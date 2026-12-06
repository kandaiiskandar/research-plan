# RM1-P1.3-FINAL — Registry Reconciliation and Consolidation Report

> **FINAL STATUS (revision 2, 2026-12-06): ACCEPTED and committed under D-RM1-012** on explicit researcher authorisation, after ChatGPT review of revision 1 (the 32 RC change-log rows and both checksums). §§1–6 below are the **reviewed revision-1 text, preserved unchanged**; their "PROPOSED" wording describes the state at review time. The supplementary changes made on authorisation are in **§7**, and the repeated checks are in **§8**.

**Date:** 2026-12-06 · **Prepared by:** Claude · **Status:** **PROPOSED — prepared, not committed. Awaiting ChatGPT review and separate researcher approval** (proposed decision D-RM1-012).
**Checkpoint:** `research-test-2`, branch `j1/manuscript-v2-evidence-review`, commit `b2619e87f10a96eb067d2c202d9cb7e0c8b860ba`. RM1 — Computational Limitation Established: **NOT ACHIEVED**.

## 1. Scope and inputs

This is administrative reconciliation only:
- no experiments, source-code changes, algorithms or guarantee claims;
- no historical audit modifications;
- no scientific claim approval;
- Drive was read only.

| Input | Locator | Use |
|---|---|---|
| Research Evidence and Computational Problem Register v1.1 | Drive `1euQWAkudxp0ZL_mY4LM7M9uDzGIcqm2AJOZmiQ1Kk18`, §§14–22 | Authoritative definitions: D4 (§18), LR15–LR21 (§15), CP14–CP20 (§16), the reconciliation list (§20) and the phase status (§21) |
| Research Continuity and New-Chat Handover | Drive `1UyDLoW0Jpr9HqdKwuD4HjTViqlrXy9EUAD9K-us4csU` | Phase status (§4), priorities (§6), reconciliation list (§7). Consistent with v1.1 |
| PhD Research Roadmap v1.0 | Drive `1x2rOfX5a3WqoHjTdwE3fc5R-Ae4fJOtbzaP-T6PeCiQ` | Phase and milestone definitions (RM1–RM5). Unchanged |
| Six coordination files | `research/rm1/{STATE.md, DECISION-LOG.md, EVIDENCE-TRACEABILITY.md, EXPERIMENT-REGISTRY.csv, ID-REGISTRY.csv, UNRESOLVED-REGISTER.csv}` at `b2619e8` (verified equal to HEAD before editing) | Edited minimally, as below |

Every edit is listed in `reconciliation-change-log.csv`: 32 rows, each giving the previous and updated wording, source, and administrative or scientific type. **All 32 are administrative**; none changes numerical evidence.

## 2. Changes by item

