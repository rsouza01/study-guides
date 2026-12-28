# Module 38: Capstone: gauge theory and gravity in one dictionary; Part III gate (Part III)

**Primary text:** Baez-Muniain (Parts II and III); your Kaluza-Klein project  
**Second voice:** Carroll ch. 3 and 4; Schutz, *Geometrical Methods*, ch. 6; Wald ch. 3 and App. E  
**Time:** 2 weeks (4 to 5 sessions).

## Why this matters

The goal of Part III was *to see physics as geometry*. This capstone makes that concrete: you fill in a dictionary between gauge theory (Maxwell, Yang-Mills) and gravity (Einstein-Cartan in the frame form), you complete the **Kaluza-Klein** calculation in which a higher-dimensional metric produces Einstein plus Maxwell, and you take the Part III gate. Everything required is already in Modules 24 to 37; the capstone adds no new theory.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. State, in one sentence each, what a chart, a tangent vector, a one-form, a connection, a curvature and a fibre bundle are.
2. Write Maxwell's equations and Einstein's equation in the language of forms and connections.
3. Name two places where the same mathematical structure appears in electromagnetism and gravity.

## Prerequisites

Modules 24 to 37 (Module 37 may be skimmed).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Baez-Muniain | Part III, chapters 'Semi-Riemannian Geometry' and 'Einstein's Equation' | chapter level | n/a |
| Baez-Muniain | Part II, chapters 'Bundles and Connections' and 'Curvature and the Yang-Mills Equation' (re-read) | chapter level | n/a |
| Schutz, *Geometrical Methods* | §6.14 Connections and gauge theories (re-read) | 219 to 222 | 229 to 232 |
| Carroll, *Spacetime and Geometry* | §4.4 Properties of Einstein's equation | 165 to 171 | 180 to 186 |
| Carroll, *Spacetime and Geometry* | §4.7 The equivalence principle revisited | 177 to 181 | 192 to 196 |
| Wald, *General Relativity* | §3.4 and App. E.1 (re-read) | 47 to 54 | 56 to 62 |

## Topic checklist

- The dictionary table below, completed from your own derivations.
- Kaluza-Klein: metric ansatz $ds^2=g_{\mu\nu}dx^\mu dx^\nu+\phi^2(dy+A_\mu dx^\mu)^2$, reduction of $R_5$ to $R_4-\tfrac14\phi^2F_{\mu\nu}F^{\mu\nu}+\dots$ (use your Kaluza-Klein project).
- Where the gauge field comes from in KK: the Killing vector $\partial_y$ (Module 30) and the circle bundle (Module 34).
- The frame-bundle picture of gravity: $e^a$ as a solder form, $\omega^a{}_b$ as the $\mathfrak{so}(3,1)$ connection, $R^a{}_b$ as its field strength.

## The dictionary (fill in, and keep updating through the module)

| Concept | Electromagnetism ($U(1)$) | Frame-bundle gravity ($SO(3,1)$) | Modules |
| --- | --- | --- | --- |
| Symmetry group | $U(1)$ | local Lorentz group $SO(3,1)$ | 33 |
| Connection (gauge field) | $A$, a one-form | $\omega^a{}_b$, an $\mathfrak{so}(3,1)$-valued one-form | 32, 34 |
| Curvature (field strength) | $F=dA$ | $R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b$ | 28, 32 |
| Gauge transformation | $A\to A+d\lambda$ | $\omega\to\Lambda\,\omega\,\Lambda^{-1}+\Lambda\,d(\Lambda^{-1})$ | 34 |
| Bianchi identity | $dF=0$ | $DR^a{}_b=0$ | 28, 31 |
| Field equation | $d{*F}=4\pi\,{*J}$ | $G_{\mu\nu}=8\pi T_{\mu\nu}$ | 28, 35 |
| Action | $-\frac1{8\pi}\int F\wedge{*F}$ | $\frac1{16\pi}\int R\,\sqrt{-g}\,d^4x$ | 35 |
| Parallel transport | Wilson line $\exp(ie\int A)$ | parallel propagator of $\omega$ (Carroll App. I) | 31, 34 |
| Holonomy around a small loop | proportional to $F$ | the Riemann tensor | 31 |
| Source | current $J$ | stress-energy $T_{\mu\nu}$ | 28, 35 |

