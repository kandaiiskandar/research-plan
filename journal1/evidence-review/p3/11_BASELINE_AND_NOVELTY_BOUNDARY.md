# 11 Baseline fairness and novelty boundary

This is not a literature-priority assessment; literature novelty verification is a separate task.

## Baselines as implemented (text read of `scripts/condition_comparison.py` lines 81-105)
| Condition | SAFE | CAUTION | UNSAFE |
|---|---|---|---|
| C0 ungated | FULL | FULL | FULL |
| C1 participation-only | FULL | FULL | EMPTY |
| C2 proposed | FULL | RESTRICTED = {Go, Delay} | EMPTY |
| C3 Flehmig-style port | FULL | FULL | EMPTY |

FULL = {Go, Delay, DepartureTime, Duration}.

## Fairness assessment
- **The baselines are fixed by definition.** C0-C3 are maps from state to admissible set over the same classified state sequence. No baseline was tuned, and none could perform better or worse, because no recommendations exist in the replay.
- **C3 is a simplified port, not a replication of Flehmig et al.** It keeps only the governance shape of a traffic light: the orange level keeps full AI scope. The literature method's supervisory behaviour, degradation index and backup control are absent. Its zero divergence from C1 follows from identical mask cells and is a structural identity, not an empirical win.
- **Pairwise divergences are identities of the mask table:**
  - C0 vs C1 = UNSAFE occupancy
  - C0 vs C2 = CAUTION + UNSAFE occupancy
  - C1 vs C2 = CAUTION occupancy
  - C1 vs C3 = 0

## Can the comparison answer the novelty question?
No. It shows that a designer-defined policy difference exists at CAUTION, and how often CAUTION occurs at this site (5.8128% / 4.4819%).

**Strong counterargument (recorded as required).** Any strict subset of FULL at CAUTION, including EMPTY, which would make the design a two-level participation gate with a different threshold, yields exactly the same Delta_L2. In P3 A04, 15 of 16 subsets give identical divergence. Delta_L2 therefore cannot distinguish the proposed graduated scope from:
- a participation-only gate that switches off at CAUTION, or
- any other restricted vocabulary.

The measured number is a property of the classifier's CAUTION band, not of the advisory restriction.

## What survives
| Category | Statements |
|---|---|
| **Survives as description** | The intermediate state occurs in 5.81% / 4.48% of eligible window hours. It is governed almost entirely by the wave CAUTION onset. Its frequency ranges 5.67-9.56% / 4.26-6.64% over sourced thresholds |
| **Tautology by construction** | Delta_L2 = P(CAUTION); C1 = C3; nesting of admissible sets; Safety Dominance for caller-supplied S |
| **Hypothesis (needs new evidence)** | That {Go, Delay} is the right CAUTION vocabulary; that restriction improves decisions or safety; that the design transfers to other sites or vessels |
| **Established mechanisms (conceded to prior work)** | Classification with max aggregation, participation gating, action masking and shielding, advisory inhibition by externally measured state, totality over incomplete observations |
| **Researcher-authored elements** | Three-state cardinality, the CAUTION vocabulary, night => UNSAFE, D = {m}, the 05:00-09:00 window, dual-configuration reporting, LOA-to-GRT transfer of wave bands, the 10.0 mm/hr non-MET boundary, and the 2.8 m medium boundary |

The itemised count of researcher-authored elements is withheld with CLM-08 (N-017).
