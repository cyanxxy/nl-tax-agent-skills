# Annual 2026 output contract

Use the shared single-file and provenance rules in
`../../nl-tax-shared-resources/runtime-workpack-files.md` and the filled
`../templates/annual-2026-workpack.md`. Appendix A uses format `nl-tax-workpack`, version `2.0`, plugin
`0.8.8`, workflow `annual_2026`, tax_year `2026` and exactly the flow section
keys. Actual evidence coverage is recorded in profile rows, not inferred from
the workflow name.

Readiness stays `draft`, including after year-end or generation confirmation.
Keep named source-content, annual-schema and missing year-end-evidence blockers
in the status banner, Open questions, Missing information and Appendix A
`sections.<key>.open`. The mapping step carries these blockers
into Appendix B. Each unknown has a Q-ID
and a missing-item link; zero and not-applicable positions have evidence. Cite
only consulted source IDs. No provisional forecast may be silently promoted to
final annual evidence. The 2026 Box 3 own-use addition belongs only to the
actual-return comparison, never to the fictitious return.

The map (`annual_return`, tax year 2026) follows
`annual-2026-field-map.md`; conceptual `annual2026.*` rows are `internal_routing`. No manual-entry amount
table or checklist is available. Changed facts that feed the map invalidate
confirmation and mark any previous output stale.

The `maximum_readiness` in `../../nl-tax-shared-resources/reference/workflow-scopes.yaml` is draft; retain this
ceiling even if individual evidence, source-content or schema checks are
complete. Only a plugin release that activates the exact scope and a map built from the published form can
change it. Do not offer a checklist containing entry amounts in this bundle.
