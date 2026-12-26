# Module 56: Monte Carlo for lattice QCD and statistical error analysis

**Books:** Gattringer and Lang, Quantum Chromodynamics on the Lattice, chapters on Monte Carlo and error analysis (from memory); RHB 31.2 to 31.4 (sample statistics and estimators, pp. 1222 to 1255) and 31.6 to 31.7 (least squares, hypothesis testing, pp. 1271 to 1298); Wolff on autocorrelation (from memory).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Lattice QCD calculations are Markov-chain Monte Carlo with a large autocorrelation problem and hard error analysis (critical slowing down, topological freezing).
- Jackknife and bootstrap are the standard error estimators; understanding them is also what lets you read lattice results critically.
- The same statistical tools apply to your own simulation outputs.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Compute the integrated autocorrelation time of a time series and the error on its mean.
2. Define jackknife and bootstrap error estimates.
3. State what critical slowing down is.
4. State what the sign problem does to Monte Carlo averages.

## Prerequisites

Modules 44, 48, 50.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Estimators and errors

**A: read**
- RHB 31.2 to 31.4 (pp. 1222 to 1255): sample statistics, estimators, bias and efficiency, standard errors, confidence limits.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute and interpret a standard error and a confidence interval
- you can state the bias and consistency of the sample variance

### Session 2: Least squares and hypothesis testing

**A: read**
- RHB 31.6 to 31.7 (pp. 1271 to 1298): linear and non-linear least squares, tests, goodness of fit.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can fit a model by least squares and test goodness of fit
- you can state the meaning of $\chi^2$ per degree of freedom

### Session 3: Resampling and autocorrelation in Monte Carlo

**A: read**
- Gattringer and Lang, error analysis chapters (from memory); Wolff, Monte Carlo errors with less errors (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can implement jackknife and bootstrap and compare
- you can estimate the integrated autocorrelation time and use it for the error

## Progress

- [ ] Session 1: Estimators and errors
- [ ] Session 2: Least squares and hypothesis testing
- [ ] Session 3: Resampling and autocorrelation in Monte Carlo
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Estimators; least squares; jackknife; autocorrelation time.

**Should**
- Bootstrap; goodness-of-fit tests.

**Could**
- Large-deviation estimates and reweighting for the sign problem.

## Derivations to see once (no shortcuts)

- Variance of the sample mean for correlated data.
- Jackknife variance formula.
- The $\chi^2$ distribution as a sum of squares.

## Pitfalls

- Quoting naive errors for autocorrelated data.
- Using a fit without covariance of the data.
- Over-interpreting $\chi^2$ per degree of freedom near one.

## Gate questions

1. Why does autocorrelation inflate the error?
2. What distinguishes jackknife from bootstrap?
3. What is topological freezing?

## One-page cheat sheet contents

Estimator formulas; jackknife recipe; autocorrelation estimator; $\chi^2$ facts.

## Connections

- Backward: Modules 44, 48, 50. Forward: Module 57.
- Link: lattice-QCD results used as inputs to EOS inference.
