# Module 25: Manifolds: charts, atlases and smooth maps (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §2.1 to 2.6 (pp. 25 to 31); Wald §2.1  
**Second voice:** Carroll §2.2 and App. A; Wald §2.1 (pp. 11 to 14)  
**Time:** 1.5 weeks (3 to 4 sessions).

## Why this matters

A manifold is the precise meaning of 'a space that looks like $\mathbb R^n$ locally'. Everything in Part II (tensors, geodesics, curvature) was defined chart by chart; here you learn how overlapping charts are glued, so that 'smooth', 'curve' and 'function on $M$' mean something independent of coordinates. Carroll's exercises 1 to 3 and Wald's problem 1 are the right size for a first contact: they ask you to build atlases by hand.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Give two charts on $S^1$ and the transition function on their overlap; say why it is smooth.
2. Define a smooth map $f:M\to N$ and a diffeomorphism using charts.
3. Is the figure eight a manifold? Why or why not?
4. What is the dimension of $S^n$, of the torus $T^n$, of $SO(3)$?

## Prerequisites

Module 24. Part II Module 12.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §2.1 Definition of a manifold | 25 to 27 | 35 to 37 |
| Schutz, *Geometrical Methods* | §2.2 The sphere as a manifold | 26 to 28 | 36 to 38 |
| Schutz, *Geometrical Methods* | §2.3 Other examples of manifolds | 28 to 29 | 38 to 39 |
| Schutz, *Geometrical Methods* | §2.4 Global considerations | 29 to 30 | 39 to 40 |
| Schutz, *Geometrical Methods* | §2.5 Curves and §2.6 Functions on $M$ | 30 to 31 | 40 to 41 |
| Wald, *General Relativity* | §2.1 Manifolds | 11 to 14 | 20 to 23 |
| Carroll, *Spacetime and Geometry* | §2.2 What is a manifold? | 54 to 63 | 69 to 78 |
| Carroll, *Spacetime and Geometry* | App. A Maps between manifolds (pushforward, pullback) | 423 to 428 | 438 to 443 |

## Topic checklist

- Chart, atlas, transition (overlap) function, compatibility; a smooth structure as a maximal atlas.
- Hausdorff and second countable, the two conditions that exclude pathological examples.
- Examples: $S^n$ (stereographic charts), $T^n$, cylinder, $\mathbb R^n$ itself, open subsets, product manifolds, matrix groups.
- Smooth maps between manifolds, diffeomorphisms, immersions and embeddings (as vocabulary).
- Curves and functions on $M$ as the objects tangent vectors will act on (Module 26).
- Pushforward of vectors and pullback of functions and forms (Carroll App. A), previewed here and used in Modules 29 and 30.

## Sessions

### Session 1: definitions

**A: read**

- Schutz *GM* §2.1 to 2.4, printed pp. 25 to 30 (PDF 35 to 40).
- Wald §2.1, printed pp. 11 to 14 (PDF 20 to 23).

**B: do**

- Skip-test items 1 to 3 on paper.
- Wald ch. 2, problem 1.

**Done when:** you can produce an atlas for $S^2$ with two charts and check the transition map.

### Session 2: examples from Carroll

**A: read**

- Carroll §2.2, printed pp. 54 to 63 (PDF 69 to 78).

**B: do**

- Carroll ch. 2, exercises 1, 2, 3 (cylinder, charts for $\mathbb R^2$ and $\mathbb R$, the torus).

**Done when:** you can say, for each, whether one chart suffices and why.

### Session 3: maps and the first vocabulary of Part III

**A: read**

- Schutz *GM* §2.5, 2.6, printed pp. 30 to 31 (PDF 40 to 41).
- Carroll App. A, printed pp. 423 to 428 (PDF 438 to 443).

**B: do**

- Check-up exercises 1 to 4 below.

**Done when:** you can compute a pushforward of a vector and a pullback of a function in a simple example.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Wald ch. 2: **1** (overlap functions for $S^2$; two charts suffice).
  - Carroll ch. 2: **1** (the cylinder $\mathbb R\times S^1$ with one chart), **3** (the torus as a manifold).
- **Core (complete the module):**
  - Carroll ch. 2: **2** (can $\mathbb R^2$ be given a one-dimensional atlas?).
  - Wald ch. 2: **2** (every smooth function on $\mathbb R^n$ has the form of eq. 2.2.2; needed in Module 26).
- **Stretch:**
  - Schutz *GM* ch. 2: read the exercises up to 2.1; none belongs to §2.1 to 2.6.
- **Skip on the first pass:**
  - Schutz *GM* §2.9 to 2.11 (fibre bundles): deferred to Module 34.

Schutz *GM* numbers its exercises chapter by chapter (2.1, 2.2, ...). The first one, 2.1, is in §2.14 (printed p. 44), so §2.1 to 2.6 carry none: the exercise practice for this module comes from Wald and Carroll.

## Derive from scratch (book closed, once)

1. An atlas of $S^1$ from stereographic projection, with its transition map.
2. That $S^n$ is a manifold of dimension $n$ (two stereographic charts suffice).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Stereographic charts of $S^1$ from the north and south poles: write the transition map.  
   *Answer:* $y=1/x$ on the overlap $x\neq0$; it is smooth, so the two charts are compatible.
2. Is the figure eight (a curve crossing itself) a manifold?  
   *Answer:* No: at the crossing point no neighbourhood is homeomorphic to an interval of $\mathbb R$.
3. Give the dimensions of $S^n$, $T^n$, $\mathbb R\times S^1$ and $SO(3)$.  
   *Answer:* $n$, $n$, $2$ and $3$.
4. Is $x\mapsto x^3$ a smooth map $\mathbb R\to\mathbb R$? A diffeomorphism?  
   *Answer:* Smooth, yes. Not a diffeomorphism (the inverse is not differentiable at $0$).

## Pitfalls

- Believing a manifold must be embedded in $\mathbb R^N$; the definition is intrinsic.
- Forgetting Hausdorff: the line with two origins has charts everywhere but is excluded.
- Confusing a coordinate system with a chart whose domain is the whole manifold: most manifolds have none.

## Gate questions (about understanding, not recall)

1. Define a smooth manifold and say what each part of the definition is for.
2. Build an atlas of $S^2$ and verify compatibility.
3. Explain pushforward and pullback with one example each.

## One-page cheat sheet contents

Chart, atlas, transition map, smooth map, diffeomorphism, pushforward and pullback of a smooth map; the $S^1$ and $S^2$ atlases.

## Connections to your other guides

Tapp-Tu-O'Neill track (manifolds); Module 12 (Part II); Module 26 (tangent vectors).
