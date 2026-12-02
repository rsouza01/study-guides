# PB-08 — Survival map, threshold and the η grid

**Why it matters:** Figures 7–9 are maps. You need to know their structure well enough to spot a wrong one by eye.

## Session 1 (threshold and structure) and Session 2 (full map)

### A. Read
- Draft, the survival-map section: classification at t0, the two grids (the original 17-element grid and the controlled `Mi = η Mc(ti)` grid with η ∈ {1e-2, … , 1e2}, 31 formation times), Figs. 7–9 captions

### B. Do
1. **Threshold function.** For each ti find the smallest `Mi` that is still alive at t0: bisection in `ln Mi` on `status != "evaporated"`. Bracket with `[0.3, 3]·M_pe` (never with `Mc(ti)` for early ti, where the run blows up: see item 4).
   Checkpoints (`Background`, `t0 = 4.35342e17 s`): `threshold/M_pe − 1 = −2.898e-2` (ti = 1e-25 s), `−5.280e-3` (5.6234e-25), `−2.976e-3` (1e-24), `−2.98e-7` (1e-20), then `+2.0e-10` (ti ≥ 1e-15: the pure-Hawking threshold, shifted by the 100 M_Pl stop).
2. **Read the shape.** Plot `threshold/M_pe − 1` against `log10 ti`. Explain the slope: the small-gain formula (PB-07 item 2) is `Mi λ0 Ti⁴ ti` with `Ti⁴ ∝ ti⁻²` and `Mi` fixed, so the shift is ∝ 1/ti. Check it against the numbers above: from 5.6234e-25 s to 1e-24 s the shift drops by 1.77 = `1e-24/5.6234e-25`; from 1e-24 s to 1e-20 s it drops by 1e4.
3. **Controlled grid.** Run the 31 × 7 map `Mi = η Mc(ti)` with `η = 1e-2, 1e-1, 0.3, 1, 3, 10, 100`, ti from 1e-32 to 1e12 s (`survival_map`). A 7×8 slice takes ≈ 0.3 s.
   Checkpoints (my `Background`): for `ti ≤ 1e-12 s` nothing survives with η ≤ 100; at `ti = 1e-6 s` only η ≥ 10; at `ti = 1 s` all η ≥ 0.1; at `ti = 1e6 s` everything survives.
   Explain each statement with `Mc(ti)` versus `M_pe`: a hole with `Mi = η Mc(ti)` and `η ≲ 1` at early ti is *much* lighter than 1.7e14 g.
4. **Blow-up region.** Locate the boundary in `(ti, Mi)` above which the ODE blows up (criterion `Mi λ0 Ti⁴ ti > 1`). Show that the blow-up mass is a fixed multiple of the horizon mass, independent of ti: `Mi_blow/M_H = 1/(λ0 Θ c³/G)` with `Θ = T⁴t²`. Checkpoints: `≈ 140` for `g* = 106.75` (`≈ 14` for 10.75). Since the collapse law gives `Mi ≲ K M_H`, the blow-up region lies outside the physical domain. State this as a validity statement for Fig. 7, and say what it means for the η = 100 column at early ti.
5. **Delay map.** For each surviving-near-threshold point compute the delay of the evaporation time (PB-07 item 6) and plot it against `Mi/M_pe − 1`. Which holes have delay > 1 % of t0?
6. **Reproduce Figs. 7–9.** Build the same three plots from the draft's grids and compare the qualitative features: which parts of the figure are reproduced and what differs (g* around the QCD epoch changes the outline at 1e-9 … 1e-3 s)?

### Done when
- You can sketch the survival map from memory *or* a cheat sheet and explain each of its four regions: all-evaporate, near-threshold, all-survive, blow-up.
- `pytest tests/test_pb07_ode.py::test_threshold_shift_early_and_late` passes.

## Bibliography
- Draft Figs. 7–9 and their captions ✓ (qualitative structure reproduced here ✓)
