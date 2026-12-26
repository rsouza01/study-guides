# Module 58: Reading real EOS-inference papers line by line

**Books:** The papers found in the search results: Biswas and Char on NICER pulse-profile systematics and EOS inference; Kedia et al. on hidden priors in EOS inference; the paper on parametric versus nonparametric EOS extrapolation systematics; the NEoST JOSS paper on nested sampling. Choose one parametric-EOS and one Gaussian-process paper.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Paper titles and arXiv identifiers are from the search results above (arXiv 2405.17326, 2509.06145, 2507.12540, JOSS 06003). Reading them in detail is the task; I have not read them line by line. Choose two and confirm they match your interest before starting.

## Why this matters

- The point of the whole course is that you can read the mathematical methods sections of these papers and judge them.
- Reading one parametric and one nonparametric paper side by side shows how modelling choices become prior choices, and how those propagate to conclusions.
- The reading should end with a short reproducible calculation of your own, not only notes.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Write the posterior of an EOS-inference paper in one line and name each term.
2. State what the prior on the EOS is and how causality and stability are imposed.
3. State what the likelihood contains for NICER, gravitational-wave and radio data.
4. State how the evidence or posterior samples are obtained.

## Prerequisites

Modules 49 to 55, 57.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Parametric EOS paper

**A: read**
- Choose a parametric-EOS paper from the search results (for example Kedia et al., arXiv 2405.17326).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can reproduce the structure of the likelihood and prior from the paper
- you can say which assumptions drive the result

### Session 2: Gaussian-process EOS paper

**A: read**
- Choose a GP-EOS paper (for example arXiv 2509.06145, parametric versus nonparametric extrapolation).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the kernel, the constraints and the sampling method
- you can compare extrapolation behaviour with the parametric case

### Session 3: A small reproduction

**A: read**
- Reproduce a toy version: a two-parameter EOS (for example a polytrope), a TOV solve (Module 54), a fake mass-radius dataset, and nested sampling (Module 51).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- your toy inference recovers the injected parameters
- you have a one-page note on which paper assumption you would challenge

## Progress

- [ ] Session 1: Parametric EOS paper
- [ ] Session 2: Gaussian-process EOS paper
- [ ] Session 3: A small reproduction
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Reading and criticism of two EOS-inference papers; one toy reproduction.

**Should**
- Comparison of priors and systematics.

## Derivations to see once (no shortcuts)

- The posterior of a chosen paper written in full once.

## Pitfalls

- Reading only the abstracts.
- Believing a result without checking prior sensitivity.
- Skipping the toy reproduction.

## Gate questions

1. What does the prior on the EOS imply for the posterior mass-radius curve?
2. How would you test sensitivity to the prior?
3. What would change if the NICER likelihood had additional systematics?

## One-page cheat sheet contents

Posterior in one line; likelihood components; prior constraints; sampling method; list of assumptions.

## Connections

- Backward: Modules 49 to 57. Forward: Module 59 capstone.
- Direct link: nicer-hands-on and eos-tov-solver repositories.
