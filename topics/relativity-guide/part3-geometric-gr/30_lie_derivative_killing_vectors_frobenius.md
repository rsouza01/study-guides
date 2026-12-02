# Module 30: Lie derivative, Lie dragging, Killing vectors and Frobenius' theorem (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §3.1 to 3.13 (pp. 73 to 92)  
**Second voice:** Carroll §3.8 and App. B, C; Wald App. C (pp. 437 to 444); Wald App. B.3 (Frobenius)  
**Time:** 2 weeks (4 to 5 sessions).

## Why this matters

A vector field generates a flow, and the **Lie derivative** measures how a tensor changes along it without any connection. The Lie derivative is the tool for symmetry: a **Killing vector** is a flow that preserves the metric, and each Killing vector gives a conserved quantity along geodesics. You used this in Part II (Schwarzschild's $E$ and $L$); here it is derived once from first principles. **Frobenius' theorem** tells you when a set of vector fields is tangent to a family of submanifolds, which is the integrability statement behind coordinates and symmetry reduction.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define $\mathcal L_V W$ by Lie dragging and show $\mathcal L_V W=[V,W]$.
2. Write the Lie derivative of the metric and derive Killing's equation.
3. Show that $K_au^a$ is conserved along a geodesic when $K$ is Killing.
4. State Frobenius' theorem (vector-field version).

## Prerequisites

Modules 26 and 27.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §3.1 Introduction: how a vector field maps a manifold into itself; §3.2 Lie dragging a function | 73 to 74 | 83 to 84 |
| Schutz, *Geometrical Methods* | §3.3 Lie dragging a vector field; §3.4 Lie derivatives; §3.5 Lie derivative of a one-form | 74 to 79 | 84 to 89 |
| Schutz, *Geometrical Methods* | §3.6 Submanifolds; §3.7 Frobenius' theorem (vector-field version); §3.8 Proof | 79 to 85 | 89 to 95 |
| Schutz, *Geometrical Methods* | §3.9 An example: the generators of $S^2$; §3.10 Invariance | 85 to 88 | 95 to 98 |
| Schutz, *Geometrical Methods* | §3.11 Killing vector fields; §3.12 Killing vectors and conserved quantities; §3.13 Axial symmetry | 88 to 92 | 98 to 102 |
| Carroll, *Spacetime and Geometry* | §3.8 Symmetries and Killing vectors | 133 to 139 | 148 to 154 |
| Carroll, *Spacetime and Geometry* | App. B Diffeomorphisms and Lie derivatives | 429 to 438 | 444 to 453 |
| Carroll, *Spacetime and Geometry* | App. C Submanifolds | 439 to 442 | 454 to 457 |
| Wald, *General Relativity* | App. C Maps of manifolds, Lie derivatives and Killing fields | 437 to 444 | 441 to 448 |
| Wald, *General Relativity* | App. B.3 Frobenius's theorem | 434 to 436 | 438 to 440 |

## Topic checklist

- Flow of a vector field; Lie dragging of functions, vectors and one-forms; $\mathcal L_V f=V(f)$, $\mathcal L_VW=[V,W]$.
- Lie derivative of tensors: Leibniz rule, commutes with contraction; $\mathcal L_V g_{ab}=\nabla_aV_b+\nabla_bV_a$ (needs the connection of Module 31).
- Invariance: a tensor is invariant under a flow iff its Lie derivative vanishes; a set of vectors under which $T$ is invariant is closed under brackets.
- Submanifolds, integral submanifolds and Frobenius' theorem: involutive iff integrable; proof outline.
- Killing vectors: definition, Killing's equation, algebra of Killing fields, maximum number $n(n+1)/2$.
- Conserved quantity $K_au^a$ along geodesics; axial symmetry and angular momentum.
- Generators of rotations on $S^2$ and the angular-momentum operators as Lie derivatives (the bridge to quantum mechanics).

## Sessions

### Session 1: Lie dragging

**A: read**

- Schutz *GM* §3.1 to 3.5, printed pp. 73 to 79 (PDF 83 to 89).

**B: do**

- Schutz *GM* exercises 3.1 to 3.4.
- Check-up exercise 1.

**Done when:** you can compute $\mathcal L_VW$ both by the limit definition and by the bracket.

### Session 2: Frobenius' theorem

**A: read**

- Schutz *GM* §3.6 to 3.8, printed pp. 79 to 85 (PDF 89 to 95).
- Wald App. B.3, printed pp. 434 to 436 (PDF 438 to 440).

**B: do**

- Schutz *GM* exercises 3.5, 3.6.
- Wald ch. 2, problem 5 (stretch).

**Done when:** you can decide whether a pair of vector fields is integrable by checking closure under the bracket.

### Session 3: invariance and Killing vectors

**A: read**

- Schutz *GM* §3.9 to 3.13, printed pp. 85 to 92 (PDF 95 to 102).
- Carroll §3.8, printed pp. 133 to 139 (PDF 148 to 154).

**B: do**

- Schutz *GM* exercises 3.7, 3.8, 3.9.
- Carroll ch. 3, exercises 12, 13, 14.

**Done when:** you can find the Killing vectors of a given simple metric and read off conserved quantities.

### Session 4: appendices (second voice)

**A: read**

- Carroll App. B and C, printed pp. 429 to 442 (PDF 444 to 457).
- Wald App. C, printed pp. 437 to 444 (PDF 441 to 448).

**B: do**

- Schutz *GM* **4.29 to 4.33** (Frobenius' theorem, forms version) as stretch.

**Done when:** you can state the form version of Frobenius (a differential ideal is closed under $d$) and match it to the vector-field version.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **3.1** ($[\mathcal L_V,\mathcal L_W]=\mathcal L_{[V,W]}$ and Jacobi for Lie derivatives), **3.2** (Leibniz rule for $\mathcal L$), **3.3** ($\mathcal L_VW=\partial_{x^1}$-derivative in adapted coordinates), **3.4** (components of $\mathcal L_V\omega$), **3.5** (closure of a span of commuting fields under brackets), **3.8** (invariance under $aV+bW$), **3.9** (axial harmonics).
  - Carroll ch. 3: **12** (Killing vectors obey $\nabla_\mu\nabla_\sigma K^\rho=R^\rho{}_{\sigma\mu\nu}K^\nu$), **14** (the Killing algebra of $S^2$).
- **Core (complete the module):**
  - Schutz *GM*: **3.6** (extension of 3.3 to any tensor), **3.7** ($L^2$ commutes with each $L_i$; the Laplacian on the sphere).
  - Carroll ch. 3: **13** (a complete set of Killing vectors for Minkowski space and for a plane-wave metric).
- **Stretch:**
  - Schutz *GM*: **4.29, 4.30, 4.31, 4.32, 4.33** (Frobenius' theorem in forms; differential ideals; a coupled PDE system).
  - Wald ch. 2: **5**; Wald ch. 7: **1** (a stationary axisymmetric identity for the Killing fields).
- **Skip on the first pass:**
  - Schutz *GM* §3.10 proofs beyond the statement: read only.

## Derive from scratch (book closed, once)

1. $\mathcal L_VW=[V,W]$ from the Lie-dragging definition.
2. Killing's equation $\nabla_aK_b+\nabla_bK_a=0$ from $\mathcal L_Kg_{ab}=0$.
3. Conservation of $K_au^a$ along a geodesic.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Compute $\mathcal L_VW$ for $V=\partial_x$, $W=x\,\partial_y$.  
   *Answer:* $[\partial_x,x\partial_y]=\partial_y$.
2. List the Killing vectors of the Euclidean plane.  
   *Answer:* $\partial_x$, $\partial_y$ and $x\partial_y-y\partial_x$: three, the maximum $n(n+1)/2$ for $n=2$.
3. How many Killing vectors can a maximally symmetric 4-space have?  
   *Answer:* $4\cdot5/2=10$.
4. Why is $\partial_\phi$ Killing for $d\theta^2+\sin^2\theta\,d\phi^2$?  
   *Answer:* The components do not depend on $\phi$, so $\mathcal L_{\partial_\phi}g=0$.
5. What is conserved along geodesics of that metric because of $\partial_\phi$?  
   *Answer:* $p_\phi=\sin^2\theta\,\dot\phi$, the angular momentum about the axis.

## Pitfalls

- Writing $\mathcal L_VW=\nabla_VW$: the Lie derivative needs no connection, and it is not tensorial in $V$.
- Forgetting that Killing vectors form a Lie algebra under the bracket (Module 33).
- Treating Frobenius' theorem as a local statement and using it globally.

## Gate questions (about understanding, not recall)

1. Derive Killing's equation and the conserved quantity along a geodesic.
2. State Frobenius' theorem in both versions and say how they are equivalent.
3. Find the Killing vectors of $S^2$ and show they close into $\mathfrak{so}(3)$.

## One-page cheat sheet contents

Flow, Lie derivative formulas for scalar, vector, one-form; Killing's equation; conserved quantity; Frobenius (involutive iff integrable); $n(n+1)/2$.

## Connections to your other guides

Part II Module 20 (Schwarzschild constants of motion); mechanics guide Modules 04 and 19 (Noether); Module 33 (Lie algebras); Module 31 (connections).
