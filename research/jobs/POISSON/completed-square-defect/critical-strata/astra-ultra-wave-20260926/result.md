# Exact critical-point elimination for the completed-square family

MODE / RESULT: DISCOVER, genuine narrowing. This is an exact necessary-and-
sufficient finite parameter criterion, not a proof that its critical-free
locus is empty and not an admitted candidate. No mate search was performed.
The parent requested freezing this narrowing after separate possible blanket
native-mate obstructions emerged; those obstructions are not premises here.

## Frozen problem and source adapter

Work over C, characteristic zero. The frozen source is section 4A of
`research/coord-20260926/replenishment/poisson-proposal.md`, base
`fee96b67c543684cac7a329bba8dca8c3d714fb7`, SHA-256
`d209784b7d5745dd93eeb301cbf77397416de316ace4f27ed58a77b820cf9eab`.
The native ring is B2=C[q,w,r]/(q²r-w(w-1)), with
{q,w}=q², {q,r}=2w-1, {w,r}=2qr. The positive sign in the last bracket
is important. Native bracket compatibility was checked from the existing
`native-bracket-structure/poisson-generators/low-first-20260926/result.md`.

Take

    F = λrw² + [q(w-v)+(aw+b)]² + C(w),
    λbv ≠ 0, v ≠ 1, 1 ≤ deg C ≤ 3.

Put A=w-v, B=aw+b, U=qA+B, H=λw³(w-1),
K=C′=k₀+k₁w+k₂w², and R=6w²-(5+4v)w+3v.
The constant coefficient of C is irrelevant. On q≠0, coordinates are q,w,
r=w(w-1)/q², and F=H/q²+U²+C. No other source is substituted.

The q=0 native boundary consists of the whole lines w=0 and w=1.
Near either line, q,r are local coordinates because the relation's w
partial is nonzero. Along w=0 the actual local q derivative is -2bv;
along w=1 the actual local r derivative is λ. Thus both whole lines are
regular. This native computation makes no whole-plane decoder assertion.

## Exact elimination and retained exceptional strata

Define the two cleared partial derivatives and a cubic combination:

    e = q³F_q/2 = A²q⁴+ABq³-H,
    N = q²F_w = H′+q²[2U(q+a)+K],
    D = AH′+2H = λw²R,
    J = AN-2e = D+2aA²q³+A(2aB+K)q².

When A≠0, e=N=0 iff e=J=0. Introduce the following explicit polynomial:

    T = 16 A³H³a⁴ - 8 A²BDH²a³ - 16 A²DH²Ka²
        - 8 AB³H²Ka³ - 12 AB²H²K²a² - 2 ABD²HKa
        - 6 ABH²K³a - AD⁴ + 2 AD²HK² - AH²K⁴ - B²D³K.
    Z(w) = T/(λ²w⁶).

The displayed quotient is polynomial identically. The exact resultant is

    Res_q(e,J) = -A⁵ λ² w⁶ Z(w).

Here the resultant has declared degrees 4 and 3. If J drops degree (in
particular a=0), the specialized determinant gains only powers of the
leading coefficient A² of e. Thus for every w≠v its vanishing is still
EXACTLY equivalent to a finite common root of the actual e,J. No leading
coefficient of K, J, or Z is inverted.

The degree of Z is at most 11. Its degree-11 coefficient is

    -(k₂²-36λ)².

The identity therefore retains the essential k₂²=36λ infinity stratum;
one must use the actual degree of Z there. Further degree losses and Z=0
identically are retained rather than discarded. Direct evaluations give

    Z(0) = k₀v[(k₀+2ab)³-27λb²v²],
    Z(v) = -8λv³(v-1)³(av+b)²K(v),
    Z(1) = λ(v-1)³ Q₁,
    Q₁ = λ(v-1)²+(a+b)²K(1).

All finite exceptions have the following exact interpretation:

* w=v: e=-H(v)=-λv³(v-1) is a nonzero constant. There is no critical
  point here, regardless of a resultant zero or degree loss.
* w=0, q≠0: e=0 uniquely forces U=0, q=b/v. Then N=q²k₀.
  Thus this native point is critical exactly when k₀=0.
