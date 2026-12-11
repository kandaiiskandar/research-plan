# 01 — RQ Authority Matrix

Task J1-P0 · baseline `bb0dfc9b28e4c35f4c17dfd2afb8d230ae291813` · prepared 2026-11-22 by Claude (local agent)
Status: **agent-reported, not yet independently reviewed.** Nothing here resolves the RQ question; it records the evidence for the researcher and supervisor.

## 1. Documented precedence

The September 21 handover (`docs/analysis/SESSION-HANDOVER-2026-09-21.md`) and Protocol v1.0 §9 give this order for research framing:

1. `docs/analysis/final-research-chain-lock.md` — "Authoritative specification. Subsequent canonical revisions must follow this document." (lock, line 4)
2. `docs/analysis/canonical-revision-report.md`
3. `docs/analysis/experiment-report-delta-l2.md`
4. `docs/analysis/rq-finalisation.md`
5. `docs/analysis/threshold-sensitivity-analysis.md`

`CLAUDE.md` is project-instruction text for agents, not one of the five controlling documents.

## 2. Every RQ definition found in the repository

| ID | Document and location | RQ set (abridged; exact text in §3 for the locked set) | Doc date | First / last commit | Role |
|---|---|---|---|---|---|
| RQA-01 | `docs/analysis/final-research-chain-lock.md` §E, lines 44–56 | RQ1 operational specification · RQ2 empirical characterisation and robustness · RQ3 structural warrant | 2026-09-21 | 3c70a1d / 3c70a1d (2026-09-22) | **Locked set. Controlling document 1** |
| RQA-02 | `docs/analysis/rq-finalisation.md` §C, lines 40–51 | Identical wording to RQA-01 | 2026-09-21 | 3c70a1d / 3c70a1d | Controlling document 4. §B (lines 24–38) audits every older RQ and maps it to the new set |
| RQA-03 | `docs/analysis/experiment-report-delta-l2.md` lines 132–136 | Identical wording to RQA-01 | (in 3c70a1d) | 3c70a1d / 3c70a1d | Controlling document 3 |
| RQA-04 | `docs/analysis/SESSION-HANDOVER-2026-09-21.md` lines 37–43 | Identical wording to RQA-01; "do not reintroduce" list | 2026-09-21 | 3c70a1d / 3c70a1d | Handover |
| RQA-05 | `research/path-b-rq-evidence-map.md` lines 7–17 | Identical wording, quoted verbatim from the lock | 2026-11-17 | e14917b / e14917b (2026-11-19) | Later analysis, preserves the lock |
| RQA-06 | `CLAUDE.md` lines 45–51 | RQ1 architecture design · RQ2 formal specification · RQ3 prototype implementation · RQ4 technical validation (C0/C1/C2) · ~~RQ5~~ fisher validation (struck, re-designated future work) | n/a | 359fd6a (2026-04-07) / 3c70a1d | **Pre-lock thesis RQ set**, partly updated |
| RQA-07 | `docs/analysis/research-chain-lock.md` §E, lines 78–84 | Two RQs: RQ1 "How can … be specified" · RQ2 "how often … admit a strictly smaller set" | 2026-09-21 (earlier draft) | 3c70a1d / 3c70a1d | **Superseded draft.** rq-finalisation §C notes RQ1 was strengthened because this wording was circular |
| RQA-08 | `publications/active/journal-1/evaluation-specification.md` lines 84–94 | RQ-J1 Safety Dominance proof · RQ-J3 C2 vs C1/C0 divergence · RQ-J4 component of governance pair; banner says RQ-J2 removed, RQ-J4 merged into RQ-J3, mapping to thesis RQ2/RQ3 | 2026-09-10, banner 2026-09-21 | 134c302 / 3c70a1d | Journal 1 evaluation design, updated with a mapping banner |
| RQA-09 | `publications/active/journal-1/research-design.md` lines 27–34, 64, 222 | RQ-J1 to RQ-J4, **RQ-J2 (latency) still listed as active** | 2026-09-10 | cdc6608 / 134c302 (2026-09-10) | **Stale: last changed before the lock.** Lock §U item 8 lists it as "revision required" |
| RQA-10 | `publications/active/journal-1/submissions/v1-initial-submission/manuscript.md` lines 99–104, 1095 | RQ-J1 to RQ-J4, RQ-J2 "not answered in this paper" | submitted | cdc6608 / ed73e22 (2026-09-14) | **Submitted V1. Immutable by protocol** |
| RQA-11 | `data/amict-conference-rebuild/rq-narrative-freeze.md` lines 24–48 | Conference RQ1 specify and verify · RQ2 how often outcomes differ · RQ3 how divergence differs under alternative data configuration | 2026-09-14 | dba4e89 / dba4e89 | AAI/AMICT conference paper only. Pre-dates the lock |

