# Module 16: Measure theory and Lebesgue integration

**Books:** Royden, Real Analysis (USP list), chapters on Lebesgue measure, measurable functions, integration, and $L^p$ spaces; Rudin, Real and Complex Analysis (USP list), chapters 1 to 3; Reed and Simon vol. I, ch. I.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Where Riley, Hobson and Bence (RHB) appear, section numbers and printed pages are checked against your 3rd edition (PDF page = printed page + 30). Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- $L^2$ is a Lebesgue space; without measure theory you cannot say what the elements of Hilbert space are.
- Measure spaces are the models for Kolmogorov's axioms (as the USP course notes), so this module also serves probability (Module 48) and path-integral measures (Module 39).
- Monotone and dominated convergence are the theorems that justify interchanging limits and integrals, the step Part I used without proof.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define the Lebesgue measure of a set and state countable additivity.
2. State the monotone and dominated convergence theorems and give an example where dominated convergence fails without a dominating function.
3. Show that $L^p$ is complete (Riesz-Fischer).
4. State Fubini and Tonelli.

## Prerequisites

Modules 14 and 15.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Measures and measurable functions

**A: read**
- Royden: outer measure, measurable sets, Lebesgue measure, measurable functions.
- Rudin RCA, ch. 1: abstract measure spaces.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can construct the Lebesgue measure at the level of outer measure and Carathéodory
- you can explain why not every set is measurable

### Session 2: Lebesgue integral and convergence theorems

**A: read**
- Royden: the Lebesgue integral, Fatou, monotone and dominated convergence; Rudin RCA ch. 1.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove dominated convergence from Fatou's lemma
- you can apply it to interchange a limit and an integral in a worked example

### Session 3: $L^p$ spaces, product measures, Radon-Nikodym

**A: read**
- Royden: $L^p$ spaces, Minkowski and Hölder; Rudin RCA ch. 3, Radon-Nikodym; Fubini and Tonelli.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove Hölder and Minkowski and the completeness of $L^p$
- you can state Radon-Nikodym and name the density it produces

## Progress

- [ ] Session 1: Measures and measurable functions
- [ ] Session 2: Lebesgue integral and convergence theorems
- [ ] Session 3: $L^p$ spaces, product measures, Radon-Nikodym
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Lebesgue measure; monotone and dominated convergence; $L^p$ completeness; Fubini and Tonelli.

**Should**
- Radon-Nikodym; product measures; absolute continuity.

**Could**
- Riesz-Markov representation theorem (appears in the USP course; relates measures to positive functionals).

## Derivations to see once (no shortcuts)

- Dominated convergence from Fatou.
- Completeness of $L^p$.
- The Riemann integral as a special case of the Lebesgue integral.

## Pitfalls

- Treating a.e.-equal functions as different elements of $L^p$.
- Interchanging limit and integral without a dominating function.
- Applying Fubini without integrability.

## Gate questions

1. Why do we identify functions equal almost everywhere?
2. What does the dominated convergence theorem give that Riemann integration does not?
3. Why does $L^2$ need Lebesgue integration to be complete?

## One-page cheat sheet contents

Measure axioms; convergence theorems; Hölder and Minkowski; Fubini and Tonelli statements.

## Connections

- Forward: Modules 17, 22, 24, 39, 48.
- Part V Module 48 reuses this machinery for probability.
