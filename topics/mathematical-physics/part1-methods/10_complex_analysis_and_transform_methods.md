# Module 10: Complex analysis for physics: branch cuts, conformal maps, dispersion relations

**Books:** RHB chapters 24 (complex variables) and 25 (applications, 25.1 to 25.5); your complex-calculus-refresher guide for the basics; Ahlfors, Complex Analysis (Caltech list); Appel, complex-analysis chapters; Arfken, Weber and Harris, complex-variable chapters.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Complex analysis is the one prerequisite for which you already have a full guide. This module adds only what the refresher skips: multivalued functions in depth, conformal maps, analytic continuation, and dispersion relations.
- Dispersion relations connect causality to analyticity; they come back in QCD sum rules and analytic S-matrix arguments (Module 45).
- Contour methods give the inverse Laplace transform and the asymptotics of Module 11.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Evaluate $\int_0^\infty\frac{x^{a-1}}{1+x}dx$ with a keyhole contour.
2. State the Kramers-Kronig relations and the analyticity that produces them.
3. Map the upper half-plane to the unit disc and say what the conformal map preserves.
4. State the Mittag-Leffler and Weierstrass factorisation theorems.

## Prerequisites

Modules 01 and 04; the complex-calculus-refresher guide.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Branch cuts and multivalued functions

**A: read**
- RHB 24.4 to 24.6 (pp. 832 to 839): elementary functions, multivalued functions and branch cuts, singularities and zeros.
- Your refresher modules ca03 and ca08 for the basics.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can choose a branch and a cut and track the phase around a branch point
- you can evaluate a real integral with a keyhole contour

### Session 2: Conformal maps and potential theory

**A: read**
- RHB 24.7 (p. 839): conformal transformations.
- RHB 25.1 to 25.2 (pp. 871 to 879): complex potentials and applications of conformal transformations.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can construct a Möbius map and say what it does to circles
- you can solve a Dirichlet problem in a simple domain by conformal mapping

### Session 3: Analytic continuation, dispersion relations and inverse transforms

**A: read**
- RHB 25.3 to 25.5 (pp. 879 to 888): location of zeros, summation of series, inverse Laplace transform.
- Arfken, Weber and Harris, complex-variable chapter on dispersion relations (topic-level).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the Kramers-Kronig relations from analyticity in the upper half-plane
- you can invert a Laplace transform by the Bromwich contour
- you can state the principle of analytic continuation

## Progress

- [ ] Session 1: Branch cuts and multivalued functions
- [ ] Session 2: Conformal maps and potential theory
- [ ] Session 3: Analytic continuation, dispersion relations and inverse transforms
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Branch points and cuts; keyhole contours; Kramers-Kronig; Bromwich inversion.

**Should**
- Conformal maps; argument principle and Rouché.

**Could**
- Mittag-Leffler and Weierstrass products; summation of series by residues.

## Derivations to see once (no shortcuts)

- Kramers-Kronig from Cauchy's formula and a semicircular contour.
- The Bromwich inversion formula from Fourier inversion.
- Keyhole evaluation of a Beta integral.

## Pitfalls

- Using the wrong branch of a logarithm on a returning contour.
- Forgetting contributions from arcs at infinity.
- Applying dispersion relations without checking decay and subtraction needs.

## Gate questions

1. Why does causality imply analyticity in the upper half-plane?
2. When does a dispersion relation need subtractions?
3. What is preserved by a conformal map and what is not?

## One-page cheat sheet contents

Keyhole template; Kramers-Kronig; Bromwich; conformal-map catalogue; argument principle.

## Connections

- Forward link: Module 45 (analyticity and sum rules), Module 11 (steepest descent).
- Backward link: complex-calculus-refresher ca01 to ca09.
