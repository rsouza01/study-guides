# Module 29: Clifford algebras and spinors

**Books:** Cambridge notes on spinor representations; Folland, QFT: Tourist Guide, chapter on spinor fields (section 5.4, from the search-result table of contents); Nakahara, Geometry, Topology and Physics, section on Clifford algebras and spin structures (from memory, unverified); Tong's QFT notes (Dirac equation).  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you state the theorems and see why they hold; proofs are done where they build your picture of the structure.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Exercise numbers are not pinned, because exercises are written later. Cross-references to your relativity guide are to modules that exist in your repository.

## Why this matters

- Dirac, Weyl and Majorana spinors are all representations of a Clifford algebra. Doing it in general dimension shows why four dimensions is special.
- Spin structures and the Dirac operator connect to the index theorem and anomalies of Module 34.
- $\gamma$-matrix identities are the daily bread of loop calculations; here you see where the identities come from.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Construct the $\gamma$-matrices for $d=4$ from the Clifford relation.
2. Show that $\sigma^{\mu\nu}=\tfrac i4[\gamma^\mu,\gamma^\nu]$ generates Lorentz transformations on spinors.
3. Define $\gamma^5$ and Weyl spinors.
4. State the conditions for a Majorana spinor.

## Prerequisites

Module 28.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Clifford algebra and gamma matrices

**A: read**
- Cambridge notes or Tong's QFT notes: Clifford relation, explicit representations, trace identities.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive $\mathrm{tr}(\gamma^\mu\gamma^\nu)=4\eta^{\mu\nu}$ from the Clifford relation and cyclicity
- you can construct an explicit representation

### Session 2: Spinor representations and the Dirac, Weyl and Majorana types

**A: read**
- Folland, spinor fields (section 5.4); Weinberg vol. 1, ch. 5.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can decompose a Dirac spinor into Weyl spinors
- you can state what charge conjugation does

### Session 3: Spin groups and generalisation

**A: read**
- Nakahara, Clifford algebras and spinors (unverified chapter); the Bott periodicity statement in outline.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can say how the spinor dimension depends on the spacetime dimension
- you can state the relation of $Spin(n)$ to $SO(n)$

## Progress

- [ ] Session 1: Clifford algebra and gamma matrices
- [ ] Session 2: Spinor representations and the Dirac, Weyl and Majorana types
- [ ] Session 3: Spin groups and generalisation
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Clifford relation; $\gamma^5$; Weyl and Majorana spinors; trace identities.

**Should**
- Charge conjugation; Fierz identities (statement).

**Could**
- Clifford algebras in general dimension; Bott periodicity.

## Derivations to see once (no shortcuts)

- The trace identities from the Clifford relation.
- Lorentz generators on spinors.
- Weyl decomposition via $\gamma^5$.

## Pitfalls

- Mixing metric signature conventions in the Clifford relation.
- Using Majorana conditions in the wrong dimension.
- Forgetting that the spinor representation is projective for $SO(1,3)$.

## Gate questions

1. Why does the Clifford algebra generate a representation of the Lorentz algebra?
2. Why can't Weyl spinors have a Dirac mass term by themselves?
3. How does spinor dimension change with spacetime dimension?

## One-page cheat sheet contents

Clifford relation; explicit gamma matrices; trace identities; Weyl and Majorana conditions.

## Connections

- Forward: Modules 34 and 37. Klauber guide chapter 4 (spinors) treats the physics workflows.
