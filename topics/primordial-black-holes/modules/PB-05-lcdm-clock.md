# PB-05 — The ΛCDM clock and Mc today

**Why it matters:** the classification happens at t0; the late-time boundary Mc,0 is reached with the ΛCDM clock, and Table 4 lists the
numbers the code must hit.

## Session 1

### A. Read
- Draft, cosmological-model section and Table 4 (H0, Ω_m, Ω_r, Ω_Λ, t0, t_eq, t_Λ)
- Any cosmology text for `t(a) = ∫ da/(aH)`, e.g. Kolb & Turner ch. 3 (locate) or Dodelson & Schmidt ch. 1–2 (locate)

### B. Do
1. **Parameters.** `H0 = 67.36 km/s/Mpc`, `Ω_m = 0.3153`, `z_eq = 3402 ⇒ Ω_r = Ω_m/(1+z_eq) = 9.26535e-5`, `Ω_Λ = 1 − Ω_m − Ω_r`. Convert H0 to s⁻¹ (`2.18299e-18`).
2. **Cosmic time.** Implement `t(a) = ∫₀^a da'/(a'H(a'))` with `H = H0 sqrt(Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_Λ)`. Use a substitution that handles the `a→0` end (the integrand behaves like `a/(H0 sqrt Ω_r)`).
   Checkpoints (mine; the draft prints 4.3553e17 s for t0): `t0 = 4.35342e17 s = 13.795 Gyr`, `t_eq = 1.60488e12 s` (50.9 kyr), `t_Λ = 3.2513e17 s` where `Ω_m a⁻³ = Ω_Λ`.
3. **Compare with Table 4.** The draft's t0 is 4.3553e17 s: 0.04 % higher than the integral. Find which choice reproduces it (different Ω_r handling, different H0 conversion, different Mpc, Julian vs. tropical year). Report the cause in your review notes.
4. **Mc today.** `Mc,0 = (A0/λ0)^{1/4}/T0` with `T0 = 2.7255 K` is `4.50156e25 g`. The draft text also prints 4.51e25 in one place and 4.50e25 in another. With `T0 = 2.725 K` you get `4.5024e25`: which number belongs where?
5. **Mc through the eras.** Evaluate `Mc(t)` at `t = 1e6, 1e9, 1e12, 3e16, t0, 1e19 s` and the local exponent `d ln Mc/d ln t`. Verify 1/2 (RD), 2/3 (MD), and growth faster than any power once Λ dominates. Explain why this does not matter for the survival question (holes of interest are far below Mc by then).

### Done when
- Your `Background` reproduces `t0, t_eq, t_Λ` to < 0.05 % and `Mc(t0) = 4.5016e25 g`.
- `pytest tests/test_pb04_cosmo.py::test_background_cosmic_times` and `::test_Mc_today_and_scalings` pass.

## Bibliography
- Draft Table 4 ✓ (my integral reproduced to 0.05 %)
- Planck 2018 cosmological parameters, A&A 641, A6 (locate; the draft's H0 = 67.36 and Ω_m = 0.3153 are consistent with the Planck 2018 combination)
