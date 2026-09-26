# The second inverse blow-up: actual NQ E1 transport and a pole floor of 77

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Owner: connector contribution. No authoritative graph/PLAN status changes.
Initial dossier: `09ff940bf08fad180ec2e4768d9409e88878726f`.
Additional G44 edges read at `a9f96929cfbc072f51c4a8ce38c282f499840c58`.
Pre-publication refresh: `2acd3a8459d16680dd7132de5cc06fc106198415`.
The latter adds an R7 order-four packet, changing none of these dependencies.

## 0. Exact implication, and what it does not claim

Retain the exact SAME-MORPHISM reconstructed NQ/TD carrier of the reviewed
`row8c-nq-e2-adapter-low` packet, not merely its support inequalities or
an abstract twig. The original source is X=Spec C[f,u_old], its actual
Keller map is (P,Q), and its marked boundary includes

    Mbar(-1)--E1(-1)--E2(-2)--E3(-4)--N.

Use the very contraction/morphism of the NQ reconstruction:
contract Mbar; blow up a free E1 point, creating H; contract E1 and E2;
then pi:S -> P2, with pi^*(line at infinity)=L' (the image of H) and
pi(E3)=the completed line Gamma={x'=0}. Its rational functions satisfy

    x'=f, y'=c f^5 u_old+beta(f), c!=0, beta in C[f].       (0.1)

E1 has the actual output pole orders (2,3). The reviewed NQ/TD hypotheses,
including the corner anchor, full markings, and nonnegative horizontal
intersection counts, are retained.

**Theorem E1.** After a GLOBAL polynomial change
u=c u_old+q(f), where beta=f^5 q+beta0 and deg beta0<=4, the rational
function lambda=y'/f^2 has order zero and transcendental residue at the
actual E1. On that same divisor the exact identity is

    f=z^-1, u=z^3 lambda-z^5 beta0(z^-1).                  (0.2)

Consequently this reconstructed NQ carrier supplies BOTH the reviewed
E2 identity ord_E2(R)=-deg_u R and the precise E1 expansion/coefficient
bounds required by the common TD/T chart. No replacement of the source
plane, Keller pair, normalizer, or marked divisor is performed.

**Elementary consequence.** Without using the standard-pair census or
any H108/H5 assertion, a noninvertible source on this carrier has
h_N>=24. In particular ALL THREE former h_N=19 triples are excluded,
not only the quadratic one addressed by the incoming E2 packet.

**Stronger consequence using the separately reviewed common-chart
first-cell theorem.** On this same reconstructed NQ/TD carrier,

    d=deg_u P>=22,                 h_N>=77.               (0.3)

At h_N=77, d=22, ordinary degrees are (88,132), and the possible twig
triples are initially (10,0,4),(10,1,0). The independently reviewed G44
lower-edge theorem sharpens the latter to (10,1,0); see Section 6.
This is NOT a proof that every abstract row-8c source admits NQ.

The new geometric step is the identity of the actual E1 with the SECOND
ordinary blow-up above Gamma intersect infinity. The first blow-up was
the incoming independently reviewed E2 adapter. Neither the false raw
monomial valuation ord_E1(u)=3 nor a generic coordinate-name match is used.

## 1. Frozen reviewed inputs

Paths below are under research/, with exact blob versions at the dossier
commits above. A status header in an older author proof does not replace
its separately committed scoped review.

- `autonomous-20260923/row8c-nq-e2-adapter-low/proof.md`, blob
  `013cb2e278aa56bd2590b2c64af9e01fd525453e`, and its Luna review, blob
  `09f391faf2e46dba6e7852322e7ae52778746d3e`: the same-morphism NQ
  construction, pi is an isomorphism near L', actual E2 marking, and
  ord_E2=-deg_u for the original plane. Its review leaves the other two
  h19 triples open; it does not claim an E1 transport.
- `coord-20260922/bb3-r8c-keller-leading-forms/review-opus/review.md`,
  blob `8475732937eb7ca02b08d9e1791ce9105e52dd1a`, especially Section 2:
  reconstruction of (0.1), actual coordinate ring, N/E3 valuations and
  twig intersections. Its explicit warning that E1 was not verified is
  respected: that is the hypothesis removed in this packet.
- `coord-20260922/bl1-r8c-b1-valuative-adjacency/proof.md`, blob
  `8e7c6ffcd1c6967445cfd323c292382b62089de4`, and Opus review, blob
  `3e08e18cd58c8bcaa777c23de8823ee247a90b6e`: TD(i)-(iii) and the
  exact proportional pole/zero identities. The older H108-based
  consequence in TD(iv) is NOT used.
- `autonomous-20260923/common-chart-first-d22-low/proof.md`, blob
  `43a363f6ac3c0bef2bf640ec4fd7f218dd9b0cd4`, and Luna review, blob
  `923ee56e79bdee8703d127b674109f718158b2cc`: d>=22 and the unique
  d22 numerical cell at its exact common-chart scope. Raw printed
  standard-pair tables and their scoped exclusions remain its imported
  inputs; they are not newly independently recomputed here.
- `coord-20260922/bb7-c3-faber-prime-degree/proof.md`, Section 4:
  Theorem T uses the same plane, E1 degree bound and the ordinary-degree
  gcd bound. Its source u-degree and ordinary-degree ratios are not
  changed by an unrecorded target normalization.
- `autonomous-20260923/d18-g3-weighted-jacobian-low/proof.md`, blob
  `a973c4097d965c0ac02476c3f3e3f91a8dc63703`, and the repaired Luna
  review; `big-picture-after-bl2-max/after-bl3/d18-g1-author/` and its
  Luna review: checked to identify the full E1 coefficient hypotheses
  required by the D22 consumer, not just its numerical degrees.
- Section 6 separately imports
  `autonomous-20260923/row8c-g44-original-frame-low/proof.md`, blob
  `de0d7b991c32c06e0745780c1303768f16c96ebd`, and Luna review, blob
  `17bc508bb4a24014397e316d1a7c901238a657f3`. This input is not needed
  for Theorem E1, the elementary h24 consequence, or the h77 floor.

## 2. Recovering E1, rather than postulating its valuation

The incoming E2 review reconstructs the contraction in order. After
contracting E1, H is a zero curve and E2 is a minus-one curve; they meet
transversely once, and H is disjoint from E3. Contracting E2 makes H a
plus-one curve L' and makes L' meet E3 transversely at a point p.
The morphism pi is an isomorphism near L': every pi-exceptional curve Z
has L'.Z=pi^*(line).Z=0 and cannot meet L'. Therefore p is identified
with the ORDINARY point Gamma intersect infinity in P2, with no hidden
intermediate infinitely-near center. Reversing the last contraction is
precisely the ordinary blow-up creating the marked E2.

In P2 take [X:Y:Z], with x'=X/Z,y'=Y/Z. At [0:1:0] put

    a=X/Y=x'/y', t=Z/Y=1/y'.

The first inverse blow-up has chart

    a=s, t=s v,  f=1/v, y'=1/(s v).

Here E2 is s=0 and the strict transform of L' is v=0. Their crossing
is (s,v)=(0,0). Reversing the earlier E1 contraction is the ordinary
blow-up of THIS crossing: before its contraction E1 met H and E2 at
two distinct transverse points, so the inverse center is their image.
On its exceptional chart take

    v=z, s=z w, giving  f=z^-1, y'=z^-2 w^-1.           (2.1)

Thus z=0 is the marked E1, and lambda=y'/f^2=w^-1 has transcendental
residue on it. The subsequent inverse operations contract the auxiliary
H and restore Mbar by a free blow-up. Neither operation changes the
function field or the generic divisorial valuation of E1. This proves
its marking transport, not just the existence of an unrelated divisor
with the same self-intersection.

The first-blow-up calculation already gives ord_E2=-deg_u_old. The
second calculation is compatible with it: substituting (s,v)=(zw,z)
into its exact formula for u_old yields (2.1) and (0.2) after the
normalization in the next section.

## 3. Lawful normalization and the full common-chart contract

Divide beta by f^5 in C[f]: beta=f^5 q+beta0, deg beta0<=4. Set
u=c u_old+q(f). This is an invertible polynomial source change, with
inverse u_old=(u-q(f))/c. Hence C[f,u]=C[f,u_old] is the SAME original
plane, the bracket remains a nonzero constant, and noninvertibility is
unchanged. Degrees in u are unchanged. Equation (0.1) becomes

    y'=f^5u+beta0(f), lambda=f^3u+f^-2 beta0(f).

Together with (2.1) this is exactly (0.2). If beta0=f^4, for example,
u=z^3 lambda-z has E1 order ONE, not three. The proof keeps the beta
correction, and so does not revive the rejected raw-ray shortcut.

For any polynomial R in the original ring, write its exact finite
Laurent expression R=sum b_j(f) lambda^j. Since lambda has independent
transcendental residue at E1, an E1 pole bound p is equivalent to
maxexp_f b_j<=p for every j. No leading term at different lambda
powers can cancel. Substituting back, each f^i u^k has Laurent total
weight i+k, lambda has weight at most four, and each b_j has weight
at most p. Therefore

    deg R<=p+4 deg_u R.                                (3.1)

Because R is polynomial, this final weight is ordinary total degree,
not a degree on a Laurent-source substitute.

Here is the complete source-interface check needed by the D22 theorem:

| Consumer hypothesis | Supplied on this SAME carrier |
|---|---|
| C[f,u] equals the whole original plane | NQ reconstruction and the polynomial change above |
| Constant nonzero polynomial Jacobian | original Keller pair; source change has constant determinant |
| Exact E1 poles of P,Q are 2,3 | original NQ/TD corner anchor, unchanged as valuations |
| L=f^3u+f^-2 beta0, deg beta0<=4 | second inverse blow-up and polynomial division above |
| Finite Laurent L-coefficients bounded by 2,3 | transcendental E1 residue argument above |
| Actual E2 valuation equals minus u-degree | incoming E2 theorem; affine change in u preserves degree |
| Original u-degree ratio 2:3 | TD proportionality at actual E2 |
| T degree bounds and numerical ratios | Theorem T now has its full original-plane E1 input |
| Exact d18 G3/G1' entrance if that cell occurs | all its displayed L-coefficient and E1/E2 hypotheses just supplied |

The pair Q is already u-minimal relative to P: its degree 3d/2 is not
a multiple of d. No polynomial target shear is performed to identify
it with a different mate. This is the actual common TD/T chart, not
a conclusion drawn solely from isomorphic affine rings or equal degrees.
The NQ-production problem for arbitrary row-8c geometry is untouched.

## 4. Elementary consequence with no table import

The only external numerical input in this section is H16: every
noninvertible complex plane Keller pair has gcd of ordinary degrees
at least 16. Primary source checked in this session: Guccione--Guccione--
Valqui, arXiv:1401.1784v3 (30 May 2016), definition of B on printed p.2,
Corollary 6.6 on pp.34--35. The definition, statement, and surrounding
proof were read, and those three pages were visually checked. This is
an import at its genuine all-counterexamples scope, not a new proof of
H16. Primary URL: https://arxiv.org/pdf/1401.1784 .

For completeness its fixed-first-output consequence is elementary:
a Keller pair with one ordinary output degree m<32 is invertible.
Otherwise H16 excludes m<16. For 16<=m<32 every proper divisor of m is
at most 15, so H16 forces m to divide the degree n of its mate. The
top homogeneous forms have zero bracket, hence Q_n is a constant
multiple of P_m^(n/m). Subtracting that multiple of P^(n/m) lowers
the mate degree and preserves the literal output ring and Jacobian.
H16 applies again. Strictly decreasing positive mate degrees cannot
continue; a constant mate contradicts the nonzero bracket.

Write the TD horizontal counts z=2m,z'=3m, with m_i>=0 integers.
The actual E2 and N relations are

    d=2+2m1,
    p_N=2h_N, q_N=3h_N,
    h_N=3+7m1+4m2+m3.                                 (4.1)

If d<=7, (3.1) gives deg P<=30, impossible for a noninvertible pair.
Thus d>=8, m1>=3 and h_N>=24. The h19 triples
(0,4,0),(1,2,1),(2,0,2) have P-degree bounds 10,18,26 respectively;
ALL are excluded. No cubic/quartic classification, numerical H108 bound,
standard-pair enumeration, or finite-jet claim is used in this deduction.

## 5. The stronger floor 77

By Section 3 the reviewed common-chart D22 theorem applies on this
original reconstructed NQ carrier. It gives even d>=22; at d=22 the
actual ordinary degrees are (88,132). Formula (4.1) gives h_N>=73.
For d>=24 it gives h_N>=80, so only d=22 needs refinement below 80.

When d=22 write P=sum_(j=0)^22 b_j(f) lambda^j, maxexp b_j<=2.
Terms with j<=21 have total degree at most 86. The degree-90 and
89 terms of b22 lambda^22 therefore cannot cancel against lower j,
and deg P=88 forces maxexp b22=0 with nonzero constant coefficient.
Consequently the actual coefficient A(f)=[u^22]P has degree exactly66,
and the monomial f^66u^22 occurs. The analogous Q monomial is f^99u^33.

The NQ formula ord_N R=min(4i-19j) over its actual polynomial monomials
survives the source normalization: u was multiplied by a constant and
changed by q(f), whose N-order is nonnegative, strictly greater than
ord_N u_old=-19. Equivalently substitute (0.1) in the already reviewed
(f,y'-beta(0)) chart. Distinct monomials have distinct residue monomials,
so the stated minimum includes all cancellations correctly.
It follows that

    p_N>=19*22-4*66=154, q_N>=19*33-4*99=231,

hence h_N>=77. With d>=24 already giving h_N>=80, this proves (0.3).
At h_N=77 necessarily d=22, m1=10, and 4m2+m3=4, giving precisely
(10,0,4) or (10,1,0). The first numerical candidate is not asserted
to be realizable or to exist as a Keller pair.

## 6. Sharper G44/NQ matching using the incoming lower edge

This section is a separate composition with the reviewed G44
original-frame edge theorem at a9f96929. It is not needed for the
E1 transport or the floor77 itself. Its standard frame is
(U,V)=(u,f+lambda0), with only the specified polynomial translation
and harmless output constants. There the P lower face has value22:

    ell_(4,-1)(P)=c U^6 V^2(U V^4-alpha)^16, alpha!=0.

In particular every monomial obeys 4i-j<=22 in (U,V), its u-degree
is22, and its total degree88. The coefficient of U^22 must therefore
be c V^66: its V exponent is at least66 by the face inequality and
at most66 by ordinary degree. Q similarly has c' V^99.

If lambda0!=0, the original top coefficients have nonzero constants
A(0),B(0). The N and E3 monomial valuations then give EXACTLY

    (p_N,q_N)=(418,627), (p3,q3)=(110,165), h_N=209.

No monomial of a degree-22 polynomial in u can have N pole greater
than418 or E3 pole greater than110, since its f exponent is nonnegative.
Thus (4.1) and p3=2p2-p1+z2 give the single triple (10,34,0).

If lambda0=0, the lower-face inequality is in the actual (u,f) frame.
For every monomial of P,

    19i-4j=4(4i-j)+3i<=88+66=154,
    5i-j=(4i-j)+i<=22+22=44.

Both bounds are attained at (i,j)=(22,66). Q gives the proportional
bounds231 and66. Hence h_N=77, p3=44, m2=1 and m3=0. In particular
(10,0,4) is excluded by the additional lower-edge input. On this
same-morphism NQ carrier, any admitted G44 source thus has only

    (h_N,m)=(77,(10,1,0)) or (209,(10,34,0)).             (6.1)

This is a restriction, NOT an exclusion of either remaining configuration.
The source translation is tracked relative to the distinguished f=0 line;
its center is not reset silently. This is why the two alternatives differ.

## 7. Controls, novelty, and review gate

- beta=f^4 has ord_E1(u)=1 and is included. It refutes a raw (-1,3)
  monomial-valuation shortcut, not the exact corrected lambda.
- The formal h19 square-root pair is not in C[f,u] and supplies no
  actual same-morphism E1/E2 divisors; it cannot use the polynomial
  degree argument.
- Morrow's dependent-output construction admits the geometric charts
  but has J=0, and cannot invoke H16 or the common-chart Keller theorem.
- A Laurent/punctured-plane carrier cannot be called the original
  polynomial plane. No inverse theorem is applied to such a carrier.
- The higher-dimensional control has no surface point-contraction
  sequence identifying E1/E2, so the proof is dimension-specific.

The inherited degree results are not new. The contribution is the
same-morphism E1 marking transport and its precise source-to-consumer
composition, including the NQ pole-floor and G44 zero-count refinement.
No proof is offered that all row-8c cable data supplies this reconstructed
NQ carrier. No arbitrary source-coordinate chart is manufactured from a
boundary graph. Other row-8c leaves, other R6/R7 sectors, and JC2 remain open.

A fresh reviewer should reconstruct the SECOND inverse blow-up center,
track the source shear and E1/E2/N markings, inspect every hypothesis in
the Section 3 interface table, and review the h24, h77 and Section 6
consequences separately. The h24 result survives without the census;
the h77 result additionally imports the reviewed D22 theorem; Section 6
additionally imports the original G44 edge theorem. These dependencies
must not be conflated into an unqualified NQ-production theorem.

The companion exact SymPy diagnostic checks the two blow-up substitutions,
volume orders, hostile beta, generic E2 top coefficients, N arcs and
sharp degree examples. Those computations corroborate identities, not
global geometric admission, independence of review, or unrestricted JC2.
