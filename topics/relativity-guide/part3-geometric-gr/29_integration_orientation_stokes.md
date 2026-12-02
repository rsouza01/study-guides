# Module 29: Integration on manifolds, orientation, Stokes' and Gauss' theorems (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §4.7 to 4.13 and §4.22 to 4.25  
**Second voice:** Carroll §2.10 and App. E; Wald App. B.2 (pp. 429 to 434)  
**Time:** 1.5 weeks (3 to 4 sessions).

## Why this matters

Forms are the objects you can integrate, and Stokes' theorem $\int_M d\omega=\int_{\partial M}\omega$ is the single theorem behind Gauss, Green and Stokes. This is also where **volume forms** and **orientability** are defined, where divergence receives a coordinate-free definition ($\mathcal L_V\Omega=(\mathrm{div}V)\,\Omega$), and where the first topological facts appear: the failure of a closed form to be exact is detected by integrals.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Compute $\int_{S^2}\sin\theta\,d\theta\wedge d\phi$ from the definition.
2. State Stokes' theorem and deduce Green's theorem in the plane.
3. Define orientability and give a non-orientable example.
4. Define the divergence of a vector field relative to a volume form.

## Prerequisites

Module 28.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §4.7 Handedness and orientability; §4.8 Volumes and integration on oriented manifolds | 121 to 125 | 131 to 135 |
| Schutz, *Geometrical Methods* | §4.9 $N$-vectors, duals and the symbol $\varepsilon_{ijk}$ | 125 to 128 | 135 to 138 |
| Schutz, *Geometrical Methods* | §4.10 Tensor densities; §4.11 Generalised Kronecker deltas | 128 to 131 | 138 to 141 |
| Schutz, *Geometrical Methods* | §4.12 Determinants and $\varepsilon$; §4.13 Metric volume elements | 131 to 134 | 141 to 144 |
| Schutz, *Geometrical Methods* | §4.22 Stokes' theorem | 144 to 147 | 154 to 157 |
| Schutz, *Geometrical Methods* | §4.23 Gauss' theorem and the definition of divergence | 147 to 150 | 157 to 160 |
| Schutz, *Geometrical Methods* | §4.24 A glance at cohomology theory; §4.25 Differential forms and differential equations | 150 to 154 | 160 to 164 |
| Carroll, *Spacetime and Geometry* | §2.10 Integration | 88 to 90 | 103 to 105 |
| Carroll, *Spacetime and Geometry* | App. E Stokes's theorem | 453 to 458 | 468 to 473 |
| Wald, *General Relativity* | App. B.2 Integration | 429 to 434 | 433 to 438 |

## Topic checklist

- Orientation, orientability, the orientation of a boundary (outward normal first).
- Volume forms; $\Omega=\sqrt{|g|}\,dx^1\wedge\dots\wedge dx^n$; the dual $\star$ and the Levi-Civita tensor.
- Integration of an $n$-form over an oriented $n$-manifold; pullback and change of variables.
- Stokes' theorem on a manifold with boundary; Gauss and Green as special cases.
- Divergence from the Lie derivative of the volume form: $\mathrm{div}\,V=\frac1{\sqrt{|g|}}\partial_\mu(\sqrt{|g|}\,V^\mu)$.
- Closed versus exact forms: the first glimpse of de Rham cohomology (Schutz §4.24).

## Sessions

### Session 1: volume and orientation

**A: read**

- Schutz *GM* §4.7 to 4.9, printed pp. 121 to 128 (PDF 131 to 138).

**B: do**

- Schutz *GM* exercises 4.11, 4.12, 4.13.
- Skip-test item 1.

**Done when:** you can compute a volume form in new coordinates.

### Session 2: tensor densities and determinants

**A: read**

- Schutz *GM* §4.10 to 4.13, printed pp. 128 to 134 (PDF 138 to 144).
- Carroll §2.10, printed pp. 88 to 90 (PDF 103 to 105).

**B: do**

- Carroll ch. 2: the integral $\int\phi\,\sqrt{|g|}\,d^nx$ as the invariant integral, with an example.

**Done when:** you can say why the integral of a scalar is coordinate independent.

### Session 3: Stokes and Gauss

