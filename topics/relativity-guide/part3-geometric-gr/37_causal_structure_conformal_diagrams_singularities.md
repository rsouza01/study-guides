# Module 37: Causal structure, conformal diagrams and singularity theorems (orientation) (Part III)

**Primary text:** Wald ch. 8 (pp. 188 to 210) and ch. 9 (pp. 211 to 242); Carroll §2.7, §5.3 and App. F, H  
**Second voice:** Wald App. A (topological spaces); Carroll §6.2 (event horizons); MTW (singularities and global methods)  
**Time:** 2 weeks (4 to 5 sessions). This is an orientation module: a first tour of the global methods behind the singularity theorems and black-hole thermodynamics, not a research-level treatment.

## Why this matters

Everything so far was local: charts, tensors, curvature. Global questions (can a spacetime be evolved from data? is there a first singularity? what is a black hole?) need the **causal structure**: the sets $I^\pm(p)$ and $J^\pm(p)$, causality conditions, **domains of dependence** and **global hyperbolicity**. The **Raychaudhuri equation** and the notion of **conjugate points** are the engine of the Penrose and Hawking singularity theorems. **Conformal diagrams** (Carroll App. H) are the working picture of all of it.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define $I^+(p)$, $J^+(p)$ and say what they are in Minkowski spacetime.
2. Draw the conformal diagram of Minkowski space and mark $i^0$, $i^\pm$, $\mathscr I^\pm$.
3. State the Raychaudhuri equation for a timelike congruence and say why it forces focusing for $R_{ab}u^au^b\ge0$.
4. Define globally hyperbolic and give an example that is not.

## Prerequisites

