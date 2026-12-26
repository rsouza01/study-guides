# Module 28: The Lorentz and Poincaré groups; Wigner's classification

**Books:** Cambridge Part III Symmetries, Fields and Particles notes (Manton, free; Allanach guide) on Lorentz and Poincaré groups; Folland, Quantum Field Theory: A Tourist Guide for Mathematicians, the chapters on one-particle spaces and Poincaré symmetry (chapter numbers not checked); Weinberg, The Quantum Theory of Fields vol. 1, chapter 2 (from memory); your electrodynamics Modules 13 and 14.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you state the theorems and see why they hold; proofs are done where they build your picture of the structure.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Exercise numbers are not pinned, because exercises are written later. Cross-references to your relativity guide are to modules that exist in your repository.

## Why this matters

- Particles are, mathematically, the unitary irreducible representations of the Poincaré group. This module says exactly what that sentence means and why the answers are mass and spin.
- $SL(2,\mathbb C)$ as the double cover of the Lorentz group is the origin of spinors (Module 29).
- Cambridge's Part III syllabus and past papers ask for the massless-representation analysis, a good sign that it is core.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State the Lie algebra of the Lorentz group and its decomposition into two copies of $\mathfrak{su}(2)$ over $\mathbb C$.
2. Show that $SL(2,\mathbb C)$ double covers $SO^+(1,3)$.
3. State Wigner's classification of unitary irreps of the Poincaré group by mass and little group.
4. Find the little group of a massive and of a massless momentum.

## Prerequisites

Modules 25 and 26; relativity guide Part I.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Lorentz group and its algebra

**A: read**
- Manton's notes (Cambridge) or Allanach guide: Lorentz group, generators, $\mathfrak{so}(1,3)\simeq\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ over $\mathbb C$.
- Your electrodynamics Module 14 for the physics version.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write the commutation relations of boosts and rotations
- you can label finite-dimensional representations by $(j_1,j_2)$

### Session 2: SL(2,C) and the double cover

**A: read**
- Manton's notes or Weinberg ch. 2: $SL(2,\mathbb C)$, relation to the Lorentz group, two-component spinors.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can show the map $SL(2,\mathbb C)\to SO^+(1,3)$ is two-to-one
- you can explain why spinors exist

### Session 3: Poincaré group and Wigner classification

**A: read**
- Manton's notes; Folland, the chapters on one-particle spaces and Poincaré symmetry (chapter numbers not checked); Weinberg ch. 2.
- Cambridge Part III Paper 302 questions on the massless little group as a check on scope.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can build the induced representation for massive and massless particles
- you can say why massless particles carry helicity rather than spin

## Progress

- [ ] Session 1: Lorentz group and its algebra
- [ ] Session 2: SL(2,C) and the double cover
- [ ] Session 3: Poincaré group and Wigner classification
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Lorentz algebra; $SL(2,\mathbb C)$; Wigner little group for massive and massless.

**Should**
- Induced representations; discrete symmetries C, P, T (overview).

**Could**
- Conformal group $SO(2,4)$ as a larger structure.

## Derivations to see once (no shortcuts)

- The $(j_1,j_2)$ labelling from the complexified algebra.
- The massless little group as $ISO(2)$.
- The map $SL(2,\mathbb C)\to SO^+(1,3)$ via $x\mapsto AxA^\dagger$.

## Pitfalls

- Confusing finite-dimensional (non-unitary) with infinite-dimensional unitary Lorentz representations.
- Forgetting that the Poincaré group is a semi-direct product.
- Applying the massive little group to massless momenta.

## Gate questions

1. Why are finite-dimensional Lorentz representations non-unitary?
2. Why does a massless particle have helicity labels only?
3. What does the double cover add physically?

## One-page cheat sheet contents

Lorentz algebra; $(j_1,j_2)$ labels; $SL(2,\mathbb C)$ map; little groups; Wigner types.

## Connections

- Backward: relativity guide Part I Modules 01 to 06, electrodynamics 13 and 14. Forward: Modules 29 and 37.
- Klauber QCD guide chapters 4 and 5 use the spinor and vector representations built here.