| Item | Files | Change |
|---|---|---|
| **RC01 — D4** | ID-REGISTRY, UNRESOLVED (AI-01), DECISION-LOG (P-RM1-02), STATE | The existing `RM1::D4` row is **defined in place** (no duplicate ID): *Evidence-Efficient Risk Certification*, **PROVISIONAL**, with the v1.1 §18 research question and motivation (CP04, CP14–CP16, LR14, T03–T05).<br>Distinct meanings are preserved: **D4** statistical evidence efficiency; **D2** less conservative risk-controlled policies; **D5** efficient non-monotonic risk-constrained policy search.<br>`collides_with` records maritime evidence item **D-4** and **LQ02-D4** as different meanings.<br>AI-01 becomes *identifier definition resolved; scientific investigation OPEN*. Not a selected contribution; no novelty |
| **RC02 — literature IDs** | ID-REGISTRY | Added `RM1::LR15` (Conformal Risk Control, ICLR 2024, arXiv:2208.02814; *prior targeted review*), `LR16` (Utility-Directed Conformal Prediction, ICLR 2025; *screened*), `LR17` (Gibbs, Cherian and Candès, Conformal Prediction with Conditional Guarantees; *screened*), `LR18` (Calibrated Selective Classification, arXiv:2208.12084; *screened*), `LR19` (Conformal Inverse Optimization for Adherence-Aware Prescriptive Analytics, SSRN 4970102; *screened*), `LR21` (Conformal Policy Control, 2026, PMLR v306; *screened*).<br>Only the details in v1.1 §15 are recorded. **Missing authors, years and locators are marked "not inferred".** Screened is distinguished from fully reviewed. Existing LR14, LR20 and LR22 were not renumbered or edited |
| **RC03 — computational problems** | ID-REGISTRY | Added `RM1::CP14`–`CP20` with the exact v1.1 §16 associations: CP14 and CP15 (LR14); CP16 (LR14 discussion, novelty unverified); CP17 (LR20); CP18 (not a defect by itself); CP19 (LR22); CP20 (LR22, unresolved). All are provisional problem candidates or established methodological properties, **not verified original gaps**. Each carries the note not to conflate CP with CL |
| **RC04 — TR-25** | EVIDENCE-TRACEABILITY | The historical row is preserved. Its trace status now reads `CONTRADICTION_UNRESOLVED (historical; RESOLVED in T05 — see CX-01, TR-44)`, with a matching note. Nothing was deleted or overwritten. CX-01 was already RESOLVED (D-RM1-011) |
| **RC05 — TR-43** | EVIDENCE-TRACEABILITY, EXPERIMENT-REGISTRY (v1.6 `arithmetic_verified`) | Attribution split by agent.<br>**Claude:** all 1,660 bounds.<br>**ChatGPT:** 114 historical search-trace bounds, 1,410 enumerated threshold bounds and selected verification calculations — not every grid bound.<br>The 76 supplementary replay bounds (TR-47) are recorded as a separate analysis, not part of the 1,660. No numerical value changed |
| **RC06 — STATE.md** | STATE | §3 stale "None independently reproduced" now lists the **four** P1.3 reproductions (v1.3, v1.6, v1.9, v2.0) with their decision IDs and accepted qualifications. Priorities are now **D2, D4, D5**, with **D1** supporting and **D3** deferred (no independent protective-omission labels). The D4 and D5 rows are kept separate. Blocker 2 (D4 undefined) is marked as proposed-resolved. Header and ID count updated (322 → 335) |
| **RC07 — phase boundaries** | STATE, DECISION-LOG (P-RM1-04) | P-RM1-04 is struck through as *resolved under P1.3*, with its original wording kept visible, plus the boundary statement: recovery, preservation and reproduction belong to **P1.3**; **P1.4** is the consolidated scientific validity assessment. STATE now records the phase status in §3 below |

**Phase status after reconciliation:**

| Phase | Status |
|---|---|
| P1.1 | provisional |
| P1.2 | provisional |
| P1.3 historical reproduction | completed with qualifications |
| P1.3 final consolidation | prepared, awaiting researcher review |
| P1.4 | pending (not started) |
| P1.5 | pending |
| P1.6 | pending |
| T06 | NOT STARTED |
| RM1 | NOT ACHIEVED |

P1.4 is **not** marked completed.

**Proposed decision:** `D-RM1-012` has been appended to DECISION-LOG with status **PROPOSED — no approval has been given**. D-RM1-001…011 are byte-unchanged (append-only check, §4).

**Not changed:** frozen research questions, thresholds, approved historical specifications, any audit directory, `evidence/`, CLAUDE.md, source code, Drive.

## 3. Resulting counts

| Register | Before | After |
|---|---|---|
| ID-REGISTRY qualified IDs | 322 | 335 (+6 LR, +7 CP; D4 edited in place) |
| EVIDENCE-TRACEABILITY claims | 50 | 50 (TR-25 and TR-43 annotated) |
| EXPERIMENT-REGISTRY records | 63 | 63 (one cell: v1.6 `arithmetic_verified`) |
| UNRESOLVED-REGISTER entries | 55 | 55 (AI-01 updated) |
| DECISION-LOG decisions | D-RM1-001…011 | + D-RM1-012 (**PROPOSED**) |
| Limitation findings CL | 32 | 32 |

## 4. Cross-register consistency checks

