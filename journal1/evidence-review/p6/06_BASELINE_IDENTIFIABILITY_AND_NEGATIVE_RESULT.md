scientific_approval: false | eligibility_is_not_approval: true | No statement in this document is an approved scientific claim.

# 06 Baseline identifiability and negative result (P6-04)

| Condition | SAFE | CAUTION | UNSAFE |
|---|---|---|---|
| C0 unrestricted | FULL | FULL | FULL |
| C1 participation-only | FULL | FULL | EMPTY |
| C2 proper CAUTION subset | FULL | {Go, Delay} | EMPTY |
| C3 | FULL | FULL | EMPTY (structurally identical to C1) |

## The identity
C1 and C2 differ only in the CAUTION cell. Δ_L2 therefore equals P(CAUTION) for **all 15 proper subsets** of FULL at CAUTION, including ∅ (P3D-09; P3 A04: 15 of 16 subsets give identical divergence).

The measured 531/9,135 = 5.8128% (PRIMARY) and 266/5,935 = 4.4819% (RESOLUTION) are **occupancy of the CAUTION state under the configured rules**.

## What it cannot show
- It cannot single out {Go, Delay}.
- It cannot show superiority over abstention at CAUTION, or any policy quality.
- It is **never reported as a governance or safety effect** (D-033 constraint 4).

No AI proposal generator exists in the replay (FND-16). Any "improvement" or "interception" statement is therefore NOT_SUPPORTED.

## C3
C3 = C1 is an identity, not an implementation of Flehmig et al. (2024). The targeted passages (PC-02, PC-06) qualify the C3 label further: in Flehmig et al. the levels are driven by AI performance degradation, and the AI is a safety function in control. C3 reproduces only the three-level shape (P6D-02).

## Alternative hypothesis
The hypothesis that restriction at CAUTION improves decisions or safety is withheld. Testing it would need real proposals and outcome evidence.
