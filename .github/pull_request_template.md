## What changes for the taxpayer

<!-- What the assistant now says, asks or produces differently. -->

## Checklist

- [ ] `claude plugin validate --strict plugins/nl-tax-agent-skills` passes
- [ ] Every changed tax fact cites its official source in the note, and the note's review header is updated
- [ ] Each changed rule is stated once; `SKILL.md` and its reference files agree (see `AGENTS.md`)
- [ ] No personal data, real documents or workspace files are included
- [ ] `CHANGELOG.md` updated if this changes what users get
