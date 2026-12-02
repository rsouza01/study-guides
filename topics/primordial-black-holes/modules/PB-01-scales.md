# PB-01 — Scales and the two coefficients A0 and λ0

**Why it matters for the paper:** every number in the draft hangs on two constants. If you can derive them
and recompute them in code, you can audit any table.

## Session 1

### A. Read
- Draft, Section 2, eqs. 2.1–2.8 (Hawking temperature, Schwarzschild radius, evaporation and absorption rates)
- Carr, Kohri, Sendouda, Yokoyama (2010), PRD 81, 104019, Section II on Hawking radiation and mass-loss rate (locate; not checked online)

### B. Do
1. **Derive A0 by hand.** Start from `T_BH = ħc³/(8πG M k_B)`, `r_g = 2GM/c²`, luminosity `L = 4π r_g² σ T_BH⁴`, and `dM/dt = −L/c²`.
   Show that `dM/dt = −A0/M²` with `A0 = σħ⁴c⁶/(256π³k_B⁴G²)`. Keep track of every power of 2, π and 8: the 256 in the denominator comes from `(8π)⁴ = 4096π⁴` divided by the `16π` of the area.
2. **Derive λ0 the same way.** Absorption of a bath of temperature T through the same area 4π r_g²:
   `Ṁ c² = 4π r_g² σ T⁴`. Show `λ0 = 16πG²σ/c⁶`. Notice that the *same* geometric area is used on both sides; this is what makes Kirchhoff's law trivial in the paper (PB-03).
3. **Code** `pbhsurv/consts.py` (CODATA 2018, cgs) and `pbhsurv/bh.py` with `T_bh, r_g, mdot_evap, mdot_abs, mdot, t_evap`.
4. **Table of scales** for M = 1e9, 1e12, 1e14, 1e15, 1e17 g: print T_BH (K and GeV), r_g (cm), `t_evap = M³/(3A0)` (s and yr), and `L = |Ṁ|c²` (erg/s). Compare r_g with the horizon-mass scale and with the Compton wavelength of the emitted quanta (ħc/(k_B T_BH)): for which M is the emission wavelength comparable to r_g? (This is why the blackbody picture is only an order-of-magnitude baseline.)
5. **Planck check.** Compute `M_Pl = sqrt(ħc/G)` and the stopping mass `100 M_Pl` used by the paper to declare evaporation. Show that `t_evap(100 M_Pl)` is a negligible fraction of any cosmological time.

### Done when
- You can write the A0 derivation without looking, but a cheat sheet is fine: the gate is that each factor has a physical origin.
- Checkpoints: `A0 = 3.96284e24`, `λ0 = 1.74892e-80`, `T_BH(1e15 g) = 1.2269e11 K`, `t_evap(1e15 g) = 8.4115e19 s = 2.665e12 yr`, `M_Pl = 2.1764e-5 g`.
- `pytest tests/test_pb01_scales.py::test_coefficients` and `::test_hawking_temperature_and_lifetime` pass.

## Bibliography
- Hawking (1975), Commun. Math. Phys. 43, 199 (origin of the temperature)
- Page (1976), PRD 13, 198 (emission rates, greybody factors; PB-02)
- Draft §2 ✓
