scientific_approval: false | eligibility_is_not_approval: true | No statement in this document is an approved scientific claim.

# 08 Novelty and contribution stress test (P6-10)

**Prior-art status (C1, section 7.1 of the task).** See section 4 below. The prior-art status is separate from the audit outcome.

## 1. Locked hierarchy reviewed
| Rank | Contribution |
|---|---|
| Primary | Empirical characterisation |
| Secondary | Domain operationalisation; G(S)/A_AI(S) specification |
| Supporting | Formal contract-conformance analysis; reproducibility |

All lock section A mechanisms are **KNOWN_MECHANISM**.

Gap A (operationalisation) and Gap B (empirical characterisation) both remain **SOURCE_LIMITED_GAP**.

Any Gap B wording ("changes the admissible set relative to a participation-only gate") must carry this qualifier: *the frequency equals P(CAUTION) for every proper CAUTION subset (P3D-09).*

## 2. Conservative contribution statement (candidate, not approved)
For one site and vessels under 10 GRT, a multi-year reanalysis replay was run under researcher-defined thresholds and a researcher-defined CAUTION vocabulary. It characterises three things:
- **Occupancy:** how often the intermediate state is occupied, 5.8128% / 4.4819% of eligible window grid-hours.
- **Sensitivity:** how that occupancy varies across sourced thresholds, 5.6705-9.5567% / 4.2628-6.6386%.
- **Attribution:** which components determine it. Wave binds 518/531 and rainfall 13/531 (PRIMARY); 253/266 and 13/266 (RESOLUTION).

The frequency equals P(CAUTION) by construction. It is an occupancy statistic, not a governance or safety effect.

Within the reviewed corpus (targeted passages of four PDFs plus project summaries), no comparable multi-year occupancy characterisation was identified. This is source-limited.

## 3. Stronger statements (all rejected)
- REJECTED: 'The intermediate state produces a governance or safety effect beyond CAUTION occupancy.' Reason: Δ_L2 = P(CAUTION) for every proper CAUTION subset (P3D-09); there are no proposals (FND-16).
- REJECTED: 'This is the first (or a novel) graduated state-gated architecture or mechanism.' Reason: lock section A concedes every mechanism (KNOWN_MECHANISM); there is no systematic search.
- REJECTED: 'Graduated gating is safer or better than a participation-only gate.' Reason: no outcome data; C1 and C2 differ only by an identity; P3D-09.
- REJECTED: 'Indykov et al. show rule-based tactics score 0 for Safety, confirming the gap.' Reason: Table 3 has no Safety row (PC-11, P6D-01).
- REJECTED: 'Flehmig et al. verifiably give identical AI output scope at the orange level.' Reason: the paper does not discuss output scope; this is an inference (PC-02, P6D-02).

## 4. Prior-art status
- **(a) B1-B4 passage results:** see 07 and `outputs/p6_passage_results.csv`.
  - CONFIRMED_IN_PASSAGE: 9.
  - QUALIFIED_BY_PASSAGE: 5.
  - CONTRADICTED_BY_PASSAGE: 1.
  - NOT_FOUND_IN_EXAMINED_PASSAGES: 0 as a primary label; partial not-found remarks are inside PC-08 and PC-14.
- **(b) Standing statement:** "Prior-art review in Pass 6 is limited to targeted passages of four approved PDFs plus project summaries. It is not a systematic or complete literature review; the wider literature has not been verified."
- **(c) Unresolved prior-art limitations, carried open under any outcome:**
  - TSO-C151c, Bauer 2011, Taleb 2023, Manski 1990/1997 and Manski & Pepper 2000 are NOT_LOCATED.
  - AC 20-151C is SECONDARY_SUMMARY_ONLY.
  - Four comparison categories are NOT_LOCATED: action masking, learning to defer, situation-aware recommendation, context-dependent envelopes.
  - All other summary-only or citation-only works.
  - F-065.
  - P6D-01..P6D-04.
- **(d) Novelty ceiling:** SOURCE_LIMITED_GAP.
