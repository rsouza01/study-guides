# Module 52: Gaussian processes and nonparametric priors

**Books:** Rasmussen and Williams, Gaussian Processes for Machine Learning (from memory); RHB 30.15 (multivariate Gaussian, p. 1207); Module 48 and Module 23 of this guide; the Landry-Essick and related nonparametric EOS papers named in the search results (topic-level).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- A Gaussian process is a prior over functions. Nonparametric EOS inference treats the pressure-density relation as such a function, as noted in the EOS-extrapolation paper in the search results.
- The mathematics is the multivariate Gaussian of Module 48 taken to the limit of infinitely many points, plus the reproducing-kernel Hilbert space picture from Part II.
- Kernel choice is the modelling assumption; understanding what a kernel encodes (smoothness, length scale) is the main skill.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the GP posterior mean and covariance given noisy observations.
2. Explain how a kernel determines the smoothness of samples.
3. Describe the RKHS associated with a kernel.
4. Explain the marginal likelihood and its use for hyperparameter selection.

## Prerequisites

Modules 15, 48, 49.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: GP regression

**A: read**
- Rasmussen and Williams, chapters 2 and 5 (regression; model selection, from memory); RHB 30.15 for the Gaussian algebra.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the posterior from conditioning of a joint Gaussian
- you can compute the posterior at test points

### Session 2: Kernels and the RKHS

**A: read**
- Rasmussen and Williams, chapters on covariance functions and RKHS (from memory); Module 15 for Hilbert spaces.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Mercer's theorem and what it says
- you can relate kernel smoothness to sample-path smoothness

### Session 3: GPs for equation-of-state priors

**A: read**
- EOS-inference papers in the search results using GP priors for the EOS; topic-level reading.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can say what a GP prior on the EOS imposes (causality, stability constraints) and how those are enforced
- you can compare a parametric versus GP prior in terms of extrapolation systematics

## Progress

- [ ] Session 1: GP regression
- [ ] Session 2: Kernels and the RKHS
- [ ] Session 3: GPs for equation-of-state priors
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- GP regression; kernels; marginal likelihood.

**Should**
- RKHS and Mercer; constrained GPs.

**Could**
- Sparse GP approximations.

## Derivations to see once (no shortcuts)

- Posterior from Gaussian conditioning.
- Mercer decomposition of a kernel.
- Marginal likelihood gradient.

## Pitfalls

- Choosing a kernel without checking sample paths.
- Forgetting that extrapolation falls back to the prior.
- Ignoring physical constraints such as causality when sampling from the GP.

## Gate questions

1. What does the kernel encode about smoothness?
2. Why does the marginal likelihood automatically penalise complexity?
3. How do parametric and GP priors differ in extrapolation?

## One-page cheat sheet contents

GP conditioning formulas; kernel table; Mercer statement; GP-EOS constraints.

## Connections

- Backward: Modules 15, 48, 49. Forward: Module 58.
- Link: the EOS-extrapolation systematics paper in the search results.
