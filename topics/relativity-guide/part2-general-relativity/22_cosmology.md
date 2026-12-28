# Module 22: Cosmology: Robertson-Walker, Friedmann and the evolution of the universe (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), Chapter 12  
**Second voice:** Carroll Chapter 8 (§8.1 to 8.5, pp. 323 to 349)  
**Time:** 2 weeks (4 to 6 sessions).

## Why this matters

Cosmology is Einstein's equations applied to the most symmetric spacetime we know: homogeneous and isotropic, the **Robertson-Walker** metric $ds^2=-dt^2+a(t)^2\left[\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right]$. The Friedmann equations follow from $G_{\mu\nu}=8\pi T_{\mu\nu}$ with a perfect-fluid source, the redshift-distance relation from null geodesics, and the history of the universe from the equation of state $p=w\rho$. Many results are first derived Newtonianly (Ex. 3) to show that the structure is already in Newtonian gravity.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. State the Robertson-Walker metric and the meaning of $k$ and $a(t)$.
2. Derive the redshift-scale-factor relation $1+z=a_0/a(t)$.
3. Write the Friedmann equation and the acceleration equation; compute the critical density for $H_0=70$.
4. Find $a(t)$ for a flat, matter-dominated universe and a flat, radiation-dominated universe.

## Prerequisites

Modules 14, 16 (Einstein equations) and 08 (perfect fluid).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §12.1 to 12.2 (cosmological kinematics: observing the expanding universe) | 335 to 353 | 353 to 371 |
| Schutz, *A First Course in GR* (2nd ed.) | §12.3 (cosmological dynamics: understanding the expanding universe) | 353 to 361 | 371 to 379 |
| Schutz, *A First Course in GR* (2nd ed.) | §12.4 (physical cosmology: the evolution of the universe we observe) | 361 to 369 | 379 to 387 |
| Carroll, *Spacetime and Geometry* | §8.1 to 8.3 (maximally symmetric universes; RW metrics; the Friedmann equation) | 323 to 338 | 338 to 353 |
| Carroll, *Spacetime and Geometry* | §8.4 to 8.5 (evolution of the scale factor; redshifts and distances) | 338 to 349 | 353 to 364 |

## Topic checklist

- The cosmological principle; homogeneity and isotropy; the three spatial geometries ($k=0,\pm1$); comoving coordinates; proper distance and the Hubble law.
- Redshift and distances: $1+z=a_0/a$; the luminosity distance; the angular diameter distance (Ex. 13).
- Friedmann equations: $\left(\frac{\dot a}{a}\right)^2=\frac{8\pi}{3}\rho-\frac k{a^2}+\frac\Lambda3$ and $\frac{\ddot a}{a}=-\frac{4\pi}3(\rho+3p)+\frac\Lambda3$; the density parameters; the critical density $\rho_c=3H_0^2/8\pi G$.
- Evolution: $a\propto t^{2/3}$ (matter), $t^{1/2}$ (radiation), exponential (vacuum energy); decoupling and the CMB temperature (Ex. 15, 23).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 12 (printed p. 370): **2, 5, 9, 10, 13, 17, 19, 23, 24.**
- **Core (complete the module):** Schutz Ch. 12: **1, 3, 4, 6, 7, 8, 11, 12, 14, 15, 16, 18, 20, 21.**
- **Stretch:** Schutz Ch. 12: **22** (a more realistic evolution; computer), **25** (limits of what we know). Carroll Ch. 8 (printed p. 374): **4** (the best-fit universe density parameters).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The Friedmann equation from the Newtonian derivation (Ex. 3) and from $G_{tt}=8\pi T_{tt}$ (Ex. 14, 16, 17).
2. $\rho\propto a^{-3(1+w)}$ from the continuity equation (Ex. 15).
3. The distance-redshift relation for small $z$ (Ex. 10).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Critical density for $H_0=70$ km/s/Mpc.  
   *Answer:* $\rho_c=3H_0^2/8\pi G=9.2\times10^{-27}$ kg/m$^3$, about $5.5$ protons per cubic metre.
2. Hubble time and the age of a flat matter-dominated universe.  
   *Answer:* $1/H_0=13.97$ Gyr; $t=2/(3H_0)=9.3$ Gyr.
3. Scale factor at redshift $z=1$.  
   *Answer:* $a/a_0=1/(1+z)=0.5$.
4. Equation of state $w$ for matter, radiation, vacuum energy.  
   *Answer:* $0$, $1/3$, $-1$.

## Pitfalls

- Interpreting the Hubble flow as galaxies moving through space: the *space* expands.
- Using $\rho$ without saying which species when $w$ differs.
- Mixing curvature $k$ with the sign convention for the spatial geometry.

## Gate questions

1. Derive the Friedmann equations and the scale-factor evolution for each $w$.
2. Compute the distance-redshift relation to first order.
3. Explain how the curvature $k$ and $\Lambda$ affect the future of the universe.

## One-page cheat sheet contents

RW metric; Friedmann and acceleration equations; $\rho(a)$ for each $w$; redshift relation; numbers ($H_0$, $\rho_c$, $t_H$).

## Connections to your other guides

Stellar-physics guide Module 19 (populations and observations); galactic-dynamics guide for the structure-formation context. The optional research capstone, [Module 39](../part3-geometric-gr/39_research_capstone_chaplygin_gas_and_five_dimensions.md), builds on the Friedmann equations and the equation-of-state evolution of this module.
