# q=3 actual-Q mixed-polar restricted-image obstruction

19 September 2026. **AUTHOR DISCOVERY NOTE; independent review pending.**
This is a bounded exact calculation for the sparse q=3,r=2 seed.  It is
not a source-to-canonical-family bridge and it does not assert a theorem for
all retained-prefix P's or for all native Q-scales.

## 1. Scope and the mixed identity

Take

\[
 H=x^2y^3-y^2,
 \qquad P=H^2+x=x^4y^6-2x^2y^5+y^4+x.
\]

Thus M=4,N=6,D=10.  In the primary chart

\[
 \Phi=\sigma^{10}P(X/\sigma,1/\sigma)
      =X^4-2X^2\sigma^3+\sigma^6+X\sigma^9,
\]
\[
 F=\Phi_X=4X^3-4X\sigma^3+\sigma^9,
 \qquad
 G=10\Phi-\sigma\Phi_\sigma-X\Phi_X
   =6X^4-10X^2\sigma^3+4\sigma^6.
\]

The coefficient of X^3 in F is the unit 4.  Hence
\[
 A=\mathbb Q[[\sigma]][X]/(F)
\]
is finite free of rank 3; no primary degree/rank drop is hidden in this
calculation.  For a native Q at scale m, allow every monomial in
`[0,2m] x [0,3m]`, including zero corner and lower-degree strata, and
homogenize to the *declared* rectangle degree d_0=5m:
\[
 \Phi_Q=\sigma^{5m}Q(X/\sigma,1/\sigma),
 \quad F_Q=(\Phi_Q)_X,
 \quad G_Q=5m\Phi_Q-\sigma(\Phi_Q)_\sigma-X(\Phi_Q)_X.
\]
If Q has actual degree below 5m, this just inserts the corresponding
power of sigma, so the same identity still holds.  A Keller value
J(P,Q)=kappa != 0 would imply the exact homogeneous identity
\[
 F G_Q-G F_Q=\kappa\sigma^{S},
 \qquad S=D+d_0-2=5m+8.                 \tag{1}
\]
Reducing (1) in A gives
\[
 G[F_Q]=-\kappa\sigma^S.              \tag{2}
\]
This is the full mixed-polar identity, not a determinant or Smith-count
surrogate.

## 2. Exact inverse and the restricted image

Put Delta=27 sigma^9-32.  Direct reduction modulo F gives
\[
 G^{-1}=
 -\frac{24}{\sigma^6\Delta}
 +\frac{64X}{\sigma^{12}\Delta}
 +\frac{72X^2}{\sigma^9\Delta}
 \quad\text{in }A\otimes_{\mathbb Q[[\sigma]]}\mathbb Q((\sigma)).
                                                        \tag{3}
\]
The exact resultant control is
\[
 \operatorname{Res}_X(F,G)=8\sigma^{27}\Delta,
 \qquad
 \det(m_G)=\frac{\sigma^{27}\Delta}{32},              \tag{4}
\]
where the second equality uses the monic normalization (F/4).  Equation
(4) is only a check that the finite algebra is the intended one; the
obstruction below uses the (X^2)-coordinate of the actual image of (F_Q).

Write
\[
 [F_Q]=h_0+h_1X+h_2X^2\quad\text{in }A.
\]
Combining (2) with (3) forces the literal coefficient equation
\[
 \Delta h_2+72\kappa\sigma^{5m-1}=0.                  \tag{5}
\]
There is no division by a (Q)-coefficient in (5), so it remains a necessary
condition on every coefficient/rank/degree-drop stratum.

### Scale (m=1)

Here F_Q has X-degree at most 1.  Therefore h_2=0, while
(5) becomes 72 kappa sigma^4=0, impossible for kappa != 0.
Thus the literal native m=1 Q-image cannot satisfy the full Keller
identity for this fixed P, including all lower-degree and zero-leading-
coefficient specializations.

### Scale (m=2)

Let (q_{ij}) denote the coefficient of (x^iy^j) in (Q).  Reducing the
full native image gives exactly
\[
 h_2=3q_{30}\sigma^7+3q_{31}\sigma^6+3q_{32}\sigma^5
    +3q_{33}\sigma^4+3q_{34}\sigma^3+3q_{35}\sigma^2
    +3q_{36}\sigma.                                  \tag{6}
\]
The x^4-terms reduce through X^3=X sigma^3-sigma^9/4 and hence
cannot add an X^2-coefficient.  Consequently Delta h_2 has only
sigma-orders 1,...,7 and 10,...,16; its sigma^9-coefficient
is zero.  In contrast, the sigma^9-coefficient of the second term in
(5) is 72 kappa.  Equation (5) is therefore impossible for every
native m=2 Q, with no generic-rank assumption.

This gives a finite necessary-condition obstruction for the actual-Q
restricted image at m=1,2.  It does not exclude m>=3, where
the X^3-and-higher bands can populate further h_2-orders; a bounded
truncation that is compatible is not a mate construction.

## 3. Opposite-face comparison and the exact sparse capacity control

The obstruction is not an unnoticed use of the odd-scale opposite-face
coupling.  At the sparse opposite face, the leading P-polynomial is
A_0(u)=u^6.  The previously recorded leading coupling row
\[
 mA_0'(u)H_0(u)-2A_0(u)H_0'(u)=0
\]
is satisfied by the collision profile H_0(u)=u^{3m} for every m,
including odd m, since both terms are 6m u^{3m+5}.  Thus the
opposite-face row does not by itself remove the m=1 or m=2 strata
used above.

For reference, the exact opposite blow-up of this same sparse (P) is
\[
 \Psi(s,u)=s^4P(1/s,u)=u^6-2s^2u^5+s^4u^4+s^3,
\]
\[
 H=4\Psi-s\Psi_s=4u^6-4s^2u^5+s^3,
 \qquad B=\Psi_u=6u^5-10s^2u^4+4s^4u^3,
\]
and the resultant is exactly
\[
 \operatorname{Res}_u(H,B)=-64s^{15}(128s^9-729).       \tag{7}
\]
Therefore B_extra=15, the opposite polar order is
6*5+15=45, and the primary order from (4) is 27.  The residual
affine critical length in this P-only control is
\[
 9=81-27-45=(4-1)(6-1)+4\cdot2+1-15.
\]
This is an exact capacity check, not an attainable universal upper bound:
the sparse (P) has no claimed Keller mate, and (7) does not prove a bound
for the full retained-prefix family.  In particular, no contradiction is
being inferred from determinant/Smith counts alone.

## 4. Verdict and limits

The full mixed-polar identity yields a genuine restricted-image obstruction
for the literal native Q rectangle at scales m=1,2 for the sparse
q=3,r=2 seed.  It survives all coefficient zeros, degree drops, and the
only primary rank issue (the X^3-coefficient of F is a unit).  It is
not yet a positive B_extra theorem, an all-m obstruction, a
source-level implication, or a statement about the enlarged retained-prefix
family.  Those implications remain open.  The exact replay is

    python3 research/r30-general-polar-rules/check_q3_actual_q_mixed_polar.py
