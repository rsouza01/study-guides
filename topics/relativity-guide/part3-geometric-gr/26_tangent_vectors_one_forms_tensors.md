# Module 26: Tangent vectors as derivations; one-forms; tensors as multilinear maps (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §2.7 to 2.8 and §2.12 to 2.28 (pp. 31 to 64)  
**Second voice:** Wald §2.2 to 2.4 (pp. 14 to 27); Carroll §2.3 to 2.4 (pp. 63 to 71)  
**Time:** 2 weeks (4 to 6 sessions). The first of the three hinges of Part III.

## Why this matters

This is where 'vector' stops meaning a column of components. A tangent vector is a **derivation** acting on functions, a one-form is a **linear map on vectors**, and a tensor is a **multilinear map**; components are then bookkeeping, and the transformation laws you memorised in Part I are theorems. The Lie bracket, introduced here, tells you when a set of vector fields can be the coordinate vectors of a chart: this is the first appearance of curvature-like obstruction in the guide.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define a tangent vector as a derivation and write $\partial/\partial x^\mu$ as a derivation.
2. Compute $[\partial_x,\;x\,\partial_y]$ and say whether $\{\partial_x,\,x\,\partial_y\}$ can be a coordinate basis.
3. Define the dual basis and show the components of $df$ in polar coordinates.
4. How many independent components has a $(0,2)$ antisymmetric tensor in 4 dimensions? A $(1,2)$ tensor with no symmetry?

## Prerequisites

Modules 24 and 25. Part I Modules 06 and 07 (one-forms and tensors in flat space).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §2.7 Vectors and vector fields; §2.8 Basis vectors and basis vector fields | 31 to 35 | 41 to 45 |
| Schutz, *Geometrical Methods* | §2.12 Vector fields and integral curves; §2.13 Exponentiation of $d/d\lambda$ | 42 to 43 | 52 to 53 |
| Schutz, *Geometrical Methods* | §2.14 Lie brackets and noncoordinate bases; §2.15 When is a basis a coordinate basis? | 43 to 49 | 53 to 59 |
| Schutz, *Geometrical Methods* | §2.16 One-forms to §2.21 Index notation | 49 to 57 | 59 to 67 |
| Schutz, *Geometrical Methods* | §2.22 Tensors and tensor fields to §2.28 Functions and scalars | 57 to 64 | 67 to 74 |
| Wald, *General Relativity* | §2.2 Vectors | 14 to 18 | 23 to 27 |
| Wald, *General Relativity* | §2.3 Tensors; the metric tensor (the metric part is revisited in Module 27) | 18 to 23 | 27 to 32 |
| Wald, *General Relativity* | §2.4 The abstract index notation | 23 to 27 | 32 to 36 |
| Carroll, *Spacetime and Geometry* | §2.3 Vectors again | 63 to 68 | 78 to 83 |
| Carroll, *Spacetime and Geometry* | §2.4 Tensors again | 68 to 71 | 83 to 86 |

Schutz *GM* §2.9 to 2.11 (fibre bundles, pp. 35 to 42) are skipped here and read in Module 34; you need only know that the tangent bundle is the manifold of all tangent vectors.

## Topic checklist

- Tangent space $T_pM$ as the space of derivations at $p$; coordinate basis $\partial_\mu$; transformation law as a theorem.
- Integral curves of a vector field; exponentiation of $d/d\lambda$ (Schutz §2.12 to 2.13).
- Lie bracket $[V,W]$ and its properties: antisymmetry, Jacobi identity; components of $[V,W]$ in a coordinate basis.
- Coordinate versus noncoordinate bases; the criterion $[e_i,e_j]=0$.
- Cotangent space $T^*_pM$; the differential $df$ as a one-form; dual basis $dx^\mu$.
- Tensors as multilinear maps; type $(p,q)$; outer product, contraction, symmetrisation.
- Components and basis changes as bookkeeping; the abstract index notation of Wald (Latin indices name slots, Greek indices name components).

## Sessions

### Session 1: vectors as derivations

**A: read**

- Schutz *GM* §2.7 to 2.8, printed pp. 31 to 35 (PDF 41 to 45).
- Wald §2.2, printed pp. 14 to 18 (PDF 23 to 27).

**B: do**

- Skip-test items 1 and 2.
- Wald ch. 2, problem 3(a) (the commutator is a vector field).

**Done when:** you can derive $v'^\mu=(\partial x'^\mu/\partial x^\nu)v^\nu$ from the derivation definition.

### Session 2: integral curves and Lie brackets

**A: read**

- Schutz *GM* §2.12 to 2.15, printed pp. 42 to 49 (PDF 52 to 59).

**B: do**

