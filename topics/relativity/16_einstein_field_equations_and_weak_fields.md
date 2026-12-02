# Module 16: The Einstein field equations and the weak-field limit (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), Chapter 8  
**Second voice:** Carroll §4.2 to 4.4 (pp. 155 to 171) and §7.1 (pp. 274 to 279)  
**Time:** 2 weeks (4 to 6 sessions). The central module of the guide.

## Why this matters

$$G_{\mu\nu}=8\pi T_{\mu\nu}$$
is the equation the whole course was built to reach. Schutz does not derive it from an action (Part III does): he *motivates* it by requiring a tensor equation whose Newtonian limit is Poisson's equation, using $G^{\mu\nu}$'s identically vanishing divergence (Module 14) to match the conservation of $T^{\mu\nu}$ (Module 08). He then **linearises** (§8.3) to obtain a wave equation in the Lorenz gauge, which you will reuse for gravitational waves. Keep in mind the three things this equation must reproduce: Newtonian gravity, conservation of energy-momentum, and a covariant structure.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Write the Einstein field equations and explain why $G_{\mu\nu}$ (not $R_{\mu\nu}$) appears.
2. Show that the Newtonian limit $G_{00}=8\pi T_{00}$ gives $\nabla^2\phi=4\pi\rho$ ($G=c=1$).
3. Linearise: write the equations for $g=\eta+h$ and state the Lorenz-gauge wave equation for $\bar h_{\mu\nu}$.
4. Convert $G$ and $M_\odot$ to geometrised units and compute the Schwarzschild radii of the Earth and the Sun.

## Prerequisites

Modules 08 (stress-energy), 14 (Einstein tensor), 15 (weak-field metric).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §8.1 (purpose and justification of the field equations) | 184 to 187 | 202 to 205 |
| Schutz, *A First Course in GR* (2nd ed.) | §8.2 (Einstein's equations) | 187 to 189 | 205 to 207 |
| Schutz, *A First Course in GR* (2nd ed.) | §8.3 (Einstein's equations for weak gravitational fields) | 189 to 194 | 207 to 212 |
| Schutz, *A First Course in GR* (2nd ed.) | §8.4 (Newtonian gravitational fields) | 194 to 197 | 212 to 215 |
| Carroll, *Spacetime and Geometry* | §4.2 (Einstein's equation) | 155 to 159 | 170 to 174 |
| Carroll, *Spacetime and Geometry* | §4.3 (Lagrangian formulation; optional preview of Part III) | 159 to 165 | 174 to 180 |
| Carroll, *Spacetime and Geometry* | §7.1 (linearised gravity and gauge transformations) | 274 to 279 | 289 to 294 |

## Topic checklist

- The requirements on a field equation; $G^{\mu\nu}=8\pi T^{\mu\nu}$ with $\nabla_\mu G^{\mu\nu}=0$; the cosmological constant $G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi T_{\mu\nu}$ (Ex. 18).
- Weak fields: $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$; the linearised Riemann and Einstein tensors; gauge transformations $h_{\mu\nu}\to h_{\mu\nu}-\partial_\mu\xi_\nu-\partial_\nu\xi_\mu$; trace-reversed $\bar h_{\mu\nu}=h_{\mu\nu}-\tfrac12\eta_{\mu\nu}h$; Lorenz gauge $\partial_\nu\bar h^{\mu\nu}=0$ giving $\Box\bar h_{\mu\nu}=-16\pi T_{\mu\nu}$.
- The Newtonian limit: $h_{00}=-2\phi$, $h_{ij}=-2\phi\delta_{ij}$, $\nabla^2\phi=4\pi\rho$; why $T_{00}\gg T_{0i}\gg T_{ij}$ for Newtonian sources.
- Geometrised units and conversion factors; active gravitational mass and rotating sources (Ex. 19, 20).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 8 (printed p. 198): **2, 3, 5, 7, 10, 11, 14, 17.**
- **Core (complete the module):** Schutz Ch. 8: **1, 8, 9, 12, 13, 15, 16, 18.**
- **Stretch:** Schutz Ch. 8: **19** (first rotational correction: frame dragging), **20** (active gravitational mass). Carroll Ch. 7: **4** (Lorenz gauge equals harmonic gauge).
- **Skip on the first pass:** Schutz Ch. 8 exercises 4 and 6 (matrix lemmas) unless you want the proof detail.

## Derive from scratch (book closed)

1. The Newtonian limit of the Einstein equations (§8.4, Ex. 15, 16).
2. The linearised Einstein tensor and the wave equation for $\bar h_{\mu\nu}$ (Ex. 7, 8, 10).
3. Gauge invariance of the linearised Riemann tensor (Ex. 5).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Schwarzschild radii of the Earth and the Sun.  
   *Answer:* $2GM/c^2=8.87$ mm and $2.953$ km.
2. Trace-reversed field of a point mass $M$ at distance $r$ (static, $G=c=1$).  
   *Answer:* $\bar h_{00}=4M/r$, with $h_{00}=2M/r$ and $h_{ij}=2M\delta_{ij}/r$.
3. Number of independent Einstein equations and constraints.  
   *Answer:* $10$ equations in total; $4$ contracted Bianchi identities leave $6$ independent evolution equations for $10$ metric functions, with $4$ coordinate freedoms.
4. Dimension of the cosmological-constant term in geometrised units.  
   *Answer:* $[\Lambda]=L^{-2}$.

## Pitfalls

- Mixing $8\pi G/c^4$ factors: use geometrised units and restore at the end.
- Dropping the trace-reversal when going from $G_{\mu\nu}$ to $\Box\bar h$.
- Believing the Einstein equations are derived in Schutz: they are motivated; Part III derives them from the Hilbert action.

## Gate questions

1. State and motivate the Einstein equations; say what each of the three requirements (Newtonian limit, conservation, covariance) does.
2. Derive the linearised equations and their gauge freedom.
3. Compute the Newtonian limit and the weak field of a point mass.

## One-page cheat sheet contents

Einstein equations; linearised equations and gauge; Newtonian limit; geometrised-unit conversions.

## Connections to your other guides

EM guide Module 10 (Lorenz gauge and the wave equation for $A^\mu$): the same structure for $\bar h_{\mu\nu}$; Part III Hilbert action module.
