# One cancellation scalar on the entire outer Newton chain

26 September 2026. AUTHOR PROOF; independent mathematical review required.
Consumer: W16_SCOPE_ASSEMBLY. Read base e1f16a1a63a7928f02d73c31127039eb6d095cb0.
Existing owner: q2-pure-beta-field-transfer. No graph promotion or full
nondividing exclusion is claimed.

This supplies a missing consequence of the outer-face argument. The two
extreme common-power constants are NOT independent once all connecting
outer faces of the SAME polynomial pair are retained. The earlier warning
not to assume their equality was appropriate, but equality can now be proved.

## 1. A polynomial lemma with all hypotheses explicit

Let P,Q be nonconstant elements of C[x,y]. For a nonzero real weight v,
write d_v(P) for the maximum of v dot (i,j) on the finite support and P_v
for its initial polynomial. Let C be a connected closed arc of weights.
Assume for EVERY v in C:

1. d_v(P), d_v(Q) are strictly positive;
2. {P_v,Q_v}=0 in the original source bracket {x,y}=1;
3. d_v(Q)/d_v(P)=k/h, where h,k are fixed coprime positive integers.

Then there is ONE lambda in C* such that

    Q_v^h = lambda P_v^k                 for every v in C.       (1)

Proof of existence at each v. For E_v=v_x*x*d_x+v_y*y*d_y, contract
 dP_v wedge dQ_v=0 with E_v. This gives

    d_v(P) P_v dQ_v = d_v(Q) Q_v dP_v.

Thus d(Q_v^h/P_v^k)=0. A rational function in C(x,y) annihilated by
both source partial derivatives belongs to C, giving a nonzero scalar
lambda_v. This uses neither integrality nor a guessed common root.

Proof of synchronization. The supports are finite, so the arc is cut by
finitely many rays where an exposed face changes. On an open interval
between rays the two initial polynomials are single fixed monomials.
Their coefficients do not depend on v; therefore lambda_v is constant
on that interval. At a tie ray v0, take a secondary initial form of the
polynomial identity Q_v0^h=lambda_v0 P_v0^k on either side. Initial forms
respect multiplication, so the same lambda_v0 is the scalar on each
adjacent interval. This propagates across all tie rays. The identical
argument on the endpoint face matches the one-sided limit to the full
endpoint polynomial, not just to its exposed vertex. Connectedness proves
(1). The case of a degenerate single-ray arc is immediate. QED.

This is a statement about a connected family of INITIAL IDENTITIES. Equality
of degree ratios at two isolated ends alone is insufficient.

## 2. Exact W16 application

Fix one centered polynomial Keller pair P,Q in the actual intersection
I_(q,e) for

    x=u^(-q), y=u^(q+e)c-u^e, gcd(q,e)=1,
    {P,Q}=kappa in C*.

Use the preceding ramified-pure-beta-descent-20260926.md only with its
stated source hypotheses. It supplies:

* both extreme signs for w=(q,-e): l(P),l(Q)<0<u(P),u(Q);
* positive source degrees on the closed half-circle e*v_x+q*v_y>=0;
* the strict outer degree inequality in its interior, hence vanishing of
  every outer initial Jacobian;
* the common rational degree ratio on that half-circle, including w and -w.

The endpoint initial Jacobians are supplied separately by the homogeneous
no-pair and sign argument. Thus every hypothesis of section 1 holds. The
e=1 version of these inputs has an independent review at
review-two-ended-descent-20260926/review.md. The ramified extension still
requires its own independent review; this note does not relabel that review.

For a terminal nondividing pair write

    P_+=a_+ H_+^h, Q_+=b_+ H_+^k,
    P_-=a_- H_-^h, Q_-=b_- H_-^k.

The conclusion is

    b_+^h/a_+^k = b_-^h/a_-^k = lambda.                (2)

The roots H_+,H_- need NOT be equal. They can have different nonzero weights
and different zero divisors. What is synchronized is the scalar in the
polynomial power identity, not the roots or their separate coefficients.

## 3. Simultaneous NONDIVIDING power cancellation

Set

    T=Q^h-lambda P^k.

T is nonzero: otherwise P,Q would be algebraically dependent, contradicting
kappa!=0. It lies in the SAME intersection I_(q,e). Equation (1) proves

    d_v(T)<h*d_v(Q)=k*d_v(P)             for every outer v.       (3)

In particular if u(P)=h*a,u(Q)=k*a and
l(P)=-h*b,l(Q)=-k*b, where a,b are positive integers, then

    l(T)>-hk*b,             u(T)<hk*a.                         (4)

Both inequalities use the SAME lambda and the SAME T. They hold even when
h,k>=2, not just on the divisible branch handled by a target shear.

The exact remaining differential identities are

    {P,T}=h*kappa*Q^(h-1),
    {Q,T}=lambda*k*kappa*P^(k-1).                              (5)

Put c=q-e and L=hk-h-k. Comparing the maximum and minimum source weights
in the first identity gives the combined necessary interval

    -hk*b < l(T) <= -b*L+c,
     a*L+c <= u(T) < hk*a.                                   (6)

For example, the upper bound on the largest weight of a bracket is
u({P,T})<=u(P)+u(T)-c; its right-hand side in (5) has largest weight
(h-1)k*a. The minimum-weight inequality is the reversed one. No sign of
c is assumed. The second identity must also be kept; it is not a license
to divide by P, Q or a vanishing coefficient.

Replacing Q by T is NOT a polynomial target automorphism when h>1.
The new bracket in (5) is not constant. Thus (3)-(6) do not finish a
Euclidean algorithm, give fractional-power shears, or close the nondividing
case. This limitation is part of the theorem, not an omitted endpoint.

## 4. Concrete falsifier: two ends are not enough

In the q=2,e=1 source ring let

    H_+=x*(x*y^2-1), H_-=y,
    P=H_+^2+H_-^2, Q=H_+^3+2*H_-^3.

Both extreme pairs for weights (2,-1) and (-2,1) commute. Their constants
are respectively 1 and 4. At the connecting outer weight (-1,2), however,

    P_v=x^4*y^4+y^2,
    Q_v=x^6*y^6+2*y^3,

and {P_v,Q_v} is not zero. This is not a Keller pair. It precisely refutes
synchronization from the two isolated end tests while satisfying ring
membership. The complete connecting-face hypothesis is indispensable.

Changing the coefficient 2 to 1 gives an algebraic control in which the
single power difference shrinks both ends; that control is still not
claimed to have nonzero constant Jacobian.

## 5. Consumer and next exact task

After independent review, retire the freedom to choose lambda_+ and
lambda_- independently in this pure-beta terminal system. Use one T with
all outer leading forms canceled, (5), the entire membership normal form,
and both bounds in (6). A failed proof must identify a failure of an actual
outer-face input or of propagation across a tie ray; a finite passing row
cannot supply or refute the theorem.

The unresolved objective is to contradict this jointly constrained
NONDIVIDING polynomial system, or to construct a lawful further reduction
preserving its original constant-J pair. No universal mixed-beta outer-face
hypothesis is supplied here. Source-wide W16 closure remains open.
