# 10 Negative, degenerate and unmeasured findings

All of these are preserved as findings. None is a defect to be repaired in P3.

## Negative results (RQ3, RQ2)
1. **Three of five components never bind window CAUTION.** g_w, g_t and g_m bind no window CAUTION hour in either configuration. g_o binds 518/531 (97.55%) and 253/266 (95.11%); g_r binds 13 in each; there are no ties. Sources: Step 4 05, cross-checked with P2.
2. **g_w activates rarely and never decides.** In the window it enters CAUTION once in PRIMARY (an hour already UNSAFE through another component) and never in RESOLUTION. Over all hours it activates 2 / 1 times, from the P0 agent check only. It never binds. Do not write "never fires".
3. **The wind boundary has no effect on window CAUTION.** W_C swept from 18 to 25 kn leaves 531/266 unchanged.
4. **The rainfall boundary has little effect.** R_C swept from 5.0 to 19.9 mm/hr moves Delta_L2 by 0.4817 pp (PRIMARY) and 0.7751 pp (RESOLUTION).
5. **The intermediate state approaches vacuity for larger vessels.** Medium 1.9595% / 0.6571%; big 1.2589% / 0.3707%. The medium figure rests on an ungrounded 2.8 m boundary.

## Degenerate or tautological results
6. **Delta_L2 equals P(S = CAUTION) by construction.** 15 of the 16 subsets X of FULL give the same C1-vs-C2_X divergence, so the result is invariant to the CAUTION vocabulary (P3 A04).
7. **C1 and C3 masks are identical.** Their 0/9,135 and 0/5,935 divergence is a structural identity, not a baseline result.
8. **C0-vs-C1 and C0-vs-C2 divergences are identities.** They equal UNSAFE and CAUTION+UNSAFE occupancy.
9. **Layer 3 output is degenerate.** Only Delay is generated: 454 advisory records across 244 of 292 enumerated synthetic episodes, and 48 episodes produce nothing. R-SAFE-001 (Go) is DEFERRED. DepartureTime and Duration are unreachable with current inputs.
10. **The non-degeneracy gate failed as preregistered.** N2 (unstratified), N3 and N4 are FALSE. The causal replication's own report withdraws its leakage magnitude statement.

## Unmeasured effects (no claim permitted)
11. **The replay has no proposal generator.** No recommendation was withheld from anyone, and no interception, incident prevention, trust, utility or safety benefit was observed.
12. **There is no ground truth.** There are no incident data, AIS trips, fisher behaviour data, issued-forecast archive, calibrated local risk labels or expert-confirmed thresholds.
13. **The marine-warning archive is absent.** With g_m pinned SAFE, every state is a lower bound on severity.
14. **Operational fail-safe behaviour is not implemented for w/r/o.** Missing-input, range and freshness handling, startup refusal and the L2-to-L3 interface are formal only (DSC-P2-01..04).
15. **Several quantities were never computed.** There is no attribution stability over the grid, no statistical uncertainty, and no independent recount of the 201-day / 85-123-event autocorrelation figures.

## How these constrain interpretation
- **RQ2** can report how often the intermediate state occurs and how sensitive that frequency is to thresholds. It cannot report that the restriction is appropriate or beneficial.
- **RQ3** can report a site-specific binding profile. It can neither establish nor refute transfer.
- **RQ1** has formal properties and engineering tests, but no empirical end-to-end demonstration of the safety contract.
