# Euler-potential / moment bridge: exact no-go for the bridge-only smash

2026-09-16. **R11 AUTHOR DERIVATION / NEGATIVE CONTROL; independent review pending.**

Decision: **PIVOT** the proposed *bridge-only* H9→H10 smash. Preserve `06-h10-moment-key-identification.md` as a valid structural identity, but do not consume it as an independent obstruction.

## 1. Question being tested

R11 note 06 proved, for the collapsed R10-09 moment system,

\[
(m+n-j)I_j=
\operatorname{Res}_{s=\infty}
\omega_sF^{-j/m}\,ds,
\qquad
\omega=nG\,dF-mF\,dG.                                   \tag{1}
\]

Because the same global one-form has polynomial potential

\[
\omega=d\bar S-(m+n)\kappa X\,dY,                       \tag{2}
\]

and because the H9 terminal key is an `x` derivative of `S`, the tempting inference was that differentiating (1), or using exactness of `dS`, might provide an additional scalar equation forcing the key defect `K` to vanish.

This inference is false: the differentiated residue identity is exactly the already-known moment derivative identity and contains no extra equation.

## 2. Exact calculation

Write

\[
\omega_s=nGF_s-mFG_s,
\qquad
\omega_w=nGF_w-mFG_w.                                   \tag{3}
\]

A direct exterior-derivative computation gives

\[
\partial_s\omega_w-\partial_w\omega_s
   =-(m+n)J(F,G),                                        \tag{4}
\]

where

\[
J(F,G)=F_sG_w-F_wG_s.                                   \tag{5}
\]

Put `a=j/m`. Differentiate (1) with respect to `w`:

\[
(m+n-j)I_j'
 =\operatorname{Res}
 \left[
   (\partial_w\omega_s)F^{-a}
   -a\omega_sF_wF^{-a-1}
 \right]ds.                                              \tag{6}
\]

By (4),

\[
\partial_w\omega_s=\partial_s\omega_w+(m+n)J(F,G).      \tag{7}
\]

The residue of an `s` derivative vanishes, so integration by parts gives

\[
\operatorname{Res}(\partial_s\omega_w)F^{-a}ds
 =a\operatorname{Res}\omega_wF_sF^{-a-1}ds.             \tag{8}
\]

The remaining numerator satisfies the exact identity

\[
\omega_wF_s-\omega_sF_w
 =-mFJ(F,G).                                             \tag{9}
\]

Substitution of (7)--(9) into (6) yields

\[
\begin{aligned}
(m+n-j)I_j'
 &=a\operatorname{Res}
   (\omega_wF_s-\omega_sF_w)F^{-a-1}ds\\
 &\qquad +(m+n)\operatorname{Res}J(F,G)F^{-a}ds\\
 &=-j\operatorname{Res}J(F,G)F^{-a}ds
   +(m+n)\operatorname{Res}J(F,G)F^{-a}ds\\
 &=(m+n-j)\operatorname{Res}J(F,G)F^{-j/m}ds.
\end{aligned}                                            \tag{10}
\]

Since `m+n-j` is a nonzero integer,

\[
\boxed{
I_j'=\operatorname{Res}J(F,G)F^{-j/m}ds.}               \tag{11}
\]

But (11) is precisely the pre-existing R10-09 moment derivative formula used to derive

\[
I_1'=-\kappa C_0,
\qquad
I_2'=-\kappa/M^2,
\qquad
I_j'=0\;(j\ge3).                                        \tag{12}
\]

Thus differentiating the Euler-potential residue representation closes tautologically onto the existing moment system.

## 3. Consequence for the proposed Gordian shortcut

The following inference is **not available**:

```text
I_1 compatibility
+ global polynomial Euler potential
=> K=0.
```

At least not from equations (1)--(2) and exterior differentiation alone. The exact `dS` term is not annihilated by the fractional factor `F^{-1/m}`; its contribution is precisely what participates in the existing moment recurrence. Treating it as cohomologically trivial would repeat the R10-05/R10-11 no-go for ordinary additive cohomology.

The valid structural result from note 06 remains useful:

- H9 key and H10 moments are shadows of the same global polynomial potential;
- but the residue bridge carries no additional independent scalar obstruction without **extra integral/descent/incidence information**.

## 4. Independent reconstruction of the displayed collapsed source formula

R10-09 displays

\[
J_{s,w}(F,G)=-\kappa\left({s\over M^2}+C_0\right),
\qquad
C_0={w\over M}-{T_0\over M^2}.                           \tag{13}
\]

The repository path for the literal earlier coordinate-change note was not located by the obvious `M,T_0,C_0` searches in this chunk. However (13) is independently consistent with the affine change

\[
s=M(w)z+T_0(w),\qquad z={s-T_0\over M},                  \tag{14}
\]

applied to a pre-collapse source `J_{z,w}(F,G)=-\kappa(z+w)`: because `\partial z/\partial s=1/M`,

\[
J_{s,w}
 ={1\over M}[-\kappa(z+w)]
 =-\kappa\left({s\over M^2}+{w\over M}-{T_0\over M^2}\right).
\]

This is recorded only as an independent algebraic reconstruction, not as provenance for an unlocated repository file.

## 5. Route decision

**PIVOT** away from “Euler-potential residue bridge alone forces `K=0`.”

The next universal attack is Route C:

1. reconstruct the exact stable-lattice/different criterion over `K_0=C(P)`, `q=Q`, `delta=partial_Q=d/dq`;
2. exploit the fact that `delta` preserves the original polynomial source algebra while finite ramification is exactly where it fails to preserve the integral normalization lattice;
3. use H9 terminal/infinity data to seek a finite `K_0[q]` submodule spanning `L=C(x,y)` and stable under `delta`;
4. equivalently, identify and eliminate every finite local different length without root-switching away from the place.

The H9 key arithmetic from R11 notes 01--02 remains an auxiliary source of strict boundary constraints during this pivot.
