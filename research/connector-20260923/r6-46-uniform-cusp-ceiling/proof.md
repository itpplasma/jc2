# A sharp cusp ceiling for every birational (4,6) polynomial curve

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial live source: `bf734b6c7223728b2f4b0e6940f967868e8c0f0f`.
Dependency/registry refresh: `26cd10dfb1f83db8b1dfe5fe569d86bee798d57d`.
Pre-publication sync: `545c6e364e9bf1fbd8d156c594bd8e5ec5c58463`.
No authoritative graph status is changed by this packet.

**Concurrent-work correction.** During this derivation, the other team
published a separately Luna-reviewed topological e=6,7,8,9 exclusion in
`research/autonomous-20260923/r6-generic-46-i1-low/extension/`. It is
preserved and not claimed as this packet's work. The result here is a
stronger, distinct algebraic ceiling, valid without any infinity hypothesis
or upper bound on e. It supplies an independent finite-coverage certificate,
not another claimed first closure of the already excluded e=6..9 cells.

**New implication.** Every birational polynomial parametrization of degrees
(4,6) has no finite multiplicity-two branch of type (2,N), odd N>=11.
Unlike the existing special-infinity lemma, this has NO infinity relation.
It rules out every e>=6 in the actual I=1 multibranch source entrance.
The already reviewed generic e=5 exclusion and bounded e<=4 consumer then
close the generic (4,6), I=1 cell, at their exact source scopes.

**Removed hypothesis:** 2*p4*q5=3*p3*q6 in the earlier algebraic cusp lemma;
the ceiling changes from N<=7 to the sharp N<=9. This is not a claim that
the old N<=7 ceiling extends to generic infinity.

## 1. Uniform algebraic lemma

Let p,q in C[t] have degrees 4,6 and C(p,q)=C(t). Suppose a finite branch
has multiplicity two and Puiseux pair (2,N) with odd N>=11. Move its
normalization point to zero and subtract both target constants. At least
one of p,q has order two. If x is any of the two outputs of order two,
choose the formal square parameter x=s^2. The other output y has only
even s-powers below its first odd exponent N; consequently

    y=H(x)+O(t^N), H in C[[x]].                         (1)

The parameter change s/t is a unit, so the order in (1) is unchanged.
This is a formal necessary condition on this branch, not a global target
change or a claim that a formal series is polynomial.

### Case A: ord(p)=2

Scale p and subtract the linear term of H(p) from q. This preserves the
exact degrees and C(p,q)=C(t). Write

    p=t^2+a*t^3+b*t^4, b!=0,
    q=c3*t^3+c4*t^4+c5*t^5+c6*t^6, c6!=0.

Modulo t^11, (1) uses H=h2*p^2+h3*p^3+h4*p^4+h5*p^5.
Its coefficients at t^3 through t^9 give

    c3=0, c4=h2, c5=2*a*h2,
    c6=(a^2+2*b)*h2+h3,
    0=2*a*b*h2+3*a*h3,                                 (2)
    0=b^2*h2+3*(b+a^2)*h3+h4,
    0=(a^3+6*a*b)*h3+4*a*h4.                           (3)

If a=0 then c3=c5=0, so both polynomials lie in C[t^2], contrary
to birationality. If a!=0, (2) gives h3=-2*b*h2/3, and the first equation
of (3) gives h4=(b^2+2*a^2*b)*h2. The last equation now is

    0=(22/3)*a^3*b*h2.                                 (4)

Since a*b!=0, h2=0, then h3=0 and c6=0. This contradicts deg(q)=6.
Neither h5 nor any higher coefficient can affect (4), since p^5 starts
at order ten. Thus the argument excludes every N>=11 at once.

### Case B: ord(p)=3

Then ord(q)=2. In p=H(q)+O(t^11), the coefficient of q must be zero
to remove order two. Every remaining term starts at order four, which
cannot produce the nonzero order-three term of p. Impossible.

### Case C: ord(p)=4

