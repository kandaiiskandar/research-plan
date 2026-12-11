# RM1-P1.4-T05-P1-S01-FINAL

## Scientific Acceptance and Evidence Reconciliation v1.0 \| 7 December 2026

# 1\. Decision and scope

Recommended disposition: ACCEPT WITH QUALIFICATIONS. P1-S01 is a bounded mathematical and computational audit, not an approved research contribution. Researcher acceptance and repository integration remain pending. RM1 NOT ACHIEVED; T06 NOT STARTED. This record consolidates the preceding Pass 1 draft and audit reviews; it does not rerun historical experiments or approve new experiments.

# 2\. Evidence authority and provenance

Historical repository execution records remain authoritative for historical experiments. The P1-S01 original package, Claude independent audit directory and uploaded source scripts/results are distinct evidence strata. Prior chat reviews reported hash checks on 20 uploaded files in three batches (7+5+8), and re-execution of lec\_counterexamples.py, lec\_routing\_check.py and s01\_compare.py. Those are attributed to the prior reviews, not newly executed in this finalisation. The currently supplied eight files were inspected in context. The earlier reports and manifest could not be retrieved by the current project search; no fresh manifest validation or live Git inspection is claimed. The full independent statistical script depends on drive\_extract files and was not rerun in the last review. No external human expert review is recorded.

# 3\. Evidence locators

Repository preservation target (reported): research/rm1/audits/RM1-P1.4-T05-P1-S01/. Original package: RM1-P1-S01-verification-record.zip. Independent evidence: claude-independent/lec\_counterexamples.py and lec\_counterexamples\_output.json; lec\_routing\_check.py and lec\_routing\_check\_output.json; s01\_compare.py and comparison\_summary.json; s01\_independent\_verify.py and claude\_results.json. Prior reports: RM1-P1.4-T05-P1-S01-independent-verification-report.md, result-comparison.csv, lec-mathematical-audit.md, source-correspondence.md, provenance-reconciliation.md, environment-manifest.json, execution-log.txt and SHA256SUMS.txt (prefix RM1-P1.4-T05-P1-S01- where applicable). These locators identify supplied or previously reported evidence, not verified live paths.

# 4\. VP01–VP12 acceptance matrix

VP01 — Accept conditional-binomial/CP examples: claude\_results.json VP01 records 22,500 exact-p versus SciPy decision comparisons, 199 near-boundary high-precision checks, zero disagreement. Not a general proof or an empirical safety guarantee.

VP02 — Accept 24 exact minimum eligibility values and predecessor checks (VP02). For J=40, epsilon=.05, delta=.05, zero-event minimum 131\. Feasibility is not power.

VP03 — Accept 18 power cells under IID units, fixed eligibility probability and risk. N=100 has exact zero; N=2000,q=1 rounds to one with failure probability approximately 1.10671e-19. Not a domain sample-size recommendation.

VP04 — Accept separate T02/T04 Bonferroni, Holm and fixed-sequence examples and acyclic graphical illustration (VP04). Independently fixed ordering required. No general graph implementation approved.

VP05 — Accept constructed CIC-style illustration (VP05): P1 (99,1) p=.0387048448, P2 (100,2) p=.1182629812, P3 (180,2) p=.0053876375. Fixed sequence returns P1; equal Bonferroni returns P3. Statistical stopping is not a numerical defect. Primary-source correspondence attributed to prior audit, not newly reviewed here.

VP06 — Accept exact boundary recurrence under common allocation; 3,000 stored boundary values across six configurations, no discrepancies reported. Finite tests supplement the proof.

VP07 — Accept descending and constant-count block search within fixed nested-count specification; 1,279 cases.

VP08 — Accept count-envelope correctness within same assumptions and rightmost tie rule. No runtime advantage, general sublinear complexity or novelty demonstrated.

VP09 — Accept routing count identities and original prefix implementation within tested scope: 7,200 original pairs plus 4,000 additional corner-sum checks; latter are not an independent prefix-array implementation.

VP10 — Accept exchangeable LEC counterexample as internal mathematical finding (section 6).

