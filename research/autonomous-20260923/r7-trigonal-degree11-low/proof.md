# Degree eleven: marked nodal quotient for the exceptional tacnodes

23 September 2026. **AUTHOR-PROOF, independent review required.**
Owner: r7_trigonal_degree11. Source base:
`b22105bf2a23d66b7d0218c7e7dd5e04c1c677d1`.

## Claim and source interface

Let p=t^3+t^2 and q in C[t], deg q<=11, with q'=hp'. Assume the
parametrization is birational and the IMAGE germs at the two critical
parameters 0,-2/3 are genuinely unibranch, with transverse cusp orders
at least seven. Then this curve cannot be the complete irreducible ACTIVE
support of a noninvertible plane Keller pair. Inactive decorations and
singular finite normalizers are allowed through the reviewed saturated
source interface, not by treating a deformed cover as a Keller source.

More precisely, every finite transitive action on mu>1 letters of its full
complement group has

    D=mu-w-delta_0-delta_1<=0,

provided the two local branch meridians commute at each tacnode. Here w is
the support size of a meridian, and delta_i=|supp K_i|-w for the two cusp
local images. There is at most one tacnode. For all other parameters this
commutation hypothesis is empty. No node rule is needed for this inequality.
The actual source supplies the tacnode commutation, and independently has
D=1+u>0. This is an all-index source exclusion, NOT a claim of unrestricted
FF for arbitrary tacnode representations or of cusp generation in the
unquotiented exceptional group.

Original carrier: the full affine curve complement. Its exceptional
representation is passed to a precisely marked quotient associated to a
nearby nodal polynomial curve. The original Keller source and its Euler
budget stay fixed throughout. Consumer: the branch-factor and equation (4)
interface of `research/connector-20260923/multi-active-fixed-core/proof.md`,
reviewed in its `review-luna/review.md`, together with the equivalent
saturated budget in `multi-active-saturation/proof.md`. These handle smooth
analytic branches at arbitrary contacts; the narrower ordinary-node FF
packet is not silently extended.

The already reviewed C/258--260 complex two-cusp theorem covers every nodal
stratum here as COMPLETE NONPROPER divisor. Its group-theoretic ingredient,
C/244 §§1 and 3 transported by C/258 §3, is stronger than that source-only
statement: the two cusp groups share a meridian and generate the full
complement. We extract this exact ingredient below. New work is the exact
degree-eleven stratification and the full marked quotient at four tacnodal
parameters, plus its source-faithful composition. Historical novelty beyond
these project inputs is not asserted.

## 1. Complete degree-eleven normal form

Define

    Q=486t^10+360t^9-1701t^8-2556t^7-980t^6,
    R=10206t^11+89397t^8+129492t^7-100408t^5-50204t^4.

The whole linear space in question is

    q=P(p)+bR+cQ,  deg P<=3.                         (1)

Indeed write h=sum_{j=0}^8 h_j t^j. At each critical parameter eliminate
terms of orders 2,4,6 by multiples of p-p(a), its square and cube. Vanishing
of the remaining orders 3,5 gives four independent linear equations on
nine h coefficients. Their kernel has independent basis

    1,p,p^2,Q'/p',R'/p'.

Integration proves (1). `check.py` computes this system from the jets.
A separate behavioral oracle starts with all twelve unrestricted q
coefficients and computes the collision divided difference; divisibility
by u^3(3u+4)^3 yields rank six and the independent kernel basis
1,p,p^2,p^3,Q,R. It does not assume q'=hp' or encode the jet equations.

If b=c=0, the map has degree three onto a graph, contrary to birationality.
If b=0, c!=0, the reviewed degree-ten theorem applies literally. Otherwise
the actual target shear and scaling (x,y)->(x,(y-P(x))/b) reduce to

    q_a=R+aQ,  a=c/b.                                (2)

It has degrees (3,11), hence is birational because the field degree divides
both. Monicity of p makes the parametrization finite, so it is the
normalization. There are no unlisted affine branches.

## 2. Exact singularity stratification

For two parameters s,t set u=s+t and v=st. Off the diagonal, equality of
p gives v=u^2+u, and therefore

    (s-t)^2=-u(3u+4),     x=p(s)=p(t)=-u(u+1)^2.

Direct divided-difference reduction gives

    (q_a(s)-q_a(t))/(s-t)=u^3(3u+4)^3 N_a(u),
    N_a(u)=-378u^4+(378-18a)u^3+(1638-36a)u^2
                         +(1309-25a)u+330-6a.        (3)

Let

    E(a)=8a^4-2464a^3+278075a^2-13605438a+243913131.

