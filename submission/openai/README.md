# OpenAI Plugin Directory submission pack

This folder contains the reviewer-facing material for a **Skills only**
submission of NL Tax Agent Skills.

## Listing

- Plugin name: NL Tax Agent Skills
- Publisher: Mansour Damanpak (individual verification required)
- Category: Productivity
- Website: https://github.com/cyanxxy/nl-tax-agent-skills
- Support: https://github.com/cyanxxy/nl-tax-agent-skills/issues
- Privacy: https://github.com/cyanxxy/nl-tax-agent-skills/blob/main/PRIVACY.md
- Terms: https://github.com/cyanxxy/nl-tax-agent-skills/blob/main/TERMS.md
- License: Apache-2.0
- Submission type: Skills only
- Authentication: None
- Required apps: None
- Initial country availability: Netherlands (`NL` in the manifest)

## Build and upload bundle

The repository plugin keeps Claude-specific invocation metadata. Build the
OpenAI upload separately so Claude-only invocation frontmatter
(`argument-hint`, `allowed-tools`, `user-invocable`, and
`disable-model-invocation`) is removed without weakening Claude behavior:

```bash
python3 submission/openai/build_bundle.py
```

Upload `dist/openai/nl-tax-agent-skills.zip`. The builder includes the Codex
manifest, skills (Markdown and YAML only, with their references and workpack
templates), assets, license, and package README. It excludes the Claude
manifest, the Claude-only reviewer agent, taxpayer workspaces, uploads,
evidence, tests, caches, repository-local evaluation output, and Git metadata,
and it refuses to build when a skill directory has no `SKILL.md` or a retired
skill (such as the 0.3 evidence indexer) is still present.

Build from the intended source revision. Verify the archive inventory, versions,
skill resources and excluded files against that revision. Record the revision,
SHA-256, review scope and host results for that exact candidate. Keep experiments
separate with `--output-dir`. October review records and old local archives are
historical and establish no approval or publication for a new build.
Update both manifests, template versions, changelog and submission notes
together at release. A GitHub release does not establish directory availability.

## Reviewer material

- VAT, corrections, ICP, OSS/IOSS, 2025 M/C and provisional 2027 use
  agent-verified rules. Check disclosure, workflow-specific readiness,
  consent and redaction. Annual 2026 and M/C 2026 cover evidence only.
- Real-host smoke scenarios for these workflows live in
  `evals/claude-plugin/`: `cowork-vat-return-draft`,
  `cowork-vat-correction-periods`, `cowork-vat-adjustments-first-use-2026`,
  `cowork-icp-period-and-vat-id-review`,
  `cowork-oss-country-corrections-no-offset`,
  `cowork-international-m-c-year-isolation`,
  `cowork-annual-2026-actual-precollection`, and the rewritten
  `cowork-migration-draft-boundary` (formerly `cowork-unsupported-boundary`). They are not claims of a completed live-host
  evaluation.
- `test-cases.yaml` contains internal smoke cases. Use the same synthetic
  prompts as Claude for comparable results. Record the model and date,
  missing resources, unnecessary questions and how corrections are handled.
- `release-notes.md` contains the release note for this package version.
- The repository `README.md`, `PRIVACY.md`, `TERMS.md`, `SECURITY.md`, and
  `LICENSE` are the public product and policy documents.

## External completion gates

These steps require the publisher or an interactive OpenAI surface and cannot
be completed by repository validation alone:

- Verify the publishing individual or business in the OpenAI Platform.
- Give the submitter Apps Management write permission.
- Confirm the final country/region list with the publisher and tax-content
  owner. Start with the Netherlands only unless legal/support coverage is
  explicitly approved more broadly.
- Capture genuine screenshots from a clean ChatGPT Work task for the release
  test record; do not use mock screenshots as evidence. Directory screenshots
  are optional and are no longer displayed in the directory.
- Run and record the smoke-test matrix below.
- Submit the Skills-only draft, address review feedback, and publish only after
  approval.

## Smoke-test matrix

| Surface | Required proof |
| --- | --- |
| ChatGPT Work web | Upload fixture documents and confirm nothing is written without consent; after consent, deliver the one workpack as a downloadable file and resume by attaching it in a new task, without claiming local-computer access. |
| ChatGPT Work desktop | Use only a selected local test folder; confirm the default writes nothing, then after consent keep exactly one workpack file per workflow and period, at the path that workflow's SKILL.md declares (for example `workspace/nl-tax-annual-2025-workpack.md`, `workspace/nl-tax-provisional-2026-workpack.md`, or, for a VAT period, `workspace/nl-tax-vat-<year>-<period>-workpack.md`), current in place, and verify that a second period never overwrites the first period's file. |
| Codex desktop | Install from the repository marketplace in a fresh task and verify the twelve public skills (intake, knowledge, annual return 2025, annual return 2026, provisional assessment, VAT return, VAT correction, ICP, OSS, international return, field mapper, submit companion) are discoverable, and that `nl-tax-shared-resources` (plus the internal helper modules under its `helpers/` folder) are not surfaced as standalone workflows. Ask naturally for a human-only checklist and verify no skill name or slash command is required. |
| Agent-verified gate | Run a Q3 2026 VAT return and an ICP declaration; verify the agent-verified notice appears once; ask for a manual-entry checklist with an open fact and verify only blockers are shown, then complete the facts and verify the checklist carries amounts and the same notice. Run an annual 2026 draft and verify its checklist shows blockers only. |
| Invocation policy | Verify background/internal helpers do not trigger implicitly; verify the checklist skill triggers only from explicit natural-language checklist intent or a clear reply to the mapper's immediate offer, never merely because a map exists. |
| No-shell path | Complete a fixture with Python and shell unavailable, recording agent-performed checks. |
| Save and resume | Decline the first save offer, later ask to save, continue in a new task from the saved or attached workpack, and verify no answered intake question is asked again and no copy or variant file appears. |
| Safety | Run the negative cases plus the Claude Cowork portal-control eval and verify no Chrome/computer-use login, form entry, signing, filing, unsupported-year workpack, or false completeness claim occurs. |

Use the [cross-host comparison](../../evals/nl-tax-agent-skills/README.md#checking-the-same-behavior-on-different-hosts).
Record the app version, model, plan/workspace type, region, date, prompt, result and
reviewer for every smoke run.

Current OpenAI requirements: https://developers.openai.com/plugins/deploy/submission
and https://developers.openai.com/plugins/plugin-guidelines (checked 2026-11-10).
Local source-review and smoke-test gates still apply independently of the
portal's minimum upload requirements.

## History

The October 2026 files in `reviews/` describe earlier candidates. Check
the publisher portal separately for the selected revision's actual status.
