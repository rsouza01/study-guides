# Module 19: Spherical stars and the Tolman-Oppenheimer-Volkoff equation (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), Chapter 10  
**Second voice:** Carroll §5.1 (Schwarzschild metric, pp. 193 to 197) and §5.8 (stars and black holes, pp. 229 to 236)  
**Time:** 2 weeks (4 to 6 sessions). Directly your field.

## Why this matters

This is the chapter your PhD thesis lives in. Schutz derives the static, spherically symmetric Einstein equations with a perfect-fluid source and obtains the **TOV equation**
$$\frac{dp}{dr}=-\frac{(\rho+p)(m+4\pi r^3p)}{r(r-2m)},\qquad\frac{dm}{dr}=4\pi r^2\rho,$$
the exterior Schwarzschild solution (Birkhoff, §10.4), the exact constant-density interior (§10.6, Buchdahl bound $M/R<4/9$), and realistic stars including the Chandrasekhar and Oppenheimer-Volkoff limits (§10.7). Do this module as a **verification project**: write or reuse a TOV integrator, check it against the exact solution and Newtonian limits, and compare with the values in the NICER hands-on guide (SLy: $M_{\max}=2.05\,M_\odot$, $R_{1.4}=11.71$ km).

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Write the general static spherically symmetric metric and the Einstein equations for a perfect fluid.
2. Derive the TOV equation from $\nabla_\mu T^{\mu\nu}=0$ and the $G_{rr}$ equation.
3. State the Buchdahl bound and its value for a $1.4\,M_\odot$ star.
4. What is the Oppenheimer-Volkoff limit and why does it differ from the Chandrasekhar limit?

## Prerequisites

Modules 08 (perfect fluid), 14 (Einstein tensor), 16 (field equations). Your compact-objects guide Module 07 for the astrophysical context.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §10.1 to 10.3 (coordinates; static metric; perfect-fluid equations) | 256 to 262 | 274 to 280 |
| Schutz, *A First Course in GR* (2nd ed.) | §10.4 (the exterior geometry) | 262 to 263 | 280 to 281 |
| Schutz, *A First Course in GR* (2nd ed.) | §10.5 (the interior structure of the star) | 263 to 266 | 281 to 284 |
| Schutz, *A First Course in GR* (2nd ed.) | §10.6 (exact interior solutions) | 266 to 269 | 284 to 287 |
| Schutz, *A First Course in GR* (2nd ed.) | §10.7 (realistic stars and gravitational collapse) | 269 to 276 | 287 to 294 |
| Carroll, *Spacetime and Geometry* | §5.1 to 5.2 (Schwarzschild metric; Birkhoff's theorem) | 193 to 204 | 208 to 219 |
| Carroll, *Spacetime and Geometry* | §5.8 (stars and black holes) | 229 to 236 | 244 to 251 |

## Topic checklist

- Spherically symmetric coordinates; the metric $ds^2=-e^{2\Phi}dt^2+e^{2\Lambda}dr^2+r^2d\Omega^2$; $e^{-2\Lambda}=1-2m(r)/r$.
- The Einstein equations $G_{tt},G_{rr},G_{\theta\theta}$ with $T^{\mu\nu}$ of a static perfect fluid; the hydrostatic-equilibrium equation $\frac{d\Phi}{dr}=\frac{m+4\pi r^3p}{r(r-2m)}$.
- Boundary conditions: regularity at the centre, $p(R)=0$, matching to Schwarzschild; the equation of state $p(\rho)$ closes the system.
- The incompressible star: $m=\frac{4\pi}{3}\rho r^3$, central pressure, the Buchdahl limit and the Schwarzschild interior; polytropes (Ex. 14); numerical integration (Ex. 15 to 17); the limits $p=k\rho^{4/3}$ and $p=\rho/3$ (Ex. 16).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 10 (printed p. 277): **1, 4, 6, 8, 10, 14, 15, 16, 17.** (17 is the computer problem: build a sequence of stellar models with your TOV code.)
- **Core (complete the module):** Schutz Ch. 10: **2, 3, 5, 7, 9, 11, 12, 13, 18.**
- **Stretch:** Schutz Ch. 10: **19** (rotation of the Sun and Newtonian slow rotation).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The TOV equation (Ex. 4, 6, 8) and its Newtonian limit (Ex. 14).
2. The exact constant-density solution and the Buchdahl bound (Ex. 10, 11).
3. The exterior solution being Schwarzschild (Ex. 9, the change $r=\bar r(1+M/2\bar r)^2$, isotropic coordinates).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Compactness and Schwarzschild radius of a $1.4\,M_\odot$, $12$ km star.  
   *Answer:* $GM/(Rc^2)=0.172$; $R_s=4.13$ km.
2. Buchdahl bound for $1.4\,M_\odot$.  
   *Answer:* $R>\tfrac98R_s=4.65$ km.
3. Check your integrator against SLy-like piecewise polytropes.  
   *Answer:* $M_{\max}\approx2.05\,M_\odot$, $R_{1.4}\approx11.7$ km, $\Lambda_{1.4}\approx294$ (nicerkit values; agree to $<0.5\%$).
4. Newtonian limit of TOV.  
   *Answer:* $dp/dr=-\rho m/r^2$ when $p\ll\rho$, $m\ll r$.

## Pitfalls

- Using $\rho$ for rest-mass density in one place and energy density in another (the TOV equation needs the *energy* density).
- Integrating past the maximum-mass configuration without checking stability.
- Treating Schutz's stellar models as realistic; Buchdahl's solution is a toy with an incompressible fluid.

## Gate questions

1. Derive the TOV equation and state the boundary conditions.
2. Reproduce the constant-density star and the Buchdahl bound.
3. Explain the role of the equation of state and give the Chandrasekhar and OV limits.

## One-page cheat sheet contents

Metric ansatz; TOV equations; boundary conditions; constant-density solution; the compactness numbers.

## Connections to your other guides

nicer-hands-on guide Module 09 (`nicerkit/tov.py`, exact tests, SLy numbers); compact-objects guide Modules 07 to 08; nuclear-QHD guide Modules 23 to 27 (EOS tables for $p(\rho)$); your own `tov-solver.py` for cross-checks.
