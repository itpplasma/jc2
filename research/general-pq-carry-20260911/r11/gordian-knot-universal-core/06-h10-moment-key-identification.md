# H10 moments are residues of the global weighted-Euler one-form

2026-09-16. **R11 AUTHOR DERIVATION; independent review pending.**
This is an exact H9/H10 bridge identity, not yet a source-nonmembership theorem.

Decision: **FOLLOW THROUGH**. The identity below directly links R10-09's universal moment adjoint to the same global one-form whose polynomial primitive yields the R10-07 key equation.

## 1. Setup

Use the exact collapsed R10-09 interface over `C(w)`:

\[
F(s,w)=s^m+\sum_{a=0}^{m-2}D_a(w)s^a,
\]

with the complete polynomial `G(s,w)` and moments

\[
I_j=\operatorname{Res}_{s=\infty}G F_s F^{-j/m}\,ds,
\qquad 1\le j\le m-1.                                   \tag{1}
\]

No source or endpoint equation is discarded.

Define the weighted target-Euler one-form on this same pair

\[
\omega=nG\,dF-mF\,dG.                                   \tag{2}
\]

This is the pullback of the original-plane form `n Q dP-m P dQ`; no inverse map is used.

## 2. Exact residue identity for every moment

Take the `ds` coefficient in (2):

\[
\omega_s=nG F_s-mF G_s.                                 \tag{3}
\]

Since the residue of a formal `s` derivative is zero,

\[
0=\operatorname{Res}_s\partial_s\bigl(GF^{1-j/m}\bigr)\,ds.
\]

Therefore

\[
\operatorname{Res}_s G_sF^{1-j/m}\,ds
 =-\left(1-{j\over m}\right)
   \operatorname{Res}_sGF_sF^{-j/m}\,ds
 =-{m-j\over m}I_j.                                     \tag{4}
\]

Substituting (4) into the residue of (3) gives

\[
\begin{aligned}
\operatorname{Res}_s\omega_sF^{-j/m}\,ds
 &=nI_j-m\operatorname{Res}_sG_sF^{1-j/m}\,ds\\
 &=(n+m-j)I_j.
\end{aligned}
\]

Hence the exact universal bridge is

\[
\boxed{\displaystyle
I_j={1\over m+n-j}
\operatorname{Res}_{s=\infty}
   \omega_sF^{-j/m}\,ds.}                               \tag{5}
\]

In particular

\[
\boxed{\displaystyle
I_1={1\over m+n-1}
\operatorname{Res}_{s=\infty}
   (nG F_s-mF G_s)F^{-1/m}\,ds.}                         \tag{6}
\]

This is coefficientwise formal algebra. It is valid on zero/collision/nonreduced coefficient strata because the only scalar divided by is the positive integer `m+n-j`.

## 3. Insert the ORIGINAL global polynomial Euler potential

For the original Keller pair R9-05 note 19, independently reconstructed in R11 note 01, supplies a polynomial `S(x,y)` with

\[
dS=nQ\,dP-mP\,dQ+(m+n)\kappa x\,dy.                    \tag{7}
\]

After ANY exact source-chart pullback carrying `P,Q` to `F,G`, equation (7) remains

\[
\omega=d\bar S-(m+n)\kappa X\,dY,                       \tag{8}
\]

where `X,Y` are the original source coordinates expressed in that chart and `bar S=S(X,Y)` is still the pullback of an ORIGINAL polynomial.

Combining (5) and (8),

\[
\boxed{\displaystyle
(m+n-j)I_j=
\operatorname{Res}_s
  \bigl(\bar S_s-(m+n)\kappa X Y_s\bigr)F^{-j/m}\,ds.}   \tag{9}
\]

Thus the complete R10-09 moment block is a residue shadow of the single global Euler potential plus the explicit source Liouville term `x dy`.

For `j=1`, integration by parts gives the equivalent form

\[
\operatorname{Res}_s\bar S_sF^{-1/m}\,ds
 ={1\over m}\operatorname{Res}_s
     \bar S F_sF^{-1/m-1}\,ds,                          \tag{10}
\]

so the last H10 sourced moment is a finite linear functional of the actual polynomial-potential pullback and the actual source coordinates. It is not a new local cohomology class.

## 4. Direct link to the H9 key

At the R10-07 terminal positive contact,

\[
A=c(y+K),\qquad c=H/D,
\]

and R11 note 01 reconstructs

\[
S_x=-\kappa A=-\kappa c(y+K).                            \tag{11}
\]

Therefore the same polynomial `S` appearing in the H10 residue formula (9) has its source-`x` derivative determined exactly by the H9 key:

\[
\boxed{\displaystyle
K=-{1\over\kappa c}S_x-y.}                               \tag{12}
\]

Equations (6), (9), and (12) establish the requested structural identification at the level of exact global objects:

- H9's key polynomial is the `x`-derivative defect of the global Euler potential;
- H10's moments, including the final sourced `I_1`, are residue pairings of the weighted-Euler one-form `dS-(m+n)kappa x dy`.

They are therefore manifestations of the SAME global polynomial potential.

## 5. Why this is not yet the Gordian theorem

A residue pairing of an exact polynomial pullback need not vanish because of the nonintegral formal factor `F^{-1/m}`. Moreover the explicit `x dy` term is sourced and can contribute. Declaring the `dS` term zero would repeat the already-falsified ordinary-cohomology shortcut.

The exact missing step is now narrower:

> On the complete H9/r collapsed marked image, compute (9) through the exact inverse source lattice and prove that H10 compatibility forces `S_x=-kappa*c*y`, equivalently `K=0`, OR exhibit the precise homogeneous marked mode that prevents this implication.

If compatibility forces `K=0`, R10-07's zero-key theorem immediately excludes the terminal contact and would close H9 and H10 together. If not, the surviving term gives a concrete falsifier and the route pivots to the different/stable-lattice lane.

## 6. Next executable calculation

Pull (9) through the literal collapsed source-chart formulas defining `M,T_0,C_0` and express the `I_1` source `-kappa*C_0` in terms of the finite coefficients of `bar S`. Compare its unique source character with the terminal key row from (11)--(12), retaining all homogeneous moment constants and endpoint marks. No image projection is allowed before incidence.
