# G09 — Generic source projection and target-polar signs

24 September 2026. **SCOPED RESULT / NO-GO FOR GENERICITY ALONE.** No status promotion.

## Question and exact reduction

Let (F=(P,Q):mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}) be an actual plane Keller pair. On one smooth proper source model resolving the rational target-coordinate maps, let (H_P) consist of the target-polar divisors where (P) is nonconstant and (Q) has pole order (q_E>0); define (H_Q) symmetrically, with pole order (p_E>0). These are divisors on the resolved source compactification over target infinity. They are not, by definition, missing-prime curves of the finite normalizer. Resolution-only divisors remain in the model; a divisor mapping to a target point has degree zero and is not in (H_P\cup H_Q).

G08 proves on this common model that

\[
u_E=k_E+m_E+1=m_E-q_E\quad(E\in H_P),\qquad
u_E=m_E-p_E\quad(E\in H_Q),
\]

where (m_E=-v_E(t)) for (t=ax+by). Thus the proposed sign condition is exactly (m_E\ge q_E) or (m_E\ge p_E).

For each fixed divisorial valuation put

\[
\alpha_E=-v_E(x),\quad \beta_E=-v_E(y),\quad M_E=\max(\alpha_E,\beta_E).
\]

The target-polar condition implies (M_E>0), since (P,Q\in\mathbb C[x,y]) and at least one of them has a pole. If (a,b) avoid the single leading-term cancellation condition at (E), then

\[
-v_E(ax+by)=M_E.
\]

There are finitely many target-polar divisors on a fixed resolved model, so the directions where this equality fails lie in a finite union of proper points of the direction line \(\mathbb P^1_{[a:b]}\). Consequently:

> **Finite-polar criterion.** A generic linear source coordinate has (m_E>0) on every target-polar divisor. It has (u_E\ge0) on every such divisor if and only if the fixed inequalities
> \[
> M_E\ge q_E\ (E\in H_P),\qquad M_E\ge p_E\ (E\in H_Q)
> \tag{G09}
> \]
> hold. If any inequality (G09) fails, no linear source coordinate can repair that divisor.

This is the exact point where “choose a generic direction” stops: it removes cancellations but cannot increase the maximum pole order of a source-linear form. G01's positivity statement concerns actual missing-prime divisors of the normalizer, not every target-polar divisor on a common resolution.

## A class where the producer works: polynomial automorphisms

For a polynomial automorphism, (G09) holds. Write its polynomial inverse as
\[
x=A(P,Q),\qquad y=B(P,Q).
\]
On (E\in H_P), (P|_E) is nonconstant and (v_E(Q)=-q_E). At least one of (A,B) depends on (Q); otherwise (x,y) would both belong to \(\mathbb C(P)\), contradicting their algebraic independence. For a polynomial (G(P,Q)) that depends on (Q), expand (G=\sum_j c_j(P)Q^j) and take its highest nonzero (j\ge1). Since the residue of (P) is nonconstant, (c_j(P)) has valuation zero, and the highest (Q)-term gives (v_E(G)=-j q_E\le-q_E). Hence (M_E\ge q_E). The same argument with (P,Q) exchanged proves (M_E\ge p_E) on (H_Q). Avoiding the finite cancellation set gives one direction working on the entire finite polar set.

For this automorphism statement the full target boundary is included: under the field isomorphism, the generic target divisors (Q=\infty) and (P=\infty) have unique source valuations, represented on a common resolution. Further blowups after the target map is resolved send new exceptional curves to target points, so they add no member of (H_P\cup H_Q). For an automorphism the finite normalizer is the original \(\mathbb A^2\) and has no missing primes; the boundary valuations just used are source-compactification divisors over target infinity, not normalizer omissions.

## Exact automorphism controls

The checker `check.py` uses exact rational differentiation for the identity and the shear (F=(x+y^2,y)).

