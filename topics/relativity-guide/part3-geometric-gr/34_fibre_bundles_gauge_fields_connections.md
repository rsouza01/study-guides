# Module 34: Fibre bundles and gauge fields as connections (Part III)

**Primary text:** Baez-Muniain, *Gauge Fields, Knots and Gravity*, Part II ('Bundles and Connections', 'Curvature and the Yang-Mills Equation')  
**Second voice:** Schutz, *Geometrical Methods*, §2.9 to 2.11, §5.10 and §6.14 (pp. 35 to 42, 174 to 175, 219 to 222)  
**Time:** 2 weeks (4 to 5 sessions). The second hinge of Part III: gauge theory as geometry.

## Why this matters

This is the centre of the modern picture. A **fibre bundle** is a space that looks locally like a product but may twist globally. A **connection** on a bundle is a rule for parallel transport; its **curvature** is the field strength. For electromagnetism the bundle is a $U(1)$ bundle, the connection is the potential $A$, and the curvature is $F=dA$ (Module 28). For gravity in the frame picture of Module 32 the bundle is the frame bundle and the connection is $\omega$. Yang-Mills and general relativity are then two instances of one construction.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define a fibre bundle and a section; give the trivial bundle and the Möbius band.
2. Write the covariant derivative of a charged field $D_\mu\psi=(\partial_\mu-ieA_\mu)\psi$ and the gauge transformation that keeps it covariant.
3. State $F=dA+A\wedge A$ and say what each term is.
4. Explain how the tangent bundle $TM$ is a vector bundle over $M$.

## Prerequisites

Modules 28, 31, 32 and 33.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §2.9 Fiber bundles; §2.10 Examples of fiber bundles; §2.11 A deeper look | 35 to 42 | 45 to 52 |
| Schutz, *Geometrical Methods* | §5.10 Fiber bundle structure of the Hamiltonian equations | 174 to 175 | 184 to 185 |
| Schutz, *Geometrical Methods* | §6.14 Connections and gauge theories: the example of electromagnetism | 219 to 222 | 229 to 232 |
| Baez-Muniain | Part II, chapter 'Symmetry' (review of Lie groups; see Module 33) | chapter level | n/a |
| Baez-Muniain | Part II, chapter 'Bundles and Connections' (principal and vector bundles, connections, parallel transport) | chapter level | n/a |
| Baez-Muniain | Part II, chapter 'Curvature and the Yang-Mills Equation' | chapter level | n/a |
| Carroll, *Spacetime and Geometry* | App. I The parallel propagator (holonomy and Wilson lines) | 479 to 482 | 494 to 497 |

I have not been able to pin Baez-Muniain page numbers or exercise numbers because the book is not among the uploaded files. Chapter titles are from the book's table of contents; use the chapter-end exercises in the order given and tell me which edition and numbering you have, and I will pin them.

## Topic checklist

- Bundle, fibre, base, projection, section; trivial and nontrivial examples: Möbius band, $TM$, $T^*M$, Hopf fibration $S^3\to S^2$.
- Vector bundles and principal $G$-bundles; associated bundles; gauge transformations as bundle automorphisms.
- Connection as a rule for parallel transport; local form as a $\mathfrak g$-valued one-form $A$; covariant derivative $D=d+A$.
- Transformation of $A$ under a change of gauge $g$: $A\to gAg^{-1}+g\,d(g^{-1})$.
- Curvature $F=dA+A\wedge A$; Bianchi identity $DF=0$; Yang-Mills equation $D{*F}={*J}$.
- Holonomy and Wilson loops; Riemann curvature as the case of the frame bundle; charge quantisation from the topology of the bundle ($U(1)$: Chern number).
- Dictionary: gauge potential $\leftrightarrow$ connection; field strength $\leftrightarrow$ curvature; gauge transformation $\leftrightarrow$ change of local section.

## Sessions

### Session 1: bundles

**A: read**

- Schutz *GM* §2.9 to 2.11, printed pp. 35 to 42 (PDF 45 to 52).
- Baez-Muniain, 'Bundles and Connections', first half (bundles, sections).

**B: do**

- Skip-test items 1 and 4.
- Draw the Möbius band as a bundle over $S^1$ with fibre $[-1,1]$.

**Done when:** you can say what a section is and why the Möbius band has no nonvanishing section.

### Session 2: connections

**A: read**