VP11 — Accept IID LEC counterexample as internal mathematical finding (section 6).

VP12 — Accept identifier completeness only: T02 MF18/MA12/MR16/SV10; T03 57→25; T04 76→30. Semantic preservation remains Pass 2\.

# 5\. Search and comparison qualification

comparison\_summary.json records 1,279 cases: 1,024 exhaustive, 250 seeded, five explicit; 527 selections, 752 NULL, 166 pass–fail–pass; zero nesting or oracle/scan/block/envelope mismatches; 13 selected duplicate ties correctly resolved; 2,787 multi-candidate interval prunes in 919 cases. s01\_compare.py lines 93–161 use direct exact CDF, not the original lookup. Lines 164–214 use brute-force corner counts and direct routing. The 61 AGREE labels are not 61 independent tests: some are assigned directly (e.g. lines 51–62, 75–77, 221–224), and zip-based comparisons do not themselves guarantee equal lengths. Accept the specific documented comparisons, not a blanket automated proof. Pruning count is not runtime improvement. No benchmark was executed in this finalisation.

# 6\. LEC Theorem 3.1 — internal finding

Scope: supplied arXiv:2512.01556v3, Eq. 7, Theorem 3.1, Appendix A.1 Eq. 17, Algorithm 2, as identified in lec\_counterexamples.py lines 3–13. Exact source version was previously reviewed; final published version not established here. At alpha=1/5, five calibration observations, six exchangeable observations with scores 0..5 and error only at 0, acceptance occurs precisely when error is held out. P(accept)=P(error,accept)=1/6, conditional risk=1. In IID population (score 0,error 1\) probability 3/10; (score 1,error 0\) probability 7/10, only all-correct calibration is feasible; q=(7/10)^5=16807/100000, v=50421/1000000, v/q=3/10. Both exceed 1/5. lec\_counterexamples\_output.json records both Algorithm 2 and supremum readings, 720 permutations and 64 IID sequences. Eq.17 exchangeability equality fails: exchangeable test expectation 2/15 versus average −1/180; IID 16807/1000000 versus −50421/2000000. Calibration-derived threshold treats the test asymmetrically. General exchangeable construction for 1/alpha≤n\<2/alpha is algebraically supported, with appropriate integer n. These are constructed examples, not measured performance. Independent human review and final-source correspondence remain mandatory before public claims.

# 7\. LEC Theorem 3.2 — routing extension

lec\_routing\_check.py lines 4–14 and 20–65 defines secondary score 0 and error 1, primary as in section 6\. Feasibility k−m/5≤−1 with m≤5 requires m=5,k=0. Secondary cannot contribute a feasible accepted calibration output. An erroneous primary calibration observation therefore prevents feasibility; all-correct calibration permits primary admission of all five. The erroneous low-score test is then accepted. The threshold grid represents all acceptance patterns for these discrete scores, and all maximisers have identical test decisions per outcome. Output: exchangeable 720 outcomes, 600 without feasible routing, q=v=1/6; IID 64 outcomes, 62 without feasible routing, q=16807/100000, v=50421/1000000. Conditional risks 1 and .3. The per-outcome min/max selection code is not a general optimiser of a ratio of probabilities, but this does not affect these examples because decisions coincide. Accept as internally reproduced finding conditional on source assumptions. Do not claim final published theorem invalid or contact authors without independent expert and source review.

# 8\. RFL20 supplement — partial resolution

Earlier execution assertions remain unsupported as historical provenance; agreement of new calculations cannot establish that they occurred. P1-S01 supplies new traceable evidence for the specified calculations and correctness cases, with Claude independent methods and prior review re-executions. Retain RFL20 unchanged as historical entry and attach this supplement. Proposed RFL23: independent verification; RFL24: Theorem 3.1 internal counterexamples; RFL25: Theorem 3.2 extension; RFL26: strong exact baseline verification. These are proposed identifiers, not approved repository decisions. CP29/CP30 strengthened internal evidence; LEC-Q01 human review and LEC-Q03 final-source correspondence remain open. Do not claim original contribution or retrospective execution provenance.

