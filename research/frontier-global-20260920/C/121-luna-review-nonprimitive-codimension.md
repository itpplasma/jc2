# Luna review: nonprimitive codimension and generic infinity

VERDICT: REPAIR

REVIEWED SCOPE:

- Frozen research/unblock-round-20260920/torsion/30-nonprimitive-infinity-m-prime-greater-than-one.md, sections 2--3 only, with the cusp-cell definitions in notes 26 and 28. I did not re-review Lemma L's van-Kampen proof.
- I checked input ownership first. At the frozen commit there is no existing Luna review of torsion/30; nearby review files concern other torsion/C nodes. No repository file was edited.

FROZEN INPUTS:

- Research commit: a8b37e0b370311bbf0ac55f0bb1a97afe14b4aa1 (tree 31333ecdb1e67ebecf82de922840a7a249a75295).
- Note 30 SHA-256: 20f59591a7d37b433bb52663af00b54367f8240a8f2a5893cbba4e97fbf5d8b5.
- Note 28 SHA-256: 1c520074c34ee133f9e66e71f152d4a41355137ab89b0a4a2991ebd91a71cab2; note 26: 9291be186ca50f04385eeb2949bfb47dc570f9f7ddc386c4204bb0dc4df7eb37.
- sage/mprime_certificates.sage SHA-256 2292896cff8cd16cbeb9e934344d4294304f998083df39b48e284d77fdb33931; frozen log SHA-256 ec8e06fd4ff59744df2a5ec2664c0c8acced0feffccc2e28e1e50752481f36ea.

FIRST BAD BRIDGE:

The universal cusp-cell codimension claim is correct after making its
dimension argument and its closure convention explicit. The first false
transfer is the unqualified sentence in note 30 section 2 that the same
count applies to the fixed-linear strata, followed by the assertion in
section 3 that the fixed-p special-infinity strata inherit the same
identification. A fixed-p slice can turn the nonbirational locus into a
divisor, so deleting it need not preserve the base fundamental group.

EVIDENCE -- UNIVERSAL CUSP CELL:

Put S=n1+n2, n1=m'r, n2=m's, m'>=2, 1<r<s, and let
0<=c<=n1-1. The parameterization used in note 28,

  p'=w a, q'=w b,

with deg(w)=c, has dimension S-c, including the two integration constants.
For a nonbirational pair of degree k>=2, k | m', use

  p=P(g), q=Q(g), deg(g)=k, g monic, g(0)=0.

Writing h=deg gcd(P',Q'),

  gcd(p',q') = g' gcd(P'(g),Q'(g)),
  deg gcd(p',q') = k-1+k h.

This is a degree identity over C, including multiplicities. To lie in the
incidence cell with a common factor of degree c, it is enough to take

  h >= h0 := max(0, ceil((c-k+1)/k)).

The image dimension is therefore at most

  D(k,c) = (k-1)+S/k-h0,

since the reduced pair with derivative gcd degree h0 has dimension at most
S/k-h0. (On the exact-gcd open stratum, the congruence
c=k-1+k h gives the same formula with equality in the parameter count.)
Consequently

  C(k,c) := (S-c)-D(k,c)
    >= (S-c)-(k-1)-S/k+(c-k+1)/k
     = ((k-1)/k)(S-c-k-1).

The final inequality uses h0 >= (c-k+1)/k. Set T=S-c. Since
c<=n1-1, T>=n2+1; since k | m' and s>=3, n2>=3k, hence T>=3k+1.
Thus

  ((k-1)/k)(T-k-1) - (T-3)/2
    = ((k-2)(T-2k-1))/(2k) >= 0.

Finally (T-3)/2 >= (n2-2)/2 >= 2. Hence the advertised codimension
>=2 is valid for every m'>=2, every c, and every divisor k>=2 of m'.
If the cell means exact gcd degree, incompatible congruence classes are
empty; the incidence-cell calculation above is the stronger statement
needed for note 28's affine parameter space.

