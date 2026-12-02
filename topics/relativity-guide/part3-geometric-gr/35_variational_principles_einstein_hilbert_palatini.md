# Module 35: Variational principles: Einstein-Hilbert, Palatini and matter couplings (Part III)

**Primary text:** Carroll §4.3 (pp. 159 to 165) and ch. 4 exercises; Wald App. E.1 (pp. 450 to 459)  
**Second voice:** MTW ch. 21; Baez-Muniain Part III ('Lagrangians for General Relativity'); Hobson et al. (the variational chapter)  
**Time:** 1.5 weeks (3 to 4 sessions).

## Why this matters

Einstein's equation is the Euler-Lagrange equation of the **Einstein-Hilbert action** $S=\frac1{16\pi G}\int R\sqrt{-g}\,d^4x$ plus a matter action; the stress-energy tensor is defined by $T_{\mu\nu}=-\frac2{\sqrt{-g}}\,\delta S_m/\delta g^{\mu\nu}$. The action formulation explains why $\nabla_\mu T^{\mu\nu}=0$ (diffeomorphism invariance) and prepares the Hamiltonian version of Module 36. The **Palatini** variation, in which metric and connection are independent, shows that metric compatibility is a result, which is the bridge to the first-order and gauge-theory formulations.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Compute $\delta\sqrt{-g}$ and $\delta R_{\mu\nu}$ in terms of $\delta g^{\mu\nu}$ and $\nabla\delta\Gamma$.
2. Derive the vacuum Einstein equation from the Einstein-Hilbert action.
3. Define $T_{\mu\nu}$ from the matter action and compute it for a scalar field.
4. Say why a boundary term is needed.

## Prerequisites

Modules 31 and 34; Part II Module 16.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Carroll, *Spacetime and Geometry* | §4.3 Lagrangian formulation | 159 to 165 | 174 to 180 |
| Carroll, *Spacetime and Geometry* | §4.1 to 4.2 (physics in curved spacetime; Einstein's equation), revisited | 151 to 159 | 166 to 174 |
| Wald, *General Relativity* | App. E.1 Lagrangian formulation of Einstein's equation | 450 to 459 | 454 to 463 |
| MTW | ch. 21 (variational principle and initial-value data), the variational part | chapter level | n/a |
| Baez-Muniain | Part III, chapter 'Lagrangians for General Relativity' | chapter level | n/a |
| Hobson et al. | the chapter titled 'A variational approach to general relativity' | chapter level | n/a |

## Topic checklist

- Variation of $\sqrt{-g}$: $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$.
- Variation of the Ricci tensor and the Palatini identity $\delta R_{\mu\nu}=\nabla_\rho\delta\Gamma^\rho{}_{\mu\nu}-\nabla_\nu\delta\Gamma^\rho{}_{\rho\mu}$; total-derivative terms.
- Einstein-Hilbert action, field equation, and the role of the Gibbons-Hawking-York boundary term.
- Matter coupling and the definition of $T_{\mu\nu}$; conservation from diffeomorphism invariance.
- Palatini formalism: independent connection; the field equation for the connection implies the Christoffel connection.
- Wald App. E.1: the action and its variation with the boundary treated carefully.

## Sessions

### Session 1: the action and its variation

**A: read**

- Carroll §4.3, printed pp. 159 to 165 (PDF 174 to 180).

**B: do**

- Check-up exercises 1 and 2.
- Re-derive Einstein's vacuum equation line by line.

**Done when:** you can derive $G_{\mu\nu}=0$ from $\delta(R\sqrt{-g})$ and say where the total derivative goes.

### Session 2: matter and stress-energy

**A: read**

- Carroll ch. 4 exercises 1 and 3 (the sources).

**B: do**

- Carroll ch. 4, exercise 1(a), 3.

**Done when:** you can derive $T_{\mu\nu}$ for electromagnetism by metric variation.

### Session 3: Palatini

**A: read**

- Carroll ch. 4, exercise 2 (statement and hint).
- Wald App. E.1, printed pp. 450 to 459 (PDF 454 to 463).

**B: do**

- Carroll ch. 4, exercise 2.

**Done when:** you can show that varying with respect to an independent torsion-free connection forces the Christoffel connection.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Carroll ch. 4: **1(a)** (the electromagnetic energy-momentum tensor from the Lagrangian by metric variation), **3** (conservation of $T^{\mu\nu}$ for dust implies the geodesic equation).
- **Core (complete the module):**
  - Carroll ch. 4: **1(b)** (a $R\,F^2$-type term and its effect on Maxwell and Einstein equations), **2** (the Palatini formalism: the connection is Levi-Civita), **6** (a Killing vector as a Maxwell potential).
- **Stretch:**
  - Carroll ch. 4: **4** (energy conditions for scalar and Maxwell fields), **5** (no static dust solution via the Raychaudhuri equation; revisit in Module 37).
- **Skip on the first pass:**
  - None.

## Derive from scratch (book closed, once)

1. $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$.
2. $\delta R_{\mu\nu}$ as a divergence (Palatini identity).
3. The vacuum equations $G_{\mu\nu}=0$ from $S_{EH}$.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Write the Einstein-Hilbert action and the resulting equation with matter.  
   *Answer:* $S=\frac1{16\pi G}\int R\sqrt{-g}\,d^4x+S_m$ gives $G_{\mu\nu}=8\pi G\,T_{\mu\nu}$ with $T_{\mu\nu}=-\frac2{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}}$.
2. Why does $\delta R_{\mu\nu}$ not contribute to the field equation?  
   *Answer:* It is a total divergence, and $g^{\mu\nu}\delta R_{\mu\nu}\sqrt{-g}$ becomes a boundary term.
3. Stress-energy tensor of $\mathcal L=-\tfrac12(\partial\phi)^2-V(\phi)$.  
   *Answer:* $T_{\mu\nu}=\partial_\mu\phi\,\partial_\nu\phi-g_{\mu\nu}\big[\tfrac12(\partial\phi)^2+V\big]$.
4. Why do we need a boundary term in the action?  
   *Answer:* $\delta R$ contains second derivatives of $\delta g$; integrating them by parts leaves a boundary term, which the Gibbons-Hawking-York term cancels.

## Pitfalls

- Sign conventions of $T_{\mu\nu}$ versus $\delta S_m/\delta g^{\mu\nu}$ versus $\delta S_m/\delta g_{\mu\nu}$: one minus sign.
- Applying Stokes to $\nabla_\mu V^\mu$ with a non-metric connection (the Palatini exercise hint).
- Forgetting the factor $\sqrt{-g}$ when varying.

## Gate questions (about understanding, not recall)

1. Derive the Einstein equation from the action.
2. Define the stress-energy tensor from the matter action and prove it is conserved on shell.
3. Explain the Palatini variation and its conclusion.

## One-page cheat sheet contents

$S_{EH}$; $\delta\sqrt{-g}$; $\delta R_{\mu\nu}$; $T_{\mu\nu}$ definition; boundary term; Palatini result.

## Connections to your other guides

Part II Module 16; Module 36 (the Hamiltonian version); Module 34 (first-order formulations); QFT track (Hilbert action as an effective action).
