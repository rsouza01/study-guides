# Module 31: Haar measure and harmonic analysis on compact groups

**Books:** Hall, Lie Groups, Lie Algebras and Representations, chapter on representations of compact groups (from memory, unverified); Folland, A Course in Abstract Harmonic Analysis (from memory); your measure theory from Module 16; Appel, groups chapter.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you state the theorems and see why they hold; proofs are done where they build your picture of the structure.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Exercise numbers are not pinned, because exercises are written later. Cross-references to your relativity guide are to modules that exist in your repository.

## Why this matters

- The Haar measure is the integration measure on a group manifold: it is what you integrate over in lattice gauge theory (Module 44) and in the group-averaging formulas of characters.
- Peter-Weyl is the Fourier analysis of compact groups: matrix elements of irreps form an orthonormal basis of $L^2(G)$, generalising the Fourier series.
- It gives the rigorous foundation for spherical harmonics as matrix elements of $SU(2)$ and for the group characters you used in Module 25.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Construct the Haar measure on $SU(2)$ in Euler angles or as the sphere $S^3$.
2. State the Peter-Weyl theorem.
3. Prove the orthogonality of characters by integrating over the group.
4. Express $Y_{\ell m}$ as a matrix element of $SU(2)$.

## Prerequisites

Modules 16, 25 and 26.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Invariant measures

**A: read**
- Hall (from memory): Haar measure on matrix groups; Folland (abstract harmonic analysis): existence and uniqueness of Haar measure (statement).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write the Haar measure on $SU(2)$ and check invariance
- you can state existence and uniqueness

### Session 2: Peter-Weyl and the Fourier analysis of compact groups

**A: read**
- Hall, representations of compact groups; Folland, harmonic analysis on compact groups.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Peter-Weyl and say what it generalises
- you can connect it to spherical harmonics

### Session 3: Characters and integration over the group

**A: read**
- Georgi and Hall: class functions; Weyl integration formula (statement).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can integrate a class function using the Weyl integration formula
- you can derive character orthogonality by Haar integration

## Progress

- [ ] Session 1: Invariant measures
- [ ] Session 2: Peter-Weyl and the Fourier analysis of compact groups
- [ ] Session 3: Characters and integration over the group
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Haar measure; Peter-Weyl; Weyl integration formula (statement).

**Should**
- Spherical harmonics as $SU(2)$ matrix elements.

**Could**
- Harmonic analysis on non-compact groups.

## Derivations to see once (no shortcuts)

- Haar measure on $SU(2)$ as the $S^3$ volume.
- Character orthogonality by Haar integration.
- $Y_{\ell m}$ from Wigner $D$ functions.

## Pitfalls

- Using the left Haar measure where a right one is needed on non-unimodular groups.
- Treating Peter-Weyl as only for abelian groups.
- Forgetting normalisation of the Haar measure.

## Gate questions

1. Why does a compact group have a finite Haar measure that can be normalised?
2. How does Peter-Weyl generalise Fourier series?
3. Why do class functions simplify Haar integrals?

## One-page cheat sheet contents

Haar measure recipes; Peter-Weyl statement; Weyl integration formula; $D$-function orthogonality.

## Connections

- Forward: Module 44 (lattice gauge integrals). Backward: Modules 16, 25.
- Relativity guide Module 33 covers Lie group actions from the geometric side.