The decisive exact eliminations are

    disc_u N_a=-2916(a-97)(a-57)E(a),
    N_a(0)=-6(a-55), N_a(-4/3)=6(a-99).

For X_a(x)=Res_u(N_a(u),x+u(u+1)^2),

    disc_x X_a=-11668386076252416(a-97)^7(a-57)^7 E(a),
    X_a(0)=-6(a-97)^2(a-55),
    X_a(4/27)=6(a-99)(a-57)^2.                       (4)

Thus the complete strata are:

* Outside {55,57,97,99} and E=0: two A6 cusps and four ordinary nodes.
* a=55 or 99: one A8, one A6, and three ordinary nodes.
* E(a)=0: two A6 cusps, one A3 tacnode, two ordinary nodes.
* a=97 or 57: an extra normalization branch meets an endpoint image;
  these violate the stipulated genuinely unibranch IMAGE germ.

Here is the geometric verification, not merely a discriminant label.
At the diagonal endpoints u=0,-4/3, the local difference s-t is a local
square-root coordinate and u-u0 has order two in it. The factor of order
three in (3) gives odd cusp order seven; an additional simple zero of N
raises it to nine. At 55,99 the relevant zero is simple and all remaining
zeros and abscissae are distinct. For E=0 the script works in the exact
quartic number field: gcd(N,N') has degree one, gcd(N,N'') is coprime to
that factor, and the abscissa polynomial likewise has exactly one double
factor. E is irreducible and squarefree over Q, so this holds at all four
complex embeddings. None of its collision roots equals 0,-4/3,-1,-1/3.
Consequently both branches there are immersive, distinct, and graphs over
x; dx/du=-(u+1)(3u+1) is nonzero. The order of N is exactly their contact
order, giving one contact-two tacnode. The two other roots give transverse
nodes at different x, away from both cusps. At a=97 the additional
parameter -1 meets t=0; at a=57 the parameter 1/3 meets t=-2/3.
These are exact equalities, not numerical approximations.

For the exceptional quartic, cusp orders stay seven and the leading
coefficient stays nonzero under a small generic perturbation of a. The
tacnode splits into two nodes, while all other singularities and infinity
stay equisingular. At infinity the fixed coprime degrees (3,11) give the
same pair with the infinity line as in C/258 §3. No collision escapes to
infinity. All calculations are over Q, or its explicitly defined quartic
field; no numerical braid continuation is invoked.

## 3. The inherited all-action inequality on the nodal strata

The following is the precise group-level part of reviewed C/244 and C/258.
For a finite coprime trigonal curve with two unibranch critical images and
otherwise ordinary nodes, there are three positive meridians d,b,c of the
same curve for which

    G=<d,b,c>,  K_0=<d,b>,  K_1=<b,c>.                (5)

For real coefficients C/244 §1 proves this by supported pair detours; each
node commutator cancels the detour conjugation. Its affine fibre-surjection
is for the full complement, including every node relation. For complex
coefficients C/258 §§1--3 and its C/259 review supply a marked ambient
isotopy to a real member of the same exact cusp-profile nodal stratum,
preserving infinity, positive meridians, and local groups. Transport (5)
back by that SAME isomorphism. Neither the actual-source retained-test
argument of C/244 §2 nor its source Euler equation is needed for (5).

In any transitive finite action, the supports of d,b,c cover all mu letters.
The cusp supports are supp(d) union supp(b) and supp(b) union supp(c).
They intersect in at least supp(b), of cardinality w. Inclusion-exclusion
proves mu<=w+delta_0+delta_1. This is independent of node rules, retained
labels and covering index. It applies both to the generic A6+A6 stratum
and to the two A6+A8 upgrade curves. In degree ten one may instead use
the direct certified marked presentation already reviewed in the parent
packet.

## 4. Full marked quotient at the tacnode

Fix any root a0 of E, and a sufficiently close generic a1. Write G0,G1 for
the full affine complement groups of q_a0,q_a1. Choose one regular vertical
fibre, its three geometric meridians, and common lasso stems to all critical
fibres outside a small x-disk Delta containing just the tacnode critical
value (or its two split values). These choices identify the fibre group F3.
Over Delta the two colliding normalization branches are unramified graphs
in x. The third vertical puncture stays apart. A disk in the vertical fibre
containing only the colliding pair can be transported over Delta; it gives
an embedded two-strand braid subgroup with a fixed outer connector gamma.

The local difference of the two graphs has one double zero at a0 and two
simple zeros at a1. The special local braid is gamma sigma^4 gamma^-1.
The two nearby local braids are gamma sigma^2 gamma^-1 each, up to inner
B2 conjugations. B2 is infinite cyclic, so those conjugations do not change
sigma^2. They introduce no third-strand twist: the pair disk is disjoint
from the third puncture over the entire small base disk. The product braid
on the boundary of Delta is unchanged. The based pair meridians will be
called r,s in F3 after transport by gamma.

For the Artin action, the fixed relations of sigma^2 are precisely [r,s]=1;
they imply all fixed relations of sigma^4. For example in the convention
sigma(r)=s, sigma(s)=s^-1 r s, the sigma^2 relation on r already says that
r and s commute, and commutation makes sigma^2 fix both. The sigma^4
relations are the usual (rs)^2=(sr)^2 tacnode relation. Replacing that
critical disk by its two node disks therefore replaces its normal relation
subgroup by the normal closure of [r,s]. All other braid relations are
identified by the external isotopy. Since the monic trigonal projection
presents the FULL affine group as F3 modulo ALL finite braid relations,
this proves the concrete quotient, not just an unmarked surjection:

    G1 = G0 / <<[r,s]>>.                             (6)

It is induced by the identity on the three fixed fibre generators. It
preserves the positive generic meridian and the two marked cusp images:
their lasso stems lie outside Delta, their local analytic types remain A6,
and their local geometric meridian disks deform without meeting Delta.
There are no missing global stable letters or infinity relation. This
based van Kampen replacement is the decisive new bridge in the packet.

Consequently any G0-action in which r and s commute factors through G1,
with the SAME sheet set, image group, transitivity, meridian permutation
and cusp subgroup images. In particular w,delta_0,delta_1 are unchanged.
Apply §3 on G1 to obtain D<=0 on that G0-action. The construction is local
around any of the four exact roots; no path joining the four exceptional
parameters and no assertion of their mutual equisingularity is needed.

Commutation is a genuine additional premise at the tacnode. The weaker
Artin-four relation alone does not imply it. `local_action_check.py` retains
an explicit permutation witness satisfying the fourth Artin action but
not its square, and checks that disjoint branch supports do supply the
square relation. Thus (6) is not being claimed to be an isomorphism, and
this packet does not assert unqualified FF at the tacnode.

## 5. Actual-source admission and contradiction

Now assume C is the complete irreducible active support of an actual plane
Keller map. Keep its original normalizer Y and etale saturation U; let u
be its count of index-one missing primes. The reviewed saturated source
interface gives transitive rho:G->Sym(Omega), chi(U)=1+u, and disjoint
local branch-factor supports for distinct analytic branches at EVERY finite
point, including arbitrary contacts. In particular the two tacnode branch
meridians have disjoint supports and commute. Thus rho meets exactly the
extra premise needed by (6).

The same reviewed interface says a smooth analytic branch factor is cyclic
and has defect zero even at tangencies. All noncuspidal branches in §2 are
smooth. The only nonzero contributions in its equation (4) are therefore
the two unibranch cusp defects, giving on the ORIGINAL source

    w+delta_0+delta_1=mu-1-u,
    D=1+u>0.                                         (7)

This contradicts §§3--4. No original source, normalizer, or retained subset
is manufactured over q_a1. Only its topological group is used as a quotient
through which the already given permutation action factors; the Euler
identity is never evaluated on a deformed source.

The plane-specific input is the reviewed original-source boundary
separation and saturated plane-curve Euler identity. The dimension-three
normalization control lacks these hypotheses. The set support inequality
alone is dimension-free and is not asserted to exclude that control.

## Scope, controls, and first remaining bridge

The degree<=10 class is subtracted rather than re-proved. The nodal
complete-divisor source exclusion was already known from C/258--260; its
marked group ingredient permits the same saturated active-support consumer
used here. The actual new exceptional cases are the four roots of E, all
handled by the one marked local replacement (6). The ordinary nodal
source hypotheses have not been assigned to the tacnode itself.

The hostile NG models from the degree-ten packet still do not refute this
argument: they do not supply the full F3 braid presentation or its marked
nodal quotient. A local Artin-four action without branch separation is a
more immediate control and is kept in the executable local check.

First remaining actual-source bridge: no theorem admits every live R7
mu=10 permutation profile to a birational p=t^3+t^2 polynomial
parametrization of q-degree<=11 with two genuinely unibranch endpoint
images. Higher q-degree, extra branches at an endpoint, multiple active
components and unrestricted R7/JC2 remain open. The stronger assertion
that the exceptional unquotiented G0 cusp groups themselves generate with
a shared meridian is not established and is not required for (7).

Review priority: reconstruct §4 as a full marked quotient, then verify
that §3 imports only the reviewed group-level content of C/244+C/258, and
that §5 uses the arbitrary-contact saturated source contract. Classification
and topology must be reviewed separately. No authoritative file, index,
stage, commit, or push has been changed by this worker.