* Identity: on (H_P), use target parameters (P=w,Q=s^{-1}), giving ((x,y)=(w,s^{-1})). On (H_Q), use (P=s^{-1},Q=w), giving ((x,y)=(s^{-1},w)). The full polar set has one component of each type. A direction with (ab\ne0) has ((m,q)=(1,1)) and ((m,p)=(1,1)). The axis directions fail one component, exactly as G08's (t=x) calibration shows.
* Shear (P=x+y^2,Q=y): the inverse is ((x,y)=(P-Q^2,Q)). On (H_P), (P=w,Q=s^{-1}), so ((x,y)=(w-s^{-2},s^{-1})); on (H_Q), (P=s^{-1},Q=w), so ((x,y)=(s^{-1}-w^2,w)). These are the two generic target-boundary valuations in the full resolution; all other resolution exceptional divisors map to target points. For (a\ne0), the same (t=ax+by) gives ((m,q)=(2,1)) on (H_P), and ((m,p)=(1,1)) on (H_Q). The excluded direction (t=y) has no pole on (H_Q). These are controls, not evidence for arbitrary Keller pairs.

## Scoped local obstruction to a valuation-only proof

The missing inequality (G09) does not follow from the local full-Jacobian identity or from the reviewed product-coordinate polar floor alone. Here is an exact divisorial control; it is **rational, not a polynomial Keller pair**, so it is not a counterexample to the task's actual-source claim.

Start with the source line at infinity in \(\mathbb P^2_{x,y}\) and blow up (p=[1:1:0]), then the crossing of the first exceptional with the strict line at infinity. In a chart at the second exceptional (E=(s=0)), write
\[
u=1/x=s^2r,\qquad v=y/x-1=s.
\]
Then
\[
x=s^{-2}r^{-1},\quad y=(1+s)s^{-2}r^{-1},\quad
dx\wedge dy=s^{-4}r^{-3}\,ds\wedge dr.
\]
Thus \(-v_E(x)=-v_E(y)=2\) and (k_E=-4). The rational pair
\[
P=-\frac1{2r^2}=-\frac{(y-x)^4}{2x^2},\qquad
Q=\frac1{3s^3}=\frac{x^3}{3(y-x)^3}
\]
satisfies (dP\wedge dQ=dx\wedge dy) exactly. Along (E), (P) varies and (Q) has pole order (q_E=3), so G08's polar identity gives (k_E=-q_E-1=-4). Every source-linear (t=ax+by) has pole order at most two there (generically two; when (a+b=0), one), hence (u_E=m_E-q_E<0) for every direction. A generic complementary linear coordinate also has pole order two, so the product pole order is four and is consistent with the (t z)-type bound (4\ge3).

This control retains a source-boundary resolution divisor but does not make it an actual missing prime, does not supply any (e_E) or (f_E) label, and does not satisfy polynomiality: the displayed (P,Q) have denominators on the original affine plane. It also has (-v_E(xy)=4\ge3), illustrating how a product pole bound can hold while every individual linear pole is below (q_E). More generally, for a linear coordinate pair ((t,z)) with pole orders (m,n), the full-form identity gives
\[
\operatorname{ord}_E(dt\wedge dz)\ge -m-n-1.
\]
Together with (operatorname{ord}_E(dP\wedge dQ)=-q_E-1), this yields only (q_E\le m+n). The control has generic (m=n=2) and (q_E=3). This is a local order estimate; this packet does not transfer the reviewed row-8c (t=xy) theorem to arbitrary linear directions. The valuation shows why local Jacobian bookkeeping and a two-coordinate pole bound cannot by themselves establish (G09). A genuine polynomial Keller source with this valuation profile would be a decisive falsifier: no linear direction could satisfy the requested signs.

## Disposition and next decisive input

The proposed producer is proved for polynomial automorphisms and reduced for arbitrary actual Keller pairs to (G09). G08 and G01 do not prove (G09), and the exact rational control rules out deriving it from the local full-Jacobian and two-coordinate order constraints alone. The reviewed row-8c product-polar theorem remains at its stated scope; this result makes no transfer of its (t=xy) assertion to a generic linear direction. No actual polynomial Keller counterexample was found, and the universal existence question remains **OPEN**. The next useful result is either a source-global proof of (G09) for actual Keller pairs, or a fully checked polynomial Keller example violating it. Finite searches or a genericity assertion without the full polar set would not decide this question.

## Provenance

The source files and hashes are recorded in `freeze.json`. The exact symbolic checks in `check.py` are controls for the named automorphism examples and the rational local model only. Base checkout at authoring: `061ec7d2c27abf19288bc585be142a29ab13d451`; no authoritative project files were edited.
