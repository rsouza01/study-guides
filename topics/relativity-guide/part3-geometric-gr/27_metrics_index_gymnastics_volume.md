# Module 27: Metrics on manifolds, index gymnastics, locally flat coordinates (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §2.29 to 2.31 (pp. 64 to 71); Carroll §2.5 and §2.8  
**Second voice:** Wald §2.3 (metric tensor); Carroll §2.8 (tensor densities)  
**Time:** 1 week (2 to 3 sessions).

## Why this matters

A metric is a symmetric nondegenerate $(0,2)$ tensor field; everything else you did in Part II (raising and lowering, lengths, the Levi-Civita connection) follows from it. The two results to own are: the **canonical form** of a metric on a vector space (so that signature is meaningful) and the existence of **locally flat coordinates** at a point (the mathematical form of the equivalence principle). With those, the volume form of Module 28 has a canonical choice: $\sqrt{|g|}\,d^nx$.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. State Sylvester's law of inertia in the form: a symmetric matrix can be brought to $\mathrm{diag}(\pm1)$, and the numbers of $+1$ and $-1$ do not depend on the basis.
2. Show that $g_{ab}$ gives an isomorphism $T_pM\to T^*_pM$ and write its inverse.
3. Write the Euclidean metric in spherical coordinates and its inverse.
4. State what 'locally flat coordinates at $p$' means (Schutz ex. 2.14).

## Prerequisites

Modules 25 and 26; Part II Modules 11 and 12.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §2.29 The metric tensor on a vector space | 64 to 68 | 74 to 78 |
| Schutz, *Geometrical Methods* | §2.30 The metric tensor field on a manifold | 68 to 70 | 78 to 80 |
| Schutz, *Geometrical Methods* | §2.31 Special relativity | 70 to 71 | 80 to 81 |
| Wald, *General Relativity* | §2.3 The metric tensor (second half) | 20 to 23 | 29 to 32 |
| Carroll, *Spacetime and Geometry* | §2.5 The metric | 71 to 76 | 86 to 91 |
| Carroll, *Spacetime and Geometry* | §2.8 Tensor densities | 82 to 84 | 97 to 99 |

## Topic checklist

- Metric as a symmetric, nondegenerate $(0,2)$ tensor; canonical form; signature; Lorentzian versus Riemannian.
- Index raising and lowering as the canonical isomorphism $V\leftrightarrow V^*$; inverse metric $g^{ab}$ as a $(2,0)$ tensor.
- Orthonormal bases and the relation to the coordinate basis; null, timelike and spacelike vectors.
- Locally flat coordinates: $g_{\mu\nu}(p)=\eta_{\mu\nu}$ and $\partial_\lambda g_{\mu\nu}(p)=0$; why second derivatives cannot be removed (curvature).
- Tensor densities, the determinant $g$, and $\sqrt{|g|}$ as a density (Carroll §2.8); the volume element as a preview.
- Special relativity as the manifold $\mathbb R^4$ with the constant metric $\eta$ (Schutz §2.31).

## Sessions

### Session 1: the metric on a vector space

**A: read**

- Schutz *GM* §2.29, printed pp. 64 to 68 (PDF 74 to 78).
- Wald §2.3, printed pp. 18 to 23 (PDF 27 to 32).

**B: do**

- Schutz *GM* exercises 2.12 and 2.13.
- Wald ch. 2, problem 7.

**Done when:** you can reduce a $2\times2$ symmetric matrix to canonical form and read off the signature.

### Session 2: the metric on a manifold

**A: read**

- Schutz *GM* §2.30 to 2.31, printed pp. 68 to 71 (PDF 78 to 81).
- Carroll §2.5 and §2.8, printed pp. 71 to 76 and 82 to 84 (PDF 86 to 91 and 97 to 99).

**B: do**

- Schutz *GM* exercises 2.14, 2.15, 2.16.
- Wald ch. 2, problem 8; Carroll ch. 2, exercises 6 and 7.

**Done when:** you can compute the metric and inverse metric for a new coordinate system and verify a transformation law.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **2.12** (matrices to unit diagonal form), **2.13** (the inverse metric is a $(2,0)$ tensor; orthonormal bases and duals), **2.15** (polar metric components on the two bases), **2.16** (components of $df$ and the vector $\nabla f$ on both bases).
  - Wald ch. 2: **7** (existence of an orthonormal basis; invariance of the signature), **8(a)** (spherical polar metric).
  - Carroll ch. 2: **6** (a helix in spherical coordinates and its tangent vector).
- **Core (complete the module):**
  - Schutz *GM*: **2.14** (a $C^\infty$ metric field is locally flat).
  - Wald ch. 2: **8(b)** (metric of flat spacetime in rotating coordinates).
  - Carroll ch. 2: **7** (prolate spheroidal coordinates).
- **Stretch:**
  - Carroll §2.8: show that $\sqrt{|g|}$ transforms as a density of weight one.
- **Skip on the first pass:**
  - None.

## Derive from scratch (book closed, once)

1. Sylvester's law of inertia (signature is basis independent).
2. That $g^{ab}$ defined by $g^{ab}g_{bc}=\delta^a{}_c$ is a tensor.
3. Local flatness at a point: choose coordinates with $g_{\mu\nu}(p)=\eta_{\mu\nu}$ and $\partial_\lambda g_{\mu\nu}(p)=0$ (Schutz ex. 2.14; you proved a version in Part II Module 11).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Signature of the metric with matrix $\begin{pmatrix}2&1\\1&-1\end{pmatrix}$.  
   *Answer:* Trace $1$, determinant $-3$: eigenvalues of opposite sign, so the signature is $(+,-)$.
2. Metric components of the unit sphere and the determinant.  
   *Answer:* $g_{\theta\theta}=1$, $g_{\phi\phi}=\sin^2\theta$, $\det g=\sin^2\theta$, so $\sqrt g=\sin\theta$.
3. Do $g_{ab}$ and $\Omega^2 g_{ab}$ (with $\Omega>0$) have the same null vectors?  
   *Answer:* Yes: $\Omega^2g_{ab}n^an^b=0$ iff $g_{ab}n^an^b=0$ (basis of conformal diagrams, Module 37).
4. Raise the index of the one-form $d\theta$ on the unit sphere.  
   *Answer:* $(d\theta)^\theta=g^{\theta\theta}=1$, so the vector is $\partial_\theta$.

## Pitfalls

- Writing $\partial_\lambda g_{\mu\nu}=0$ as if true in all coordinates: it holds at one point of locally flat coordinates.
- Confusing the metric on the vector space (§2.29) with the metric field; the field is smooth in $p$.
- Forgetting that raising an index with a Lorentzian metric changes signs of time components.

## Gate questions (about understanding, not recall)

1. Prove the signature is basis independent.
2. State and prove the existence of locally flat coordinates, and say what obstructs a larger neighbourhood.
3. Explain why $\sqrt{|g|}\,d^nx$ is the natural volume element.

## One-page cheat sheet contents

Canonical form and signature; $g_{ab}$ and $g^{ab}$; orthonormal basis; local flatness; $\sqrt{|g|}$ as density.

## Connections to your other guides

Part II Modules 11 and 12; Part I Module 07; Module 28 (volume form and Hodge star); Module 31 (metric compatibility).
