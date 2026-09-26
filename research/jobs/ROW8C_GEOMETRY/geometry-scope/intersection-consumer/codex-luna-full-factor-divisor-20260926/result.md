# Full factor-divisor check for the exact-J test

**Scoped no-go with a global divisor identity.** Using the two complete m=9 chart arrays, the exact Jacobian on the same source, and both rows of the paired source-infinity bound, the factor-block test yields a divisor balance on the normalization of each retained factor. At every forced mark the signed valuation cancels from that balance. Its remaining finite and infinity divisors are not bounded by the supplied data, so it does not give a negative infinity remainder or a relation between the two signed valuations.

## Fixed source and complete marked data

Keep the original polynomial Keller pair (P,Q), with (J_{x,y}(P,Q)=1), the target equation
\[
H=G(P,Q)=Q^2-P(P+1)^2,
\]
and the actual charts
\[
t=xy,\quad D_i=1+it+t^2w_i,\quad x=D_i/t^2,\quad y=t^3/D_i\quad(i=0,1).
\]
The complete restrictions are
\[
(P,Q)|_{M_0}=(w^2,w^3-3w/4),\qquad
(P,Q)|_{M_1}=(w^2+1,w^3+3w/4).
\]
Thus (H|_{M_0}=-7w^2(8w^2+1)/16), with one double root and two simple roots, and (H|_{M_1}=-(56w^4+119w^2+64)/16), with four simple roots. The argument below concerns one actual irreducible factor (fmid H), its full complementary cofactor (K=H/f), and every point of the normalization of that same factor curve. It does not identify missing normalizer primes with factors of (H).

## Exact identity on the entire factor curve

The product rule and (J_{x,y}(H,P)=-2Q) give, on (f=0),
\[
KJ_{x,y}(f,P)=-2Q. \tag{A}
\]
This is an identity of restricted rational functions on the normalization (\widetilde C_f), not only an identity at the seven marked germs. Consequently its complete divisor is
\[
\operatorname{div}_{\widetilde C_f}(K)
+\operatorname{div}_{\widetilde C_f}(J_{x,y}(f,P))
=\operatorname{div}_{\widetilde C_f}(Q). \tag{B}
\]
Every finite zero or pole and every projective infinity place of this one factor is included in (B). In particular, no term from an unmarked finite point or infinity branch can be dropped when taking degrees or restricting (B) to a subset. For a factor where (Q\) restricts identically to zero, (A) instead forces (J(f,P)|_{C_f}\equiv0); this is incompatible with (J(P,Q)=1) and nonconstant (P,Q) on that curve, so such a factor is not an omitted exceptional case.

In chart (i), write (f=t^{v_i}u_i), (K=t^{-v_i}k_i), with (u_i=0) the normalized factor equation. At each forced marked branch the reviewed unique-branch property gives (k_i) a unit. The chart determinant is (-t^2/D_i), so (A) becomes
\[
k_iJ_{t,w_i}(u_i,P)=2Qt^2/D_i.
\]
Thus (\operatorname{ord}_b J_{t,w_i}(u_i,P)=2m_b+\operatorname{ord}_b(Q)), where (m_b=\operatorname{ord}_b(t)). From the full arrays, (Q\ne0) at the six simple marks, giving order (2m_b); at the double (M_0) mark, (Q|_{M_0}=w(w^2-3/4)), so its order on the branch is positive and the displayed formula retains it exactly. Returning to (J_{x,y}(f,P)) adds the factor (t^{v_i}) and the coordinate determinant; its marked order therefore includes (m_bv_i). The order of (K) is (-m_bv_i). These terms cancel in (A)/(B), as required.

## Both rows and all infinity remainders

For (N=\deg f), the complete paired rows are
\[
E_0=2N+v_0-12W_0-11W_1\ge0,\qquad
E_1=2N+v_1-11W_0-12W_1\ge0.
\]
Equivalently, the two marked cofactor orders are
\[
\operatorname{ord}_b(K)=m_b(2N-12W_0-11W_1-E_0)\quad(b\in M_0),
\]
\[
\operatorname{ord}_b(K)=m_b(2N-11W_0-12W_1-E_1)\quad(b\in M_1).
\]
The two rows are independent lower bounds for (v_0,v_1), respectively. Substitution into (B) only recovers the local exact-J order already displayed; it gives no equation for (E_0) or (E_1). Both nonnegative O-remainders remain, and the divisor terms at all other finite points and at every infinity place remain in (B). The rows do not constrain other source-infinity points, and the full normalizer ledger still has its retained, missing, and exceptional primes. Hence this calculation supplies no sign reversal or negative remainder.

The first missing bridge is an upper bound, from the same original polynomial source, on the complete divisor of (J_{x,y}(f,P)) (or on its unmarked finite and infinity contributions) in terms of (N,W_0,W_1), compatible with both rows. Polynomiality and the seven germs alone remain subject to the degree-46 scalar control; this exact divisor identity does not improve that control. The same m=7 source adapter and the full retained/missing-prime transfer remain separate obligations.

**Falsifier for this no-go:** a source-valid estimate for the complete divisor in (B) that controls its unmarked finite terms and all infinity places, and, after substitution of both displayed rows, forces (E_0<0), (E_1<0), or incompatible signed valuations. No such estimate is established here. Scope remains the assigned m=9 factor-block test; no parent consumer or graph status is promoted.
