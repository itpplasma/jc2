# Signed prime-companion obstruction with an actual (4,14) consumer

23 September 2026. AUTHOR-PROOF, not independently reviewed. Owner: Astra Low.
Exact revision, dependency hashes and patch digest are in freeze.json.

## Statements and source carrier

Theorem P. In the actual smooth one-prime residue-one marked-cap contract,
let the full field degree be mu=2e, e>=2, and the literal end be
C_(2,a)(T(2,s)), a positive odd integer, s an odd prime >=5. Put
B=a-2s+3. If B!=0 and gcd(e,B)<=2, the actual plane Keller source is
impossible. This includes negative B and regular signed cap orders +/-1.

Theorem C. A complete irreducible nonproper divisor of a plane Keller map
cannot have birational polynomial normalization of exact coordinate degrees
(4,2s), intrinsic finite excess I=1, and literal first odd infinity index
j=2s+1 or j=2s+5, for any prime s>=5. In particular the (4,14) levels
j=15 and 19 are excluded at every normal index. No cusp cutoff is used.

Keep R=C[P,Q] inside S=C[x,y], L=Frac(S), the actual finite normalizer
Y of R in L, and the original X=Spec S. All retained and missing sheets
and one connector frame remain fixed. The lowercase normalization pair
p(t),q(t) is not P,Q. I is the sum of mult(beta)-1 over finite analytic
branches; finite contacts are unrestricted. The decisive dimension-two
property is that the filled source boundary is the actual S3, which forces
integral homology restrictions on all embedded Seifert pieces. The 3D
control has no such boundary and this proof says nothing about its inversion.

## Exact imports and scope subtraction

The independently reviewed signed T(2,5) packet is
`research/autonomous-20260923/r6-remaining-j-uniform-low/proof.md`, with
`review-luna/review.md`. Its actual-source entrance, signed cap filling,
complete star accounting and source homology argument are reused unchanged.
Its numerical companion inequality D<=5L/3 is NOT imported.

The direct producers (frozen with their reviews in inputs.json) are:

* R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md, sections 0--3:
  I=1 plus a finite multibranch point gives smooth Y, exactly one missing
  A1 of residue one and index e, mu=2e, and an isolated cusp (2,2e-1).
  This source theorem expressly has no coprime-degree restriction.