| # | Check | Result |
|---|---|---|
| 1 | No duplicate qualified identifiers (ID, experiment, issue, TR, decision IDs) | **PASS** |
| 2 | No unintended renumbering: all 322 prior IDs are present with the same namespace and local ID; only `RM1::D4` was edited; 13 IDs added | **PASS** |
| 3 | All evidence-claim IDs traceable: every TR row is well-formed (13 fields) with its source field | **PASS** |
| 4 | All 63 experiment and protocol records preserved, in order; one cell changed (RC05) | **PASS** |
| 5 | All scientific-claim approval flags are NO (63 / 63) | **PASS** |
| 6 | All 50 traceability claims present (TR-01…TR-50, same order) | **PASS** |
| 7 | All 32 limitation findings present (`RM1-T01::CL-01…17`, `RM1-T04::CL-18…25`, `RM1-T05::CL-26…32`) | **PASS** |
| 8 | Resolved issues keep historical traceability: 55 / 55 entries preserved; only AI-01 changed; TR-25 and CX-01 retained with cross-references | **PASS** |
| 9 | All audit and evidence manifests unchanged and valid | **PASS** (verified on the device after placement; see the task report) |
| 10 | The 30 previously staged unrelated files unchanged | **PASS** (verified on the device) |
| — | Decision log append-only (D-RM1-001…011 text unchanged) | **PASS** |

## 5. Other inconsistencies found (reported only; **not changed**, to stay within scope)

| ID | File | Observation | Suggested action (needs approval) |
|---|---|---|---|
| X1 | ID-REGISTRY | `RM1::LR14`, `LR20` and `LR22` still read `defined_in = RM1-P1.3-T01 task text (LQ02-D); register entry not seen` and `status = active; source register not accessible to Claude`. Register v1.1 §15 now supplies their entries (core extraction; arXiv:2110.01052v5, PMLR v204, arXiv:2602.20151v1) | Update their provenance and screening status from v1.1 §15 |
| X2 | STATE §1 (LQ02-D row) | Says "source documents for LR14–LR22 are not in this repository". The LTT (LR14) PDF and its markdown conversion are in `papers/sources/` and were used in T03/T04 | Correct the wording |
| X3 | EXPERIMENT-REGISTRY (v1.3, v1.9, v2.0 `arithmetic_verified`) | They credit "CONFIRMED (ChatGPT)" without itemising scope, the same pattern RC05 corrected for v1.6. Their acceptance records (T03-FINAL §2, T04-FINAL §2) do itemise ChatGPT's scope | Optionally align the wording with those records |
| X4 | UNRESOLVED UD-01…UD-15 | `required_action` reads "Audit in P1.4…". This is consistent with P1.4 as the validity assessment, but the documents are recovery items | Confirm the phase assignment during P1.4 planning |
| X5 | Register v1.1 §15 vs the task list | The task lists LR15 among items to register; v1.1 gives LR15 as a *prior targeted review*, not *screened*. It is recorded as v1.1 states | None (noted for review) |

No inconsistency was found in the counts reported by Register v1.1 §17 (63 / 322 / 50 / 55 before this reconciliation) or in the T03–T05 summaries it gives.

## 6. Not done

No Git commit or push; no branch change; P1.4 and T06 not started; nothing approved. On approval of D-RM1-012, the proposed commit scope is `research/rm1/audits/RM1-P1.3-FINAL/` plus the six coordination files.

---

## 7. Supplementary changes on authorisation (revision 2)

**Authorisation:** RM1-P1.3-FINAL — Final Review and Commit Authorisation (2026-12-06). ChatGPT accepted RC01–RC07 from the scientific-documentation perspective; the researcher authorised execution and commit. **D-RM1-012 has been finalised as the administrative acceptance decision** (DECIDED).

The change log has 36 new rows (33–68), labelled `SUPP-X1` … `SUPP-X4` and `SUPP-FINAL`; rows 1–32 are the reviewed RC rows, unchanged. **All are administrative.**

