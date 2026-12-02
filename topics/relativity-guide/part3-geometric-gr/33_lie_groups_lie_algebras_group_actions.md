# Module 33: Lie groups, Lie algebras and group actions (Part III)

**Primary text:** Schutz, *Geometrical Methods*, §3.14 to 3.18 (pp. 92 to 112) and §5.19 to 5.23 (pp. 186 to 199)  
**Second voice:** Baez-Muniain Part II ('Symmetry'); Carroll §3.9 (maximally symmetric spaces)  
**Time:** 2 weeks (4 to 5 sessions).

## Why this matters

A Lie group is a manifold that is also a group; its tangent space at the identity carries the **Lie algebra**, and every Lie algebra is the algebra of left-invariant vector fields (Module 30's bracket). The Killing vectors of a symmetric spacetime generate a group, the rotation group gives angular momentum and spherical harmonics, and Schutz closes the chapter with the cosmological principle: homogeneous and isotropic three-spaces are fixed by their Killing algebra. This is the module that connects your QFT/QCD track to geometry.

## Skip-test (30 to 40 minutes; a cheat sheet is fine)

If you can do all of these with understanding, skim the module and go to the gate questions.

1. Define a Lie group and its Lie algebra; compute the bracket for $\mathfrak{so}(3)$ and $\mathfrak{su}(2)$.
2. State the dimension of $SO(n)$, $U(n)$, $SU(n)$ and $GL(n,\mathbb R)$.
3. State the relation between $SU(2)$ and $SO(3)$.
4. Define a homogeneous and an isotropic space and say how many Killing vectors a maximally symmetric 3-space has.

## Prerequisites

Modules 26 and 30.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *Geometrical Methods* | §3.14 Abstract Lie groups | 92 to 95 | 102 to 105 |
| Schutz, *Geometrical Methods* | §3.15 Examples of Lie groups | 95 to 101 | 105 to 111 |
| Schutz, *Geometrical Methods* | §3.16 Lie algebras and their groups | 101 to 105 | 111 to 115 |
| Schutz, *Geometrical Methods* | §3.17 Realizations and representations | 105 to 108 | 115 to 118 |
| Schutz, *Geometrical Methods* | §3.18 Spherical symmetry, spherical harmonics and representations of the rotation group | 108 to 112 | 118 to 122 |
| Schutz, *Geometrical Methods* | §5.19 The cosmological principle to §5.23 Open, closed and flat universes | 186 to 199 | 196 to 209 |
| Carroll, *Spacetime and Geometry* | §3.9 Maximally symmetric spaces | 139 to 144 | 154 to 159 |
| Baez-Muniain | Part II, chapter 'Symmetry' (groups, representations) | chapter level | n/a |

## Topic checklist

- Lie group, left and right translation, left-invariant vector fields; the Lie algebra $T_eG$ with the bracket.
- One-parameter subgroups and the exponential map; $\exp(A)$ for matrices.
- The classical groups: $GL(n)$, $O(n)$, $SO(n)$, $U(n)$, $SU(n)$; dimensions and Lie algebras ($\mathfrak{so}(n)$ antisymmetric, $\mathfrak{su}(n)$ anti-Hermitian traceless).
- $SU(2)\to SO(3)$ is a 2-to-1 homomorphism (double cover).
- Structure constants; the adjoint action $\mathrm{Ad}_g$ and $\mathrm{Ad}_{\exp(sX)}=\exp(s\,\mathrm{ad}_X)$.
- Realizations (a group acting on a manifold) and representations; spherical harmonics as representations of $SO(3)$.
- Maximal symmetry: $n(n+1)/2$ Killing vectors; homogeneous and isotropic three-spaces: $K>0,0,<0$; Robertson-Walker metrics from symmetry.

## Sessions

### Session 1: Lie groups and examples

**A: read**

- Schutz *GM* §3.14 to 3.15, printed pp. 92 to 101 (PDF 102 to 111).

**B: do**

- Schutz *GM* exercises 3.10, 3.11, 3.13, 3.14, 3.15.
- Skip-test items 1 and 2.

**Done when:** you can show a matrix group is a Lie group and write its dimension.

### Session 2: Lie algebras

**A: read**

- Schutz *GM* §3.16, printed pp. 101 to 105 (PDF 111 to 115).

**B: do**

- Schutz *GM* exercises 3.16, 3.17, 3.18, 3.19, 3.21.
- Wald ch. 2, problem 3(c) (structure functions).

**Done when:** you can derive the $\mathfrak{so}(3)$ and $\mathfrak{su}(2)$ brackets and see they are the same.

### Session 3: representations and spherical harmonics

**A: read**

- Schutz *GM* §3.17 to 3.18, printed pp. 105 to 112 (PDF 115 to 122).

**B: do**

- Schutz *GM* exercises 3.12, 3.20, 3.22, 3.23, 3.24, 3.25, 3.26.

**Done when:** you can build $Y_{1m}$ as an eigenfunction of $L^2$ and $L_z$ using only bracket relations.

### Session 4: maximal symmetry and cosmology

**A: read**

- Schutz *GM* §5.19 to 5.23, printed pp. 186 to 199 (PDF 196 to 209).
- Carroll §3.9, printed pp. 139 to 144 (PDF 154 to 159).

**B: do**

- Schutz *GM* exercises 5.23, 5.24, 5.25 and 5.27 to 5.30 (stretch).
- Check-up exercises 1 to 5.

**Done when:** you can derive the form of the Robertson-Walker spatial metric from isotropy and homogeneity.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):**
  - Schutz *GM*: **3.10** (right-invariant fields), **3.11** (left-invariant fields from a basis of $T_eG$), **3.13** (a matrix in $GL(2,\mathbb R)$ in the identity component but in no one-parameter subgroup), **3.14** (eigenvalues of orthogonal matrices), **3.15** (canonical form of $O(n)$), **3.16** (any $SO(n)$ element lies on a one-parameter subgroup), **3.17** (the $\mathfrak{so}(3)$ brackets), **3.18** (the Lie algebra of $SU(n)$), **3.19** ($\mathfrak{su}(2)$ basis), **3.21** (Jacobi identity and a basis with the $\mathfrak{so}(3)$ brackets).
