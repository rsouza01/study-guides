# Module 28: Differential forms, the exterior derivative and Maxwell in forms (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §4.1 to 4.6, §4.14 to 4.18 and §5.11 to 5.14  
**Second voice:** Carroll §2.9; Baez-Muniain Part I ('Differential Forms', 'Rewriting Maxwell's Equations'); MTW ch. 3 to 4; Wald App. B.1  
**Time:** 2 weeks (4 to 5 sessions).

## Why this matters

Forms are the antisymmetric tensors that can be integrated. The exterior derivative $d$ needs no metric and no connection, satisfies $d^2=0$, and turns Maxwell's equations into two lines: $dF=0$ and $d{*F}=4\pi{*J}$ (Gaussian units). This module is where physics as geometry becomes visible: charge conservation is $d^2=0$, and the potential $A$ with $F=dA$ is a one-form, which Module 34 will recognise as a connection.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define a $p$-form and the wedge product; write $dx\wedge dy$ evaluated on two vectors.
2. State the three defining properties of $d$ and verify $d^2f=0$.
3. Show that div curl $=0$ and curl grad $=0$ are the same statement $d^2=0$.
4. Write $F=dA$ in components and state which two Maxwell equations follow from $dF=0$.

## Prerequisites

Modules 26 and 27; Part I Module 09 (EM in SR); your EM guide Modules 13 to 16.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §4.1 Definition of volume; §4.2 Notation for antisymmetric tensors | 113 to 117 | 123 to 127 |
| Schutz, *Geometrical Methods* | §4.3 Differential forms; §4.4 Manipulating differential forms | 117 to 120 | 127 to 130 |
| Schutz, *Geometrical Methods* | §4.5 Restriction of forms; §4.6 Fields of forms | 120 to 121 | 130 to 131 |
| Schutz, *Geometrical Methods* | §4.14 The exterior derivative to §4.16 Familiar examples | 134 to 137 | 144 to 147 |
| Schutz, *Geometrical Methods* | §4.17 Integrability conditions; §4.18 Exact forms | 137 to 140 | 147 to 150 |
| Schutz, *Geometrical Methods* | §5.11 Rewriting Maxwell's equations; §5.12 Charge and topology; §5.13 The vector potential; §5.14 Plane waves | 175 to 181 | 185 to 191 |
| Carroll, *Spacetime and Geometry* | §2.9 Differential forms | 84 to 88 | 99 to 103 |
| Wald, *General Relativity* | App. B.1 Differential forms | 428 to 429 | 432 to 433 |
| Baez-Muniain | Part I, chapters 'Differential Forms' and 'Rewriting Maxwell's Equations' | chapter level | n/a |
| MTW | ch. 3 and 4 (the electromagnetic field; electromagnetism and differential forms) | chapter level | n/a |

## Topic checklist

- Antisymmetric tensors, $p$-forms, the wedge product, the dimension $\binom np$ of the space of $p$-forms.
- Restriction (pullback) of forms to submanifolds.
- The exterior derivative: $d$ of a $p$-form is a $(p+1)$-form; linearity; Leibniz rule with sign; $d^2=0$; $d$ commutes with pullback.
- Closed and exact forms; the local exactness theorem (Poincaré lemma): closed implies locally exact.
- Vector calculus translated: gradient, curl, divergence as $d$ on 0-, 1-, 2-forms; the cross product as a wedge plus the dual (Schutz ex. 4.10).
- Maxwell: $F=\tfrac12F_{\mu\nu}dx^\mu\wedge dx^\nu$, $dF=0$, $d{*F}=4\pi{*J}$; conservation of charge from $d^2=0$; the potential $F=dA$ and gauge freedom $A\to A+d\lambda$.

## Sessions

### Session 1: forms as antisymmetric tensors

**A: read**

- Schutz *GM* §4.1 to 4.6, printed pp. 113 to 121 (PDF 123 to 131).

**B: do**

- Schutz *GM* exercises 4.1, 4.5, 4.6, 4.8.
- Skip-test item 1.

**Done when:** you can compute $(dx\wedge dy)(U,V)$ and the components of a wedge product.

### Session 2: the exterior derivative

**A: read**

- Schutz *GM* §4.14 to 4.18, printed pp. 134 to 140 (PDF 144 to 150).
- Carroll §2.9, printed pp. 84 to 88 (PDF 99 to 103).

**B: do**

- Schutz *GM* exercises 4.14, 4.16, then 4.15, 4.17, 4.18.
- Carroll ch. 2, exercise 8.

**Done when:** you can prove $d^2=0$ from equality of mixed partials and read vector identities as $d^2=0$.

### Session 3: Maxwell in forms

**A: read**

- Schutz *GM* §5.11 to 5.14, printed pp. 175 to 181 (PDF 185 to 191).
- Wald §4.3 (Maxwell's equations in GR, pp. 66 to 74) for the curved-space statement.

**B: do**

- Schutz *GM* exercises 5.11, 5.12, 5.14, then 5.10, 5.13, 5.16.
- Wald ch. 4, problems 1 and 2.

**Done when:** you can derive charge conservation from $d^2=0$ and write Maxwell's equations with a metric entering only through the dual.

### Session 4: algebra of forms and the cross product

**A: read**

- Re-read Schutz *GM* §4.2 to 4.4 with the exercises.

**B: do**

- Schutz *GM* exercises 4.2, 4.3, 4.4, 4.7, 4.9, 4.10.
- Carroll ch. 2, exercises 9 and 10.

**Done when:** you know why the cross product exists only in three dimensions (Schutz ex. 4.10).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **4.1** ($B(V,V)=0\Rightarrow$ antisymmetric), **4.5** ($\sigma\wedge\sigma=0$ for a one-form $\sigma$), **4.6** (basis of two-forms), **4.8** (components of a wedge product), **4.14** ($d(f\,dg)=df\wedge dg$), **4.16** (div curl and curl grad vanish), **5.11** (the sourced Maxwell equations), **5.12** (equivalence with the four classical equations), **5.14** (charge conservation by exterior differentiation).
  - Wald ch. 4: **2(a), 2(b)** (the dual of a $p$-form and Maxwell in forms).
- **Core (complete the module):**
  - Schutz *GM*: **4.2, 4.3, 4.4, 4.7, 4.9, 4.10, 4.15, 4.17, 4.18, 5.10, 5.13, 5.16.**
  - Wald ch. 4: **1** (Maxwell's equation implies charge conservation), **2(c)** (duality rotation leaves $T_{ab}$ unchanged).
  - Carroll ch. 2: **8** (Leibniz rule for $d$), **9** (a dual field strength in Euclidean space), **10** (Maxwell in two dimensions).
- **Stretch:**
  - Schutz *GM*: **5.17** (a plane wave has transverse fields), **5.15** (integral theorem for charge).
  - Carroll ch. 2: **11** (the three-form potential in 11 dimensions; read it as a preview of p-brane charges).
- **Skip on the first pass:**
  - Schutz *GM* §4.19 (proof of local exactness): read once, do not reproduce.

## Derive from scratch (book closed, once)

1. $d^2=0$ from equality of mixed partial derivatives.
2. The Leibniz rule $d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^p\alpha\wedge d\beta$.
3. The two Maxwell equations $dF=0$ and $d{*F}=4\pi{*J}$ in components, and their equivalence to the four classical equations.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. What is $d$ of $\omega=x\,dy-y\,dx$ on $\mathbb R^2$?  
   *Answer:* $d\omega=2\,dx\wedge dy$.
2. How many independent components has a two-form in 4 dimensions? A three-form?  
   *Answer:* $6$ and $4$.
3. Evaluate $(dx\wedge dy)(\partial_x+\partial_y,\;\partial_y)$.  
   *Answer:* $1$ (the matrix of $dx,dy$ on the two vectors is $\begin{pmatrix}1&0\\1&1\end{pmatrix}$, determinant $1$).
4. Show that $F=dA$ implies $dF=0$.  
   *Answer:* $dF=d^2A=0$; the two homogeneous Maxwell equations are an identity once the potential exists.
5. Under $A\to A+d\lambda$, how does $F$ change?  
   *Answer:* It does not: $d(A+d\lambda)=dA$.

## Pitfalls

- Normalisation conventions for the wedge product and for $p$-form components differ between books (factors of $1/p!$); check each book's definition before comparing formulas.
- Dropping the sign $(-1)^p$ in the Leibniz rule.
- Using the dual operation without an orientation and a metric; $d$ needs neither, ${*}$ needs both.

## Gate questions (about understanding, not recall)

1. Prove $d^2=0$ and explain why charge conservation follows.
2. Translate div, grad and curl into $d$ in three dimensions.
3. Write Maxwell's equations in forms and explain where the metric enters.

## One-page cheat sheet contents

Wedge product and dimension count; $d$ and its three properties; $d^2=0$; Poincaré lemma; $dF=0$, $d{*F}=4\pi{*J}$; $F=dA$.

## Connections to your other guides

EM guide Modules 13 to 16 (the same equations in components); Module 29 (Stokes); Module 34 ($A$ as a connection); Kaluza-Klein project.
