# Module 36: Hamiltonian GR: the 3+1 (ADM) decomposition and constraints (Part III)

**Primary text:** Wald §10.2 (pp. 252 to 268) and App. E.2 (pp. 459 to 469)  
**Second voice:** Carroll App. D (hypersurfaces, pp. 443 to 452); MTW ch. 21; Baez-Muniain Part III ('The ADM Formalism')  
**Time:** 2 weeks (4 to 5 sessions). Orientation, not mastery: the aim is to see GR as constrained dynamics.

## Why this matters

To treat GR as an *evolution* problem one slices spacetime into spacelike hypersurfaces with intrinsic metric $h_{ab}$ and extrinsic curvature $K_{ab}$. Einstein's equations then split into **constraints** (four equations on each slice, no time derivatives of the data) and **evolution equations**. The **Hamiltonian** form, with $h_{ab}$ and its conjugate momentum, shows that gravity has two physical degrees of freedom per point and that its Hamiltonian is a sum of constraints plus a boundary term, the ADM energy. This is the route to numerical relativity and to canonical quantum gravity.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define the lapse, the shift, the intrinsic metric $h_{ab}$ and the extrinsic curvature $K_{ab}=\tfrac12\mathcal L_nh_{ab}$.
2. State the Hamiltonian and momentum constraints in vacuum.
3. Count the degrees of freedom: why two per point?
4. State the Gauss-Codazzi relations.

## Prerequisites

Modules 29, 31, 32 and 35; Part II Modules 16 and 22.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Wald, *General Relativity* | §10.2 Initial value formulation of general relativity | 252 to 268 | 258 to 274 |
| Wald, *General Relativity* | §10.1 Initial value formulation for particles and fields (context) | 244 to 252 | 250 to 258 |
| Wald, *General Relativity* | App. E.2 Hamiltonian formulation | 459 to 469 | 463 to 473 |
| Carroll, *Spacetime and Geometry* | App. D Hypersurfaces (induced metric, extrinsic curvature, Gauss-Codazzi) | 443 to 452 | 458 to 467 |
| MTW | ch. 21 (variational principle and initial-value data; the ADM split) | chapter level | n/a |
| Baez-Muniain | Part III, chapter 'The ADM Formalism' | chapter level | n/a |

## Topic checklist

- Foliation by spacelike hypersurfaces; unit normal $n^a$; induced metric $h_{ab}=g_{ab}+n_an_b$; extrinsic curvature $K_{ab}=h_a{}^c\nabla_cn_b$ (symmetric).
- Lapse and shift: $ds^2=-N^2dt^2+h_{ij}(dx^i+N^idt)(dx^j+N^jdt)$.
- Gauss-Codazzi relations connecting the 4D Riemann tensor to the 3D curvature and $K_{ab}$.
- Constraints: Hamiltonian constraint ($R^{(3)}+K^2-K_{ab}K^{ab}=16\pi\rho$) and three momentum constraints; evolution equations.
- Initial-value problem: data $(\Sigma,h_{ab},K_{ab})$ satisfying constraints; well-posedness (global hyperbolicity, Module 37).
- Hamiltonian formulation: canonical momentum $\pi^{ab}$, Hamiltonian as sum of constraints with $N$ and $N^i$ as Lagrange multipliers; ADM energy from a boundary term.
- Function counting: $12-2\times4=4$ phase-space dimensions per point, that is two degrees of freedom.

## Sessions

### Session 1: slicing and extrinsic curvature

**A: read**

- Carroll App. D, printed pp. 443 to 452 (PDF 458 to 467).
- Wald §10.2 first pages, printed pp. 252 to 258 (PDF 258 to 264).

**B: do**

- Wald ch. 10, problem 3 ($h_a{}^c\nabla_cn_b=\tfrac12\mathcal L_nh_{ab}$ for a hypersurface-orthogonal unit normal).
- Check-up exercises 1 and 3.

**Done when:** you can define $K_{ab}$ and show it equals $\tfrac12\mathcal L_nh_{ab}$.

