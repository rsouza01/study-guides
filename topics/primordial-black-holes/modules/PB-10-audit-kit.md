# PB-10 — Audit kit: what to check in the draft and in the code

**Why it matters:** your stated role is to validate and reorganise the code and report to the coauthors. This module is the checklist
and the list of findings from the comparison done while writing this guide.

## Session 1

### A. Read
- The draft's colored passages (red marks items still to validate; the authors' Portuguese comments), the section of Tables 1–4 and the appendix on delay

### B. Do
1. **Table-by-table reproduction.** Confirm in one script: constants (A0, λ0, T_BH), Table 3 (β), Table 1 (nine mass columns, ≤ 3e-4), Table 2 (Mc(ti) with constant g*, ≤ 3e-4 for ti ≤ 1e-12 s), Table 4 (t0, t_eq, t_Λ), the 224 Myr delay.
2. **Findings to bring to the coauthors** (from this guide's reproduction; verify each before quoting):
   - ✓ **g\* consistency is fine.** Table 2 and the 224 Myr delay are both consistent with g* = 106.75 at ti ≈ 5.6e-25 s. (With g* = 10.75 in the ODE you would get 2.5 Gyr, ten times larger.) The earlier suspicion of a mismatch between the g* in Mc(ti) and the g* in the ODE temperature is *not* supported.
   - ✗ **K.** Main text `K = 3.3`; the appendix says `K ≃ 3` and `ξ_M = K/8` (PB-06 item 6).
   - ✗ **Delay numbers.** Draft quotes ≈1.6 % / 224 Myr in one place and 3.3 % / 455 Myr in another. I reproduce 1.6 % and 222–224 Myr. I did **not** reproduce 3.3 % / 455 Myr: find which `Mi`, `ti`, g* it refers to (or whether a different delay definition, PB-07 item 6, is used).
   - ✗ **Mc(T0).** `4.51e25 g` in one place, `4.50e25 g` in another; `4.5016e25` for 2.7255 K, `4.5024e25` for 2.725 K.
   - ✗ **t0.** Table 4 prints 4.3553e17 s; the ΛCDM integral with the printed parameters is 4.3534e17 s (0.04 % lower).
   - ✗ **Unresolved reference** ("equation ??") in the text.
   - ⚠ **Table 2 around QCD.** Implied g* at 1e-9, 1e-6, 1e-3 s is 91.4, 69.9, 15.6. Ask for the g*(T) source; my toy SM crossover disagrees by 1 % to 7 % there.
   - ⚠ **Benchmark is horizon-sized.** At ti = 5.6e-25 s, `Mi/M_H = 0.76` and `r_g H/c = 0.76`: the "small hole in a bath" assumption is marginal exactly where the effect is largest (PB-09 item 3).
   - ⚠ **Baseline A.** Present-evaporation mass 1.73e14 g (single-channel blackbody) versus ≈ 5e14 g: say clearly which statements are baseline-only.
3. **Code-review unit tests** (physics-based, for the repo): each of the tests in `tests/` is intended to be kept in the PBH repo as a regression test: `test_critical_mass_is_detailed_balance`, `test_pure_hawking_limit`, `test_quantile_is_inverse_conditional_cdf`, `test_blowup_flag`. Add three of your own: (a) mass conservation for `T = 0` over 20 decades, (b) invariance of survival classification under changing the integrator tolerance by 100×, (c) `Mi/M_H` bound check in the map generator.
4. **Reorganisation sketch.** Draw (on paper) the module graph: `consts → bh → gstar → cosmo → initial → evolve → survival → plots`, and mark which functions are pure (no I/O). Which of the draft's figures should be produced by a single `make figures` command?

### Done when
- You have a single report (markdown, GitHub-ready) with one line per finding above, each tagged `reproduced / not reproduced / needs author input`.
- `pytest tests` passes and the repo regression tests are in place.

## Bibliography
- Draft in full ✓ (internal inconsistencies as listed)
