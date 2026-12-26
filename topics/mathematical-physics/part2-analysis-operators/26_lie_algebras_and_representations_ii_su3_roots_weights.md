# Module 26: Lie algebras and representations II: roots, weights, SU(3), Casimirs

**Books:** Georgi, Lie Algebras in Particle Physics, chapters on roots, weights and SU(3); Hall, Lie Groups, Lie Algebras and Representations, chapters 3 and 6 to 8 (from memory); Cambridge Part III Symmetries, Fields and Particles notes (Manton, free: damtp.cam.ac.uk/user/examples/3P2.pdf, from the search results); Oxford Groups and Representations synopsis (Lukas) as a check on scope.  
**Time:** 4 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- This is the mathematical heart of QCD flavour and colour: weights, multiplets, Casimirs, the eightfold way.
- The Cartan-Weyl structure is the same machine that classifies all simple Lie algebras. You need the machinery for $\mathfrak{su}(3)$ and enough of the classification to recognise $\mathfrak{so}(N)$, $\mathfrak{sp}(N)$ and exceptional cases when they appear.
- Casimir operators are the labels of irreducible representations and appear in colour factors of every QCD amplitude.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Write the Cartan-Weyl basis of $\mathfrak{su}(3)$ and its root diagram.
2. State the theorem of the highest weight.
3. Decompose $3\otimes\bar3$ and $3\otimes3$ into irreducibles.
4. Compute the quadratic Casimir of the fundamental and adjoint of $SU(3)$.

## Prerequisites

Module 25.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Structure of Lie algebras

**A: read**
- Georgi, the chapters on Lie algebras and Cartan subalgebras; Hall, ch. 3 (Lie algebras) and ch. 6 (semisimple structure).
- Manton's Cambridge notes: Killing form, Cartan-Weyl basis.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define the Killing form and state Cartan's criterion
- you can define roots and describe their geometry

### Session 2: Representations: highest weights and SU(3)

**A: read**
- Georgi, SU(3) chapters; Hall, ch. 7 and 8 (roots and the theorem of the highest weight).
- Cambridge Part III syllabus (SU(3) as the worked example).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can draw the weight diagrams of $3$, $\bar3$, $6$, $8$, $10$
- you can decompose tensor products by weight-diagram methods

### Session 3: Casimirs, classification overview and Dynkin diagrams

**A: read**
- Georgi, Casimir operators; Hall ch. 8 and 9 (Dynkin diagrams, classification overview).
- Oxford Groups and Representations synopsis: root systems, Cartan classification.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute Casimirs and colour factors $C_F$, $C_A$ for $SU(N)$
- you can read a Dynkin diagram and recover the Cartan matrix

## Progress

- [ ] Session 1: Structure of Lie algebras
- [ ] Session 2: Representations: highest weights and SU(3)
- [ ] Session 3: Casimirs, classification overview and Dynkin diagrams
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Cartan-Weyl basis; roots and weights; theorem of the highest weight; $SU(3)$ multiplets; Casimirs and colour factors.

**Should**
- Dynkin diagrams and the classification overview.

**Could**
- Exceptional algebras; Weyl group.

## Derivations to see once (no shortcuts)

- The root system of $\mathfrak{su}(3)$ from the Cartan subalgebra.
- The decomposition $3\otimes\bar3=1\oplus8$ by weights.
- $C_F=(N^2-1)/(2N)$ by direct computation.

## Pitfalls

- Mixing conventions for weights and normalisation of generators.
- Confusing the dimension formula for general $SU(N)$ with its fundamental case.
- Forgetting that a tensor-product decomposition needs both highest-weight states and counting.

## Gate questions

1. Why do weight diagrams of $\mathfrak{su}(3)$ multiplets have hexagonal or triangular shapes?
2. What does the highest-weight theorem say about uniqueness?
3. How do Casimirs enter the colour factors of QCD diagrams?

## One-page cheat sheet contents

Root diagram of $\mathfrak{su}(3)$; weight diagrams; Casimirs for $SU(N)$; Dynkin diagrams list.

## Connections

- Forward: Modules 30, 33. Klauber QCD guide uses $C_F$ and $T_F$ as given; here you derive them.
- Backward: Module 25.