Modules 27, 31 and 36; Part II Module 21 (black holes).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Carroll, *Spacetime and Geometry* | §2.7 Causality | 78 to 82 | 93 to 97 |
| Carroll, *Spacetime and Geometry* | App. H Conformal diagrams | 471 to 478 | 486 to 493 |
| Carroll, *Spacetime and Geometry* | App. F Geodesic congruences (Raychaudhuri) | 459 to 466 | 474 to 481 |
| Carroll, *Spacetime and Geometry* | §5.3 Singularities | 204 to 205 | 219 to 220 |
| Carroll, *Spacetime and Geometry* | §6.2 Event horizons | 239 to 244 | 254 to 259 |
| Wald, *General Relativity* | §8.1 Futures and pasts: basic definitions and results | 189 to 195 | 196 to 201 |
| Wald, *General Relativity* | §8.2 Causality conditions | 195 to 200 | 201 to 206 |
| Wald, *General Relativity* | §8.3 Domains of dependence; global hyperbolicity | 200 to 210 | 206 to 216 |
| Wald, *General Relativity* | §9.1 What is a singularity? | 212 to 216 | 218 to 222 |
| Wald, *General Relativity* | §9.2 Timelike and null geodesic congruences | 216 to 223 | 222 to 229 |
| Wald, *General Relativity* | §9.3 Conjugate points; §9.4 Existence of maximum length curves | 223 to 237 | 229 to 243 |
| Wald, *General Relativity* | §9.5 Singularity theorems | 237 to 242 | 243 to 248 |
| Wald, *General Relativity* | App. A Topological spaces | 423 to 427 | 427 to 431 |
| MTW | the chapter on singularities and global methods, as a survey (look it up in your copy's contents) | chapter level | n/a |

Bare-minimum path for this module: Carroll §2.7, App. H and App. F; Wald §8.1 and §9.1; statements (not proofs) of the theorems in Wald §9.5. The rest is the stretch tier.

## Topic checklist

- Chronological and causal futures and pasts $I^\pm$, $J^\pm$; achronal sets; causal curves.
- Causality conditions: chronology, strong causality; why causal pathologies (closed timelike curves) matter.
- Domain of dependence $D^\pm(S)$, Cauchy surfaces and horizons, global hyperbolicity and the initial-value problem.
- Conformal compactification and conformal (Penrose) diagrams of Minkowski, Schwarzschild, de Sitter.
- Geodesic congruences: expansion, shear, twist; Raychaudhuri equation.
- Conjugate points and focusing; statement of the Penrose and Hawking-Penrose theorems, with the physical meaning of the hypotheses.
- What 'singularity' means: geodesic incompleteness, not a curvature blow-up.

## Sessions

### Session 1: causal structure and conformal diagrams

**A: read**

- Carroll §2.7, printed pp. 78 to 82 (PDF 93 to 97).
- Carroll App. H, printed pp. 471 to 478 (PDF 486 to 493).

**B: do**

- Skip-test items 1 and 2.
- Check-up exercise 2.

**Done when:** you can draw the conformal diagram of Minkowski space from the map $t\pm r=\tan\frac{T\pm R}2$.

### Session 2: Wald §8

**A: read**

- Wald §8.1 to 8.3, printed pp. 189 to 210 (PDF 196 to 216).

**B: do**

- Wald ch. 8, problems 1, 2, 5.

**Done when:** you can prove the elementary identities for $I^+$ and $J^+$ and state what global hyperbolicity buys.

### Session 3: Raychaudhuri and conjugate points

**A: read**

- Carroll App. F, printed pp. 459 to 466 (PDF 474 to 481).
- Wald §9.2 to 9.3, printed pp. 216 to 233 (PDF 222 to 239); read for statements.

**B: do**

- Check-up exercise 4.
- Carroll ch. 4, exercise 5 (no static dust solution), if not already done.

**Done when:** you can derive focusing from Raychaudhuri and the null/timelike energy condition.

### Session 4: singularities

**A: read**

- Wald §9.1 and §9.5, printed pp. 212 to 216 and 237 to 242 (PDF 218 to 222 and 243 to 248).

**B: do**

- Wald ch. 9, problems 1 and 2 (the Misner torus).

**Done when:** you can state the Penrose singularity theorem and say what each hypothesis does.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Wald ch. 8: **1** ($I^+[I^+(S)]=I^+(S)$ and closure statement), **2** ($J^+(S)\subset\overline{I^+(S)}$ and $I^+(S)=\mathrm{int}\,J^+(S)$), **5** (a formula for the Cauchy horizon $H^+(S)$ of a closed achronal set; read the printed formula).
  - Wald ch. 9: **1** (timelike Killing field and bounded acceleration), **2** (the Misner torus: a compact manifold with a smooth metric that is geodesically incomplete).
- **Core (complete the module):**
  - Wald ch. 8: **3** (prove Lemma 8.3.3), **4** (a statement relating $D^+(C)$ to $J^+$ for a closed subset $C$ of a Cauchy surface; read the printed statement), **8** ($J^+(C)$ is closed for a closed, possibly noncompact, $C$ in a Cauchy surface; and a closed achronal set in Minkowski spacetime whose $J^+$ is not closed).
  - Carroll ch. 4: **5** (no static solution with zero pressure and positive energy density, via Raychaudhuri).
- **Stretch:**
  - Wald ch. 8: **6** (prove Proposition 8.3.6), **7** (prove Theorem 8.3.11).
  - Wald ch. 9: **3** (remove the strong-causality hypothesis in Theorem 9.5.2).
- **Skip on the first pass:**
  - Proofs in Wald §9.4 (existence of maximum-length curves): read the statements.

## Derive from scratch (book closed, once)

1. Raychaudhuri's equation for a timelike geodesic congruence.
2. The conformal map taking Minkowski space to the Einstein static universe (2D case).
3. The qualitative argument of the Penrose theorem (trapped surface, focusing, incompleteness).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. What are $I^+(p)$ and $J^+(p)$ in Minkowski spacetime?  
   *Answer:* $I^+(p)$ is the open interior of the future light cone; $J^+(p)$ is the closed cone (interior plus null cone).
2. Conformal map of 2D Minkowski space.  
   *Answer:* $t\pm r=\tan\frac{T\pm R}2$ with $|T\pm R|<\pi$; the metric becomes $\Omega^{-2}$ times a finite diamond.
3. Which of Minkowski, de Sitter, anti-de Sitter is not globally hyperbolic?  
   *Answer:* Anti-de Sitter: timelike infinity is at finite conformal distance, so boundary conditions are needed.
4. Raychaudhuri's equation for a timelike congruence in four dimensions.  
   *Answer:* $d\theta/d\tau=-\tfrac13\theta^2-\sigma_{ab}\sigma^{ab}+\omega_{ab}\omega^{ab}-R_{ab}u^au^b$.
5. Why does $R_{ab}u^au^b\ge0$ lead to focusing for a twist-free congruence?  
   *Answer:* All terms on the right are then nonpositive, so $\theta$ decreases and a congruence with negative initial $\theta$ reaches $\theta\to-\infty$ in finite proper time.

## Pitfalls

- Identifying 'singularity' with 'curvature blows up': the theorems prove incompleteness, not what the curvature does.
- Using $I^+$ and $J^+$ interchangeably: $I^+$ is open, $J^+$ need not be closed in general.
- Skipping the topology: Wald's ch. 8 proofs use Hausdorff, compactness and closure; keep App. A at hand.

## Gate questions (about understanding, not recall)

1. Define the objects of causal structure and draw the Minkowski diagram.
2. State Raychaudhuri's equation and one consequence.
3. State the Penrose theorem in words and say which hypothesis can fail.

## One-page cheat sheet contents

$I^\pm$, $J^\pm$, $D^\pm$; global hyperbolicity; Minkowski diagram; Raychaudhuri; Penrose theorem in words.

## Connections to your other guides

Part II Module 21 (black holes, horizons); Module 36 (initial value problem); Module 35 (energy conditions).
