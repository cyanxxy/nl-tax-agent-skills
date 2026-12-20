## Manual-entry checklist

<!-- Content spec for the "## Manual-entry checklist" section of the workflow's
workpack. Show the same content in the conversation. Write it into the saved
workpack only while save consent is active in this conversation (checked in the
conversation, never from the file's save_consent), replacing "not requested"
or the previous checklist; never as a separate file. Never copy a value from
a stale map or from the previous checklist; when a fact affecting a mapped
value, field, eligibility/allocation, or route changes after generation, the
owning workflow adds the STALE line at the top of this section, and only
regeneration followed by a new checklist request removes it.
A rebuilt checklist replaces the previous one, STALE line included. For provisional workpacks
use the matching year, identity, form and dates from
../nl-tax-shared-resources/reference/provisional-tax-years.md. Replace every
[bracketed] instruction; drop subsections that do not apply. -->

> **HUMAN-ONLY PORTAL STEPS.** You, the taxpayer or an authorized human,
> perform every portal step below on your own device. The assistant does not
> open or operate Mijn Belastingdienst, enter values, click controls, sign,
> send, or submit.

Workflow: [annual_2025 / provisional_2026_request / provisional_2026_change / provisional_2026_review / provisional_2026_stopzetten / provisional_2027_request / provisional_2027_change / provisional_2027_review / provisional_2027_stopzetten / vat_<year>_<period> / vat_correction_<year>_<period> / icp_<year>_<period> / oss_<scheme>_<year>_<period> / international_2025_<migration|nonresident>]
[For vat_*, vat_correction_*, icp_*, oss_* and international_2025_* workflows, add the line: "The rules in these notes were checked earlier by the agent against the official sources, not reviewed by a tax professional." For provisional_2027_* workflows, add the line: "The 2027 rules in these notes were checked earlier by the agent against the official Belastingdienst pages, not reviewed by a tax professional." Omit both for annual_2025 and provisional_2026_*.]
Prepared: [date]
Based on: [workpack STATUS; field map readiness, or "no field map for this subflow"]

### 1. Blockers: resolve these before you open the portal

[If `generation_confirmed` is false, or the Field map summary or Appendix B
carries a line that starts with STALE, list only the stale blocker, "The field
map predates the change to <fact> (<date>); the workpack and field map must be
regenerated before use.", and stop: no warnings, no steps, and no values until
regeneration re-runs the field mapper. A STALE line only on the previous
checklist is not a blocker: build this checklist from the current map and
replace the previous one.
Otherwise list every item that must be resolved first, each with its ID:
- `MISSING - enter manually` rows and **unsettled** `manual_review_required`
  rows from the Field map summary (rows whose value, choice, or tax treatment
  is still open; confirmed `manual_review_required` rows such as a confirmed
  expected-profit forecast or a confirmed partner split go under **Warnings**
  as "check this" items instead);
- blocking Q-IDs in Open questions and M-IDs in Missing information;
- unconfirmed assumptions;
- each open source-conflict item (two official pages that disagree), with the
  instruction to compare the portal's figure with both pages; the rest of the
  checklist is still produced;
- for a provisional review (provisional_2026_review or
  provisional_2027_review): Review questions rows that are open or whose
  recommended action is the change subflow;
- for a change: "Prepare and verify the complete dataset; the change form
  requires all applicable categories, not only the changed item.";
- for stopzetten: a passed stopzetten cutoff (1 October 2026 for 2026,
  1 October 2027 for 2027).]
[If there are none, write "No blockers."]
[A field map is expected for annual, provisional request, provisional
change, the VAT return or correction, ICP, OSS/IOSS, and the 2025 M/C return
only. Do not list a missing field map as a blocker for provisional
review or stopzetten.]

### 2. Warnings

[Confirmed `manual_review_required` rows to double-check in the portal (e.g.
confirmed business profit forecast or confirmed partner split), low-confidence
rows, non-material administrative checks (e.g. whether an earlier payment was
booked), and user-accepted assumptions (A-IDs) to verify while entering values.]

### 3. Before you start

- [ ] You have this workpack open beside the portal, including the Field map summary when this workflow has one.
- [ ] You have the documents listed in Documents and sources at hand.
- [ ] [If fiscal partner: you know whether you file together or separately. Together, both partners review and sign. Separately, each partner signs their own return and the shared allocation entries stay consistent across both returns.]
- [ ] [If someone else files for you: their authorization has been checked.]

### 4. Steps

[Workflow-specific human steps from the matching submit-step reference, every
portal action with an explicit human subject such as "**You (the taxpayer):**".
Cross-reference field-map rows only for annual, provisional request,
provisional change, the VAT return or correction, ICP, OSS/IOSS, or the 2025
M/C return, printing a double-entry fact once per screen path. For a VAT
return or correction, list only `manual_entry` rubric rows; the internal rows
`vat.5a.vat`, `vat.total.balance` and `vat.correction.delta` are check
amounts to compare with the form's own totals, never values to enter:

| Step | Portal label | Value to enter | Source | field_id |
|---|---|---|---|---|

For review, use the Review questions rows.
For stopzetten, do not invent field-map rows.]

### 5. Final human review

- [ ] I compared every entered value with the Field map summary or the workpack.
- [ ] I resolved or consciously accepted every blocker and warning above.
- [ ] I reviewed the portal's own summary before deciding to sign and send.

### 6. After sending

- [ ] I saved the confirmation/receipt.
- [ ] I noted the date I sent it.
- [ ] If annual: I recorded the expected definitieve-aanslag timeframe.
- [ ] If provisional: I noted the response timing shown in Mijn Belastingdienst or the confirmation.
- [ ] I kept my documents for my records; for winst uit onderneming, I followed AWR article 52 (`law_awr_artikel_52`) via `nl-tax-shared-resources/knowledge/years/2025/entrepreneur/winst-en-kosten.md`.

### Authorization check

- [ ] I am submitting my own return
- [ ] OR: I am authorized to submit on behalf of the taxpayer
- [ ] I understand paper filing is outside this supported online workflow unless exact official guidance has been added for my case
