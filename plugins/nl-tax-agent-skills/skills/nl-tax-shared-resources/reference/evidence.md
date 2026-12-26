# Evidence and extraction boundaries

Read shared documents where the user provided them; never copy, move, rename,
convert, or rewrite them. Recording a document in `## Sources` classifies what
it shows — it does **not** decide deductibility, box placement, or partner
allocation.

## Contents

- Data minimization and prohibited identifiers
- Typed figures vs. documentary prerequisites
- Document traps and conflicts
- Note freshness

## Data minimization and prohibited identifiers

Apply `../boundaries.md` §3 strictly to every chat recap, `## Sources` row,
provenance quote, and saved workpack:

- **Never extract or store:** BSN, full IBAN or account number, policy /
  contract / *aanslag* / reference number (`polisnummer`, `contractnummer`,
  `aanslagnummer`, `kenmerk`), passwords or PINs, identity-document details
  (note only presence if shared), medical diagnoses or treatment descriptions,
  file hashes, or copied document text beyond a short safe quote.
- **Medical expenses:** record category totals only (e.g., `zorgkosten: €1,200`),
  never diagnoses, treatments, or provider details beyond insurer/category.
- **Account disambiguation:** use masked last 4 digits (`****1234`) only when
  needed to tell two accounts at the same bank apart.
- **Cross-border, VAT, ICP and OSS exclusions:** never store foreign tax or
  account IDs, real customer VAT numbers, VAT/IOSS registration or verification
  reference numbers, certificate numbers, invoice IDs, or payment references.
  Use safe aliases (`Customer A`, `Supplier B`) and record verification status
  and date separately.
- **Identifiers in filenames or quotes:** replace the filename with provider
  name and tax year (e.g., `ABN AMRO — jaaroverzicht 2025`), and strip any
  identifier from quotes.
- **Personal dates and addresses:** prefer AOW status + transition month,
  child age bands relevant to IACK, residence period dates, and safe labels
  (`home 1`) over raw dates of birth or street addresses. In M/C work, for 2025
  and 2026, never record a birth date, genuine name or street address; exact
  residence, work and insurance dates stay.

Format each `## Sources` row concisely:
`F# — safe provider & document label (type, tax year, owner, location/values taken; extracted | needs review)`.

## Typed figures vs. documentary prerequisites

- **Typed chat figures (`U`) are valid sourced input** for ordinary amounts and
  can support `review_ready`. Having no uploaded files is never itself a gap.
- **Documentary prerequisites** still apply where official Dutch tax rules
  require an issued decision or finalized accounts — earlier workpacks or
  recollections cannot establish these balances:
  - finalized *jaarrekening* / *jaarstukken* (a draft set stays a review
    question, not final figures);
  - official RVO declaration (*verklaring* / *beschikking*) for EIA, MIA or
    Vamil;
  - official *verliesbeschikking* (loss carry-forward/back);
  - official *beschikking niet-gerealiseerde zelfstandigenaftrek*;
  - official *aanslag Zvw* / *voorlopige aanslag Zvw* for Zvw baseline figures;
  - official *beschikking* or filed return confirmation for baseline VAT or
    provisional amounts (a bank payment or draft workpack alone cannot
    establish originally declared VAT rubric totals).
- **Baseline provenance (`B`):** always trace a baseline figure to its source
  (`B:F1` for a shared *beschikking*/return, or `B ("current VA €...",
  YYYY-MM-DD)` when read out by the taxpayer).

## Document traps and conflicts

- **Pension statements:** distinguish a payment-year statement (proves pension
  actually paid and *loonheffing* withheld in the tax year) from a Uniform
  Pensioenoverzicht (**UPO** — shows accrual/projection only and **never**
  proves payment or withholding). If ambiguous, mark `needs review` and do not
  extract payment/withholding figures.
- **WOZ-beschikking:** distinguish business-premises WOZ from own-home WOZ, and
  check the *waardepeildatum* (1 January of the year *before* the tax year for
  own home).
- **Lijfrente statements:** if one statement informs both Box 1 *lijfrente*
  deduction and another section, record it once in `## Sources` and cite that
  same `F#`.
- **Conflicting sources:** when two documents, or a document and a chat value,
  disagree, keep both visible as `needs review`, describe the discrepancy, and
  ask the taxpayer which controls. Never pick one silently.
- **Unreadable documents:** if a file is corrupt, encrypted, or illegible,
  extract nothing and ask for a readable copy or typed figures.
- **Context compaction:** never reconstruct or guess a numeric amount that is
  no longer visible verbatim in the conversation or saved workpack — reconfirm
  it with the taxpayer.

## Note freshness

The first time a knowledge note is opened in a session for an active topic,
check its `last_checked` header date. If it is more than 12 months old, add a
nonblocking **Warning** naming the stale sources by title. Never check or warn
about notes that do not apply to the taxpayer's case.
