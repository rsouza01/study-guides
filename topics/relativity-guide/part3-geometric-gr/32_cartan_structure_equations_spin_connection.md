# Module 32: Cartan structure equations, orthonormal frames and the spin connection (Part III)

**Primary text:** Carroll App. J and ch. 3 exercise 16; Wald §3.4 (pp. 47 to 54)  
**Second voice:** Schutz, *Geometrical Methods*, §2.14 and §6.4; MTW ch. 14; Hobson, Efstathiou and Lasenby (chapter on tetrads)  
**Time:** 1.5 weeks (3 to 4 sessions).

## Why this matters

In an **orthonormal frame** the metric is $\eta_{ab}$ everywhere and all the geometry lives in the connection one-forms $\omega^a{}_b$ and the frame $e^a$. The structure equations $de^a+\omega^a{}_b\wedge e^b=0$ and $R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b$ replace the Christoffel-Riemann computation and are usually shorter by an order of magnitude. This is the form in which fermions couple to gravity and in which the gauge-theory analogy of Module 34 becomes literal: $\omega$ is a $\mathfrak{so}(3,1)$ gauge field and $R$ is its field strength.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. State the two Cartan structure equations and the condition $\omega_{ab}=-\omega_{ba}$.
2. Find an orthonormal frame for the unit sphere and compute $\omega^{\hat\phi}{}_{\hat\theta}$.
3. Obtain the curvature two-form of the unit sphere and the scalar curvature $R=2$.
4. Count the components of the spin connection in four dimensions.

## Prerequisites

Modules 28 (forms) and 31 (curvature); Part II Module 14.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Carroll, *Spacetime and Geometry* | App. J Noncoordinate bases (tetrads, spin connection, structure equations) | 483 to 494 | 498 to 509 |
| Wald, *General Relativity* | §3.4 Methods for computing curvature (coordinate and tetrad) | 47 to 54 | 56 to 62 |
| Schutz, *Geometrical Methods* | §2.14 Lie brackets and noncoordinate bases | 43 to 47 | 53 to 57 |
| Schutz, *Geometrical Methods* | §6.4 Components: covariant derivatives of the basis | 205 to 207 | 215 to 217 |
| MTW | ch. 14 (calculation of curvature; Cartan's method) | chapter level | n/a |
| Hobson et al. | the chapter on tetrads and the spin connection (title in your copy) | chapter level | n/a |

Carroll's chapter-3 exercise 16 (the three-sphere via the spin connection) is the principal practice problem. Hobson et al. is optional here: use it only if you want a second derivation.

## Topic checklist

- Orthonormal frame (tetrad) $e^{\hat a}{}_\mu$ and the metric $g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu$.
- Spin connection $\omega^a{}_{b\mu}$, antisymmetric in the pair when indices are lowered with $\eta_{ab}$: $\omega_{ab}=-\omega_{ba}$.
- First structure equation $de^a+\omega^a{}_b\wedge e^b=0$ (torsion free) determines $\omega$ from $e$.
- Second structure equation: curvature two-form $R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b$; components $R^a{}_{b\mu\nu}$ and conversion to the coordinate basis.
- Local Lorentz transformations act as gauge transformations on $e^a$ and $\omega$.
- Wald's two methods in §3.4: coordinate-basis formulas versus tetrad commutator method.

## Sessions

### Session 1: frames and structure equations

**A: read**

- Carroll App. J, printed pp. 483 to 494 (PDF 498 to 509).
- Schutz *GM* §2.14, printed pp. 43 to 47 (PDF 53 to 57).

**B: do**

- Skip-test items 1 and 2.
- Check-up exercises 1 and 2.

**Done when:** you can solve $de^a+\omega^a{}_b\wedge e^b=0$ for $\omega$ on the unit sphere.

### Session 2: curvature from forms

**A: read**

- Wald §3.4, printed pp. 47 to 54 (PDF 56 to 62).

**B: do**

- Carroll ch. 3, exercise 16 (three-sphere: frame, spin connection, curvature).
- Wald ch. 3, problems 7 and 8.

**Done when:** you can compute the Riemann tensor of a diagonal metric both ways and compare the effort.

### Session 3: payoff and cross-check

**A: read**

- Schutz *GM* §6.4, printed pp. 205 to 207 (PDF 215 to 217).

**B: do**

- Wald ch. 6, problem 2 (Ricci tensor of a static spherically symmetric metric by coordinates; compare with the tetrad method of §6.1).
- Schutz *GM* exercise 6.14(b).

**Done when:** you believe, from your own timing, that the frame method is shorter.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Carroll ch. 3: **16(a), 16(b)** (an orthonormal frame on the three-sphere, then the spin connection from $de^a+\omega^a{}_b\wedge e^b=0$).
  - Wald ch. 3: **8** (solve for $\omega_{\mu\nu\rho}$ in terms of commutators of the frame vectors).
  - Schutz *GM*: **6.14(b)** (Riemann in a noncoordinate basis).
- **Core (complete the module):**
  - Carroll ch. 3: **16(c)** (Riemann in the coordinate basis from the curvature two-form).
  - Wald ch. 3: **7(a), 7(b)** (Riemann of $ds^2=\Omega(x,t)(-dt^2+dx^2)$ by coordinates and by tetrads).
- **Stretch:**
  - Wald ch. 6: **2** (static spherically symmetric Ricci tensor by coordinates, to compare with the text's tetrad calculation).
  - MTW ch. 14 exercises (Schwarzschild via forms), at chapter level.
- **Skip on the first pass:**
  - None.

## Derive from scratch (book closed, once)

1. The first structure equation from the torsion-free condition.
2. The second structure equation from $R=d\omega+\omega\wedge\omega$.
3. Riemann of $S^2$ from $e^1=d\theta$, $e^2=\sin\theta\,d\phi$.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Orthonormal frame and spin connection of the unit sphere.  
   *Answer:* $e^1=d\theta$, $e^2=\sin\theta\,d\phi$; $de^2=\cos\theta\,d\theta\wedge d\phi$, so $\omega^2{}_1=\cos\theta\,d\phi$ (and $\omega^1{}_2=-\omega^2{}_1$).
2. Curvature two-form of the unit sphere.  
   *Answer:* $R^2{}_1=d\omega^2{}_1=-\sin\theta\,d\theta\wedge d\phi=-e^1\wedge e^2$, equivalently $R^1{}_2=e^1\wedge e^2$, i.e. $R^1{}_{212}=1$.
3. Scalar curvature of the unit sphere from that.  
   *Answer:* $R=2$.
4. How many independent components does $\omega_{ab\mu}$ have in four dimensions?  
   *Answer:* $6\times4=24$ (six antisymmetric pairs, four directions).

## Pitfalls

- Sign conventions for the structure equations differ between MTW, Carroll and Wald; follow one book per calculation.
- Forgetting that $\omega^a{}_b$ is antisymmetric only when both indices are on the same level (use $\eta_{ab}$).
- Mixing tetrad and coordinate indices in the final answer; convert at the end.

## Gate questions (about understanding, not recall)

1. Derive $\omega$ and $R$ for a given diagonal metric using forms.
2. Explain why $\omega$ is not a tensor but $R$ is.
3. Say how local Lorentz transformations act on $e^a$ and $\omega$.

## One-page cheat sheet contents

Two structure equations; antisymmetry of $\omega_{ab}$; sphere example; conversion to coordinate Riemann.

## Connections to your other guides

Module 31 (connections); Module 34 (gauge connection and field strength); QFT track (Dirac spinors in curved space).
