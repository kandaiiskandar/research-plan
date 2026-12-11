# J1-P2 Formal Properties (P2-03)

The proofs below are in `docs/canonical/appendix-c-formalisation.md` at HEAD 883ce92 (line numbers are from that file). "Independent check" means a check carried out in P2. A formal property is not empirical safety evidence.

| Property | Statement | Proof location | Assumptions | Character | P2 independent check | Implementation status |
|---|---|---|---|---|---|---|
| Severity order | UNSAFE ≻ CAUTION ≻ SAFE, a total strict order | Definition C.1 (line 94) | none | definition | Encoded as 0 < 1 < 2 (`canonical_figures.py:89`), so the numeric `max` is the severity maximum | IMPLEMENTED |
| Theorem C.1, totality over ideal domains | f(E) is defined and single-valued for every valid E | lines 675–701 | the component bands partition each domain | proof by partition | Operators were checked against the bands (02 matrix). On 43,848 + 28,501 replay rows, `f` takes values only in {0,1,2} and equals the max of the components (CE-08). This is not exhaustive over ℝ. | IMPLEMENTED for valid values |
| Theorem C.1b, operational totality | F_{D,τ} = f∘ρ_{D,τ} is total on the observation space for any well-formed D | lines 703–741 | well-formed D (D1–D3), configured v, ρ total | proof by cases over Xᵢ ∪ {⊥} | **Vacuity check:** the case "yᵢ = ⊥ for w, r, o" is never constructed by any code path; ρ (val, fresh) does not exist in code | **FORMAL_PROPERTY only**; ρ not implemented (DSC-P2-01, DSC-P2-02) |
| Corollary C.1b.1, fail-safe | yᵢ = ⊥ for i ∉ D gives F = UNSAFE | line 733 | gᵢ(⊥) = UNSAFE; UNSAFE maximal | derived | g_t branch code-verified (`canonical_gt.py:97–104`). For w/r/o, a NaN would classify SAFE, not UNSAFE (static reading) | **g_t only**; w/r/o NOT IMPLEMENTED |
| Lemma C.1c, monotone degradation | enlarging D can only lower or preserve f | C.2.0.5 | pin at SAFE | proof by least element | By construction, max with a SAFE constant never increases | consistent with `g_m = SAFE` |
| Observation C.1c.1 | g_r(r,0) ⪯ g_r(r,1) | C.2.0.5 | — | trivial (UNSAFE is the top element) | code: `storm` gives UNSAFE regardless of the rate | IMPLEMENTED |
| Theorem C.2 / Corollary C.2, nesting | S₁ ≻ S₂ ⇒ A_AI(S₁) ⊆ A_AI(S₂); strict | lines 840–876 | the three set definitions | true by definition (lock §N: design property) | Truth table 03 for both `GOVERNANCE_MAP` and the C2 mask; all three ordered pairs hold strictly | IMPLEMENTED (data) |
| Theorem C.3, Safety Dominance | AI ⊆ A_AI(S); S = UNSAFE ⇒ AI = ∅ | lines 882–970 | A1 rule engine, A2 RS(S) supply, A3 gate, A4 engine fidelity | **assumption-dependent and close to definitional**: A2 restates the conclusion for each state; the proof is a case analysis on the value of S | Code: A3 at `reasoning_episode.py:196`; A2 at `rule_set_provider.py:160–177` plus a runtime containment check at :207 (stronger than the proof needs); A4 because `Advisory.type = rule.conclusion_type`. Tests: TestUNSAFEShortCircuit, TestA_AIContainmentViolation, TestRuleSetSelection (all pass) | IMPLEMENTED for the S supplied; S itself comes from a caller, and no code joins the classifier to Layer 3 (DSC-P2-04) |
| C1 ≡ C3 | divergence(C1, C3) = 0 on any trace | experiment-report-delta-l2.md P4; `condition_comparison.py:95,101` | the mask definitions | **entailed by identical dictionary values**; the 0.00% replay value is harness consistency | 03 truth table: identical in all three states | IMPLEMENTED (data) |
| Δ_L2 identity | Δ_L2 = P(S = CAUTION) for C1 vs C2 | lock §H | the masks differ only at CAUTION | identity by construction | 03 table; P2 counts 531/9,135 and 266/5,935 | IMPLEMENTED |

## Non-trivial versus trivial
- **Theorems C.2, C.3, C1 ≡ C3 and the Δ_L2 identity** follow directly from finite set definitions. They are correct and useful as contract-conformance statements. They are not discoveries, and they do not support any claim of mechanism novelty (lock §A, §N).
- **Theorem C.1b** is the substantive specification result. Its operational content (validation, freshness, fault resolution for w/r/o) has no executable counterpart, so it is a property of the specification, not of the deployed or replayed code.
- **Vacuous artefact.** `historical_replay.py:246` compares each set with itself and must not be cited for C.3 (DSC-P2-09).

## Circularity
- C.3 depends on A2, which is the containment property restricted to the rule sets. The proof is therefore sound but adds no guarantee beyond A1–A4. The runtime check at `rule_set_provider.py:207` is what makes A2 hold for an arbitrary repository, and the unit tests show that it rejects violations.
- C.1b.1 is derived correctly from gᵢ(⊥) = UNSAFE and the maximality of UNSAFE. Its premise, that ⊥ ever reaches gᵢ, is not realised in code for w/r/o.
