# Module 20: Orbits in the Schwarzschild geometry and the classic tests of GR (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §11.1  
**Second voice:** Carroll §5.1 (pp. 193 to 197), §5.4 (geodesics, pp. 205 to 212) and §5.5 (experimental tests, pp. 212 to 218)  
**Time:** 2 weeks (4 to 6 sessions).

## Why this matters

With the Schwarzschild metric in hand, geodesics reduce to a one-dimensional effective-potential problem (conserved $E$ and $L$ from the Killing vectors). The classic results follow: the innermost stable circular orbit at $r=6M$, the photon sphere at $r=3M$, the perihelion advance of Mercury ($43''$ per century), the deflection of light ($4M/b$, $1.75''$ at the solar limb), and the gravitational redshift. These are the numbers that made GR credible; deriving them from the geodesic equation is the best integration test of the machinery of Modules 13 to 16.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Derive the effective-potential equation for timelike geodesics in the Schwarzschild metric.
2. Find the ISCO radius and the photon-sphere radius.
3. Derive the perihelion advance per orbit $6\pi M/[a(1-e^2)]$ and evaluate it for Mercury.
4. Derive the deflection angle $4M/b$ of a light ray at large impact parameter.

## Prerequisites

Modules 13, 15 and 19 (the exterior Schwarzschild metric).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §11.1 (trajectories in the Schwarzschild spacetime) | 281 to 298 | 299 to 316 |
| Carroll, *Spacetime and Geometry* | §5.1 (the Schwarzschild metric) | 193 to 197 | 208 to 212 |
| Carroll, *Spacetime and Geometry* | §5.4 (geodesics of Schwarzschild) | 205 to 212 | 220 to 227 |
| Carroll, *Spacetime and Geometry* | §5.5 (experimental tests) | 212 to 218 | 227 to 233 |

## Topic checklist

- Conserved quantities $\tilde E=-p_t/m$, $\tilde L=p_\phi/m$; the effective potential $\tilde V^2(r)=\left(1-\frac{2M}{r}\right)\left(1+\frac{\tilde L^2}{r^2}\right)$ and the equation $\left(\frac{dr}{d\tau}\right)^2+\tilde V^2=\tilde E^2$.
- Circular orbits, stability and the ISCO ($r=6M$, $\tilde E=2\sqrt2/3$); photon orbits at $r=3M$; the critical impact parameter for capture $3\sqrt3M$.
- Bound orbits and the advance of the perihelion (Ex. 11 to 14); light deflection (Ex. 15); gravitational redshift (Ex. 6) and time dilation in circular orbit (Ex. 7).
- Numerical orbits (Ex. 9, the computer problem).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 11 (printed p. 328): **1, 3, 4, 5, 6, 7, 9, 10, 14.** (9 is the computer problem.)
- **Core (complete the module):** Schutz Ch. 11: **2, 8, 11, 12, 13, 15.**
- **Stretch:** Carroll Ch. 5 (printed p. 236): **1** (a space monkey orbiting a Schwarzschild black hole).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The orbit equation $\frac{d^2u}{d\phi^2}+u=\frac{M}{\tilde L^2}+3Mu^2$ (Ex. 8) and the perihelion shift (Ex. 12, 13, 14).
2. The ISCO from $\tilde V^2$ and its derivatives (Ex. 3, 4).
3. The deflection of light (Ex. 15).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Mercury's perihelion advance per century.  
   *Answer:* $\Delta\phi=6\pi M/[a(1-e^2)]$ per orbit gives $42.98''$/century.
2. Deflection at the solar limb.  
   *Answer:* $4GM_\odot/(c^2R_\odot)=1.75''$.
3. GPS clocks: net relativistic offset per day.  
   *Answer:* Gravitational $+45.7\ \mu$s, orbital speed $-7.2\ \mu$s: net $+38.4\ \mu$s/day (ignoring Earth's rotation and eccentricity).
4. ISCO radius and specific energy.  
   *Answer:* $r=6M$; $\tilde E=2\sqrt2/3=0.943$ (binding energy $5.7\%$).

## Pitfalls

- Mixing coordinate time $t$ with proper time $\tau$ in the orbital frequency and periods.
- Using $r$ as 'distance': $r$ is the areal radius.
- Forgetting the sign of the $3Mu^2$ term: it is what makes orbits precess and causes the ISCO.

## Gate questions

1. Derive the effective potential and find the ISCO and photon sphere.
2. Derive the perihelion advance and the deflection angle to first order in $M$.
3. Explain each of the four classic tests with a number.

## One-page cheat sheet contents

Effective potential; ISCO, photon sphere; perihelion and deflection formulas with numbers; GPS offset.

## Connections to your other guides

Mechanics guide Modules 05 and 14 (central forces; action-angle: the Kepler problem as the comparison case); nicerkit TOV for the interior counterpart.
