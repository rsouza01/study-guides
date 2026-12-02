# Module 31: Connections, torsion, curvature and holonomy (Part III)

**Primary text:** Wald §3.1 to 3.3 (pp. 30 to 47); Schutz, *Geometrical Methods*, ch. 6 (§6.2 to 6.13, pp. 201 to 219)  
**Second voice:** Carroll §3.2 to 3.4, §3.6 to 3.7 and App. I; MTW ch. 10, 11, 13  
**Time:** 2 weeks (4 to 5 sessions). A second pass over Part II Modules 11 to 14.

## Why this matters

You have already used the covariant derivative, Christoffel symbols and the Riemann tensor in coordinates. The modern view defines a **connection** as an extra structure on a manifold (not derived from a metric), with **torsion** and **curvature** as its tensors, and the Levi-Civita connection as the unique one that is torsion free and metric compatible. The **holonomy** of a connection around a small loop is the Riemann tensor: curvature is what remains of a vector after parallel transport. This is the picture that generalises, in Module 34, to gauge fields.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define a covariant derivative axiomatically and show that two connections differ by a tensor.
2. Define torsion and curvature as tensors, from commutators.
3. State the fundamental theorem: a metric has a unique torsion-free compatible connection.
4. Transport a vector around the octant triangle of the unit sphere and say what angle it rotates through.

## Prerequisites

Modules 26 and 27; Part II Modules 11 to 14.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §6.2 Parallelism on curved surfaces; §6.3 The covariant derivative | 201 to 205 | 211 to 215 |
| Schutz, *Geometrical Methods* | §6.4 Components; §6.5 Torsion; §6.6 Geodesics | 205 to 210 | 215 to 220 |
| Schutz, *Geometrical Methods* | §6.7 Normal coordinates; §6.8 Riemann tensor; §6.9 Geometric interpretation | 210 to 214 | 220 to 224 |
| Schutz, *Geometrical Methods* | §6.10 Flat spaces; §6.11 Compatibility with volume measure; §6.12 Metric connections | 214 to 218 | 224 to 228 |
| Schutz, *Geometrical Methods* | §6.13 The affine connection and the equivalence principle | 218 to 219 | 228 to 229 |
| Wald, *General Relativity* | §3.1 Derivative operators and parallel transport | 30 to 36 | 39 to 45 |
| Wald, *General Relativity* | §3.2 Curvature | 36 to 41 | 45 to 50 |
| Wald, *General Relativity* | §3.3 Geodesics | 41 to 47 | 50 to 56 |
| Carroll, *Spacetime and Geometry* | §3.2 Covariant derivatives to §3.4 Properties of geodesics | 94 to 113 | 109 to 128 |
| Carroll, *Spacetime and Geometry* | §3.6 Riemann tensor; §3.7 Properties | 121 to 133 | 136 to 148 |
| Carroll, *Spacetime and Geometry* | App. I The parallel propagator | 479 to 482 | 494 to 497 |
| MTW | ch. 10 (affine geometry), 11 (geodesic deviation), 13 (Riemannian geometry) | chapter level | n/a |

## Topic checklist

- Connection $\nabla$ as a derivative operator with Leibniz rule and torsion-free condition; two connections differ by a $(1,2)$ tensor.
- Christoffel components as the coefficients of a particular chart; not a tensor, but the difference is.
- Parallel transport along a curve; geodesics as self-parallel curves; affine parameter.
- Torsion $T(U,V)=\nabla_UV-\nabla_VU-[U,V]$ and curvature $R(U,V)W=\nabla_U\nabla_VW-\nabla_V\nabla_UW-\nabla_{[U,V]}W$.
- Compatibility with a metric ($\nabla g=0$) and with a volume form; Levi-Civita connection and its formula.
- Normal coordinates; geometric meaning of Riemann as holonomy around an infinitesimal loop.
- Symmetries of Riemann, Bianchi identities, independent components $n^2(n^2-1)/12$; Ricci and Einstein tensors (Schutz ex. 6.23).
- The affine connection and the equivalence principle (Schutz §6.13).

## Sessions

### Session 1: covariant derivative and torsion

**A: read**

- Wald §3.1, printed pp. 30 to 36 (PDF 39 to 45).
- Schutz *GM* §6.2 to 6.5, printed pp. 201 to 208 (PDF 211 to 218).

**B: do**

- Schutz *GM* exercises 6.1, 6.3, 6.4, 6.5, 6.8, 6.9.
- Wald ch. 3, problem 1 (a, b).

**Done when:** you can show torsion is a tensor and write the covariant derivative of a one-form and a $(1,1)$ tensor.

### Session 2: geodesics, normal coordinates, Riemann

**A: read**

- Wald §3.2 to 3.3, printed pp. 36 to 47 (PDF 45 to 56).
- Schutz *GM* §6.6 to 6.9, printed pp. 208 to 214 (PDF 218 to 224).

**B: do**

- Schutz *GM* exercises 6.12, 6.13, 6.14, 6.15.
- Wald ch. 3, problem 4(a).

