# Module 15: Physics in curved spacetime: the weak-field metric and conserved quantities (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), Chapter 7  
**Second voice:** Carroll §3.8 (symmetries and Killing vectors, pp. 133 to 139) and §4.1 (pp. 151 to 155)  
**Time:** 1 to 2 weeks (3 to 5 sessions).

## Why this matters

Chapter 7 is the **transition from geometry to gravity**: the principle of minimal coupling (replace $\partial\to\nabla$, $\eta\to g$) turns every flat-space law into a curved-spacetime law; the slightly-curved metric $g_{00}=-(1+2\phi)$, $g_{ij}=(1-2\phi)\delta_{ij}$ reproduces Newtonian gravity as the limit of geodesic motion; and **Killing vectors** produce conserved quantities. The same two weak-field numbers explain light bending ($1.75''$ at the Sun's limb) and gravitational redshift, and you will use this metric again for gravitational waves (Modules 17 and 18).

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. State the principle of minimal coupling and apply it to a perfect fluid and to Maxwell's equations.
2. Show that geodesic motion in $g_{00}=-(1+2\phi)$ gives $\ddot{\mathbf x}=-\nabla\phi$ for slow particles.
3. If the metric components are independent of a coordinate $x^\mu$, show that $p_\mu$ is conserved along geodesics.
4. Find the energy of a particle as measured by a static observer and by an observer at infinity.

## Prerequisites

Modules 13 and 14.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §7.1 (the transition from differential geometry to gravity) | 171 to 175 | 189 to 193 |
| Schutz, *A First Course in GR* (2nd ed.) | §7.2 (physics in slightly curved spacetimes) | 175 to 177 | 193 to 195 |
| Schutz, *A First Course in GR* (2nd ed.) | §7.3 (curved intuition) | 177 to 178 | 195 to 196 |
| Schutz, *A First Course in GR* (2nd ed.) | §7.4 (conserved quantities) | 178 to 181 | 196 to 199 |
| Carroll, *Spacetime and Geometry* | §3.8 (symmetries and Killing vectors) | 133 to 139 | 148 to 154 |
| Carroll, *Spacetime and Geometry* | §4.1 (physics in curved spacetime) | 151 to 155 | 166 to 170 |

## Topic checklist

- Minimal coupling: $\eta_{\alpha\beta}\to g_{\alpha\beta}$, $\partial\to\nabla$, applied to $T^{\mu\nu}$ and $F^{\mu\nu}$; local inertial frames make this automatic.
- The Newtonian limit: geodesic equation for slow motion in a weak static field $\Rightarrow$ $\ddot x^i=-\partial_i\phi$; Poisson's equation is for Module 16.
- Gravitational redshift and the time-dilation of clocks in the weak-field metric; why $g_{00}$ alone fixes the Newtonian limit (Ex. 4).
- Conserved quantities: if $\partial_\mu g_{\alpha\beta}=0$ for a fixed $\mu$, the covariant component $p_\mu$ is conserved; Killing's equation $\nabla_\alpha\xi_\beta+\nabla_\beta\xi_\alpha=0$ (Ex. 8, 10).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 7 (printed p. 181): **2, 3, 5, 6, 7, 8, 10.**
- **Core (complete the module):** Schutz Ch. 7: **1, 4, 9.**
- **Stretch:** Carroll Ch. 3: **12, 13, 14** (Killing vectors: relations, explicit sets for simple spaces, the commutators on the 2-sphere); Carroll Ch. 3: **6** (metric outside the Earth).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The Newtonian limit of the geodesic equation (Ex. 3, 4).
2. Gravitational redshift from $g_{00}$ (via $E=-\mathbf p\cdot\mathbf U_{\rm obs}$).
3. The conserved quantity associated with a Killing vector: $\xi_\alpha p^\alpha$ (Ex. 8, 10).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Fractional frequency shift of a photon leaving the Sun's surface.  
   *Answer:* $GM_\odot/(R_\odot c^2)=2.12\times10^{-6}$.
2. Deflection of a ray grazing the Sun in the weak-field metric (twice the Newtonian value).  
   *Answer:* $4GM_\odot/(c^2R_\odot)=8.49\times10^{-6}$ rad $=1.75''$.
3. For the metric with $\partial_t g_{\mu\nu}=0$, which component of $p_\mu$ is conserved and what is its meaning?  
   *Answer:* $p_t=-E$: the energy at infinity of a particle (per unit mass for a massive geodesic).
4. Show that $\xi^\alpha=\partial_\phi$ is a Killing vector of the sphere.  
   *Answer:* $\partial_\phi g_{\mu\nu}=0$; so $\xi_\alpha p^\alpha=p_\phi$ (angular momentum) is conserved.

## Pitfalls

- Applying the weak-field metric where $\phi$ is not small or where velocities are relativistic.
- Forgetting that conserved quantities are with respect to a *Killing vector*, not any coordinate.
- Confusing the energy $E=-p_t$ at infinity with the locally measured energy.

## Gate questions

1. State minimal coupling and apply it to a given flat-space law.
2. Derive the Newtonian limit and the redshift from the weak-field metric.
3. Derive a conserved quantity from a Killing vector.

## One-page cheat sheet contents

Weak-field metric; Newtonian limit; redshift and deflection numbers; Killing-vector conservation law.

## Connections to your other guides

Mechanics guide Module 04 (Noether and symmetries) is the same theorem in a Lagrangian guise.
