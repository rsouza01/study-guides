# PB-02 — Hawking law, lifetimes, and why 1.73e14 g is not 5e14 g

**Why it matters:** the paper's baseline is a single-channel blackbody. Referees will ask how much the
conclusions depend on that. You need the size of the correction at your fingertips.

## Session 1

### A. Read
- Draft, eq. 2.6 (lifetime), eq. 5.2 (pure-Hawking trajectory) and the paragraph that quotes the present-evaporation mass
- Page (1976), PRD 13, 198: emission rates per species and greybody factors (locate Table/equations for the photon and neutrino rates)
- MacGibbon & Webber (1990), PRD 41, 3052: emission from a black hole with the full particle spectrum (locate)
- Carr et al. (2010), PRD 81, 104019: the factor f(M) that counts emitted species (locate)

### B. Do
1. **Solve the pure-Hawking ODE by hand.** From `dM/dt = −A0/M²` show `M(t) = (Mi³ − 3A0(t − ti))^{1/3}` and `t_evap = Mi³/(3A0)`. Implement `M_hawking(t, Mi, ti)` (zero after evaporation).
2. **Present-evaporation mass.** Find `Mi` such that evaporation ends at `t0 = 4.3553e17 s` (`M_present_evap`). Checkpoint: `1.73001e14 g`.
3. **Effective coefficient.** If the real answer is ≈ 5e14 g, what effective `A_eff` does that imply? Compute `A_eff = M³/(3 t0)` and `A_eff/A0`. Checkpoint: of order 24. Explain in two sentences which physical effects change A (more species than photons, particle spin and greybody suppression) and why `M ∝ A^{1/3}` makes the mass only a factor ~2.9 higher.
4. **Sensitivity.** Show that a 10 % change in A shifts the present-evaporation mass by 3.2 % (`M ∝ A^{1/3}`). In PB-07 you will find that absorption moves the survival threshold by only 0.5 % at ti = 5.6e-25 s and by 2.9 % at ti = 1e-25 s. Which is larger, the absorption effect or the uncertainty from the baseline A? Write two sentences on what this implies for how the paper should phrase its claims.
5. **Plot** `M(t)/Mi` for Mi = 1.73e14 g over `t/t_evap ∈ [0, 1]` and mark the "last 1 %" of the lifetime in mass. Show analytically that 50 % of the mass is lost at `t/t_evap = 7/8`.

### Done when
- You can explain why the 1.73e14 g of the draft and the commonly quoted 5e14 g refer to different physics, and which one the paper uses.
- `pytest tests/test_pb01_scales.py::test_hawking_trajectory_closed_form` and `::test_present_evaporation_mass` pass.

## Bibliography
- Page 1976 ✗ (not checked online), MacGibbon & Webber 1990 ✗, Carr et al. 2010 ✗
- Draft eqs. 2.6, 5.2 ✓
