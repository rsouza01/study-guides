# Module 08: Perfect fluids and the stress-energy tensor (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), Chapter 4 (§4.1 to 4.8)  
**Second voice:** Carroll §1.9 (pp. 33 to 37) on dust, perfect fluids and the energy-momentum tensor  
**Time:** 2 weeks (4 to 6 sessions). This tensor is the source of Einstein's equations.

## Why this matters

Chapter 4 builds $T^{\mu\nu}$, the stress-energy tensor, from the physics of dust (a number-flux vector $\mathbf N$ and its surface integrals), then general fluids, then the **perfect fluid**
$$T^{\mu\nu}=(\rho+p)U^\mu U^\nu+p\,\eta^{\mu\nu}.$$
Its conservation law $\partial_\nu T^{\mu\nu}=0$ contains the continuity and Euler equations. In GR this tensor replaces mass density as the source of gravity (Module 16), and in Module 19 you will use exactly this fluid to derive the structure of neutron stars. For you this chapter is also a direct bridge to your EOS work: $p(\rho)$ is the only input needed to close the equations.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Write the stress-energy tensor of dust at rest and of the same dust boosted to $v=0.6$ along $x$.
2. Write $T^{\mu\nu}$ of a perfect fluid and show that radiation ($p=\rho/3$) has $T^\mu{}_\mu=0$.
3. Derive the energy density $T_{\mu\nu}U^\mu_{\rm obs}U^\nu_{\rm obs}$ seen by a moving observer.
4. Show that the Newtonian limit of $\partial_\nu T^{\mu\nu}=0$ gives the Euler and continuity equations.

## Prerequisites

Module 07 (tensors, metric, differentiation); thermodynamics basics from your stat-mech guide ($\rho$, $p$, $n$, $T$, $S$).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §4.1 to 4.2 (fluids; dust, the number-flux vector $\mathbf N$) | 84 to 88 | 102 to 106 |
| Schutz, *A First Course in GR* (2nd ed.) | §4.3 (one-forms and surfaces) | 88 to 91 | 106 to 109 |
| Schutz, *A First Course in GR* (2nd ed.) | §4.4 (dust again: the stress-energy tensor) | 91 to 93 | 109 to 111 |
| Schutz, *A First Course in GR* (2nd ed.) | §4.5 (general fluids) | 93 to 100 | 111 to 118 |
| Schutz, *A First Course in GR* (2nd ed.) | §4.6 (perfect fluids) | 100 to 104 | 118 to 122 |
| Schutz, *A First Course in GR* (2nd ed.) | §4.7 to 4.8 (importance for GR; Gauss' law) | 104 to 106 | 122 to 124 |
| Carroll, *Spacetime and Geometry* | §1.9 (energy and momentum), dust and perfect fluid | 33 to 37 | 48 to 52 |

## Topic checklist

- The continuum approximation; the momentarily comoving reference frame (MCRF).
- Dust: $\mathbf N=n\mathbf U$ with conserved number $\partial_\alpha N^\alpha=0$; $T^{\alpha\beta}=nm\,U^\alpha U^\beta=\rho U^\alpha U^\beta$; physical meaning of each component $T^{00},T^{0i},T^{ij}$.
- General fluids: components of $T$ as energy density, momentum density, energy flux, stress; symmetry of $T^{\alpha\beta}$.
- Perfect fluid in the MCRF: $T=\mathrm{diag}(\rho,p,p,p)$; covariant form; the conservation law gives continuity and relativistic Euler equations; Newtonian limit.
- Gauss' law as a consequence of $\partial_\alpha T^{\alpha\beta}=0$; particle non-conservation and sources (Ex. 20).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 4 (printed p. 107): **2, 4, 9, 10, 12, 17, 21, 23.**
- **Core (complete the module):** Schutz Ch. 4: **3, 5, 6, 7, 8, 11, 13, 14, 15, 16, 18, 19, 20, 22, 24.**
- **Stretch:** Schutz Ch. 4: **25** (electromagnetism in special relativity, if you have not done it in the EM guide).
- **Skip on the first pass:** Schutz Ch. 4 exercise 1 is conceptual (read it, discuss it, do not grind).
- **Second voice (optional):** Carroll Ch. 1: **8, 9** (energy-momentum tensor of dust and of point particles).

## Derive from scratch (book closed)

1. $\partial_\nu T^{\mu\nu}=0$ for dust gives geodesic motion and number conservation (Ex. 12, 13).
2. The Newtonian limit of the perfect-fluid equations (Ex. 9, 10, 17).
3. Gauss' law from $\partial_\alpha T^{\alpha\beta}=0$ for a bounded system (Ex. 23).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Dust at rest with density $\rho$, boosted by $v=0.6$ along $x$: $T^{00},T^{0x},T^{xx}$.  
   *Answer:* $\rho\gamma^2=1.5625\rho$, $\rho\gamma^2v=0.9375\rho$, $\rho\gamma^2v^2=0.5625\rho$.
2. Trace of the perfect-fluid tensor and its value for radiation.  
   *Answer:* $T^\mu{}_\mu=-\rho+3p$; for $p=\rho/3$ it vanishes.
3. Energy density measured by an observer moving at $v$ through a perfect fluid at rest.  
   *Answer:* $\gamma^2(\rho+pv^2)$; for $v=0.6$: $1.5625\rho+0.5625p$.
4. What does $T^{0i}$ mean physically, and why is $T^{\alpha\beta}$ symmetric?  
   *Answer:* $T^{0i}$ is the momentum density = energy flux (they are equal by symmetry, a statement that energy carries inertia).
5. Speed of sound in a perfect fluid.  
   *Answer:* $c_s^2=dp/d\rho$ at fixed entropy (the quantity you check for causality in your EOS work).

## Pitfalls

- Using $\rho$ for the energy density in one place and rest-mass density in another; Schutz's $\rho$ includes internal energy.
- Forgetting the $p\,\eta^{\mu\nu}$ term: it contributes to $T^{00}$ in a moving frame.
- Treating the Newtonian limit as setting $p=0$; $p\ll\rho$ is required, not $p=0$ (the pressure still drives the Euler equation).

## Gate questions

1. Build $T^{\mu\nu}$ for dust from $\mathbf N$ and explain each component.
2. Derive the perfect-fluid $T^{\mu\nu}$ and its conservation equations.
3. State the Newtonian limit and the trace for radiation.

## One-page cheat sheet contents

$\mathbf N=n\mathbf U$; $T^{\mu\nu}$ for dust and for a perfect fluid; conservation law and its Newtonian limit; the energy-density formula for a moving observer.

## Connections to your other guides

Thermodynamics guide Module 15 (adiabatic exponents, $c_s^2$); compact-objects guide Module 07 (neutron-star structure); nuclear-QHD guide Module 23 ($\varepsilon$ and $P$ from the energy-momentum tensor of the mean-field Lagrangian).
