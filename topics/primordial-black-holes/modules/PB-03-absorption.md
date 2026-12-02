# PB-03 — Absorption, Kirchhoff and the critical mass

**Why it matters:** the whole paper is the statement that Mc is a *moving unstable boundary*, not an equilibrium. This
module makes you own that sentence.

## Session 1

### A. Read
- Draft, eqs. 2.8–2.10 and the discussion that follows (ratio of absorption to evaporation, sign of the net rate)
- Draft, the paragraph on Kirchhoff / detailed balance (independence from the cross-section)

### B. Do
1. **Critical mass.** From `A0/M² = λ0 M² T⁴` derive `Mc = (A0/λ0)^{1/4}/T`. Compute the constant `(A0/λ0)^{1/4} = 1.2269e26 g·K`.
2. **Kirchhoff check.** Show `T_BH(Mc) = T`. Why is this independent of the capture cross-section? Write the argument for a general cross-section σ_abs(M) multiplying both emission and absorption (same factor cancels), and say which assumption of the paper it relies on (same σ_abs for emission and absorption, thermal bath).
3. **Ratio law.** Show `Ṁ_abs/|Ṁ_evap| = (M/Mc)⁴` and code it. Evaluate at `M = 0.5, 0.9, 1, 1.1, 2 Mc`.
4. **Instability.** Linearise `f(M) = (A0/M²)[(M/Mc)⁴ − 1]` around `Mc` for *frozen* T. Show `∂_M f|_{Mc} = +4 A0/Mc³ > 0`: any deviation grows. Compute the e-folding time `Mc³/(4A0)` at T = 2.7255 K and compare with t0: it is many orders of magnitude longer, so today the instability is irrelevant. Repeat at T = 1e10 K (t ≈ 1 s) and at T = 1e22 K and note where the e-folding time becomes shorter than the age at that epoch.
5. **Moving boundary.** In the radiation era `T ∝ t^{-1/2}` so `Mc ∝ t^{1/2}`. A hole sitting above Mc grows only if it grows faster than Mc does; write the condition `dM/dt > dMc/dt` and find, at `T = 1e10 K`, the mass above which `Ṁ_abs` exceeds `dMc/dt`. Explain why this is what produces survival maps with a *tilted* boundary (PB-08).
6. **Today.** `Mc(T0 = 2.7255 K) = 4.50156e25 g`. Compare with an asteroid mass and with the lightest PBH that can survive to now (1.73e14 g): why are all PBHs of interest far *below* today's Mc and yet absorption mattered in the past?

### Done when
- You can state in one sentence why Mc is not an equilibrium point and what controls whether a hole near Mc(t) grows or shrinks.
- Checkpoints: `Mc(2.7255 K) = 4.50156e25 g`, `T_BH(Mc) = T` to 1e-9, `(0.7)⁴ = 0.2401`.
- `pytest tests/test_pb01_scales.py` passes completely.

## Bibliography
- Draft eqs. 2.8–2.10 ✓; Kirchhoff / detailed-balance discussion in draft ✓
- Carr & Hawking (1974), MNRAS 168, 399, black holes in the early Universe, including accretion (locate); Zel'dovich & Novikov (1967), Sov. Astron. 10, 602 (locate)
