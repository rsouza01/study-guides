# Module 43: The renormalisation group: flows, fixed points, universality

**Books:** Zinn-Justin, Quantum Field Theory and Critical Phenomena (from memory); Weinberg vol. 2, chapter 18 (from memory); Tong, Statistical Field Theory notes (from memory); the HRI graduate syllabus on momentum-shell RG, from the search results, as a scope check.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The renormalisation group is the framework that explains asymptotic freedom, universality and effective field theories.
- Fixed points, scaling dimensions and linearised flows are the dynamical-systems mathematics behind it; you already have the tools from Part I.
- It connects your thermodynamics work (phase transitions) to QFT, which is why it belongs in a course on mathematics for both.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the one-loop beta function for $\lambda\phi^4$.
2. Write the Callan-Symanzik equation and solve it at one loop.
3. Linearise an RG flow near a fixed point and classify relevant, irrelevant and marginal operators.
4. State asymptotic freedom for $SU(N)$ Yang-Mills in terms of $\beta(g)$.

## Prerequisites

Modules 12, 40, 41.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Wilsonian RG and fixed points

**A: read**
- Zinn-Justin or Tong: momentum-shell RG; relevant, marginal, irrelevant operators.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can integrate out a momentum shell in $\phi^4$ at one loop
- you can find the Gaussian and Wilson-Fisher fixed points

### Session 2: Callan-Symanzik and running couplings

**A: read**
- Weinberg vol. 2 ch. 18; Zinn-Justin.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the Callan-Symanzik equation from scale dependence of bare parameters
- you can solve for the running coupling at one loop

### Session 3: Asymptotic freedom and the nonperturbative picture

**A: read**
- Weinberg vol. 2 ch. 18; Gross-Wilczek and Politzer papers (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute $\beta_0$ for $SU(N)$ with $n_f$ flavours
- you can explain the connection between $\Lambda_{\rm QCD}$ and dimensional transmutation

## Progress

- [ ] Session 1: Wilsonian RG and fixed points
- [ ] Session 2: Callan-Symanzik and running couplings
- [ ] Session 3: Asymptotic freedom and the nonperturbative picture
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Wilsonian flow; fixed points; Callan-Symanzik; beta function for $\phi^4$ and Yang-Mills.

**Should**
- Universality and critical exponents; dimensional transmutation.

**Could**
- Functional RG (Wetterich) equation.

## Derivations to see once (no shortcuts)

- One-loop $\beta$ function for $\lambda\phi^4$.
- $\beta_0=\tfrac{11}{3}N-\tfrac23n_f$ from the one-loop calculation.
- Linearised flow near a fixed point.

## Pitfalls

- Confusing the bare and renormalised coupling.
- Taking $\beta_0$ sign conventions inconsistently.
- Applying perturbative RG near a strongly coupled fixed point.

## Gate questions

1. Why does universality follow from a fixed point?
2. How does asymptotic freedom follow from the sign of $\beta_0$?
3. What is dimensional transmutation?

## One-page cheat sheet contents

Beta functions; Callan-Symanzik; fixed-point classification; $\beta_0$ formula.

## Connections

- Backward: Modules 12, 40, 41; thermo-statmech Module 13. Forward: Modules 44, 46.
- Klauber QCD guide chapter 18 treats the running coupling at the physics level.
