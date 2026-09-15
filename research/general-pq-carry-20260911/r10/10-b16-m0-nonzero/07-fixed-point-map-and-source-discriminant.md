# R10-10: exact source fixed-point map and pulled-back discriminant

Decision: FOLLOW THROUGH / INVENT NEW PATH from the universal companion factorization.
Status: AUTHOR PROOF of the identities below. They retain the full actual `m0!=0` source algebra but do not by themselves prove emptiness.

Fix one paired source branch and write

    b=xi^2 != 0,   m=m0 != 0,   u=m/xi,
    P(z)=z^4+u*z^3-z^2+u*z=z*C(z),
    C(z)=z^3+u*z^2-z+u.

For the actual source put

    D(y)=q^4-2*m*q^3+4*b*y*q^2-8*m*b*y^2*q-16*b^2*y^3.

The complete scalar residual is equivalently

    D=(8/3)*A*B,
    B=4*y*A'-6*A+3*q^2-3*m*q+2*b*y.                       (1)

No factor of `A`, `B`, `D`, a discriminant, or a Jacobian minor is inverted below.

## 1. A rational self-map whose fixed divisor is exactly the source divisor

Define

    phi(y)=P(2*xi*y/q(y)).                                (2)

Clearing only the displayed power of `q`, direct expansion gives the polynomial identity

    q(y)^4 * (y-phi(y)) = y*D(y).                         (3)

This is exactly the source-allocation identity of note 05, now read as a fixed-point equation. Since `q(0)=m!=0`, the marked origin is a genuine finite fixed point. Its multiplier is

    phi'(0)=2,                                            (4)

so its fixed-point index is `1/(1-phi'(0))=-1`.

At infinity, `2*xi*y/q(y)=O(y^(1-d))`, hence `phi(y)=O(y^(1-d))`; in particular infinity maps to the marked origin and is not a fixed point for `d>=2`.

The numerator of `phi` and `q^4` are coprime: at a root of `q`, the cleared numerator has value `(2*xi*y)^4`, and `q(0)=m` excludes `y=0`. Hence `phi` has degree `4d`. Formula (3) therefore lists its complete finite fixed divisor, with multiplicity: the marked point `y=0` plus the degree-`4d` divisor `D=0`.

## 2. Pullback to the quartic intersection polynomial

Set

    R(z)=q(P(z))-2*xi*C(z).                               (5)

As in notes 05--06, a hypothetical source solution supplies a literal factorization

    R=H*K,   deg H=deg K=2d,                              (6)

where `H` is the scheme-theoretic factor corresponding to `A` and `K` is the complementary factor. Neither factor need be reduced.

At a point of the fixed divisor represented on the source branch by `y=P(z)`, so that `R(z)=0`, differentiation of (2) gives the exact identity

    1-phi'(P(z)) = z^2*R'(z)/(2*xi*P(z)).                 (7)

Proof. Put `z(y)=2*xi*y/q(y)`. Then

    z'(y)=2*xi*(q-y*q')/q^2.