# 9\. Pass 1 reconciliation and closure boundary

EC01/EC02: prior Pass 1 draft classified TR01–50 and CL01–32 at register/selected report level. EC03/04: reproduction, arithmetic, mathematical and empirical status distinguished. EC05: CR01–15 proposed corrections retained. EC06: recent literature reconciliation provisional. EC07: VP01–12 addressed within declared scope; historical provenance and external review remain open. EC08: claim boundaries below. This final record closes the bounded P1-S01 review recommendation, not an exhaustive original-source audit of all 82 entries. The full Pass 1 claim matrix remains the prior draft; no original row-level register evidence was reopened in this finalisation. Recommend Pass 1 acceptance with those qualifications after researcher review, not silent approval.

# 10\. Scientific claim boundaries and direction

D4 remains leading investigation: limited evidence is demonstrated in historical synthetic cases; strong LTT/Holm/fixed-sequence/graphical/uniform alternatives and domain necessity remain unresolved. D2 independently measured useful advice is the objective, not mere coverage. D5a remains falsification: exact simpler alternatives agree; no speed benefit demonstrated. D5b conditional on genuine interacting thresholds and matched strong structured baselines. D1 supporting resource requirements; D3 deferred pending independent protective-opportunity references. Permission-set equivalence weakens basic architecture novelty. Non-certification does not prove unsafe population risk; numerical passes do not imply simultaneous certification; reference suitability does not establish operational harm reduction. No locked RQ changed.

# 11\. Repository preservation instruction (proposed; not executed)

After explicit researcher approval, ask Claude to verify current branch/HEAD and staged/unstaged/untracked status, retain original and independent evidence separately, validate manifest, add this acceptance record with its Drive URL and explicit qualifications, and report exact changed files. Expected branch j1/manuscript-v2-evidence-review; last reported historical HEAD ecd00c3dcdc85ec4bdbb0ca6cee16303117f9b4e; 30 staged files and six untracked papers reportedly preserved. Do not assume live state. Do not reset, clean, stage unrelated files, commit, push, change scientific approval flags or start T06 without explicit authorisation. If current state differs, preserve and report. Proposed acceptance is bounded to P1-S01, not RM1.

# 12\. Pass 2 handover

Reconcile MA01–12, MR01–16, EDR01–25, CBL01–30 (71 requirements plus 12 assumptions). Reopen actual definitions; preserve each source ID and mandatory/conditional scope. Test semantic preservation, not only identifier counts. Separate mathematical, statistical, experimental, reference, comparative, computational and reproducibility obligations. Then Pass 3 problem disposition, register v1.2 proposal, Pass 4, roadmap reconciliation and P1.5. No additional numerical audit needed absent specific discrepancy. External LEC review may remain a bounded parallel open issue; LEC must not be a guarantee-matched comparator until resolved.

# 13\. Source document index and approval

Research Decision and Finding Log: https\://docs.google.com/document/d/1opj6lMWvgrizBwhYdt0ZGb\_oFYayCRuBv7T5OQoiL3U/edit

T02: https\://docs.google.com/document/d/198JWpAZVY-MAeTW55\_53uaNy1oXbNZifLLGeDkUk6oQ/edit

T03: https\://docs.google.com/document/d/160FoYwlhcd3nPZCJSMD0alo3qSlGRzhoEpD-k7tEOqE/edit

T04: https\://docs.google.com/document/d/15pAzT06z3jF8nOQfS8GuXIjI9mbdcSj-NW9jvicImhs/edit

T01: https\://docs.google.com/document/d/1\_dUwZAdA7EQuRCZSeCM\_RHh5khkLpZzFDOzQecyAm6Y/edit

Register v1.1: https\://docs.google.com/document/d/1euQWAkudxp0ZL\_mY4LM7M9uDzGIcqm2AJOZmiQ1Kk18/edit

Researcher acceptance: pending. Version 1.0, 7 December 2026\. RFL20 reopened in this finalisation; remaining Drive documents linked for traceability, not newly reaudited. No new calculations, source PDF inspections, code changes or experiments claimed.