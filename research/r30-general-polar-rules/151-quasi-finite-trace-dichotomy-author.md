# 151 — Quasi-finite source trace dichotomy

19 September 2026. **AUTHOR-DERIVATION; fresh Luna review pending.** This
note records the Fable clean-room M1 result. It is not a proof of TR-Keller,
JC2, or a polynomial counterexample. No repository proof is promoted by this
note.

## Exact scope

Let

\[
A=\mathbf C[P,Q]\subset B=\mathbf C[x,y],\quad
K=\operatorname{Frac}(A),\quad L=\mathbf C(x,y),\quad N=[L:K],
\]

where `F=(P,Q): A^2 -> A^2` is dominant and quasi-finite. For an
irreducible height-one prime `h` in `A`, put

\[
R=A_{(h)},\qquad S=B\otimes_A R,
\]

and let `S'` be the integral closure of `R` in `L`. Since `S` is a normal
localization of `B` with fraction field `L`, `S'` is contained in `S`. A
prime `q` of `S'` is retained when its DVR contains `x,y`, and missing
otherwise.

## Author theorem candidate

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{L/K}(x^j),\operatorname{Tr}_{L/K}(y^j)\in R
\quad(1\le j<N)\\
&\hspace{35mm}\Longleftrightarrow
\quad\text{there is no missing prime of }S'\text{ over }h.
\end{aligned}}
\tag{M1}
\]

This is restricted to the polynomial-plane source. It does not apply to
localized controls whose pullback of `h` is a unit.

## Proof skeleton

### 1. Every target divisor has a retained branch

The polynomial `h(P,Q)` is nonconstant. Every irreducible component `D` of
its zero set is a curve in `A^2`. Quasi-finiteness prevents `D` from being
contracted, so `F(D)` is dense in the irreducible target curve `V(h)`. The
DVR `B_D` therefore dominates `R`, and its corresponding prime `q_0` in
`S'` is retained. Thus

\[
v_{q_0}(x),v_{q_0}(y)\ge0.
\tag{1}
\]

### 2. Valuation dichotomy for one coordinate

Let \(\chi_x(T)=T^N-e_1T^{N-1}+\cdots+(-1)^Ne_N\) be the characteristic
polynomial of `x`. If `e_1,...,e_{N-1}` are in `R`, set

\[
u=x^{N-1}-e_1x^{N-2}+\cdots+(-1)^{N-1}e_{N-1},
\qquad xu=(-1)^{N-1}e_N.
\]

At a prime `q` with `v_q(x)<0`, the first term of `u` has strictly
smallest valuation, so `v_q(e_N)=N v_q(x)<0` after the usual ramification
normalization. At a prime with `v_q(x)>=0`, all terms of `u` are integral
and `v_q(e_N)>=0`. Since `e_N` is in `K` and has one `h`-adic valuation,
mixed signs are impossible. Hence, if all lower `e_j` are regular, either
`x` is integral at every `q`, or it is nonintegral at every `q`.

### 3. A mixed retained/missing pattern forces a pole

Suppose `v_q(x)<0` for at least one `q`, while (1) holds for `q_0`. In an
algebraic closure of the completed `h`-adic field, the conjugates of `x`
split into `e_q f_q` roots of valuation `v_q(x)/e_q` for each `q`. Let

\[
m=\sum_{v_q(x)<0}e_qf_q\in\{1,\ldots,N-1\},qquad
n=-\sum_{v_q(x)<0}f_qv_q(x)>0.
\]

The unique lowest-valuation term in the `m`-th elementary symmetric sum is
the product of all negative-valued conjugates. Therefore

\[
\operatorname{ord}_h(e_m)=-n,
\qquad
\operatorname{ord}_h(e_j)\ge-n\quad(1\le j\le N).
\tag{2}
\]

Newton identities imply that regularity of all power traces
`Tr(x^j)`, `1 <= j <= m`, would make `e_m` regular, contradicting (2).
The same argument applies to `y`.

### 4. Finish the equivalence

If all lower traces of both coordinates are regular, the retained branch and
the dichotomy force `x,y` to lie in `S'`, hence

\[
S=R[x,y]\subseteq S'\subseteq S,
\]

so `S=S'` and no branch is missing. Conversely, if `S=S'`, finiteness
and integrality give regularity of all traces. This proves (M1), subject to
the valuation/conjugate-count and normalization adapters listed below.

## Consequence for the Keller route

For a Keller pair, `J(P,Q)=1` implies quasi-finiteness. If `N>1`, the
absence of missing branches would make the source finite over `A`, hence
finite étale and therefore degree one over `C`. Thus any hypothetical
noninvertible Keller map must have a missing divisor, and (M1) says that at
that divisor at least one lower coordinate trace has a pole.

This does **not** construct a Keller counterexample. It says that the broad
positive statement “all lower coordinate traces are regular at every actual
missing divisor” is essentially JC2 rather than an independent bridge.

## Controls and nonclaims

- `F_m=(x,xy^m+y)` reproduces the endpoint pole at `j=N-1` and is
  non-Keller; it is an exact compatibility replay, not a counterexample.
- `G_N=(xy,y^N)` has root-of-unity cancellation but is not quasi-finite.
- The localized Jacobian-one control has a missing branch at `U=0`, but its
  source has nonconstant units; at `U=-1/4` the target divisor pulls back to
  a unit, so the retained-branch lemma does not apply.
- Cyclic nodes, cusps, and triangular automorphisms remain compatible controls.
- The source-line eliminant/action and fiberwise Riemann–Hurwitz portions of
  the Fable response are not promoted here; their closure implications remain
  open.

## Required fresh Luna checks

1. Verify `S' subset S`, the retained-branch construction, and
   `S=S'` iff no branch is missing at the localized target.
2. Verify the completed valuation conjugate count `e_q f_q`, the unique
   lowest term in (2), and repeated/nonprimitive coordinates.
3. Verify that no missing height-one branch globally implies finiteness,
   including the codimension-two normality step.
4. Replay the (F_m), (G_N), and localized controls with exact valuations.

Until these checks pass, classify M1 as **AUTHOR-DERIVATION / CENTRAL IDEA
FALSIFIED WITH USEFUL SURVIVOR CLASS**, not as a green JC2 result.