| Item | Disposition |
|---|---|
| **X1 — literature provenance** | `RM1::LR14`, `LR20` and `LR22` updated from Register v1.1 §15. The stale "register entry not seen / source register not accessible" wording is replaced. Qualified IDs are kept; source versions and locators recorded (arXiv:2110.01052v5 and Annals of Applied Statistics 2025; PMLR v204; arXiv:2602.20151v1 preprint); status *core extraction (literature extraction, not verified novelty)*; v1.1's mathematical and scientific qualifications carried into the notes. The grouped placeholder `RM1::LR15-LR19,LR21` (previously `UNKNOWN`) is marked **SUPERSEDED (historical placeholder, preserved)** and cross-referenced to the individual IDs. Not deleted |
| **X2 — source availability** | Repository verified first:<br>• LR14 (LTT), LR20 and LR22 each have a PDF in `papers/sources/` and a markdown conversion in `papers/sources/markdown/`;<br>• all six files are **staged, not committed** (`git`: not in HEAD; index `A`), i.e. among the 30 previously staged files;<br>• no sources for LR15–LR19 or LR21 are in the repository.<br>The `STATE.md` LQ02-D row now separates register entries, recovered sources, review depth (core extraction / prior targeted review / screened) and full proof review (not completed for any). It does not imply that every source was recovered |
| **X3 — verification attribution** | `arithmetic_verified` for v1.3, v1.9 and v2.0 now records Claude's and ChatGPT's verification separately, from T04-FINAL §2, T03-FINAL §2, T03-R01 §2 and TR-14. **No re-execution is attributed to ChatGPT.**<br>**Uncertainty reported:** for v2.0 the acceptance records itemise only ChatGPT's 8 minimum sample-size calculations. Of the v2.0 family minimum-n values, 59 and 131 coincide with values in that set; ChatGPT verification of 72, 99 and the 60 power cells is **not itemised**, so it is recorded as uncertain and not inferred |
| **X4 — unaudited documents** | All 15 UD entries preserved (status unchanged; nothing audited or recovered). Each `required_action` adds: P1.4 prioritises by relevance to material scientific validity questions, and auditing all 15 is **not** a mandatory P1.4 completion criterion. The same is recorded in `STATE.md` |
| **X5 — LR15** | Kept as *prior targeted review, not core extraction*. No change |

**Decision content (D-RM1-012):**
- **Accepted:** RC01–RC07 and the X1–X5 dispositions.
- **Research directions:** D4 PROVISIONAL; D5 PROVISIONAL; D1 supporting; D3 deferred; investigation priorities D2, D4, D5. **No final PhD contribution selected.**
- **Phase status recorded in `STATE.md`:** P1.1 and P1.2 provisional; **P1.3 consolidated and accepted with scientific qualifications**; **P1.4 ready to begin, not completed**; P1.5 and P1.6 pending; **T06 NOT STARTED**; **RM1 NOT ACHIEVED**.

**Final register counts:**

| Register | Count |
|---|---|
| ID-REGISTRY qualified IDs | 335 (322 + 13; 5 edited in place: LR14, LR20, LR22, the LR15-LR19,LR21 placeholder, D4) |
| Traceability claims | 50 |
| Experiment and protocol records | 63 (arithmetic_verified cells of v1.3, v1.6, v1.9, v2.0 annotated) |
| Issue records | 55 (AI-01 and UD-01…15 annotated) |
| Decisions | D-RM1-001…012 |
| Limitation findings | CL-01…32 |
| Scientific-claim approval flags | all NO |

## 8. Repeated cross-register checks (revision 2)

All PASS, compared against the committed versions at `b2619e8`:
- no duplicate IDs in any register (ID 335, experiment 63, issue 55, TR 50, decisions 12);
- decision log append-only (D-RM1-001…011 unchanged);
- no qualified ID deleted or renumbered (322 → 335);
- 63 experiment records in the same order, with only the 4 intended cells changed;
- every approval flag NO;
- 32 CL findings present;
- 55 issue records present, with item and location unchanged;
- TR-25 historical row kept with its cross-reference;
- D4 and D5 PROVISIONAL; the LR and CP additions present; the placeholder superseded;
- no residual "PROPOSED" status for D-RM1-012.

Audit and evidence manifests and the staged set are verified on the device immediately before the commit (task completion report).

## 9. Remaining inconsistencies (not changed)

- **v2.0 ChatGPT verification scope** is partly unitemised (X3 above). The uncertainty is recorded rather than resolved.
- **Six LR14/LR20/LR22 source files are staged but uncommitted**, among the 30 unrelated staged files outside this commit's scope. Until they are committed, the repository locations in `STATE.md` exist in the working tree and index only.
