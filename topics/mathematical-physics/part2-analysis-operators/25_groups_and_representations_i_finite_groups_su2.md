# Module 25: Groups and representations I: finite groups, characters, SU(2)

**Books:** RHB chapters 28 (group theory, 28.1 to 28.7, pp. 1041 to 1070) and 29 (representation theory, 29.1 to 29.11, pp. 1076 to 1113); Georgi, Lie Algebras in Particle Physics (Cambridge recommended text), chapters on groups and on SU(2); Hall, Lie Groups, Lie Algebras and Representations, chapters 1 to 4 (from memory, unverified); Manton's Cambridge Part III notes, Symmetries, Fields and Particles (free).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** RHB section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Georgi, Hall and the Cambridge notes are cited by topic, from memory: confirm them. Exercise numbers are not pinned.

## Why this matters

- Group theory is the language of flavour and colour. SU(2) is the template for isospin, spin and weak isospin; everything for SU(3) is a generalisation of it.
- Schur's lemma and characters are the finite-dimensional versions of decomposing a Hilbert space into irreducible sectors, which is what the spectral theorem and Wigner classification do in infinite dimensions.
- This module moves ahead of Part III so that your QCD work can proceed in parallel.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State Schur's lemmas and use them to show an irreducible representation of an abelian group is one-dimensional.
2. Use character orthogonality to decompose a representation of $S_3$.
3. Construct the finite-dimensional irreducible representations of $\mathfrak{su}(2)$.
4. Decompose $j_1\otimes j_2$ into irreducibles.

## Prerequisites

Modules 01 and 15; the QM-for-QCD angular-momentum module.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Groups and finite groups

**A: read**
- RHB 28.1 to 28.7 (pp. 1041 to 1070): groups, finite and non-Abelian groups, permutation groups, mappings, subgroups, cosets and classes.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Lagrange's theorem and describe the class structure of a group
- you can describe $S_3$ and its subgroups

### Session 2: Representation theory of finite groups

**A: read**
- RHB 29.2 to 29.8 (pp. 1078 to 1102): formalism, reducibility, orthogonality theorem, characters, counting irreps, character tables.
- RHB 29.10 to 29.11 (pp. 1103 to 1113): product representations; physical applications.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can build a character table for a small group and decompose a representation
- you can state Schur's lemmas and the orthogonality relations

### Session 3: SU(2) and angular momentum representation

**A: read**
- Georgi, the chapters on SU(2); Manton's Cambridge notes on SU(2) and SO(3).
- Hall ch. 4, representations of $\mathfrak{su}(2)$ (topic-level).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can construct the spin-$j$ representation from raising and lowering operators
- you can describe the relation of $SU(2)$ and $SO(3)$ as a double cover
- you can compute Clebsch-Gordan series by character methods

## Progress

- [ ] Session 1: Groups and finite groups
- [ ] Session 2: Representation theory of finite groups
- [ ] Session 3: SU(2) and angular momentum representation
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Schur lemmas; characters; $\mathfrak{su}(2)$ irreps; tensor products.

**Should**
- Double cover $SU(2)\to SO(3)$; Wigner-Eckart (statement).

**Could**
- Dihedral and point groups in physics (RHB 29.11).

## Derivations to see once (no shortcuts)

- Schur's lemma from kernel and image arguments.
- Orthogonality of characters from the orthogonality theorem.
- Spin-$j$ matrices from the algebra alone.

## Pitfalls

- Confusing the group with its Lie algebra when counting representations.
- Forgetting that $SU(2)$ has half-integer representations that $SO(3)$ lacks.
- Assuming all representations of non-compact groups are unitary.

## Gate questions

1. Why does an irreducible representation of an abelian group have dimension one over $\mathbb C$?
2. Why are there half-integer spin representations of $SU(2)$ but not of $SO(3)$?
3. What does the class structure tell you about the number of irreps?

## One-page cheat sheet contents

Schur; character orthogonality; $\mathfrak{su}(2)$ ladder algebra; Clebsch-Gordan series.

## Connections

- Forward: Modules 26, 28, 30. Your QM-for-QCD Module 06 uses the results; here the structure.
- Module 12 of analytical mechanics gives the classical rotation group view.
