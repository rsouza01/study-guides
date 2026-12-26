# Module 48: Probability foundations: Kolmogorov axioms, distributions, characteristic functions, the central limit theorem

**Books:** RHB chapter 30 (probability, sections 30.1 to 30.15, pp. 1119 to 1211); Feller, An Introduction to Probability Theory and Its Applications vols. I and II (USP list); Royden and Rudin for the measure-theoretic side (Module 16); Appel, probability chapters.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Every inference method in this part rests on probability. Module 16 gave you measures; here a measure of total mass one becomes a probability space.
- Characteristic functions are the Fourier transform of a distribution (Modules 04 and 23) and give the cleanest proof of the central limit theorem.
- Multivariate Gaussians and their conditional and marginal distributions are the algebra of Gaussian processes (Module 52).

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State Kolmogorov's axioms and show how a probability space is a measure space.
2. Define the characteristic function and show it determines the distribution.
3. State the central limit theorem and the conditions for it.
4. Compute the marginal and conditional of a bivariate Gaussian.

## Prerequisites

Modules 04 and 16.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Axioms, random variables and distributions

**A: read**
- RHB 30.1 to 30.6 (pp. 1119 to 1157): Venn diagrams, probability axioms, Bayes' theorem, permutations, random variables and distributions, properties, functions of random variables.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the axioms and Bayes' theorem
- you can transform a distribution under a change of variable

### Session 2: Generating functions and standard distributions

**A: read**
- RHB 30.7 to 30.9 (pp. 1157 to 1195): generating functions, characteristic functions, cumulants, discrete and continuous distributions (Gaussian, Poisson, gamma, chi-squared, Cauchy, Breit-Wigner).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute a cumulant generating function
- you can name the distribution that arises in a counting experiment, a waiting time and a sum of squares

### Session 3: Central limit theorem and joint distributions

**A: read**
- RHB 30.10 to 30.15 (pp. 1195 to 1211): CLT, joint distributions, covariance, multivariate Gaussian.
- Feller vol. II for the characteristic-function proof (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the CLT and give a case where it fails (Cauchy)
- you can write the multivariate Gaussian and its conditional distributions

## Progress

- [ ] Session 1: Axioms, random variables and distributions
- [ ] Session 2: Generating functions and standard distributions
- [ ] Session 3: Central limit theorem and joint distributions
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Axioms; Bayes; characteristic functions; CLT; multivariate Gaussian.

**Should**
- Cumulants; transformation of variables in joint distributions.

**Could**
- Stable laws; large-deviation principle (preview of Module 56).

## Derivations to see once (no shortcuts)

- The CLT via characteristic functions.
- Conditional Gaussian from the joint.
- Bayes' theorem from the definition of conditional probability.

## Pitfalls

- Treating covariance zero as independence outside the Gaussian case.
- Applying the CLT to heavy-tailed variables.
- Confusing density with probability.

## Gate questions

1. Why is a probability space a measure space?
2. Why do Gaussians appear so often?
3. What does the characteristic function encode that the density does not make easy?

## One-page cheat sheet contents

Axioms; Bayes; characteristic function table; CLT statement; Gaussian conditioning formula.

## Connections

- Backward: Modules 04, 16. Forward: Modules 49 to 52, 57.
- Thermo-statmech Module 08 (fluctuations) uses the same objects.
