# Module 32: Topology for physicists: homotopy groups, winding numbers, characteristic classes

**Books:** Nakahara, Geometry, Topology and Physics, chapters on homotopy groups and characteristic classes (from memory, unverified chapter numbers); Tong's lectures on gauge theory (topological aspects, from memory); Schuller's lectures on topological spaces (video); relativity guide Module 24 (topology and maps).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you state the theorems and see why they hold; proofs are done where they build your picture of the structure.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Exercise numbers are not pinned, because exercises are written later. Cross-references to your relativity guide are to modules that exist in your repository.

## Why this matters

- Topological winding numbers classify instantons, vortices, monopoles and skyrmions. $\pi_3(SU(2))=\mathbb Z$ is the reason QCD has $\theta$-vacua.
- Characteristic classes (Chern, Pontryagin) are the integrals of $\mathrm{tr}\,F\wedge F$ that appear in anomalies.
- You do not need algebraic topology in depth: you need the tools that let you read the instanton literature.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define the fundamental group and compute it for $S^1$ and $S^2$.
2. State $\pi_3(S^3)=\mathbb Z$ and explain what the winding number counts.
3. Define the first Chern class of a $U(1)$ bundle.
4. State the classification of principal $G$-bundles over spheres by homotopy groups.

## Prerequisites

Modules 14, 25, 26 and relativity guide Modules 24 to 26.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Homotopy and the fundamental group

**A: read**
- Nakahara, homotopy groups chapter; Schuller's lectures on topological spaces and invariants.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute $\pi_1$ for simple spaces
- you can state what higher homotopy groups classify

### Session 2: Higher homotopy groups and winding numbers

**A: read**
- Nakahara, homotopy groups of spheres and Lie groups; Tong's gauge-theory notes on $\pi_3(SU(2))$ and instantons.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can explain why $\pi_3(SU(N))=\mathbb Z$
- you can compute a winding number from an explicit map

### Session 3: Characteristic classes

**A: read**
- Nakahara, characteristic classes; relativity guide Module 34 for curvature of connections.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the Chern and Pontryagin classes in terms of the curvature form
- you can evaluate an instanton number as an integral of $\mathrm{tr}\,F\wedge F$

## Progress

- [ ] Session 1: Homotopy and the fundamental group
- [ ] Session 2: Higher homotopy groups and winding numbers
- [ ] Session 3: Characteristic classes
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Fundamental group; higher homotopy groups of spheres and $SU(N)$; winding number; Chern class.

**Should**
- Pontryagin class; classification of bundles over spheres.

**Could**
- Homology and de Rham cohomology comparison.

## Derivations to see once (no shortcuts)

- $\pi_1(S^1)=\mathbb Z$ from the covering map.
- Winding number of the map $S^3\to SU(2)$.
- The Chern number of a line bundle over $S^2$.

## Pitfalls

- Treating homotopy and homology groups as interchangeable.
- Assuming $\pi_n$ is abelian for $n=1$ (it need not be).
- Confusing the topological charge with a conserved Noether charge.

## Gate questions

1. Why does $\pi_3(SU(2))=\mathbb Z$ lead to a vacuum angle?
2. What do characteristic classes measure that curvature alone does not?
3. Why is the winding number independent of smooth deformations?

## One-page cheat sheet contents

Homotopy definitions; $\pi_n(S^k)$ values; winding number formula; Chern and Pontryagin classes.

## Connections

- Forward: Modules 33 and 34. Backward: relativity guide Modules 24 and 26.
- Optional video: Schuller, topological manifolds and bundles.
