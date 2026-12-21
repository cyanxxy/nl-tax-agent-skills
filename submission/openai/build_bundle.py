#!/usr/bin/env python3
"""Build a clean OpenAI submission bundle from the cross-host source plugin."""

from __future__ import annotations

import argparse
import shutil
import zipfile
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
SOURCE_PLUGIN = REPO / "plugins" / "nl-tax-agent-skills"
DEFAULT_OUTPUT = REPO / "dist" / "openai" / "nl-tax-agent-skills"
PLUGIN_DIRS = (".codex-plugin", "assets", "skills")
PLUGIN_FILES = ("LICENSE", "README.md")
# Skills retired from the plugin: merged into the five public skills, or demoted
# to internal helpers under nl-tax-shared-resources/helpers/. A stale local copy must never ship.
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


def _assert_safe_output(output_dir: Path) -> None:
    output = output_dir.resolve()
    source = SOURCE_PLUGIN.resolve()
    if output == source or source in output.parents:
        raise ValueError("output directory must not be inside the source plugin")
    if output == REPO.resolve():
        raise ValueError("output directory must not replace the repository root")


def build_bundle(output_dir: Path, zip_path: Path | None = None) -> tuple[Path, Path, int]:
    output_dir = output_dir.resolve()
    _assert_safe_output(output_dir)
    zip_path = (zip_path or output_dir.with_suffix(".zip")).resolve()

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)

    for name in PLUGIN_DIRS:
        shutil.copytree(
            SOURCE_PLUGIN / name,
            output_dir / name,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
        )
    for name in PLUGIN_FILES:
        shutil.copy2(SOURCE_PLUGIN / name, output_dir / name)

    _assert_shippable_skills(output_dir / "skills")
    removed = sum(sanitize_skill(path) for path in output_dir.glob("skills/*/SKILL.md"))

    zip_path.parent.mkdir(parents=True, exist_ok=True)
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(p for p in output_dir.rglob("*") if p.is_file()):
            relative = path.relative_to(output_dir.parent).as_posix()
            info = zipfile.ZipInfo(relative, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())

    return output_dir, zip_path, removed


def export_spec_skills(output_dir: Path) -> tuple[Path, int]:
    """Copy the plugin's skills with only the Claude Code plugin keys removed."""
    output_dir = output_dir.resolve()
    _assert_safe_output(output_dir)
    if output_dir.exists():
        shutil.rmtree(output_dir)
    shutil.copytree(
        SOURCE_PLUGIN / "skills",
        output_dir,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
    )
    _assert_shippable_skills(output_dir)
    removed = sum(
        sanitize_skill(path, CLAUDE_CODE_PLUGIN_KEYS)
        for path in output_dir.glob("*/SKILL.md")
    )
    return output_dir, removed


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