Caution: the rows are an analogy with one genuine difference. In gravity the frame $e^a$ (the solder form) ties the internal index to spacetime, and diffeomorphisms add a second kind of gauge freedom; electromagnetism has neither.

## Sessions

### Session 1: fill in the dictionary

**A: read**

- Re-read your cheat sheets for Modules 28, 31, 32, 34.

**B: do**

- Complete every row of the dictionary table below in your own words and symbols.

**Done when:** you can defend each row with a formula.

### Session 2: Kaluza-Klein

**A: read**

- Your Kaluza-Klein project notes; Module 30 (Killing vectors), Module 35 (action).

**B: do**

- Derive the reduced action from the five-dimensional Einstein-Hilbert action; check the Maxwell term and its coefficient.

**Done when:** you can say where charge quantisation comes from in the compact dimension.

### Session 3: the gate

**A: read**

- Gate questions below.

**B: do**

- Answer all, with a cheat sheet; then the projects.

**Done when:** you can answer without panic and know which module to revisit for any gap.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Complete the dictionary table below.
  - Redo Carroll ch. 3 exercise 16 (three-sphere by forms) without looking at your previous solution.
- **Core (complete the module):**
  - Complete the Kaluza-Klein reduction of the Einstein-Hilbert action (from your project).
  - Baez-Muniain: any remaining exercises from Part III ('Semi-Riemannian Geometry', 'Einstein's Equation').
- **Stretch:**
  - Wald ch. 3 problem 7 and Carroll ch. 4 exercise 2 combined: Palatini variation in the frame formulation (first-order gravity).
- **Skip on the first pass:**
  - None.

## Derive from scratch (book closed, once)

1. The dictionary rows 'potential, field strength, Bianchi identity, equation of motion' for $U(1)$ and for the frame bundle.
2. The Kaluza-Klein reduction of the five-dimensional Ricci scalar for the circle ansatz.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. What is the Kaluza-Klein gauge field geometrically?  
   *Answer:* The off-diagonal part of the five-dimensional metric, i.e. the connection one-form of the circle bundle $dy+A$.
2. Which vector field generates the $U(1)$ gauge symmetry in KK?  
   *Answer:* The Killing vector $\partial_y$ of the compact direction.
3. Charge quantisation in KK: why is charge quantised?  
   *Answer:* Momentum along a compact circle of radius $R$ is quantised, $p_y=n/R$, and that momentum is the electric charge.
4. Is the Riemann tensor of the Levi-Civita connection the curvature of a connection on the tangent bundle?  
   *Answer:* Yes: the curvature two-form of the frame bundle connection $\omega$, as in Module 32.

## Pitfalls

- Treating the dictionary as a literal equivalence: gravity is the gauge theory of a *spacetime* symmetry and has the extra structure of the solder form $e^a$.
- KK conventions for $\phi$ and the factor in front of $F^2$: derive, do not recall.
- Skipping the gate because the capstone 'adds nothing': the gate is where the gaps show.

## Gate questions (about understanding, not recall)

1. Prove $d^2=0$ and use it to derive charge conservation (Module 28).
2. State and prove Killing's equation and the conserved quantity (Module 30).
3. Define a connection, torsion and curvature; derive Riemann as a holonomy (Module 31).
4. Derive the spin connection and curvature of $S^2$ by forms (Module 32).
5. Derive $F=dA+A\wedge A$ (Module 34).
6. Derive the Einstein equation from the action (Module 35).
7. Explain the constraint structure of GR in the 3+1 split (Module 36).
8. Explain the Penrose theorem in words and draw the Minkowski conformal diagram (Module 37).

## One-page cheat sheet contents

The dictionary table; KK ansatz and reduced action; the eight gate derivations in one line each.

## Connections to your other guides

Kaluza-Klein project; QFT/QCD track; differential-geometry (Tapp-Tu-O'Neill) track; the Part II gate in Module 23.

Optional next step: [Module 39](39_research_capstone_chaplygin_gas_and_five_dimensions.md), a research capstone that reuses your Kaluza-Klein reduction (with a radion) to test whether the dark sector could be a five-dimensional Chaplygin gas.
