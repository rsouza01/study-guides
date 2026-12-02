# Module 24: Bridge: from coordinates to manifolds (topology, maps, groups, linear algebra) (Part III)

**Primary text:** Schutz, *Geometrical Methods of Mathematical Physics* (Cambridge, 1980), ch. 1 (§1.1 to 1.6)  
**Second voice:** Wald, *General Relativity*, App. A (topological spaces); Carroll §2.1 (motivation)  
**Time:** 1 week (2 to 3 sessions). A fast module if your Tapp-Tu-O'Neill track is under way.

## Why this matters

Part II worked in coordinates: components, Christoffel symbols, index gymnastics. Part III asks which statements survive a change of coordinates, and answering that needs four words: **open set**, **map**, **group**, **dual space**. This module is the minimum of topology and linear algebra that every later module uses. It is deliberately short: it is a tool kit, not a course in topology.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define an open set in $\mathbb R^n$, a continuous map via inverse images, and a homeomorphism. Give a bijective continuous map that is not a homeomorphism.
2. Say what it means for a map $\mathbb R^n\to\mathbb R^m$ to be $C^k$, and state the inverse function theorem.
3. Define a group, a subgroup and a homomorphism, with $SO(2)$ as the example.
4. Define the dual of a vector space, the dual basis, and the transpose of a linear map.

## Prerequisites

Part II, Modules 10 to 14 (so that you know what coordinates are being generalised). Calculus of several variables; matrix algebra.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §1.1 The space $\mathbb R^n$ and its topology | 3 to 5 | 13 to 15 |
| Schutz, *Geometrical Methods* | §1.2 Mappings | 5 to 9 | 15 to 19 |
| Schutz, *Geometrical Methods* | §1.3 Real analysis | 9 to 11 | 19 to 21 |
| Schutz, *Geometrical Methods* | §1.4 Group theory | 11 to 15 | 21 to 25 |
| Schutz, *Geometrical Methods* | §1.5 Linear algebra | 15 to 17 | 25 to 27 |
| Schutz, *Geometrical Methods* | §1.6 The algebra of square matrices | 17 to 21 | 27 to 31 |
| Wald, *General Relativity* | App. A Topological spaces (Hausdorff, compact, connected) | 423 to 427 | 427 to 431 |
| Carroll, *Spacetime and Geometry* | §2.1 Gravity as geometry (motivation only) | 48 to 54 | 63 to 69 |

## Topic checklist

- Open balls, open sets, neighbourhoods; closed sets and compactness at the level of 'closed and bounded' in $\mathbb R^n$.
- Maps: injective, surjective, bijective, inverse, composition; continuity through inverse images of open sets.
- Differentiability class $C^k$; smooth means $C^\infty$; diffeomorphism versus homeomorphism.
- Inverse function theorem: a smooth map with invertible Jacobian is locally a diffeomorphism.
- Groups, subgroups, homomorphisms; the matrix groups you will meet in Module 33.
- Dual vector space, dual basis, transpose; the canonical pairing; $V$ versus $V^*$.
- Hausdorff and compact, as defined in Wald App. A (you need only the statements).

## Sessions

### Session 1: topology and maps

**A: read**

- Schutz *GM* §1.1 to 1.3, printed pp. 3 to 11 (PDF 13 to 21).

**B: do**

- Work the four skip-test items on a page; write one example for each definition.
- Check-up exercises 1, 2 and 5 below.

**Done when:** you can tell a homeomorphism from a diffeomorphism and say why the difference matters for a metric.

### Session 2: groups and linear algebra

**A: read**

- Schutz *GM* §1.4 to 1.6, printed pp. 11 to 21 (PDF 21 to 31).
- Wald App. A, printed pp. 423 to 427 (PDF 427 to 431): read for definitions only.

**B: do**

- Check-up exercises 3, 4 and 6 below.

**Done when:** the dual basis condition $\omega^i(e_j)=\delta^i{}_j$ and the definition of a group homomorphism are second nature.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM* ch. 1 has **no numbered exercises** (numbered exercises start in §2.1 of that book). Use the check-ups below instead.
  - Wald App. A has no problems either.
- **Core (complete the module):**
  - Re-read your Part II answers to Module 12 (curved manifolds) with the question: which of these statements needed coordinates?
- **Stretch:**
  - If you have Tapp, *Differential Geometry of Curves and Surfaces*, or Tu, *An Introduction to Manifolds*: the first chapter on topological spaces; treat it as the longer version of Wald App. A.
- **Skip on the first pass:**
  - The remaining sections of Wald App. A beyond the definitions of Hausdorff and compact (needed only in Module 37).

## Derive from scratch (book closed, once)

1. That the preimage definition of continuity agrees with the $\varepsilon$-$\delta$ definition on $\mathbb R^n$.
2. That the dual basis is a basis of $V^*$ and that $\dim V^*=\dim V$.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Is $(0,1)$ open in $\mathbb R$? Is $[0,1]$?  
   *Answer:* $(0,1)$ is open. $[0,1]$ is not: every neighbourhood of $0$ contains negative numbers.
2. Show that $f(x)=x^3$ is a homeomorphism of $\mathbb R$ but not a diffeomorphism.  
   *Answer:* It is a continuous bijection with continuous inverse $x^{1/3}$, but the inverse is not differentiable at $0$ (the Jacobian $3x^2$ vanishes there).
3. Identify $SO(2)$ as a group and as a topological space.  
   *Answer:* Rotations by $\theta$, with $R(\theta_1)R(\theta_2)=R(\theta_1+\theta_2)$; homeomorphic to the circle $S^1$ through $\theta\mapsto e^{i\theta}$.
4. State $\dim V^*$ and the dual-basis condition.  
   *Answer:* $\dim V^*=\dim V=n$; $\omega^i(e_j)=\delta^i{}_j$.
5. Why is $\mathbb R$ not homeomorphic to $\mathbb R^2$?  
   *Answer:* Removing one point disconnects $\mathbb R$ but not $\mathbb R^2$; a homeomorphism would carry one situation to the other.
6. For $A=\mathrm{diag}(a,b)$ verify $\det(e^A)=e^{\mathrm{tr}A}$.  
   *Answer:* $e^A=\mathrm{diag}(e^a,e^b)$, so $\det=e^{a+b}=e^{\mathrm{tr}A}$.

## Pitfalls

- Thinking a $C^1$ homeomorphism is a diffeomorphism ($x^3$ is the counterexample).
- Being 'open' depends on the ambient space: $[0,1)$ is open in $[0,1]$ but not in $\mathbb R$.
- Spending a month on point-set topology; Part III needs only the vocabulary.

## Gate questions (about understanding, not recall)

1. Explain why a coordinate-free definition of 'smooth' needs more than a topology.
2. Given two bases of $V$, write how the dual bases are related.
3. Give two groups that are topologically circles and one that is not.

## One-page cheat sheet contents

Open set, continuity by preimage, homeomorphism versus diffeomorphism, inverse function theorem, group axioms, dual basis.

## Connections to your other guides

Your Tapp-Tu-O'Neill differential-geometry track; Module 12 (curved manifolds, Part II); Module 33 (Lie groups).