- Schutz *GM* exercises 2.1, 2.2, 2.3.
- Carroll ch. 2, exercises 4 and 5.

**Done when:** you can decide, by computing a bracket, whether a given frame is a coordinate frame.

### Session 3: one-forms

**A: read**

- Schutz *GM* §2.16 to 2.21, printed pp. 49 to 57 (PDF 59 to 67).
- Carroll §2.3, printed pp. 63 to 68 (PDF 78 to 83).

**B: do**

- Check-up exercise 3 below.
- Wald ch. 2, problem 6.

**Done when:** you can compute $df$ in two coordinate systems and relate the components.

### Session 4: tensors

**A: read**

- Schutz *GM* §2.22 to 2.28, printed pp. 57 to 64 (PDF 67 to 74).
- Wald §2.3 to 2.4, printed pp. 18 to 27 (PDF 27 to 36).
- Carroll §2.4, printed pp. 68 to 71 (PDF 83 to 86).

**B: do**

- Schutz *GM* exercises 2.4 to 2.11.
- Check-up exercise 4 below.

**Done when:** you can build a tensor of any type from vectors and one-forms and state its transformation law without looking.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **2.1** (polar unit basis is noncoordinate), **2.2** (exponentials commute iff brackets vanish), **2.3** (Jacobi identity), **2.4** (a linear transformation acting on matrices is a tensor; find its type), **2.5** (not every $(0,2)$ tensor is an outer product), **2.8** (composition of $(1,1)$ tensors), **2.9** (components transform with two $\Lambda$'s).
  - Wald ch. 2: **3(a), 3(b)**, **4(a)**.
  - Carroll ch. 2: **4** (commutator claims), **5** (nonvanishing commutator example).
- **Core (complete the module):**
  - Schutz *GM*: **2.6** (the tensor space is a vector space and $e_i\otimes e_j$ a basis), **2.7** (counting the different tensors obtainable by contraction; read the printed statement for the type), **2.10**, **2.11** (a set of numbers defines a tensor iff it transforms correctly).
  - Wald ch. 2: **3(c)** (structure functions and the Jacobi identity), **4(b)**, **6** (dual basis and contraction independent of basis).
- **Stretch:**
  - Wald ch. 2: **5** (commuting vector fields forming a basis are coordinate vector fields; the key local theorem behind the 'coordinate basis' criterion).
- **Skip on the first pass:**
  - Schutz *GM* exercises 2.12 to 2.16 are about the metric and belong to Module 27.

## Derive from scratch (book closed, once)

1. The transformation law of vector components from the derivation definition.
2. $[V,W]^\mu=V^\nu\partial_\nu W^\mu-W^\nu\partial_\nu V^\mu$, and that it is a vector.
3. That $\partial_\mu V^\mu$ is not a scalar but $[V,W]^\mu$ is a vector (Schutz 4.15 uses this).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Compute $[\partial_x,\,x\,\partial_y]$ on $\mathbb R^2$.  
   *Answer:* $\partial_y$. Since this is nonzero, $\{\partial_x,\,x\partial_y\}$ is not a coordinate basis.
2. Is $\{\partial_x,\partial_y\}$ the same frame as $\{\partial_r,\partial_\theta\}$?  
   *Answer:* No; they are different bases of the same tangent space at each point (and the polar frame fails at the origin).
3. Components of $df$ for $f=x^2+y^2$ in polar coordinates.  
   *Answer:* $df=2r\,dr$, so $(\partial_r f,\partial_\theta f)=(2r,0)$.
4. How many components do a $(1,2)$ tensor and an antisymmetric $(0,2)$ tensor have in 4 dimensions?  
   *Answer:* $4^3=64$ and $\binom42=6$.

## Pitfalls

- Treating $\partial_\mu V^\mu$ as covariant: it is only a scalar in a flat Cartesian setting.
- Mixing Wald's Latin abstract indices with components: a Latin index does not run over $0,\dots,3$.
- Assuming a frame that is orthonormal is a coordinate frame; check the brackets.

## Gate questions (about understanding, not recall)

1. Define a tangent vector, a one-form and a $(p,q)$ tensor without components.
2. State and use the criterion for a set of vector fields to be a coordinate basis.
3. Show that contraction is basis-independent.

## One-page cheat sheet contents

Derivation definition of $T_pM$; Lie bracket and its Jacobi identity; criterion $[e_i,e_j]=0$; $df$; $(p,q)$ tensor as multilinear map; transformation laws as theorems.

## Connections to your other guides

Part I Modules 06 to 07 and Part II Modules 11 to 12 (the same objects with coordinates); Tapp-Tu-O'Neill track; Module 30 (Lie derivative extends the bracket).
