# A cross-layer residue identity for an exact source Keller pair

25 September 2026. **AUTHOR-PROOF; no independent review yet.** The exact
coefficient equation has a degree-independent scalar residue consequence.
It pairs arbitrary positive Laurent layers of one output with a uniquely
specified negative layer of the other. The identity is source-global and
invisible to every fixed transverse jet once the positive layer is high
enough. It rejects the reviewed `(-2,-2)` shortlist-01 control at the exact
coefficient where (J=1) requires the value one. It does not by itself
exclude that valuation vector for an actual Keller pair.

## Exact coefficient equation and source cone

Set (S=\mathbb C[x,y]), (t=xy), (D=x^3y^2). Then
(x=D/t^2, y=t^3/D), and the Laurent monomial conversion is
\[
x^iy^j=t^kD^m,\qquad k=-2i+3j,\quad m=i-j;
\qquad i=k+3m,\ j=k+2m.
\]
Thus a finite Laurent sum belongs to the embedded source ring precisely
when every supported pair ((k,m)) satisfies the source cone
\[
k+3m\ge0,\qquad k+2m\ge0. \tag{C}
\]
Write (P=\sum_k t^ka_k(D)), (Q=\sum_l t^lb_l(D)), with finite Laurent
polynomials (a_k,b_l\in\mathbb C[D,D^{-1}]). Since
\(dx\wedge dy=-dt\wedge dD/D\), the exact equation (J_{xy}(P,Q)=1) is
\[
\sum_{k+l=n}\bigl(k a_k b_l'-l a_k'b_l\bigr)
 =\begin{cases}-D^{-1}&n=1,\\0&n\ne1,\end{cases} \tag{K}
\]
for every integer (n), as Laurent-polynomial identities in (D).

Expand (a_k=\sum_m a_{k,m}D^m) and (b_l=\sum_m b_{l,m}D^m), taking
coefficients absent from the finite supports to be zero. The coefficient of
(t^1D^{-1}) in (K) gives
\[
\boxed{\displaystyle\sum_{k,m\in\mathbb Z}
 m\,a_{k,m}b_{1-k,-m}=1.} \tag{R}
\]
Indeed the contributing exponents obey (m+n=0), and their multiplier in
(K) is (kn-(1-k)m=-m). The sum is finite for each pair of source
polynomials.

The source cone sharpens (R): for each (k\ge2), a contribution from the
positive layer (a_k) can pair only with the indicated monomial of the
negative layer (b_{1-k}), namely
\[
 m=-\lfloor k/2\rfloor,\qquad
 (-\lfloor k/2\rfloor)\,a_{k,-\lfloor k/2\rfloor}
 b_{1-k,\lfloor k/2\rfloor}. \tag{R_k}
\]
To see uniqueness, (C) for (a_{k,m}) forces (m\ge-\lfloor k/2\rfloor);
(C) for (b_{1-k,-m}) forces (m\le-\lceil(k-1)/2\rceil), and these
endpoints agree. Thus (R) contains a diagonal sum over arbitrarily high
positive layers and matching negative layers, with no degree parameter or
cutoff.

## The two actual chart centers

At (D_0=1+t^2w_0) and (D_1=1+t+t^2w_1), the coordinate Jacobian gives
\[
P_{i,t}Q_{i,w_i}-P_{i,w_i}Q_{i,t}=-\frac{t^2}{D_i},\qquad i=0,1. \tag{J_i}
\]
These are exact Laurent-series identities, not truncations. If
(P_i=\sum_r p_{i,r}(w_i)t^r), (Q_i=\sum_s q_{i,s}(w_i)t^s), their
coefficient tower is
\[
\sum_{r+s-1=N}(r p_{i,r}q'_{i,s}-s p'_{i,r}q_{i,s})
=-[t^{N-2}]D_i^{-1}\quad(N\in\mathbb Z). \tag{T_i}
\]
For chart 0, (D_0^{-1}=\sum_{j\ge0}(-1)^jt^{2j}w_0^j). For chart 1,
its coefficients (c_n(w_1)=[t^n](1+t+t^2w_1)^{-1}) satisfy
(c_0=1,c_1=-1,c_n=-c_{n-1}-w_1c_{n-2}) for (n\ge2).
The overlap is (w_0=w_1+t^{-1}); the same source polynomials are
substituted in both (J_i). In particular, (R) is one global coefficient
of (K), while (T_0),(T_1) are its transports to the two prescribed centers.

For every fixed (N), a term (t^kD^{-\lfloor k/2\rfloor}) with (k>N)
has order at least (k) at both centers, since each (D_i\equiv1\pmod t).
It therefore vanishes modulo (t^{N+1}) in either transverse jet, yet its
coefficient occurs in (R_k). The partner in the negative layer is retained
in (R_k); no regularity or cancellation of that layer is assumed by (R).
This makes (R) a genuine all-layer test beyond any fixed jet truncation.

## Controls and consumer

The archived `unbounded_support` result/review verifies that the source cone,
its two center conditions, fixed leading data and arbitrary fixed jets do not
bound the number of positive layers. Its family is not a full-J control: a
critical point rules out every Keller mate. It therefore supports the need
for a degree-independent identity but does not refute (R).

For the hostile shortlist-01 source-polynomial control, exact rational
coefficient extraction from its displayed (P,Q\in S) gives the left side
of (R) equal to (0), while (J=1) demands (1). Its direct check also has
(J(P,Q)(0,0)=0). Thus its factor (x) with valuations ((-2,-2)) does
not transfer to the exact-J case. The reviewed source-jet construction gives
actual source-polynomial pairs at every finite chart-jet order, but no single
exact Keller pair; it is compatible with (R)'s role as an all-layer
condition. The exact verifier also returns 1 for the positive Keller control
(P,Q)=(x,y) and 2 for the determinant-2 mutation (P,Q)=(x,2y), matching the
corresponding right sides of (K).

**Consumer:** use (R), together with (K) if needed, as a source-global
coefficient constraint when testing whether the signed factor ledger in
shortlist 01 can occur for an exact Keller pair. It is a necessary equation,
not a factorwise valuation theorem: no implication from (R) to nonnegative
or zero individual factor valuations is established. The identity is an
extraction from exact (K), so it adds a usable scalar conservation test, not
an independent support bound or a closure of the chart coefficient tower.

**Non-claims:** no actual exact Keller pair with the hostile signed factor
pattern; no contradiction to that pattern under (J=1); no source-degree
bound, all-prime or normalizer constraint, m=9 exclusion, or JC2 conclusion.