**Done when:** you can derive $R^a{}_{bcd}$ from a commutator and recognise it in the holonomy.

### Session 3: compatibility and metric connections

**A: read**

- Schutz *GM* §6.10 to 6.13, printed pp. 214 to 219 (PDF 224 to 229).
- Carroll §3.2 to 3.3, printed pp. 94 to 108 (PDF 109 to 123).

**B: do**

- Schutz *GM* exercises 6.16, 6.17, 6.18, 6.19, 6.20, 6.21.
- Carroll ch. 3, exercise 5 (parallel transport on the sphere).

**Done when:** you can derive the Levi-Civita formula from $\nabla g=0$ and zero torsion.

### Session 4: holonomy and Riemann properties

**A: read**

- Carroll §3.6 to 3.7 and App. I, printed pp. 121 to 133 and 479 to 482 (PDF 136 to 148 and 494 to 497).

**B: do**

- Schutz *GM* exercises 6.22, 6.23.
- Carroll ch. 3, exercises 7 and 8.

**Done when:** you can repeat Carroll's loop computation of the parallel propagator and obtain Riemann.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **6.4** (connection coefficients on the unit sphere), **6.5** (derivative of the dual basis), **6.8** (symmetric connection iff coefficients symmetric), **6.9** (torsion is a tensor), **6.13** (Riemann is a tensor), **6.14** (Riemann components in coordinate and noncoordinate bases), **6.15** (Bianchi identity in normal coordinates).
  - Wald ch. 3: **1(a), 1(b)** (torsion tensor and its action on functions and vectors), **3** (symmetries and component count), **4(a)** (two dimensions: $R_{abcd}=\tfrac12R\,(g_{ac}g_{bd}-g_{ad}g_{bc})$).
  - Carroll ch. 3: **5** (geodesics and parallel transport on $S^2$).
- **Core (complete the module):**
  - Schutz *GM*: **6.1, 6.2, 6.3, 6.6, 6.7, 6.10, 6.11, 6.12, 6.16, 6.17, 6.18, 6.19, 6.20, 6.21, 6.22, 6.23.**
  - Wald ch. 3: **1(c)** (unique connection with given torsion, metric compatible), **5** (affine reparametrisation), **6** (Christoffel symbols and geodesics in spherical coordinates).
  - Carroll ch. 3: **1** (consequences of $\nabla g=0$), **3** (Christoffel symbols of a diagonal metric), **7** (Riemann from a loop; uses App. I), **8** (the three-sphere).
- **Stretch:**
  - Schutz *GM*: **6.24** (a geodesic is an extremum of length).
  - Wald ch. 3: **4(b)** (the Weyl tensor vanishes in three dimensions); Carroll ch. 3: **9, 10** (Weyl tensor, conformal invariance and Bianchi).
- **Skip on the first pass:**
  - Schutz *GM* **6.25** belongs to Module 34 (gauge transformations).

## Derive from scratch (book closed, once)

1. Torsion and curvature as tensors from commutators.
2. The Levi-Civita connection from $\nabla g=0$ and $T=0$.
3. Riemann as holonomy: transport around an infinitesimal parallelogram.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Components of the torsion in a coordinate basis.  
   *Answer:* $T^k{}_{ij}=\Gamma^k{}_{ij}-\Gamma^k{}_{ji}$; zero for a symmetric connection.
2. A vector is parallel transported around the octant triangle of the unit sphere (three right angles). By how much does it rotate?  
   *Answer:* By $\pi/2$: the holonomy angle equals the enclosed area (Gauss-Bonnet), and the octant has area $4\pi/8=\pi/2$ on the unit sphere.
3. How many components does a symmetric connection have in $n=4$?  
   *Answer:* $n\cdot n(n+1)/2=40$.
4. Two connections $\nabla$ and $\tilde\nabla$ on the same manifold: is their difference a tensor?  
   *Answer:* Yes, a $(1,2)$ tensor $C^c{}_{ab}$ (Schutz ex. 6.10); the Christoffel symbols individually are not tensors.
5. How many independent Riemann components in $n=2,3,4$?  
   *Answer:* $1,6,20$.

## Pitfalls

- Index placement: the order of lower indices on $\Gamma^k{}_{ij}$ differs between books (Schutz GM versus Wald versus Carroll); check which index is the derivative index.
- Different sign conventions for Riemann in some books; Wald follows MTW (the same as Schutz FCGR and Carroll).
- Using normal-coordinate simplifications (first derivatives of $g$ vanish) at points other than the origin.

## Gate questions (about understanding, not recall)

1. Define a connection, torsion and curvature, and prove the first two are tensors.
2. Prove the existence and uniqueness of the Levi-Civita connection.
3. Explain Riemann as holonomy with a picture on the sphere.

## One-page cheat sheet contents

Connection axioms; torsion and curvature formulas; Levi-Civita formula; Bianchi identities; component counts; holonomy on $S^2$.

## Connections to your other guides

Part II Modules 11 to 14 (coordinate versions); Module 32 (Cartan); Module 34 (gauge connections); Tapp-Tu-O'Neill track.
