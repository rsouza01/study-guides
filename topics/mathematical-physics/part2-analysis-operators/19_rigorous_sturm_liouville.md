# Module 19: Rigorous Sturm-Liouville theory and completeness of eigenfunctions

**Books:** Kreyszig ch. 8 and 9 (applied to Sturm-Liouville operators); Reed and Simon vol. I, ch. VI; Coddington and Levinson (USP list), the chapters on boundary-value problems and eigenfunction expansions; Sagan (USP list); RHB chapter 17.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- This module closes the gap that Module 07 left open: why the eigenfunctions of a regular Sturm-Liouville problem are complete.
- The proof is a clean application of Module 17: the inverse operator (Green function) is compact and self-adjoint.
- The singular cases (Legendre, Bessel, Hermite) show where the regular theory ends and Weyl's limit-point/limit-circle classification begins.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Show that the inverse of a regular Sturm-Liouville operator is a Hilbert-Schmidt integral operator.
2. Deduce completeness of the eigenfunctions in $L^2$.
3. Explain Weyl's limit-point and limit-circle cases.
4. State the oscillation theorem.

## Prerequisites

Modules 07, 08, 15, 17, 18.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: The regular problem

**A: read**
- Coddington and Levinson, chapter on regular boundary-value problems; Kreyszig ch. 8 and 9.
- RHB 17.4 to 17.5 for the physicist version.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove completeness via the compact Green operator
- you can state what regularity of the coefficients is needed

### Session 2: Examples and special functions

**A: read**
- Reed and Simon vol. I, applications to Legendre, Hermite and Bessel operators (topic-level).
- Blanchard and Brüning, the examples on special functions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can identify the Hilbert space, domain and boundary conditions for the Legendre, Hermite and Bessel problems

### Session 3: Singular problems and limit-point, limit-circle

**A: read**
- Coddington and Levinson, Weyl theory; Reed and Simon vol. II, ch. X (self-adjointness), first sections.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Weyl's alternative and give one limit-point and one limit-circle example
- you can say what extra data a limit-circle endpoint requires

## Progress

- [ ] Session 1: The regular problem
- [ ] Session 2: Examples and special functions
- [ ] Session 3: Singular problems and limit-point, limit-circle
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Completeness for regular problems via compact inverse.

**Should**
- Limit-point and limit-circle; the three classical families as examples.

**Could**
- Oscillation theorem; Prüfer transformation.

## Derivations to see once (no shortcuts)

- Compactness of the inverse from the Green function.
- Completeness of $\{\sin n\pi x\}$ via the spectral theorem.
- Weyl's alternative in a model case.

## Pitfalls

- Assuming completeness for singular problems without checking.
- Mixing domain issues with formal differential expressions.
- Forgetting that boundary conditions define the operator.

## Gate questions

1. Why does a compact inverse give a complete eigenbasis?
2. What distinguishes limit-point from limit-circle at an endpoint?
3. Why does the Legendre problem need no boundary condition at $\pm1$ beyond regularity?

## One-page cheat sheet contents

Compactness argument; Weyl classification; the three examples with their Hilbert spaces and weights.

## Connections

- Backward: Modules 07, 08, 17. Forward: Modules 20 and 21 (self-adjoint extensions).
- Applies to stellar pulsations in Module 55.
