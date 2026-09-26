# Complementary paired-row bounds on an exact-J factor block

**Scoped narrowing, with no-go for a negative-remainder conclusion from these data.** On the unchanged m=9 Keller source, apply each paired row to an actual reduced factor `f | H` and also to its full complementary cofactor `K=H/f`. This gives a separate upper bound for each of `E_0(f), E_1(f)` and hence for both marked cofactor orders. Combining this with the exact Jacobian identity fixes their local derivative orders, but leaves both nonnegative remainders possible. No source-global estimate for the unmarked divisor has been found.

## Frozen source and two complete rows

Keep `J_{x,y}(P,Q)=1`, `H=Q^2-P(P+1)^2=fK`, and the common charts
`t=xy`, `D_i=1+it+t^2w_i`, `x=D_i/t^2`, `y=t^3/D_i` for `i=0,1`. The complete arrays are
\[
(P,Q)|_{M_0}=(w^2,w^3-3w/4),\qquad
(P,Q)|_{M_1}=(w^2+1,w^3+3w/4).
\]
They give four units of weighted marked intersection in each chart: weights `(2,1,1)` at `M_0` and four simple roots at `M_1`. Keep the complete reduced divisor and its other factors; this is one source factor and its full cofactor, not a claim that it equals a normalizer prime.

For any source polynomial `g`, write `N_g=deg(g)`, signed chart valuations `v_i(g)`, marked weights `W_i(g)`, and the complete nonnegative row remainders from the paired source-infinity theorem as
\[
E_0(g)=2N_g+v_0(g)-12W_0(g)-11W_1(g)\ge0,\\
E_1(g)=2N_g+v_1(g)-11W_0(g)-12W_1(g)\ge0.
\]
Each equation is retained independently; no sum has been substituted for them.

Because `H=fK` is squarefree, degrees, signed valuations, marked weights, and the complete row identities add between `f` and `K`. Therefore, row by row,
\[
E_i(f)+E_i(K)=E_i(H)\quad(i=0,1).
\]
The arrays give `W_0(H)=W_1(H)=4` and `v_i(H)=0`, so with `D=deg H`,
\[
E_0(H)=E_1(H)=2D-92,\qquad D\ge46.
\]
Since both complementary remainders are nonnegative, the separate bounds are
\[
0\le E_0(f),E_1(f)\le 2D-92.
\]
Equivalently, for `N=deg f`, each signed valuation lies in its own interval:
\[
12W_0(f)+11W_1(f)-2N\le v_0(f)\le12W_0(f)+11W_1(f)-2N+2D-92,
\]
\[
11W_0(f)+12W_1(f)-2N\le v_1(f)\le11W_0(f)+12W_1(f)-2N+2D-92.
\]
These are the requested factorwise constraints from both rows, including their independent signed valuations.

At every forced mark `b` in chart `i`, the reviewed unique-branch property makes the normalized coefficient of the *full* `K` a unit, so
\[
\operatorname{ord}_b(K)=-m_bv_i(f)
=m_b\bigl(2N-12W_i(f)-11W_{1-i}(f)-E_i(f)\bigr),
\quad m_b=\operatorname{ord}_b(t).
\]
Thus the same row bounds the cofactor order between the expression with `E_i=2D-92` and that with `E_i=0`, multiplied by `m_b`. No regularity sign for this order follows: chart substitution of a polynomial can have a pole.

## Exact-J test on the same factor

The chart determinant is `-t^2/D_i`, and `J_{x,y}(H,P)=-2Q`. Product differentiation, restricted to `f=0`, gives
\[
KJ_{x,y}(f,P)=-2Q,
\qquad KJ_{t,w_i}(f,P)=2Qt^2/D_i.
\]
At a forced mark write `f=t^{v_i}u_i`, `K=t^{-v_i}k_i` with `k_i` a unit and `u_i=0` the normalized factor. The signed powers cancel:
\[
k_iJ_{t,w_i}(u_i,P)=2Qt^2/D_i,
\qquad \operatorname{ord}_bJ_{t,w_i}(u_i,P)=2m_b+\operatorname{ord}_b(Q).
\]
The full arrays give order `2m_b` at each simple mark and `2m_b+ord_b(Q)` at the double `M_0` mark. In the original `(x,y)` derivative, the factor `t^{v_i}` returns, so its order includes `m_bv_i`, while `K` has order `-m_bv_i`; this is precisely the full local cancellation in the exact identity. The exact-J relation consequently adds no equation for either `E_i(f)`.

On the full normalization of `f=0`, the identity also gives
\[
\operatorname{div}(K)+\operatorname{div}(J_{x,y}(f,P))=\operatorname{div}(Q).
\]
Every unmarked finite point and every source-infinity place remains in this equality. Taking total degrees only gives the degree-zero identity for principal divisors; restricting to marked germs would discard uncontrolled complementary terms. The derived interval `0<=E_i(f)<=2D-92` permits zero and hence no negative infinity remainder. At the scalar floor `D=46`, both total remainders vanish and force `E_i(f)=E_i(K)=0`; they still do not become negative. The degree-46 control concerns polynomiality and germs and has zero Jacobian, so it is not an exact-Keller counterexample and does not certify any stronger exact-J claim.

## Scope and missing bridge

This result is limited to the m=9 actual factor block in the stated common frame. All other reduced factors, unmarked places and infinity branches remain in the complete identities, and the separate retained/missing/exceptional normalizer-prime ledger is unchanged. An estimate controlling the complete unmarked divisor of `J(f,P)` (including every infinity place and any normalization correction) is still needed to force a negative row remainder. No m=7 adapter is supplied; its constants require a separate derivation. No transfer to the d=0 complement, historical gate, or unrestricted Jacobian conjecture is made.
