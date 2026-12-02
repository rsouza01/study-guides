# Module 09: Part I gate, electromagnetism in SR, and mini-projects

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), exercises 4.24 and 4.25; your EM guide Modules 14 to 16  
**Second voice:** Carroll §1.8 (Maxwell's equations, pp. 29 to 30), §1.10 (classical field theory, pp. 37 to 45)  
**Time:** 1 to 2 weeks.

## Why this matters

This closes Part I. You consolidate by (i) writing $F^{\mu\nu}$ and Maxwell's equations as tensor equations (Schutz Ex. 4.25 is the compact version of what your EM guide does at length), (ii) taking the blank-page gate, and (iii) building two small pieces of code that you will reuse (a boost library and a spacetime-diagram plotter).

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Write $F^{\mu\nu}$ in terms of $\mathbf E$ and $\mathbf B$ and Maxwell's equations as $\partial_\nu F^{\mu\nu}=J^\mu$ and $\partial_{[\alpha}F_{\beta\gamma]}=0$.
2. Transform $\mathbf E$ and $\mathbf B$ between frames from the tensor law.
3. Show that $F_{\mu\nu}F^{\mu\nu}=2(B^2-E^2)$ is invariant.

## Prerequisites

Modules 01 to 08. EM guide Modules 13 to 16 if available (this module overlaps them deliberately).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | Chapter 4 exercise 25 (electromagnetism in SR) and exercise 24 (astronomical flux) | 107 to 110 | 125 to 128 |
| Carroll, *Spacetime and Geometry* | §1.8 (Maxwell's equations) | 29 to 30 | 44 to 45 |
| Carroll, *Spacetime and Geometry* | §1.10 (classical field theory), optional | 37 to 45 | 52 to 60 |

## Topic checklist

- The Faraday tensor $F^{\mu\nu}$, the current $J^\mu$; the two covariant Maxwell equations; invariants $E^2-B^2$ and $\mathbf E\cdot\mathbf B$.
- Stress-energy tensor of the EM field (cross-check with Module 08's structure).
- Part I summary: everything is a statement about invariants, four-vectors, and the single tensor $T^{\mu\nu}$.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 4: **24, 25.**
- **Core (complete the module):** Carroll Ch. 1: **8, 9, 10** (the EM field strength transformed; $E$ and $B$ in a boosted frame).
- **Stretch:** Carroll Ch. 1: **11, 12** (classical field theory: equivalence of formulations; the two field theories).
- **Skip on the first pass:** Carroll Ch. 1: 13 (adding a term to the Lagrangian) until you reach the Lagrangian modules in Part III.

## Derive from scratch (book closed)

1. $F^{\mu\nu}$ and the two tensor Maxwell equations, from the three-vector Maxwell equations.
2. The transformation of $\mathbf E$ and $\mathbf B$ under a boost (the Lorentz-force field transformation).
3. That $\partial_\mu T^{\mu\nu}_{\rm EM}=-F^{\nu\lambda}J_\lambda$ (energy-momentum exchange with charges).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Invariants of the field with $\mathbf E=(3,0,0)$, $\mathbf B=(0,5,0)$ (units with $c=1$).  
   *Answer:* $B^2-E^2=16$, so $F_{\mu\nu}F^{\mu\nu}=32$; $\mathbf E\cdot\mathbf B=0$.
2. Is a purely electric field (no $\mathbf B$) always purely electric in every frame?  
   *Answer:* No: a boost perpendicular to $\mathbf E$ produces a $\mathbf B$; but $B^2-E^2<0$ stays invariant.
3. Number of independent components of $F_{\mu\nu}$ and of $T^{\mu\nu}$.  
   *Answer:* $6$ and $10$.

## Part I blank-page gate (about 2 hours, closed book)

1. Derive the invariance of the interval and the Lorentz transformation; define rapidity.
2. Derive time dilation, length contraction and velocity composition.
3. Define a four-vector, the four-velocity and the four-momentum; derive $E^2=m^2+p^2$.
4. Solve one threshold problem and one two-body decay with invariants.
5. Define a one-form and a tensor as linear maps; state the transformation laws.
6. Raise and lower indices with $\eta$; prove that antisymmetric times symmetric vanishes.
7. Write $T^{\mu\nu}$ for dust and for a perfect fluid and state $\partial_\nu T^{\mu\nu}=0$.
8. Write $F^{\mu\nu}$ and the two covariant Maxwell equations; compute the invariants.

**Pass criterion:** items 1, 5 and 7 cleanly; the other five after at most one look at the notes.

## Mini-projects (code, optional but recommended)

1. **Boost library.** A small Python module with `boost(beta, axis)` returning the $4\times4$ matrix, `rapidity(beta)`, and tests that boosts along one axis compose by adding rapidities and that $\Lambda^T\eta\Lambda=\eta$ to machine precision.
2. **Spacetime-diagram plotter.** Given $\beta$, draw the axes of $O$ and $\bar O$, the invariant hyperbolae and the light cone; reproduce the construction of Schutz Ex. 3 programmatically.
3. **Non-collinear boosts.** Compose two perpendicular boosts and decompose the result into a boost times a rotation (the Wigner rotation; your EM guide computes $\theta\approx0.143$ rad for $\beta_1=\beta_2=0.5$).


## Pitfalls

- Mixing Gaussian and SI unit conventions for $F^{\mu\nu}$ (Jackson ch. 11 uses Gaussian).
- Sign conventions for $\epsilon^{0123}$ and the dual tensor $\tilde F$.

## Gate questions

1. Derive the invariants of the EM field and the transformation of $\mathbf E,\mathbf B$.
2. Explain what $T^{\mu\nu}$ is and how it enters in a conservation law.
3. Reproduce the six-line summary of Part I on a blank page.

## One-page cheat sheet contents

$F^{\mu\nu}$ matrix; covariant Maxwell; invariants; $T^{\mu\nu}$ of dust, fluid, EM.

## Connections to your other guides

EM guide Modules 14 to 18; Part II uses all of this as the flat-space limit.
