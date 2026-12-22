#!/usr/bin/env python3
"""Build a clean OpenAI submission bundle from the cross-host source plugin."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
SOURCE_PLUGIN = REPO / "plugins" / "nl-tax-agent-skills"
DEFAULT_OUTPUT = REPO / "dist" / "openai" / "nl-tax-agent-skills"
PLUGIN_DIRS = (".codex-plugin", "assets", "skills")
PLUGIN_FILES = ("LICENSE", "README.md")
# Skills retired from the plugin: their content was merged into the five public
# skills and nl-tax-shared-resources. A stale copy must never ship.
RETIRED_SKILLS = {
    "nl-tax-evidence-indexer",
    "nl-tax-box1-home",
    "nl-tax-box2",
    "nl-tax-box3",
    "nl-tax-winst",
    "nl-tax-partner-deductions",
    "nl-tax-vat-adjustments",
    "nl-tax-intake",
    "nl-tax-annual-return-2026",
    "nl-tax-vat-return",
    "nl-tax-vat-correction",
    "nl-tax-icp",
    "nl-tax-oss",
    "nl-tax-field-mapper",
    "nl-tax-submit-companion",
}
CLAUDE_ONLY_KEYS = {
    "allowed-tools",
    "argument-hint",
    "disable-model-invocation",
    "disable_model_invocation",
    "disable-slash-command",
    "user-invocable",
}
# Keys the Claude Code plugin reads but the Agent Skills specification does not
# allow. `allowed-tools` is a specification key, so a spec-only export keeps it.
CLAUDE_CODE_PLUGIN_KEYS = CLAUDE_ONLY_KEYS - {"allowed-tools"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the skills-only OpenAI Plugin Directory bundle."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output plugin directory (default: dist/openai/nl-tax-agent-skills).",
    )
    parser.add_argument(
        "--zip-path",
        type=Path,
        help="Output ZIP path (default: <output-dir>.zip).",
    )
    parser.add_argument(
        "--spec-skills-dir",
        type=Path,
        help=(
            "Instead of the bundle, write a copy of the Claude plugin's skills "
            "with only the Claude Code plugin keys removed (allowed-tools kept), "
            "for `skills-ref validate`."
        ),
    )
    return parser.parse_args()


def _frontmatter_bounds(text: str, path: Path) -> tuple[int, int]:
    if not text.startswith("---\n"):
        raise ValueError(f"missing YAML frontmatter: {path}")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"unterminated YAML frontmatter: {path}")
    return 4, end


def sanitize_skill(path: Path, keys: set[str] = CLAUDE_ONLY_KEYS) -> int:
    """Remove the given top-level frontmatter keys from one copied SKILL.md."""
    text = path.read_text(encoding="utf-8")
    start, end = _frontmatter_bounds(text, path)
    lines = text[start:end].splitlines()
    kept: list[str] = []
    removed = 0
    skipping_value = False
    for line in lines:
        if skipping_value:
            if not line or line.startswith((" ", "\t")):
                continue
            skipping_value = False
        stripped = line.lstrip()
        key = stripped.split(":", 1)[0] if ":" in stripped else ""
        if not line.startswith((" ", "\t")) and key in keys:
            removed += 1
            skipping_value = True
            continue
        kept.append(line)
    sanitized = "---\n" + "\n".join(kept) + text[end:]
    path.write_text(sanitized, encoding="utf-8")
    return removed


def _assert_shippable_skills(skills_dir: Path) -> None:
    """Refuse retired skills and skill folders without a SKILL.md."""
    for skill_dir in sorted(path for path in skills_dir.iterdir() if path.is_dir()):
        if skill_dir.name in RETIRED_SKILLS:
            raise ValueError(f"retired skill must not ship: {skill_dir.name}")
        if not (skill_dir / "SKILL.md").is_file():
            raise ValueError(f"skill directory without SKILL.md: {skill_dir.name}")


def _marker_path(output_dir: Path) -> Path:
    """Return the sibling marker file tracking a directory created by this script."""
    return output_dir.parent / f".{output_dir.name}.nl-tax-generated"


def _expected_marker(output_dir: Path, spec_mode: bool) -> str:
    mode = "spec" if spec_mode else "bundle"
    return f"nl-tax-build-bundle:{mode}:{output_dir.name}\n"


def _is_recognized_generated_dir(output_dir: Path, spec_mode: bool) -> bool:
    """Return True only when an explicit sibling marker identifies prior script output."""
    marker = _marker_path(output_dir)
    if not marker.is_file() or marker.is_symlink():
        return False
    try:
        return marker.read_text(encoding="utf-8") == _expected_marker(output_dir, spec_mode)
    except OSError:
        return False


def _assert_safe_output(output_dir: Path, *, spec_mode: bool = False) -> Path:
    if output_dir.is_symlink():
        raise ValueError(f"output directory must not be a symlink: {output_dir}")
    output = output_dir.resolve()
    source = SOURCE_PLUGIN.resolve()
    repo = REPO.resolve()
    if output == repo or output == source:
        raise ValueError("output directory must not replace the repository or source plugin")
    if source in output.parents:
        raise ValueError("output directory must not be inside the source plugin")
    if output in source.parents or output in repo.parents:
        raise ValueError("output directory must not be an ancestor of the repository or source plugin")
    if output.exists():
        if not output.is_dir():
            raise ValueError(f"output path exists and is not a directory: {output}")
        if any(output.iterdir()) and not _is_recognized_generated_dir(output, spec_mode):
            raise ValueError(
                f"refusing to overwrite non-empty unrecognized directory: {output}"
            )
    return output


def _assert_safe_zip_path(zip_path: Path, output_dir: Path) -> Path:
    if zip_path.is_symlink():
        raise ValueError(f"ZIP path must not be a symlink: {zip_path}")
    resolved = zip_path.resolve()
    source = SOURCE_PLUGIN.resolve()
    if resolved == source or source in resolved.parents:
        raise ValueError("ZIP path must not be inside the source plugin")
    if resolved == output_dir or output_dir in resolved.parents:
        raise ValueError("ZIP path must not be inside the output directory")
    if resolved.exists():
        if resolved.is_dir():
            raise ValueError(f"ZIP path is an existing directory: {resolved}")
        if resolved.suffix.lower() != ".zip":
            raise ValueError(f"refusing to overwrite non-.zip file: {resolved}")
    return resolved


def _tracked_source_paths(paths: tuple[str, ...]) -> list[str]:
    """List git-tracked files under SOURCE_PLUGIN for the given relative paths."""
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", *paths],
        cwd=SOURCE_PLUGIN,
        check=True,
        capture_output=True,
        text=True,
    )
    entries = [entry for entry in result.stdout.split("\0") if entry]
    if not entries:
        raise ValueError(f"no git-tracked files found under {SOURCE_PLUGIN} for {paths}")
    return entries


def _copy_tracked_files(dest_root: Path, rel_paths: list[str], *, strip_prefix: str = "") -> None:
    """Copy tracked files into dest_root, refusing symlinks."""
    for rel in rel_paths:
        src = SOURCE_PLUGIN / rel
        if src.is_symlink() or any(
            parent.is_symlink()
            for parent in src.parents
            if parent != SOURCE_PLUGIN and SOURCE_PLUGIN in parent.parents
        ):
            raise ValueError(f"refusing to package symlink: {src}")
        if not src.is_file():
            raise ValueError(f"tracked source file is missing: {src}")
        out_rel = rel[len(strip_prefix) :] if strip_prefix and rel.startswith(strip_prefix) else rel
        target = dest_root / out_rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)


def _replace_directory(staged_dir: Path, output_dir: Path, *, spec_mode: bool) -> None:
    if output_dir.exists():
        shutil.rmtree(output_dir)
    shutil.move(str(staged_dir), str(output_dir))
    _marker_path(output_dir).write_text(
        _expected_marker(output_dir, spec_mode), encoding="utf-8"
    )


def build_bundle(output_dir: Path, zip_path: Path | None = None) -> tuple[Path, Path, int]:
    output = _assert_safe_output(output_dir, spec_mode=False)
    zip_target = _assert_safe_zip_path(
        zip_path or output.with_suffix(".zip"),
        output,
    )

    tracked = _tracked_source_paths((*PLUGIN_DIRS, *PLUGIN_FILES))
    output.parent.mkdir(parents=True, exist_ok=True)
    zip_target.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(dir=output.parent, prefix=".nl-tax-stage-") as tmp:
        staged_dir = Path(tmp) / output.name
        staged_dir.mkdir(parents=True, exist_ok=True)
        _copy_tracked_files(staged_dir, tracked)
        _assert_shippable_skills(staged_dir / "skills")
        removed = sum(sanitize_skill(path) for path in staged_dir.glob("skills/*/SKILL.md"))

        fd, tmp_zip_name = tempfile.mkstemp(dir=zip_target.parent, prefix=".nl-tax-", suffix=".zip.tmp")
        os.close(fd)
        tmp_zip = Path(tmp_zip_name)
        try:
            with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                for path in sorted(p for p in staged_dir.rglob("*") if p.is_file()):
                    relative = path.relative_to(staged_dir.parent).as_posix()
                    info = zipfile.ZipInfo(relative, date_time=(1980, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    archive.writestr(info, path.read_bytes())

            _replace_directory(staged_dir, output, spec_mode=False)
            os.replace(tmp_zip, zip_target)
        except Exception:
            tmp_zip.unlink(missing_ok=True)
            raise

    return output, zip_target, removed


def export_spec_skills(output_dir: Path) -> tuple[Path, int]:
    """Copy tracked plugin skills with only Claude Code plugin keys removed."""
    output = _assert_safe_output(output_dir, spec_mode=True)
    tracked = _tracked_source_paths(("skills",))
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(dir=output.parent, prefix=".nl-tax-spec-") as tmp:
        staged_dir = Path(tmp) / output.name
        staged_dir.mkdir(parents=True, exist_ok=True)
        _copy_tracked_files(staged_dir, tracked, strip_prefix="skills/")
        _assert_shippable_skills(staged_dir)
        removed = sum(
            sanitize_skill(path, CLAUDE_CODE_PLUGIN_KEYS)
            for path in staged_dir.glob("*/SKILL.md")
        )
        _replace_directory(staged_dir, output, spec_mode=True)

    return output, removed


def main() -> None:
    args = parse_args()
    if args.spec_skills_dir:
        output, removed = export_spec_skills(args.spec_skills_dir)
        print(f"Spec-only skills directory: {output}")
        print(f"Removed {removed} Claude Code plugin frontmatter field(s)")
        return
    output, zip_path, removed = build_bundle(args.output_dir, args.zip_path)
    print(f"OpenAI bundle directory: {output}")
    print(f"OpenAI bundle ZIP: {zip_path}")
    print(f"Removed {removed} Claude-only frontmatter field(s)")


if __name__ == "__main__":
    main()
