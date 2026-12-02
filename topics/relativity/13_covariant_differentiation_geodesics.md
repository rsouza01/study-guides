# Module 13: Covariant differentiation, parallel transport and geodesics (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §6.3 to 6.4  
**Second voice:** Carroll §3.2 to 3.4 (pp. 94 to 113)  
**Time:** 2 weeks (4 to 6 sessions).

## Why this matters

Two geometric ideas define the dynamics of GR: **parallel transport** (the closest thing to a constant vector along a curve) and the **geodesic** (the curve whose tangent is parallel transported: the generalisation of a straight line, and the path of a free-falling particle). Schutz derives the geodesic equation in several ways (§6.4), including as a curve of extremal length (Ex. 14 and 15). The result is that free fall is *geometry*, with the Christoffel symbols playing the role of gravitational field strengths.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Write the geodesic equation and derive it from extremal proper length.
2. Show that if $\mathbf A$ and $\mathbf B$ are parallel-transported then $\mathbf A\cdot\mathbf B$ is constant.
3. Compute the Christoffel symbols of the unit 2-sphere and show that meridians are geodesics.
4. What is the angle by which a vector is rotated after parallel transport around a latitude circle $\theta=\theta_0$?

## Prerequisites

Modules 11 and 12.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §6.3 (covariant differentiation) | 150 to 153 | 168 to 171 |
| Schutz, *A First Course in GR* (2nd ed.) | §6.4 (parallel transport, geodesics, and curvature) | 153 to 157 | 171 to 175 |
| Carroll, *Spacetime and Geometry* | §3.2 to 3.3 (covariant derivatives; parallel transport and geodesics) | 94 to 108 | 109 to 123 |
| Carroll, *Spacetime and Geometry* | §3.4 (properties of geodesics) | 108 to 113 | 123 to 128 |

## Topic checklist

- Covariant derivative and the Leibniz rule (Ex. 31); metric compatibility; $\nabla_\alpha(\det g)^{1/2}$ identities and the divergence formula (Ex. 7, 8, 9).
- Parallel transport along a curve with tangent $\mathbf U$: $U^\alpha\nabla_\alpha V^\beta=0$; preservation of inner products (Ex. 13).
- Geodesics: $U^\alpha\nabla_\alpha U^\beta=0$, i.e. $\frac{d^2x^\mu}{d\lambda^2}+\Gamma^\mu{}_{\alpha\beta}\frac{dx^\alpha}{d\lambda}\frac{dx^\beta}{d\lambda}=0$; affine parameters; a geodesic is a straight line in a local inertial frame.
- Curvature as the failure of parallel transport around a closed loop (the angle-sum test on a sphere, Ex. 10).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 6: **5, 8, 9, 10, 13, 14, 31.**
- **Core (complete the module):** Schutz Ch. 6: **6, 7, 11, 12, 15, 16.**
- **Stretch:** Schutz Ch. 6: **17, 18** (local-inertial-frame derivations); Carroll Ch. 3: **5** (the 2-sphere: Christoffels, geodesics).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The geodesic equation from the principle of extremal proper time (Ex. 14, 15, with the Euler-Lagrange equations of your mechanics guide).
2. $\nabla_\alpha g_{\mu\nu}=0$ and the formula for $\Gamma$ (Ex. 5).
3. The holonomy of parallel transport around a latitude circle on the sphere (Ex. 10, 11).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Christoffel symbols of $ds^2=d\theta^2+\sin^2\theta\,d\phi^2$.  
   *Answer:* $\Gamma^\theta{}_{\phi\phi}=-\sin\theta\cos\theta$, $\Gamma^\phi{}_{\theta\phi}=\Gamma^\phi{}_{\phi\theta}=\cot\theta$.
2. Show that $\phi=\mathrm{const}$ is a geodesic.  
   *Answer:* With $\dot\phi=0$ the $\phi$ equation is satisfied and the $\theta$ equation reduces to $\ddot\theta=0$: constant speed along the meridian.
3. Rotation angle of a vector parallel-transported once around the latitude $\theta_0=60^\circ$ of a unit sphere.  
   *Answer:* Equal to the enclosed solid angle $2\pi(1-\cos\theta_0)=\pi$: the vector comes back reversed (and $0$ for the equator, a geodesic).
4. Why do geodesics preserve $\mathbf U\cdot\mathbf U$?  
   *Answer:* $U^\alpha\nabla_\alpha(U_\beta U^\beta)=2U_\beta U^\alpha\nabla_\alpha U^\beta=0$.

## Pitfalls

- Using a non-affine parameter in the geodesic equation without the extra term (Ex. 12).
- Believing geodesics are always shortest paths: in Lorentzian signature timelike geodesics *maximise* proper time.
- Treating parallel transport as path-independent: it is path-dependent exactly where curvature is non-zero.

## Gate questions

1. Derive the geodesic equation two ways (extremal length; parallel transport of the tangent).
2. Compute geodesics and parallel transport on the sphere.
3. Explain how holonomy detects curvature without referring to embedding.

## One-page cheat sheet contents

Geodesic equation; parallel transport; $\Gamma$ for the sphere; holonomy formula.

## Connections to your other guides

Mechanics guide Modules 03 and 07 (action principle; geodesic = Euler-Lagrange for $\int ds$); Part III connections module.