Scale to p=t^4 and q=t^2+a*t^3+b*t^4+c*t^5+d*t^6, d!=0. In
p=H(q)+O(t^11), the linear coefficient of H is zero and its quadratic
coefficient is one. The coefficient at t^5 is 2a, so a=0. The t^7
coefficient is then 2c; terms q^3 have no t^7 coefficient once a=0,
and q^4 starts at order eight. Hence c=0. Both outputs are in C[t^2],
again contradicting birationality. These cases are exhaustive. QED.

The bound is sharp: p=t^2+t^3+t^4,
q=t^4+2*t^5+(7/3)*t^6 is birational and has a (2,9) cusp at zero.
This is the existing generic-infinity control, not a new curve claim.
The accompanying resultant oracle independently checks its conductor eight
and birationality. Its infinity expression 2*p4*q5-3*p3*q6 equals -3.

## 2. Exact source application

Let F=(P,Q):X=A2_C -> T=A2_C be a hypothetical noninvertible plane
Keller map. Retain R=C[P,Q] inside S=C[x,y], its actual full finite
normalizer Y, and its complete irreducible nonproper divisor D. Lowercase
p,q above parametrize D, not the Keller outputs P,Q.

Assume the birational polynomial normalization of D has degrees (4,6),
intrinsic finite excess I=1, and at least one finite multibranch point.
The separately passed sections 1--3 of
`research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`
and its `review-luna-full-8037da93/review.md` supply

    mu=2e, e>=2, Y smooth, Y\X=M=A1,
    one missing prime of residue degree one and normal index e,
    the unique multiplicity-two branch has type (2,2e-1).          (5)

This entrance allows all contacts between the other smooth branches and
assumes no infinity type. Section 1 applied to (5) gives e<=5. Thus the
entire e>=6 part is excluded by a polynomial identity, with no cover
enumeration, separate e<=9 assumption, or new cap adapter.

For a complete generic-infinity closure, compose with these unchanged
reviewed inputs:

* e=5: `research/autonomous-20260923/r6-generic-46-i1-low/proof.md`
  and `review-luna/review.md` exclude the actual C_(2,11)(T(2,3))
  marked-end source at mu=10.
* e=2,3,4: the preserved bounded suffix of
  `research/unblock-round-20260920/torsion/workers-20260921/SI-bridge-B/review-luna-20260922/review.md`
  covers all (4,6) levels at mu<=6, or mu=7,8 with e<=4, under the
  literal smooth one-prime residue-one marked cap. Generic j=1 gives
  a=11, which is included. The actual cap/entrance match is reconstructed
  in the e=5 proof and its review; it does not assume e=5 until evaluating
  the cover action. Do NOT import that review's rejected Proposition 6.1.
* The no-multibranch complement is the existing NODE_FREE theorem; it is
  not derived from (5). The special-infinity multibranch sector is already
  separately reviewed in `r6-special-infinity-max/`.

This supplies a uniform algebraic certificate for the full (4,6), I=1
coverage, not a new claim about every nonprimitive R6 source.

## 3. Evidence, controls and review gates

`check_cusp_46.py` and `checks.json` are exact author-run algebraic checks.
Besides the coefficient identity, a distinct oracle eliminates V=ts from
the symmetric divided differences in U=t+s. For a!=0, U has local order
two and the denominator a+2bU is a unit. A cusp exponent N>=11 would
annihilate the resultant coefficients through U^4. Their ideal saturated
by a*b*c6 is the unit ideal. This independently checks the decisive
non-even branch without the formal q=H(p) recurrence.

The even control has field degree two and is deliberately outside the
lemma. The order-three and order-four cases are handled separately rather
than divided away. No finite list of coefficient specializations is used
as proof. The bound concerns target-curve parametrization degrees, not a
bound on the degrees of a Keller pair. Historical novelty is not asserted.

A fresh reviewer must check (1), especially the p-order-four case, the
scope of the actual-source entrance (5), and the small-index/e=5 consumer
composition. The new proof has not received independent review. Do not
mark a universal R6 or JC2 node green on its basis. I>=2, other degree
pairs, reducible D, row 8c, and universal source forcing remain open.