I independently enumerated 2<=m'<=30, 2<=r<s<=20, all 0<=c<n1, and all
k | m': 1,693,244 cases, no violation, and minimum nonempty codimension 2
(the boundary is m'=2,(r,s,c)=(2,3,3)). This is only an oracle check; the
displayed dimension proof is the argument.

EVIDENCE -- DELETING Bad:

The phrase “same codimension” is valid in the universal cell because the
free constant-term translations act freely on the affine coefficient chart,
and the nonbirational locus and its closure are translation saturated. Thus
the u-quotient (and also a quotient by u,v, if that is the chosen chart)
preserves codimension. The source should define

  C = closure(im(NB intersect Y_c)) subset B'
  and use B'' = B' minus C,

not leave Bad as an unspecified constructible image. In natural coordinates
B' is affine space: fix the p constant term after the u-quotient in the
w,a,b parameterization (with any q constant retained as a coordinate).
Since C has complex codimension at least two, general-position perturbation
of loops and null-homotopies gives

  pi_1(B' minus C) -> pi_1(B')=1

as an isomorphism. This is the legitimate repair of the section-2 deletion
step, conditional on the already-scoped Lemma L inputs. If Bad means only
the nonclosed image, replace it by its closure; this only removes more base
points and ensures that every remaining u-line is birational.

COUNTERCONTROL -- FIXED-p DOES NOT INHERIT CODIMENSION TWO:

Take the ordinary maximal cusp cell (n1,n2,c)=(4,6,3), fix

  g=x^2, P(z)=z^2+z, p=P(g)=x^4+x^2, p'=2x(2x^2+1).

The fixed-p c=3 cell is q'=p'B, with B monic quadratic; it is an affine
3-space of monic degree-6 q's. Writing

  B=(3/2)x^2+mu x+nu,

integration gives

  q=x^6+(4/5)mu x^5+(nu+3/4)x^4+(2/3)mu x^3+nu x^2+C.

The nonbirational sublocus q=Q(x^2) is exactly mu=0 (generically the
reduced P',Q' share the root -1/2); it is a divisor in this fixed-p
3-space. Therefore its complement has a meridian and

  pi_1(C^3 minus {mu=0}) = Z,

not the simply connected base asserted by the codimension-two transfer.
This does not refute the universal-cell estimate: in the full (p,q) cell
the same locus has codimension two, exactly as the formula predicts. It
does refute using that formula unchanged for fixed-p or arbitrary joint
linear slices. Such a slice needs a separate meridian/monodromy argument,
or must be excluded from the claim.

EVIDENCE -- GENERIC INFINITY:

For a birational type (n1,n2) curve, the projective closure has degree n2,
one branch at [0:1:0], and

  delta_aff + delta_infinity = (n2-1)(n2-2)/2.

The statement that generic infinity minimizes delta_infinity is a standard
upper-semicontinuity consequence for the fixed-degree projective family
(restricted to the birational open); it should be cited or stated, not
inferred from the (4,6) example alone. For an ordinary member of the c-cusp
cell, a generic direction (alpha,beta), avoiding the infinity direction,
has

  N = delta_aff + (n2-1-c)

distinct singular fibres: one for every ordinary node/cusp and the simple
roots of (beta p' - alpha q')/w. This count is independent of the
nonprimitive gcd once delta_infinity is fixed. A special-infinity member
that remains ordinary has larger delta_infinity, hence smaller delta_aff,
and is on the corresponding direction-Sigma; this is the correct
generic-infinity extension. “Every direction” must be read as “every
sufficiently generic direction”, since vertical/tied/tangent directions
are excluded in the definition of the count.

The source's stronger sentence about all special-infinity levels does not
follow: note 30 section 5 explicitly leaves a uniform statement over those
levels open, and its frozen certificates cover only first levels of (4,6)
and (6,9). Moreover special members can be nonordinary, in which case a
drop in total delta does not by itself imply a drop in the number of
singular fibres. The fixed-p linear-stratum claim is also subject to the
codimension-one countercontrol above.

CONDITIONAL SUFFIX THAT SURVIVES:

Subject to the separately reviewed Lemma L/van-Kampen machinery and the
universal cusp-cell group theorem, the following is sound: for every
m'>=2, every c, and every birational ordinary curve in
Y^(n1,n2,c) with generic infinity, the repaired codimension-two deletion
leaves the base pi_1 unchanged; the generic-direction count puts the curve
off Sigma; and n2-n1=m'(s-r)>=2 excludes the graph-dual exception.
Therefore the source's generic-infinity ordinary conclusion pi_1=Z survives
conditionally.

UNNECESSARY DEPENDENCIES:

- No numerical one_curve.sage group computation is needed for the
  codimension or generic-infinity bridge. The frozen mprime certificates are
  exact finite examples, not evidence for all m',c.
- No re-review of Lemma L itself was used; only its stated base-deletion
  interface and the already available universal-cell theorem were consumed.

NON-CLAIMS:

- This report does not certify special-infinity strata at every level,
  fixed-p nonordinary members, or arbitrary joint-linear slices.
- It does not promote note 30 or alter any repository state.

REOPENING CONDITION:

Promote the generic-infinity suffix only after note 30 replaces Bad by its
closed universal-cell locus and either (a) scopes the codimension argument to
the universal/joint space where codimension is actually checked, or (b)
supplies a separate argument for every fixed-p slice. Any claim covering
special-infinity levels beyond the two frozen certificates needs a uniform
stratum theorem, not the finite certificate log.
