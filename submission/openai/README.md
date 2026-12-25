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
(`argument-hint`, `allowed-tools`, `user-invocable`,
`disable-model-invocation` and `disable-slash-command`) is removed without weakening Claude behavior:

```bash
python3 submission/openai/build_bundle.py
```

Upload `dist/openai/nl-tax-agent-skills.zip`. The builder includes the Codex
manifest, skills (Markdown and YAML only, with their references), assets, license, and package README. The skills are the five public
skills (`nl-tax-knowledge`, `nl-tax-annual-return`,
`nl-tax-provisional-assessment`, `nl-tax-international-return`, `nl-tax-vat`)
plus the internal `nl-tax-shared-resources` bundle they read from. The builder
excludes the Claude manifest, taxpayer workspaces, uploads, evidence, tests,
caches, repository-local evaluation output, and Git metadata, and it refuses to build when a skill directory has no `SKILL.md` or a retired
skill (such as `nl-tax-intake` or `nl-tax-submit-companion`) is still present.

Build from the intended source revision. Verify the archive inventory, versions,
skill resources and excluded files against that revision. Record the revision,
SHA-256, review scope and host results for that exact candidate. Keep experiments
separate with `--output-dir`. October review records and old local archives are
historical and establish no approval or publication for a new build.
Update the three manifests, the workpack example version, changelog and submission notes
together at release. A GitHub release does not establish directory availability.

## Reviewer material

- The bundled rules come from official sources checked mostly by AI, not
  reviewed by a tax professional. Check disclosure, workflow-specific readiness,
  consent and redaction. Where a 2026 or 2027 form is not final, check that the full
  preparation is given with a one-line note.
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
| Codex desktop | Install from the repository marketplace in a fresh task and verify the five public skills (`nl-tax-knowledge`, `nl-tax-annual-return`, `nl-tax-provisional-assessment`, `nl-tax-international-return`, `nl-tax-vat`) are discoverable, and that `nl-tax-shared-resources` is not surfaced as a standalone workflow. Ask naturally for a human-only checklist and verify no skill name or slash command is required. |
| Agent-verified gate | Run a Q3 2026 VAT return and an ICP declaration; verify the agent-verified notice appears once per conversation and once in each saved workpack; ask for a manual-entry checklist with an open fact and verify the known amounts are shown with the open item first and no amount for it, then complete the facts and verify the full list without repeating the notice. Run an annual 2026 return and verify it gives an entry list and says once what is not final. |
| Invocation policy | Verify `nl-tax-shared-resources` does not trigger implicitly. Verify the skill that owns the workflow writes the manual-entry checklist itself, without a handoff, and only when the user explicitly asks for it or accepts its offer. |
| No-shell path | Complete a fixture with Python and shell unavailable, recording agent-performed checks. |
| Save and resume | Decline the first save offer, later ask to save, continue in a new task from the saved or attached workpack, and verify no answered screening question is asked again and no copy or variant file appears. |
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