### Session 2: Gauss-Codazzi and constraints

**A: read**

- Wald §10.2, printed pp. 258 to 268 (PDF 264 to 274).

**B: do**

- Wald ch. 10, problems 4 and 5 (the Gauss-Codazzi relation (10.2.24); $G_{ab}n^b$ has no second time derivatives).

**Done when:** you can show why the momentum and Hamiltonian constraints contain no second time derivatives.

### Session 3: Hamiltonian form

**A: read**

- Wald App. E.2, printed pp. 459 to 469 (PDF 463 to 473).

**B: do**

- Wald ch. 10, problem 6 (function counting for the electromagnetic and gravitational fields).
- Wald ch. 10, problem 2 (Maxwell initial-value formulation).

**Done when:** you can reproduce the count 'two degrees of freedom per point' from the constraints.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Wald ch. 10: **3** (show $h_a{}^c\nabla_cn_b=\tfrac12\mathcal L_nh_{ab}$ for a hypersurface-orthogonal unit normal), **4** (derive the Gauss-Codazzi relation (10.2.24)), **5** (the components $G_{ab}n^b$ contain no second time derivatives).
- **Core (complete the module):**
  - Wald ch. 10: **2** (Maxwell's equations as an initial-value problem: constraints $D_aE^a=4\pi\rho$, $D_aB^a=0$ and a well-posed evolution), **6** (function counting, concluding that the electromagnetic field has two degrees of freedom per point, and then gravity).
- **Stretch:**
  - Wald ch. 11: **1** and **2** (gauge conditions and asymptotically flat initial-data sets; read the printed statements).
- **Skip on the first pass:**
  - Wald ch. 10: **1** (a Sobolev-type inequality for functions on a cone domain): functional analysis, not needed for the geometry.

## Derive from scratch (book closed, once)

1. The Hamiltonian constraint from $G_{ab}n^an^b=8\pi\rho$ and the Gauss-Codazzi relation.
2. The statement $K_{ab}=\tfrac12\mathcal L_nh_{ab}$.
3. The degree-of-freedom count: $6$ components of $h_{ij}$ and $6$ of $\pi^{ij}$, minus $4$ constraints, minus $4$ gauge: $4$ phase-space dimensions.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Count the metric components in the 3+1 split.  
   *Answer:* $10=1\ (N)+3\ (N^i)+6\ (h_{ij})$.
2. How many constraints does vacuum GR have on each slice?  
   *Answer:* $4$: one Hamiltonian and three momentum constraints.
3. How many degrees of freedom per point in vacuum GR?  
   *Answer:* $2$ (phase space $12$, minus $4$ constraints and $4$ gauge conditions: $4$ phase-space dimensions).
4. Vacuum Hamiltonian constraint in terms of $K_{ab}$.  
   *Answer:* $R^{(3)}+K^2-K_{ab}K^{ab}=0$.
5. What is $K_{ab}$ for a static slice $t=\text{const}$ of a static spacetime?  
   *Answer:* Zero (the slice is momentarily static: $\partial_th_{ij}=0$ and $N^i=0$).

## Pitfalls

- Sign conventions of $K_{ab}$ (Wald, MTW and Carroll differ); fix one.
- Treating lapse and shift as dynamical variables: they are Lagrange multipliers.
- Confusing the four-dimensional connection on a slice with the intrinsic connection $D_a$ of $h_{ab}$.

## Gate questions (about understanding, not recall)

1. Write the 3+1 metric and name each piece.
2. Derive (or at least state with the origin of each term) the constraints.
3. Count degrees of freedom and explain what the counting shows.

## One-page cheat sheet contents

Lapse, shift, $h_{ab}$, $K_{ab}$; Gauss-Codazzi; constraints; evolution; DOF count; ADM energy.

## Connections to your other guides

NICER/TOV guides (Hamiltonian constraint in a static slice gives the TOV mass function); Module 35; Module 37 (global hyperbolicity ensures the slicing exists).