- Baez-Muniain, 'Bundles and Connections', second half (connections, parallel transport).
- Schutz *GM* §6.14, printed pp. 219 to 222 (PDF 229 to 232).

**B: do**

- Schutz *GM* exercise 6.25 (gauge transformation of $D_\mu$, check of (6.46)).
- Check-up exercises 1 and 2 below.

**Done when:** you can derive $D_\mu\psi$ covariance under $\psi\to e^{i\alpha}\psi$, $A\to A+d\alpha/e$.

### Session 3: curvature and Yang-Mills

**A: read**

- Baez-Muniain, 'Curvature and the Yang-Mills Equation'.

**B: do**

- Derive $F=dA+A\wedge A$ from the commutator of covariant derivatives (see Derive-from-scratch).

**Done when:** you can state the Bianchi identity and the Yang-Mills equation and say how each reduces for $U(1)$.

### Session 4: the dictionary with gravity

**A: read**

- Re-read Module 32 (spin connection) and Carroll App. I (parallel propagator).

**B: do**

- Fill in the dictionary table in Module 38 for the rows you can already do.

**Done when:** you can say which part of the Riemann computation of Module 32 is the Yang-Mills field strength for $G=SO(3,1)$.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **6.25(a)** ($D_\mu\psi$ transforms covariantly under a gauge transformation), **6.25(b)** (verify the displayed gauge-invariance equation (6.46)).
  - Baez-Muniain: the first exercise set in each of the two chapters named above (chapter level; see the note).
- **Core (complete the module):**
  - Baez-Muniain: the remaining exercises of 'Bundles and Connections' and 'Curvature and the Yang-Mills Equation', in book order.
  - Carroll ch. 3: **7** (holonomy around a loop; revisit with the gauge-theory eye).
- **Stretch:**
  - Baez-Muniain: the chapter 'Chern-Simons Theory', as an excursion once the bundle language is fluent.
- **Skip on the first pass:**
  - Knot-theory chapters of Baez-Muniain (not needed for the geometry of GR).

## Derive from scratch (book closed, once)

1. $F=dA+A\wedge A$ as $[D_\mu,D_\nu]$.
2. The transformation law of $A$ under $\psi\to g\psi$.
3. Charge quantisation $\oint_{S^2}F=2\pi n$ for a $U(1)$ bundle over $S^2$ (Dirac monopole), at the level of the transition function.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Under $\psi\to e^{i\alpha}\psi$, how must $A_\mu$ transform in $D_\mu=\partial_\mu-ieA_\mu$?  
   *Answer:* $A_\mu\to A_\mu+\frac1e\partial_\mu\alpha$.
2. Is $F=dA$ gauge invariant in the abelian case?  
   *Answer:* Yes: $d(A+d\lambda)=dA$.
3. Why does the nonabelian $F$ have the extra term $A\wedge A$?  
   *Answer:* The components of $A$ do not commute; $[D_\mu,D_\nu]$ contains $[A_\mu,A_\nu]$.
4. Give a nontrivial bundle with base $S^2$ and fibre $S^1$.  
   *Answer:* The Hopf fibration $S^3\to S^2$ (the $U(1)$ bundle of Chern number one).
5. What does the holonomy of $D$ around a small loop measure?  
   *Answer:* The curvature $F$ times the area of the loop, to lowest order.

## Pitfalls

- Conventions for $D$: $d-ieA$ versus $d+ieA$ versus $d+A$ with $A$ anti-Hermitian; fix one and keep it.
- Confusing a connection on the tangent bundle with a gauge connection on an internal bundle: the same mathematics, different bundles.
- Treating the gauge potential as a vector field; it is a one-form valued in the Lie algebra.

## Gate questions (about understanding, not recall)

1. Define a connection on a bundle and show how gauge transformations act on it.
2. Derive the field strength as curvature and state the Bianchi identity.
3. Explain, in your own words, why electromagnetism is a $U(1)$ gauge theory and gravity the gauge theory of the frame bundle.

## One-page cheat sheet contents

Bundle, section, connection, $D$, $F$, gauge law; Yang-Mills and Bianchi; the dictionary row by row.

## Connections to your other guides

Module 28 ($F=dA$), Module 32 (spin connection), Module 33 (the gauge group); QFT/QCD track; Kaluza-Klein project (the gauge field as a connection on the circle bundle).