* w=1, q≠0: e=0 forces U=0. A nonzero q exists exactly when a+b≠0,
  and q=-(a+b)/(1-v). The second equation holds exactly when Q₁=0.
  If a+b=0, Q₁=λ(v-1)²≠0, so Q₁=0 alone is the exact criterion.
* w outside {0,1,v}: a zero of Z gives a finite common root of e,J,
  and e(0,w)=-H(w)≠0 forces q≠0. Hence it is an actual critical point.

These statements perform the required q-saturation at the level of exact
complex points: q=0 artifacts at w=0,1 are explicitly removed and their
actual nonzero-q possibilities are separately tested. No claimed equality
of unsaturated polynomial ideals is needed.

## Complete finite criterion

For every allowed parameter, F has no native critical point if and only if

    k₀ ≠ 0, Q₁ ≠ 0, and
    Z(w) = c w^m (w-v)^n

for some c∈C*, integers m,n≥0 with m+n≤11. The Q₁ condition is redundant
once the displayed monomial identity holds, but is kept to expose the w=1
exception explicitly. Z identically zero always gives critical points by
choosing w outside {0,1,v}; it is never a critical-free exception.

Proof: the preceding resultant argument gives a critical point at every
root of Z outside {0,1,v}; the two additional explicit conditions remove
the genuine critical possibilities at 0 and 1. The fundamental theorem of
algebra then says that a nonzero Z with no other roots has exactly the
stated form. Conversely that form and the explicit conditions exclude
all the listed strata, and the native q=0 boundary is regular.

Equivalently, the remaining locus is a union of 78 explicit coefficient
systems, indexed by m+n≤11, with c≠0 and the original parameter inequations.
This includes constant Z and every exceptional degree. It is a finite exact
algebraic characterization, not evidence that any one system is consistent.

## Behavioral checks and limitations

Run `python3` on the adjacent `check.py`. The exact checker reconstructs F,
differentiates it, computes the abstract resultant independently, and checks
all three exceptional evaluations. An independent algebraic critical-point
control uses a=0,b=λ=1,v=2,C=w. Its degree-11 Z takes values -214,2,-64 at
0,1,2; gcd calculations exclude all reconstruction denominators, and exact
polynomial remainders verify e=N=0 after substituting
q=(D²-H)/D at any root of Z. This is a behavioral oracle beyond merely
checking the printed resultant identity.

Further controls verify the actual native critical point q=1/2,w=r=0 for
C=w²; verify that the native function q has no critical point by the unit
ideal (q²,2w-1,q²r-w(w-1)); retain the false w=v resultant roots; and detect
a deliberate sign mutation of C′. All checks pass with exact arithmetic.
No finite sampling is used as a universal theorem.

A native critical point at w=0,q≠0 does NOT lift through the decoder,
because its equations w=D²=0 and q=xD would imply q=0. Points with w≠0,
q≠0 do lift: choose D²=w, x=q/D, y=(D-1)/x²; the local Jacobian of
(q,w) is 2q²≠0. Thus torus criticality alone must not be blindly promoted
to a decoded-plane critical point on the w=0 exceptional stratum.

FIRST GAP: consistency or emptiness of the residual 78-system monomial
locus is not settled. Neither a uniform critical-point theorem nor a
critical-free member of this family has been produced.

SURVIVING CONDITIONAL SUFFIX: any parameter with k₀=0, Q₁=0, Z=0, or a
root of Z outside {0,v} fails native critical-freeness, with the explicit
construction above. An arbitrary exact parameter can be decided by this
finite criterion with no mate-degree cutoff.

NON-CLAIMS: no native mate, admission, complete no-mate theorem, unrestricted
JC2 result, or arbitrary-plane-mate exclusion is proved by this packet.

NEXT DISTINCT ACTION: if critical geometry is independently needed, solve
the coefficient systems, beginning with k₂²=36λ and av+b=0 or K(v)=0;
otherwise prioritize independent review of the parent's separate bottom-row
obstruction. The reported line-injectivity/collision route, if validated,
would exclude native pairs without resolving this critical-free locus;
collision is not automatically inherited by an arbitrary plane mate.