- **Core (complete the module):**
  - Schutz *GM*: **3.12** (properties of $\exp(tA)$), **3.20** ($\det\exp A=\exp\mathrm{tr}A$), **3.22** (a subgroup of $GL(2,\mathbb C)$ and its algebra), **3.23** ($\mathrm{Ad}_{\exp(sX)}=\exp(s\,\mathrm{ad}_X)$), **3.24** (spherical harmonics from $L_\pm$), **3.25**, **3.26** (matrix of $L_z$ on the harmonics).
  - Wald ch. 2: **3(c)** (structure functions; Jacobi identity).
- **Stretch:**
  - Schutz *GM*: **5.23 to 5.32** (the Killing vectors of a maximally symmetric 3-space; isotropy; open, closed and flat models).
  - Carroll ch. 3: **11** (the Poincare half-plane in polar form), **14** (the $S^2$ Killing algebra).
- **Skip on the first pass:**
  - Schutz *GM* **4.34** (vector spherical harmonics): application, needs §3.18 first; do it after 3.24.

## Derive from scratch (book closed, once)

1. That left-invariant vector fields close under the bracket and give $T_eG$ its Lie algebra.
2. $\det\exp A=\exp\mathrm{tr}A$ (Schutz ex. 3.20).
3. The $\mathfrak{so}(3)$ brackets $[L_i,L_j]=\epsilon_{ijk}L_k$ from rotation matrices.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Dimensions of $SO(n)$, $U(n)$, $SU(n)$.  
   *Answer:* $n(n-1)/2$, $n^2$, $n^2-1$.
2. Exponentiate $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.  
   *Answer:* $\exp(\theta J)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$.
3. Why are $SO(3)$ and $SU(2)$ locally but not globally isomorphic?  
   *Answer:* The map $SU(2)\to SO(3)$ is 2-to-1: $\pm1\in SU(2)$ map to the identity, so $SU(2)$ is the double cover (topologically $S^3$).
4. Check $\det\exp A=\exp\mathrm{tr}A$ for $A=\mathrm{diag}(a,b)$.  
   *Answer:* $e^ae^b=e^{a+b}$.
5. How many Killing vectors has a maximally symmetric 3-space?  
   *Answer:* $3\cdot4/2=6$: three translations (or their analogues) and three rotations.

## Pitfalls

- Believing the exponential map is onto: $\exp:\mathfrak{gl}(2,\mathbb R)\to GL(2,\mathbb R)$ misses a connected component, and even the identity component can have elements not on a one-parameter subgroup (Schutz ex. 3.13).
- Confusing left- and right-invariant fields: their brackets differ by a sign.
- Mixing real and complex Lie algebras: $\mathfrak{su}(2)$ is a real 3-dimensional vector space even though the matrices have complex entries.

## Gate questions (about understanding, not recall)

1. Construct the Lie algebra of a matrix group and compute one bracket.
2. Explain why a Killing algebra of dimension $n(n+1)/2$ forces constant curvature.
3. State the relation between spherical harmonics and representations of $SO(3)$.

## One-page cheat sheet contents

Lie group, left-invariant fields, bracket; classical groups and dimensions; $\exp$; $SU(2)\to SO(3)$; maximal symmetry and Robertson-Walker.

## Connections to your other guides

QFT/QCD track ($SU(N)$ and its generators); quantum-mechanics guide (angular momentum); Module 30 (Killing algebra); Module 34 (gauge groups).