* w7r3-r6a-cap-si-scope-audit/proof.md, sections 1--3: at degrees
  (m'r,m's), gcd(m',j)=1 supplies the literal cable C_(m',m'rs-j)(T(r,s))
  and the same marked cap. Here m'=r=2, so odd j suffices.
* SI-stein-trace/bridge-b-astra/proof.md, sections 0--4: signed fibre,
  actual retained fillings and full source star, including negative B.
* r6-c25-a17-e5/proof.md and extension.md, source homology and complete
  companion accounting; only the s=5-specific cone arithmetic is replaced.
* R1-TUBE/source-equality-04b870fa-astra/node-free-exclusion.md: the
  complementary everywhere-finite-unibranch complete source is impossible.

Claude's author-only `r6-prime-companion-small-gcd/proof.md`, especially
sections 2--4 and 7, already contains the same prime arithmetic and a
conditional broader consumer. This packet does not claim discovery priority
or review that author. It independently reconstructs that arithmetic and
makes the all-index (4,2s) source composition explicit with nonempty (4,14)
curve controls. Existing (4,10) exclusions are not new scope. The reviewed
(4,14) rotational multicore and R6(c) two-cusp families have I>=2 and do not
cover this full I=1 sector. Individual low-index controls can overlap older
pointwise exclusions; the new claim is the uniform sector implication.

## Companion reconstruction

The cable conductor is c_inf=2(s-1)+(a-1)=a+2s-3, giving B=2a-c_inf.
Set G=gcd(e,B), N=e/G, A=B/G. The primitive lifted cable fibre is
h_*=A m_M-N lambda. Missing filling is regular when |A|=1 and otherwise
adds one cone of order |A|. The sign is preserved in this slope.

Let the distinguished cable piece have k retained boundaries and t outer
boundaries. Its degree is N(G+k), 0<=k<=G. After restoring the k retained
tubes its base genus b and number v of inherited order-two cones obey

    4b+2(t-1)+v=G-k.                                      (1)

After missing filling it embeds in S3. Its H1 is free of rank t. The
Seifert presentation forces b=0 and v<=1, and v=0 if |A| is even and >1:
two even exceptional orders add mod-2 homology. This remains valid for
negative A and does not insert an exceptional cone when |A|=1.

Cut ALL lifted splice tori. Their incidence graph is a tree. Every cable
component except the distinguished one, after its actual retained fillings,
is an unbranched cover of a solid torus and is a solid-torus leaf. Every
companion component has exactly one edge to the distinguished component.
There are t such companions. Restore every attached retained leaf to get
one-boundary submanifolds Q_i of S3. If n_i is fibre degree, L_i=n_i q_i
the distinguished edge degree, and r_i the number of restored leaves, then

    D_i=n_i(q_i+r_i), sum L_i=N(G+k), sum D_i=2e.           (2)

A retained leaf has degree n_i: the meridian is trivial there and the
companion fibre h0=2s m0+ell0 acts as its transitive longitude. The fillings
are regular. Thus (2) retains all sheets, not just the distinguished orbit.

Since s is prime, lifted exceptional orders divide 2 or s and the only
nontrivial possibilities are 2 and s. Embedded H1 forces genus zero and
at most one cone of either order. For indicators a2,as in {0,1}, direct
orbifold Euler multiplicativity before the r_i regular fillings gives

    1-a2/2-as(1-1/s)=(q_i+r_i)(2-s)/(2s)+r_i,
    (s+2)r_i=(s-2)q_i+E_i,
    E_i in {2s,s,2,2-s}.                                 (3)

This rederives the companion equation; composite s is outside the claim.

Every integral record q>=1,r>=0 in (3) has r<q. Otherwise put r=q+z,
z>=0, to obtain E=4q+(s+2)z. At z=0 no permitted positive E is divisible
by four. At z>=1 only E=2s could work; z>=2 is too large, while z=1
requires 4q=s-2, impossible for odd s. Therefore D<2L.

No record has q=3r>0. It would give E=-2(s-4)r, hence
2(s-4)r=s-2. For s=5 this is 2r=3, and for s>=7 the left side is already
larger at r=1. The s>=5 hypothesis is real: s=3,q=3,r=1 is allowed.

Finally a companion with r=0 has base degree one: among its four possible
restored orbifold characteristics only (2-s)/(2s) is negative, so
multiplicativity forces q=1. Its fibre is a full D-cycle. The relation
x^2=h0 in the torus-knot group makes D odd, since an even full cycle has
negative permutation sign and cannot be a square.

If G=1, B is nonzero even, so v=0. Equation (1) forces k=t=1.
Equation (2) gives a sole ordinary companion of even degree 2e, impossible.
For G=2 the full list is (k,t,v)=(2,1,0),(0,2,0),(1,1,1).
The first again gives an ordinary even companion. The second has
sum L_i=2N=e but sum D_i=2e, contradicting D_i<2L_i. The third has one
companion with L=3N,D=4N, hence q=3r>0, contradicting (3). This proves P
without an index bound, positivity of B, or false regular-filling cone.

The hostile record s=7,q=4,r=3,a2=1,as=0 satisfies the direct Euler
equation and has D/L=7/4>5/3. Thus the older bound is false in this scope;
it is not used anywhere in the argument.

## Actual-source composition and a nonempty new sector

In Theorem C, if every finite point is unibranch, use the reviewed node-free
exclusion. Otherwise the contact-unrestricted entrance supplies exactly
the source contract used above. CAP-SI gives a=4s-j. At j=2s+1 or 2s+5,
a=2s-1 or 2s-5 is positive odd, and B=2s+3-j equals +2 or -2. Therefore
G<=2 at every e. Theorem P applies directly. There is no unproved source
adapter remaining in this composition and no need to classify other j.

The new (4,14) sector hypotheses are not vacuous as polynomial-curve data.
Set p=t^4+4t and

    H7=t^14+14t^11+70t^8+140t^5+70t^2,
    H5=t^10+10t^7+30t^4+20t.

The curves q=H7+H5+50t^2 and q=H7+(14/5)H5+14t^2 have respectively
j=15 and j=19, I=1. To check, set z=p^(-1/4), t=z^-1 T(z), where
T^4+4z^3 T=1 and T(0)=1. Exact expansion gives the first odd terms in q
at exponents 1 and 5, respectively, with nonzero coefficients (check.json).
All preceding powers are even. Changing to u=q^(-1/14) has invertible
linear leading term; its first parity-breaking term gives the first odd
term of p=u^-4 A(u) at j=14+1 or 14+5. The same first odd term shows the
map of the infinity germ has degree one: the value gcd drops from
 gcd(4,14)=2 to 1. Hence C(p,q)=C(t).

For both curves gcd(p',q') is exactly a nonzero multiple of t+1. At t=-1,
p''!=0 and p''q'''-q''p'''!=0, so the single nonsmooth analytic branch is
an ordinary cusp. Its intrinsic contribution is one. Moreover
 gcd(p+3,q-q(-1))=(t+1)^2 up to scalar, so that cusp is isolated from other
branches in its fibre. Other analytic branches are smooth. These exact
curve controls demonstrate realizable I=1/j data; they do not realize a
Keller source, certify novelty of each individual example, or create a
counterexample to the theorem.

The script checks curve data by the p-root expansion rather than the
literal q-root derivation, and checks companion records through direct
rational orbifold characteristics rather than a copied integer test.
Finite scans corroborate the proof; they do not establish its all-index
claims. Larger G, B=0, composite s, I>=2, other degree types and unrestricted
JC2 remain open here. Fresh independent review is required before promotion.