**A: read**

- Schutz *GM* §4.22 to 4.23, printed pp. 144 to 150 (PDF 154 to 160).
- Carroll App. E, printed pp. 453 to 458 (PDF 468 to 473).

**B: do**

- Schutz *GM* exercises 4.19, 4.20, 4.21, 4.22, 4.23.

**Done when:** you can compute divergence in spherical coordinates from the volume form (4.21) and derive the continuity equation (4.22).

### Session 4: cohomology, a first look

**A: read**

- Schutz *GM* §4.24 to 4.25, printed pp. 150 to 154 (PDF 160 to 164).

**B: do**

- Schutz *GM* exercises 4.24, 4.25, 4.28.

**Done when:** you can exhibit a closed one-form on $\mathbb R^2\setminus\{0\}$ that is not exact.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **4.12** (determinant via $\varepsilon$), **4.13** (the metric volume form $\sqrt{|g|}\,dx^1\wedge\cdots$), **4.19** (restriction is unique for the Gauss construction), **4.20** (divergence in coordinates), **4.21** (spherical divergence from the volume form), **4.22** (the continuity equation), **4.23** (divergence as ${*d*}$).
- **Core (complete the module):**
  - Schutz *GM*: **4.11** (generalised Kronecker delta), **4.24** (exactness on $S^2$ and the integral test), **4.25** (equivalence classes: cohomology), **4.28** (closed curves and exactness; simply connected).
- **Stretch:**
  - Schutz *GM*: **4.26** (a nowhere-zero vector field on odd spheres), **4.27** (the $(n-1)$-form on spheres).
- **Skip on the first pass:**
  - Schutz *GM* **4.29 to 4.33** belong to Frobenius' theorem (Module 30); **4.34** (vector spherical harmonics) is an application in Module 33.

## Derive from scratch (book closed, once)

1. Stokes' theorem for a coordinate cube (one dimension and two).
2. $\mathrm{div}\,V=\frac1{\sqrt{|g|}}\partial_\mu(\sqrt{|g|}V^\mu)$ from the Lie derivative of the volume form.
3. That $\int_M\phi\,\Omega$ is invariant under change of coordinates.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Evaluate $\int_{S^2}\sin\theta\,d\theta\wedge d\phi$.  
   *Answer:* $4\pi$.
2. Is $\omega=\dfrac{x\,dy-y\,dx}{x^2+y^2}$ closed on $\mathbb R^2\setminus\{0\}$? Exact?  
   *Answer:* Closed ($d\omega=0$), not exact: $\oint\omega=2\pi$ around the origin, while an exact form integrates to zero over a closed curve.
3. Pull back $dx\wedge dy$ to polar coordinates.  
   *Answer:* $r\,dr\wedge d\theta$.
4. Check Stokes for $\omega=x\,dy$ on the unit disk.  
   *Answer:* $\int_D dx\wedge dy=\pi$ and $\oint x\,dy=\int_0^{2\pi}\cos^2\theta\,d\theta=\pi$.
5. Is the Möbius band orientable?  
   *Answer:* No: a continuous choice of orientation does not close up after one trip around.

## Pitfalls

- Forgetting the orientation convention on $\partial M$ (outward normal first) and getting a sign error in Stokes.
- Integrating a non-top form; only $n$-forms are integrated over $n$-manifolds.
- Applying Gauss' theorem with $\partial_\mu V^\mu$ instead of $\frac1{\sqrt{|g|}}\partial_\mu(\sqrt{|g|}V^\mu)$ in curvilinear coordinates.

## Gate questions (about understanding, not recall)

1. State Stokes' theorem and deduce Gauss' and Green's theorems.
2. Explain how a volume form turns a vector field into a divergence.
3. Give an example of a closed non-exact form and say what it detects.

## One-page cheat sheet contents

Orientation; $\Omega=\sqrt{|g|}\,d^nx$; pullback and change of variables; Stokes; divergence formula; closed versus exact.

## Connections to your other guides

EM guide (Gauss and Stokes in Jackson ch. 1); Module 28; Module 30 (Lie derivative of $\Omega$); Module 35 (the action as $\int R\,\Omega$).
