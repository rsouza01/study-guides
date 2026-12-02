# PB-07 — The ODE: u = M³, x = ln t, blow-up and delay

**Why it matters:** this is the numerical heart of the paper. A naive integrator in `t` and `M` will fail at 10⁻³² s or near
evaporation; the right variables make it trivial. You also get closed forms that give the paper's headline number.

## Session 1 (analysis) and Session 2 (code)

### A. Read
- Draft, eqs. 5.2–5.3 (pure-Hawking trajectory, delay definition), eq. 8.8 and C.12 (delay normalisation) and the text around Figure 8
- Any text on stiff ODE integrators: Hairer & Wanner Ch. IV.1 (locate), or the SciPy `solve_ivp` LSODA documentation

### B. Do
1. **Substitution.** With `u = M³`: `du/dt = −3A0 + 3λ0 T⁴ u^{4/3}`. Show it is regular as `M → 0` (the original `Ṁ = −A0/M²` is singular). With `x = ln t`: `du/dx = t·(...)`. Write down why `x` is the natural variable when t ranges over 1e-32 … 4e17 s.
2. **Closed form of the absorption era.** In the radiation era `T⁴ t² = Θ` (constant, for constant g*). Neglecting Hawking loss, solve `dM/dt = λ0Θ M²/t²`:
   `1/M = 1/Mi − λ0Θ (1/ti − 1/t)`.
   Derive: (a) finite-time blow-up iff `Mi λ0 Ti⁴ ti > 1`; (b) otherwise the mass saturates at `ΔM/Mi ≈ Mi λ0 Ti⁴ ti` (small-gain limit, since `1/t ≪ 1/ti`).
   Evaluate `Mi λ0 Ti⁴ ti` for `Mi = 1.73e14 g`, `ti = 5.6234e-25 s`, `g* = 106.75`: **0.54 %**. For `g* = 10.75` you would get 5.3 %, ten times larger. (This is the quickest way to tell which g* a result implies.)
3. **From gain to delay.** `t_evap ∝ M³` so `δt_evap/t_evap ≈ 3ΔM/Mi`: predict `≈ 1.6 %`.
   Compare with the draft: 224 Myr; the draft also quotes 1.6 % in one place and 3.3 % ≈ 455 Myr in another (see PB-10).
4. **Code `evolve.evolve`.** Integrate `u(x)` with LSODA (`rtol = 1e-11`, `max_step = 0.5` in x). Terminal events: `M < 100 M_Pl` → `evaporated` (time `t_evap`), `M > 1000 Mi` → `blowup`. Return a dict with `status`, `t_evap`, `M_end`.
   Test 1: switch the bath off (`T = 0`): you must reproduce `ti + Mi³/(3A0)` to 1e-6.
   Test 2: `Mi = 3e14 g`, `ti = 1e-3 s` is a pure-Hawking case in practice (gain ≪ 1e-9).
5. **Reproduce the 224 Myr.** Take `ti = 5.6234e-25 s` and `Mi = (3A0(t0 − ti))^{1/3} = 1.7298e14 g` (the pure-Hawking mass that dies at t0).
   Evolve with (a) constant `g* = 106.75` using `T_rad`; (b) your `Background`.
   Checkpoints: (a) `t_evap − t0 = 224.07 Myr` (1.62 %); (b) `222.03 Myr` (1.61 %).
   Why do (a) and (b) differ by 0.9 %? (PB-04 item 5.)
6. **Delay definition.** The draft normalises the delay in at least three ways: by `t_evap^{(0)} − ti` (eq. 5.3), by `t_evap^{(0)}` (eqs. 8.8, C.12) and in absolute Myr. Show that for `ti ≪ t0` these agree to better than 1e-7 relative; then state in one sentence why you would pick one definition and use it everywhere.
7. **Stopping.** The draft stops at `100 M_Pl`. Show that changing 100 → 10 or 1000 changes `t_evap` by < 1e-30 relative (the last stage is ~1e-30 of the lifetime), but that the stopping rule matters for the *status* classification at exactly t0 (a hole that is `evaporating` at t0).

### Done when
- You can derive both the blow-up criterion and the small-gain formula and use them to predict the 1.6 % before running anything.
- `pytest tests/test_pb07_ode.py` passes.

## Bibliography
- Draft eqs. 5.2, 5.3, 8.8, C.12 and Fig. 8 ✓ (224 Myr reproduced)
- Hairer & Wanner, Solving ODEs II ✗
