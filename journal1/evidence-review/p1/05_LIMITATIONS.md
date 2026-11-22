# 05 — Limitations (Pass 1)

Task J1-P1 (J1_P1_TASK_v0.2) · agent-reported, awaiting independent review.

## What Pass 1 establishes
- The four canonical inputs are the committed bytes (SHA-256 and git blob at `bb0dfc9`, HEAD and on disk).
- The study populations can be rebuilt from those bytes, with stdlib code independent of the canonical loader: 43,848 / 9,135 (PRIMARY) and 28,512 joined → 28,501 usable / 5,935 (RESOLUTION).
- The reconstruction agrees with pandas' behaviour, with A18.1 Step 4's population reconciliation, with A18.1 Step 2's missingness table, and with P0 CHK-05.

## What Pass 1 does not establish
1. **Provider authenticity.** A hash proves the bytes are unchanged since commit, not that Open-Meteo, ERA5 or MFWAM produced them. Provider identity is DOCUMENTED_ONLY (DSC-P1-08).
2. **Decision-time availability.** Every input is a retrospective reanalysis or model hindcast. Nothing here shows what a fisher could have known at 05:00 on any historical day.
3. **Timing semantics.** The local-time interpretation and the instantaneous versus accumulated semantics come from embedded metadata and project documentation, not independent validation.
4. **Classification.** No safety state was computed. The CAUTION numerators (531, 266) are IMPORTED_FROZEN_RESULT. Whether the states are correct is Pass 2 and Pass 4 scope.
5. **Complete-case population.** The canonical populations exclude rows with a missing wave, wind or precipitation value. A deployed classifier would classify such hours UNSAFE (DSC-12). The 266/5,940 = 4.4781% illustration depends on two assumptions: the five retained window rows are UNSAFE, and nothing else changes. It is not a canonical figure and not a deployment observation.
6. **Independence.** The stdlib check shares the raw files and the parsing decisions with the canonical code, so it can't detect an error in the raw data itself. The pandas replica re-states the canonical calls, so it isn't independent of pandas semantics. Neither uses `g_t`, so neither tests the solar artefact's use.
7. **Run-level flags.** Code shows the superseded files are only reachable behind `--v1-historical`. The frozen run logs don't record flags, so whether any historical run used the flag is UNKNOWN (DSC-P1-06).
8. **Statistical meaning.** The 9,135 and 5,935 window hours are autocorrelated hours, not independent cases.
9. **Scope.** One site, one requested coordinate, small-vessel figures only where imported. Nothing here generalises across Sabah or vessel classes.

## Not checked in Pass 1, by design
- The A18.1 Step 2–4 report prose (DSC-07, separate task).
- The source-versus-designer inventory (N-017), the 2.8 m boundary (DSC-05) and A18.2 (D-009).
- Governance-engine tests (N-011).
