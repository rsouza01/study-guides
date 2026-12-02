# Module 10: Gravity as curvature: the equivalence principle and tensors in curvilinear coordinates (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §5.1 to 5.2  
**Second voice:** Carroll §2.1 (Gravity as geometry, pp. 48 to 54)  
**Time:** 1 to 2 weeks (3 to 5 sessions).

## Why this matters

Chapter 5 is where the book changes gear. §5.1 argues from the **equivalence principle** and the gravitational redshift that gravity cannot be a force field on flat spacetime: it must be curvature. §5.2 then does the necessary technical work **in a flat space you already understand** (the Euclidean plane in polar coordinates), so that the machinery of Module 11 (Christoffel symbols, covariant derivatives) is learned without the extra burden of curvature. This is the best pedagogical trick in the book; do not skip it.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. State the weak and strong equivalence principles and say which experiment tests each.
2. Derive the gravitational redshift $\Delta\nu/\nu=g h/c^2$ from energy conservation, and evaluate it for Pound and Rebka ($h=22.5$ m).
3. Compute the tidal acceleration across $1$ m at the Earth's surface due to the Earth itself, radial direction.
4. Write the basis vectors $\mathbf e_r$ and $\mathbf e_\theta$ of polar coordinates in terms of Cartesian ones, and the metric $g_{ij}$.

## Prerequisites

Modules 06 and 07 (tensors, the metric).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §5.1 (on the relation of gravitation to curvature) | 111 to 118 | 129 to 136 |
| Schutz, *A First Course in GR* (2nd ed.) | §5.2 (tensor algebra in polar coordinates) | 118 to 125 | 136 to 143 |
| Carroll, *Spacetime and Geometry* | §2.1 (gravity as geometry) | 48 to 54 | 63 to 69 |

## Topic checklist

- Weak and strong equivalence principles; why local freely falling frames are inertial; gravitational redshift from energy conservation (and from the clock hypothesis).
- Tidal forces as the *non-removable* part of gravity: the tidal tensor $-\partial_i\partial_j\phi$ and its measurement by a pair of freely falling particles.
- Curvilinear coordinates in the plane: transformation matrices $\Lambda^{\bar\alpha}{}_\beta=\partial\bar x^\alpha/\partial x^\beta$, tangent vectors to curves, basis vectors that vary from point to point, the polar metric $\mathrm{diag}(1,r^2)$.
- Why components of vectors and one-forms in polar coordinates still obey the same transformation rules, but are no longer constant in space.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 5 (printed p. 139): **2, 3, 4, 5, 7, 8.**
- **Core (complete the module):** Schutz Ch. 5: **1, 6, 9.**
- **Stretch:** Carroll Ch. 2 (printed p. 90): think through the manifold examples of §2.2 (no numbered exercise needed yet).
- **Skip on the first pass:** Schutz Ch. 5 exercises 10 onwards belong to Module 11.

## Derive from scratch (book closed)

1. The gravitational redshift from conservation of energy for a photon falling a height $h$ (§5.1; Ex. 1 refines the argument).
2. The tidal acceleration of two nearby free-falling particles in a Newtonian field: $\delta a^i=-\partial_i\partial_j\phi\,\delta x^j$ (and why a uniform field produces none: Ex. 2).
3. The transformation matrices and metric of polar coordinates from $x=r\cos\theta$, $y=r\sin\theta$ (Ex. 7).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Tidal stretching across $1$ m at the Earth's surface due to the Earth.  
   *Answer:* $2GM_\oplus/R_\oplus^3=3.08\times10^{-6}\ \mathrm{s^{-2}}$, i.e. $3.1\times10^{-6}\ \mathrm{m\,s^{-2}}$ per metre (radial stretch).
2. Pound-Rebka: fractional frequency shift over $22.5$ m.  
   *Answer:* $gh/c^2=2.46\times10^{-15}$.
3. Polar metric and the Jacobian $\partial(x,y)/\partial(r,\theta)$.  
   *Answer:* $g=\mathrm{diag}(1,r^2)$; $\partial x/\partial r=\cos\theta$, $\partial x/\partial\theta=-r\sin\theta$, $\partial y/\partial r=\sin\theta$, $\partial y/\partial\theta=r\cos\theta$; determinant $r$.
4. Show that $|\mathbf e_\theta|=r$ and $\mathbf e_r\cdot\mathbf e_\theta=0$.  
   *Answer:* $\mathbf e_\theta=(-r\sin\theta,r\cos\theta)$ so $|\mathbf e_\theta|^2=r^2$; the dot product with $(\cos\theta,\sin\theta)$ vanishes.

## Pitfalls

- Reading the equivalence principle as 'gravity does not exist': only *local* gravity is removable; tides are not.
- Treating $\mathbf e_\theta$ as a unit vector: it has length $r$ (the non-coordinate unit basis is introduced in Module 11).
- Using the Newtonian tidal formula at distances where the field is not weak.

## Gate questions

1. Argue from the equivalence principle that light must be redshifted climbing out of a gravitational field.
2. Explain what is and is not removable by going to a freely falling frame.
3. Write the basis vectors, transformation matrices and metric of polar coordinates.

## One-page cheat sheet contents

Equivalence principles; redshift formula; tidal tensor; polar-coordinate transformation matrices and metric.

## Connections to your other guides

Compact-objects guide Module 06 (GR for compact stars); thermodynamics guide Module 04 (adiabatic processes) for $c_s^2$ later.