At `R(z)=0`, `q(P)=2*xi*C=2*xi*P/z`. Therefore

    phi'(P)=P'(z)*z*(2*xi-z*q'(P))/(2*xi*P).

On the other hand, using `C=P/z`,

    z^2 R'
      = z^2*q'(P)*P' - 2*xi*z^2*C'
      = z^2*q'(P)*P' - 2*xi*(z*P'-P),

which is equivalent to (7). QED.

For a simple root of `R`, the fixed-point index is consequently

    iota(z)=2*xi*P(z)/(z^2*R'(z)).                        (8)

Repeated roots are retained by interpreting the same expression as a residue of the rational differential in the next theorem rather than by dividing by `R'` pointwise.

## 3. Exact global fixed-index sum, including repeated roots

Consider

    omega = 2*xi*P(z)/(z^2*R(z)) dz.                      (9)

Because `R(0)=-m` and `P(z)=u*z+O(z^2)` with `u=m/xi`,

    Res_(z=0) omega = -2.                                 (10)

At infinity the residue is zero: `deg R=4d`, while `deg P=4`, and `d>=5`. The residue theorem therefore gives

    sum_(alpha: R(alpha)=0) Res_alpha omega = 2,          (11)

where roots are counted by their local residue, so no squarefreeness hypothesis occurs. At every simple root this local residue is exactly (8).

Together with the marked-origin index `-1`, (11) recovers the rational-map fixed-point identity `sum iota=1`. Thus the total source index is a theorem, but it is not yet a contradiction: the required new information must distinguish the `H`-part from the complementary `K`-part.

This gives a precise terminal subtarget:

> compute or constrain
>
>     I_H = sum_(H(alpha)=0) Res_alpha omega
>
> from the differential factor relation (1), and show that no degree-`2d` factor `H` with the actual source norms can realize it.

A calculation of only the total sum (11) is tautological and must not be mistaken for source exclusion.

## 4. The differential row gives a square discriminant modulo A

Differentiate `D=(8/3)AB` and reduce modulo `A`. Since modulo `A`

    B = 4*y*A' + L,
    L=3*q^2-3*m*q+2*b*y,

one obtains

    3*D' = 8*A'*(4*y*A'+L)             mod A.

Equivalently,

    (8*y*A'+L)^2 = L^2+6*y*D'          mod A.             (12)

This is a scheme-theoretic congruence in `S[y]/(A)`; it remains valid on repeated-root and nonreduced strata.

There is also the following literal global identity, useful for keeping track of what (12) forgets. From `D=(8/3)AB` and `B=4yA'-6A+L`, set

    U=2*B-L=8*y*A'-12*A+L.

Then direct differentiation gives

    U^2-(L^2+6*y*D') = -8*A*(3*B+2*y*B').                 (13)

Thus (12) is not an independently imposed square condition: (13) is its exact cofactor certificate.

## 5. Source-curve pullback of the discriminant

Let `w` be an independent symbol standing for `q'(P(z))`, and put

    Q=2*xi*C(z),
    L_s=3*Q^2-3*m*Q+2*b*P(z),
    S0(z)=6*z^3+6*u*z^2-5*z+3*u.                         (14)

Evaluate the total derivative of `D(y,q(y))` on the source branch `y=P(z), q=Q` with derivative value `w`. A direct polynomial expansion gives

    L_s^2 + 6*P * D'_s
      = 4*xi^4*C^2*S0^2
        +48*xi^3*z*C^3*(P'*w-2*xi*C'),                   (15)

where `D'_s = D_y(P,Q)+D_q(P,Q)*w`.

For the actual graph, `w=q'(P)` and

    R'=P'*q'(P)-2*xi*C'.                                 (16)

Hence (15) becomes

    L_s^2+6*P*D'_s
      =4*xi^4*C^2*S0^2+48*xi^3*z*C^3*R'.                 (17)

Modulo `H`, one has `R=0`, `P=y`, `Q=q`, and the algebra isomorphism of note 06 identifies (12) with a square congruence whose defect from the explicit source square `4*xi^4*C^2*S0^2` is exactly the intersection derivative term

    48*xi^3*z*C^3*R'.                                    (18)

Every multiplier in (18) other than `R'` is a unit modulo `H`: `xi` is a source unit, `z` and `P=zC` are units by note 06, hence `C` is a unit. Consequently the only way the pulled-back discriminant equals the tangent source square modulo a component is controlled exactly by the ramification/intersection derivative `R'`; no source discriminant or critical-value denominator has been introduced.

This sharpens note 05's transversality statement. At a common root of `H` and `R'` the differential discriminant specializes to the explicit square on the right of (17). It does not by itself exclude the root, and no sign choice is made.

## 6. What this proves and the next gap

The quartic source norm is now linked to a degree-`4d` rational dynamical object with a complete, all-multiplicity index formula. The full differential row supplies the exact square congruence (12)--(18). Neither statement discards the cancellation stratum `H(-u)=0`, the possible repeated common-root stratum, a zero coefficient, or a discriminant-zero fibre.

The remaining terminal obligation is narrower than in note 06:

1. split the exact residue sum (11) between `H` and `K` using (1)/(12), or
2. derive from (17) a norm/resultant relation on `H` incompatible with
   `Res(H,P)=-m^2/(4lambda)` and `H(0)K(0)=-m`, or
3. prove an equivalent polynomial identity in the finite source algebra forcing a unit into the tail ideal.

Do not promote (11) or the fact that the discriminant is a square modulo `H`: over a reduced finite algebra a unit can have componentwise square roots. The load-bearing step is a source-compatible GLOBAL choice/norm relation, not local squareness.