## 3. Locked RQ1–RQ3, exact text (lock §E, lines 46–50)

> **RQ1 — Operational specification.** Can AI participation and admissible advisory scope be specified as two separate state-conditioned functions over a classified multi-component environmental state such that classification remains total and the containment property is preserved when some conceptually required components are structurally unavailable — and which elements of that specification must be decided by the designer rather than derived from published sources?

> **RQ2 — Empirical characterisation and robustness.** Over a multi-year historical environmental record for the deployment site, how frequently does the intermediate safety state produce a stricter admissible recommendation set than a participation-only gate, and how sensitive is that frequency to defensible environmental-threshold and data configurations?

> **RQ3 — Structural warrant of the multi-component classifier.** Which components of the environmental state actually determine the intermediate classification at the deployment site, and is the multi-component structure warranted by the evaluated record?

Byte check: the RQ1–RQ3 paragraphs in RQA-02, RQA-03, RQA-04 and RQA-05 match RQA-01 word for word (read on 2026-11-22).

## 4. Differences between versions

| Older item | Where it went (per `rq-finalisation.md` §B, lines 26–36) |
|---|---|
| CLAUDE.md RQ1 architecture design | Merged into locked RQ1 |
| CLAUDE.md RQ2 formal specification | Merged into locked RQ1 |
| CLAUDE.md RQ3 prototype implementation | Removed as an RQ; kept as an implementation chapter |
| CLAUDE.md RQ4 technical validation | Rewritten as locked RQ2 ("validation" dropped: no incident record) |
| CLAUDE.md RQ5 fisher validation | Future work; not conducted |
| RQ-J1 Safety Dominance proof | Demoted to supporting formal property P3 |
| RQ-J2 target-hardware latency | Removed; deferred deployment evaluation |
| RQ-J3 C2 vs C1/C0 divergence | Merged into locked RQ2 |
| RQ-J4 component attribution | Merged into locked RQ3 |
| Conference RQ1–RQ3 (RQA-11) | Not addressed by rq-finalisation. Conference-paper scope; the AAI paper is accepted and its RQs are not the thesis set |

## 5. Current authority assessment

**Provisional authority: RQA-01 (lock §E), used provisionally in this package as the task instructs.** Reasons, all documentary:

- The lock declares itself authoritative (line 4) and sits first in the documented precedence.
- rq-finalisation §B is an explicit, item-by-item audit of the CLAUDE.md and RQ-J sets that maps each into the locked set. The CLAUDE.md table is therefore **not a rival definition but a stale one**: the mapping already exists.
- The canonical revision deliberately struck only CLAUDE.md RQ5 (`canonical-revision-report.md` line 27), because lock §S required only that change for CLAUDE.md's RQ lines (§S rows for lines 49, 51, 86, 107). CLAUDE.md RQ1–RQ4 were never in scope for the revision.

**What the documents do not establish:**

- No supervisor sign-off of RQ1–RQ3 was found anywhere in the repository. `research/supervisor-decision-memorandum.md` (d1c35e9, 2026-11-17) is the researcher's memo *to* the supervisory team recommending that RQ1–RQ3 be retained. `research/supervisor-comments-path-b.md` and `-v2.md` (e14917b) are rehearsal comments that state "Not Prof. Rayner Alfred's views — do not represent them as his".
- Those rehearsal comments propose **demoting RQ1 to methodology** (`supervisor-comments-path-b.md` line 45 and row 3 at line 95; `-v2.md` line 79). This is an open proposal, not a decision.

## 6. Items requiring researcher or supervisor confirmation

| ID | Item | Who |
|---|---|---|
| RQC-01 | Confirm lock RQ1–RQ3 as the authoritative thesis and Journal 1 RQ set (ledger D-007) | Supervisor |
| RQC-02 | Decide whether RQ1 stays an RQ or becomes methodology, as the rehearsal comments propose | Researcher, then supervisor |
| RQC-03 | Decide whether to update CLAUDE.md lines 45–51 to the locked set. Until then, any agent reading CLAUDE.md sees the old set first | Researcher |
| RQC-04 | Decide whether `research-design.md` (RQA-09) is updated or annotated as superseded, per lock §U item 8 | Researcher |
| RQC-05 | Confirm that Journal 1 V2 uses the thesis RQ1–RQ3 rather than the RQ-J numbering of V1 and the evaluation specification | Researcher |

Neither CLAUDE.md nor any other file was modified in this task.
