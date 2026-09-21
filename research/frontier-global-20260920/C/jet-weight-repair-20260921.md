# Universal finite-jet cyclicity and repairs to torsion/38--39

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF / INDEPENDENT REVIEW PENDING. No JC2 completion claim.
Consumer: torsion/34, /36, /38, /39 and the universal/member split in C/200.

This is an additive repair packet, not a replacement of the coordinator's
PLAN or an independently reviewed promotion. It was developed from frozen
repository reads and integrated only after refreshing current main. The
accompanying checker is an author test, not an independent review or a
formalization. The unrestricted all-member nonordinary adapter is not claimed.

## 1. Frozen inputs and exact scope

The selected inputs were read at `9af5891ff9ef7c2df751ef615d2a967ecfed854a`
or its descendant `de310fe884986dcb74ab62e42901c88fd5359853`:

- torsion/34: blob `c52896a55471eaa202da3ab47b716e81cf1b001e`;
- torsion/36: blob `f3e17d070efef46b4455e7db7938f970c00df962`;
- torsion/38: blob `cdabc2e8941dddcae044ef22b34a1869b541b61c`;
- torsion/39: blob `e02f89c2a14a88612f33c2da834ffd6d9ee5928a`;
- C/193: blob `268c0a5f5657c6de3bb6911425a2cdc6bf84bf93`;
- C/200: blob `fcd3f15ef46438e822dac1b96fc9fa3fe9167a16`.

Here `torsion/` means `research/unblock-round-20260920/torsion/`, and `C/`
means this directory. The frozen refs below record development inputs; current theorem status is
governed by the live PLAN and canonical proof graph.

During development, main advanced to `0bbc46a669244f389de778c87246aa56a55841fc`
and acquired `research/frontier-parallel-20260921/TEMPLATE-REPAIR/01-two-spare-degree-certificate.md`
(blob `68cf55d97bf2b7691b9881114e42a52b3b81f573`). That incoming note already
proves the same numerical cutoff, with a stronger explicit bounded search.
Section 2 below is an alternative proof, NOT a priority claim or another
independent-review PASS. The principal additional contribution here is
section 3's universal-space proof and the repairs in sections 4--6.
The checker now also implements the incoming note's bounded search.

A later refresh to `92a5a4d7f16a79f5d4b4382dce155a0fb4c65458` brought
`TEMPLATE-REPAIR/02-saturation-ramification-and-filling-repair.md` (blob
`83049ead9c10149cbabc40635d2c3cfdfa444be2`), which already records the
same equality/generator/sign repairs. Sections 4--6 below are alternative
supporting arguments and regression controls, not new closures of those
items. The later C/243 independent review now supplies the fixed-degree exact-profile
member adapter at its recorded scope; this packet does not supersede it.

Let p be a monic polynomial of degree r>=2. Let I be the common kernel of
homogeneous, linear, **finite** jet conditions on q. At each distinct jet
point a let K_a be the largest derivative order used. Define

    h(t) = product_a (t-a)^(K_a+1),  D=deg(h),
    L = {q in I : q is monic of degree s},
    L0 = I intersect Poly_(<=s-1).

Then h*C[t] is contained in I. This inclusion is the real hypothesis used
below. Additional nonlinear, open equisingularity, fixed-leading-jet or
infinity constraints must not be silently folded into this affine L.
The same point is listed once, with its maximum required jet order.

Unlike the old general criterion, Theorem J does NOT assume 1 or p belongs
to L0. Those directions remain relevant to separate member-transfer results.

## 2. Theorem J: D <= s-2 gives a line-slice certificate

**Theorem J.** Under section 1, if D<=s-2, then every squarefree fibre of p
which avoids the zeros of h admits m in L0 and q0 in L such that the lines

    v = q0(t_i) + lambda*m(t_i),   p(t_i)=u0,

have distinct slopes and no triple concurrence. In particular a certificate
exists, without assumptions on decomposition or monodromy of p.

**Proof.** Write n=s-D>=2. The polynomials h and th are in L0. If a!=b
are fibre roots and neither direction separates them, then
h(a)=h(b)=H!=0 and aH=bH, a contradiction. Thus every pair is separated.

Moreover h, th and t^2h belong to the linear span of the affine space L.
For n>2 all three are directions; for n=2 the third polynomial is itself
a monic member of L. This boundary use of L, rather than just L0, is essential.
On any triple of distinct roots a,b,c their evaluation determinant is

    h(a)h(b)h(c) (b-a)(c-a)(c-b) != 0.                 (J1)

Here is the concurrence argument without a hidden constant-direction
assumption. On the triple put V=ev(L0), W=w+V=ev(L), and e=(1,1,1).
We have dim(V)>=2 and span(W)=C^3. If dim(V)=3, the polynomial
`det[e,v,w']` on V x W is plainly not identically zero. If dim(V)=2 and
e is not in V, take independent v1,v2 in V: the difference between this
determinant at w' and at w'+v2 is `det[e,v1,v2]!=0`. If e is in V,
choose v independent of e; since span(W)=C^3, W is not contained in V,
and `det[e,v,w']!=0` for w' outside V.

Thus every pair-slope and triple-concurrence bad locus is a proper closed
subset of the irreducible affine parameter space L0 x L. A finite union of
these cannot cover it. Choose (m,q0) outside their union. For r=2 there are
no triple conditions. The exceptional u0 values (critical values of p and
p(a) at jet points) form a finite set. QED.

**Corollary J.** Persistent certificate failure implies D>=s-1. This is a
statement about the specified affine jet space, not yet about every actual
nonabelian curve. It includes decomposable and small-monodromy p.

The proof also gives generic evaluation ranks at least
`min(r,s-D)` for L0 and `min(r,s-D+1)` for span(L), in this range. It needs
only three-point interpolation, rather than the full r-point interpolation
used for the older sufficient bound D<=s-r in torsion/36.

### Sharpness of the numerical cutoff

Let p=t^3-3t, s=4 and impose q'(1)=0 and q(1)=q(-2). Then

    h=(t-1)^2(t+2)=p+2,  D=3=s-1,
    L0=span(1,p),  q*=t*h is a monic member.

The two independent linear conditions on Poly_(<=3) give exactly this L0.
Every direction is constant on every p-fibre, so pair separation fails.
This is a finite-jet countercontrol to lowering the cutoff to D<=s-1.
It is NOT claimed to have a nonabelian complement or to be Keller data.

## 3. Universal space: an explicit repair of the fibre and cyclicity steps

Put B=L x C_u, and let f(q,u,v) be the resultant of p(t)-u and q(t)-v,
multiplied by (-1)^r to be monic in v. Set Y=(B x C_v) minus V(f).
Theorem J supplies a point where the r v-roots are distinct, so the
v-discriminant is not the zero polynomial. No irreducibility of this
**base discriminant** is claimed or needed.

**Monic fibre-surjection lemma.** For any polynomial f(b,v), monic in v,
over an affine space B, with nonzero discriminant, a fibre over a point
off the discriminant surjects on pi1(Y).

Proof. On the discriminant complement B0, the complement Y0 is a locally
trivial punctured-line bundle. This follows by following distinct roots
in disjoint small discs; monicity bounds all roots on compact base sets.
If f=v^r+a_(r-1)(b)v^(r-1)+...+a_0(b), the continuous positive real function

    R(b)=2+sum_j |a_j(b)|

lies beyond every root by the elementary Cauchy root bound. Thus b maps to
(b,R(b)) as a continuous section of Y over ALL of B. The homotopy exact
sequence over B0 says pi1(Y0) is generated by the image of the fibre group
and the image of pi1(B0) under this section. Inclusion Y0 into Y is
surjective on pi1: perturb a loop in the smooth manifold Y off the inverse
image of the algebraic discriminant, of real codimension at least two.
The section loops become nullhomotopic in Y, since the section extends
over the contractible B. Only the fibre image remains. QED.

The line arrangement from Theorem J contains a whole such punctured fibre.
Its inclusion into Y therefore surjects on pi1. Hattori's general-position
affine-line theorem gives the arrangement group Z^r, so pi1(Y) is abelian.
For r=2 this group calculation is simply (C*)^2 after an affine change.

To obtain Z, rather than merely a quotient of Z^r, use the incidence map

    L x C_t -> L x C_u x C_v,  (q,t) -> (q,p(t),q(t)).

Its image is precisely the resultant support, and it is finite onto that
image: t satisfies the monic equation p(t)-u=0. The image is consequently
closed, irreducible and a hypersurface. Its smooth locus is connected.
The r meridians in a discriminant-free fibre are meridians at smooth points
of this one hypersurface; transporting normal circles along paths in its
smooth locus makes them conjugate in pi1(Y). They generate pi1(Y) by the
lemma. Since pi1(Y) is abelian, they are all equal, so the group is cyclic.
A reduced irreducible equation for the support maps Y to C* and sends a
positive meridian to winding number one. The cyclic group is therefore
infinite, and

    pi1(Y) = H1(Y;Z) = Z.                              (J2)

This gives an AUTHOR proof of the universal-space conclusion for D<=s-2,
and hence also the older D<=s-r range. It supplies the two missing universal
arguments requested in C/200. It does not prove the nonordinary member
identification `pi1(C^2 minus image(p,q*)) = pi1(Y)`.

## 4. Theorem R: retain the bound, repair the equality divisor

The proof that maximal rigidity forces D>=s-1 is sound at the literal
finite-jet scope: if D<=s-2, both h and th would lie in C[p], forcing
`t=(th)/h` into C(p), contrary to deg(p)>=2.

When D=s-1, maximal rigidity implies h=A(p). The correct multiplicity rule is

    ord_a(h) = e_a(p) * ord_(p(a))(A).                  (R1)

Thus the jet multiplicities divided by ramification indices, not the jet
multiplicities themselves, are constant on a fibre. The zero divisor must
be a pullback divisor under p. The original phrase "equal jet orders on
each fibre" is false at ramified points. Its own example
`(t-1)^2(t+2)=p+2`, p=t^3-3t, has multiplicities 2 and 1 over -2.
Their ratios to the ramification indices 2 and 1 are both 1.
Replace the equality clause and its "in particular" sentence in /38 by
this pullback-divisor condition. The numerical weight is presentation-
dependent; no universal delta comparison or finite all-degree list follows.

## 5. Theorem T: a polynomial lower-degree generator, without m in L0

Retain the monodromy/triple-rank step of /39 only at its stated scope.
The following is a self-contained algebraic replacement for its generator
step. It assumes the rank conclusion, not a universal geometric reduction.

Let R=C[p], S=C[t], 1 in L0, and M=R*span_C(L). Suppose rank_R(M)=2 and
L0 contains a polynomial outside R. Then there exists m in M such that

    M = R direct-sum R*m,  deg(m) not divisible by r,
    1 <= deg(m) <= s-1,  L subset R+R*m.              (T1)

Proof. S is free over R with basis 1,t,...,t^(r-1). The quotient M/R
embeds in S/R, hence is a finite torsion-free rank-one R-module, and is
free because R is a PID. Lift its basis to m. Then M=R+Rm. Subtract
polynomials in p from m until its leading degree is not divisible by r;
this terminates and cannot leave m in R. For A,B in C[u], the nonzero
terms A(p) and B(p)m have leading degrees in different residue classes
modulo r. Therefore

    deg(A(p)+B(p)m)=max(r*deg(A), r*deg(B)+deg(m)),    (T2)

with absent terms omitted. A non-R member of L0 has degree <=s-1 and
nonzero B, so deg(m)<=s-1. QED. Saturation is unnecessary for this proof.

If gcd(r,s)=1, applying (T2) to q*=A(p)+B(p)m gives
`s=r*deg(B)+deg(m)`, hence gcd(r,deg(m))=1 and deg(B)>=1. Thus polynomial
coordinate-degree descent really survives the repair. It does NOT imply
that the lower-degree curve is another actual Keller nonproper divisor.

The stronger assertion m in L0 is not justified by the saturation argument.
An exact control of that algebraic inference is

    p=t^3-t,  s=7,
    L0=span_C(1,p,p^2,p*t),  q*=(p^2+1)*t.

Generic pair separation holds, while every triple evaluation has rank <=2.
M=R+Rt because q*-p*(pt)=t. But every non-R element of L0 has t-coefficient
c*p, which cannot polynomially generate the t-coefficient p^2+1 of q*.
There is no generator in L0. This control is NOT asserted to be the full
intrinsic singularity stratum of a curve. Extra geometric constraints must
be proved before using them to rescue the stronger claim. In particular,
if the full solution space I is an R-submodule, then M is contained in I;
(T1) and deg(m)<s do imply m in L0. This is a sufficient additional
hypothesis, not an automatic property of arbitrary homogeneous jets.

## 6. Twisted filling: fix conventions before a marked group formula

For phi(u,v)=(u,A(u)+B(u)v), write B(u)=(u-c)^k*b(u), b(c)!=0.
A positive u-meridian at fixed target value w0!=A(c) pulls back to

    v(u)=(w0-A(u))/B(u).

Its fibre winding is -k. In the local exterior frame where mu is the
positive base meridian at fixed large v and delta is the counterclockwise
circle around all finite fibre punctures, the pulled-back slope is
`mu*delta^(-k)`, up to the based transport/conjugacy. For phi(u,v)=(u,u^k*v)
and w0=1 the winding pair is exactly (1,-k).

A formula with +k requires the opposite fibre-circle convention. Do not
promote the unmarked +k formula in /39 to a source filling theorem. This
local calculation neither supplies global simultaneous markings nor proves
that Keller-source data survives the lower-degree transformation.

## 7. Integration and review obligations

Insert Theorem J and (J2) as AUTHOR results, with /38 equality and /39
generator repairs as above. C/193 remains a valid control; no existing
reviewed sector is demoted. C/243 now reviews the fixed-degree exact-profile
member transfer at its stated scope. Keep the following as distinct unresolved
inputs: independent review of the universal cyclicity proof; exact
source-to-jet-space/profile coverage beyond C/243; infinity/nonlinear/joint-
stratum handling; source-Euler exclusion at high weight; and actual-source
recursive twisted-filling applicability.
The packet does not alter the special-infinity or reducible-source tasks.

The global-section proof uses the FULL affine base. For example, over
B=C*, the monic polynomial f=v(v-1) gives
Y=C* x (C minus {0,1}); a vertical fibre does not surject onto the base Z
factor of pi1(Y). Passing to an exact-type open parameter stratum would
therefore require a new argument, not the same fibre lemma unchanged.

The universal weight implication is conditional only at the **member** step:
for a member with a proved identification with Y, nonabelianity implies
D>=s-1. Without that identification, no conclusion about its group follows.
A smaller affine family is also not interchangeable with its whole jet
space without checking the inclusion h*C[t] and the topological adapter.

Requested fresh review: independently reconstruct (J1), the constant-free
concurrence argument, the global-section fibre-surjection proof, the
irreducible-support meridian argument, (R1), and the degree-reduced module
proof (T1)--(T2). The author tests do not satisfy this review obligation.
No novelty or priority claim is made.

## 8. Reproduction and sources

Run `python research/frontier-global-20260920/C/check_jet_weight_repair_20260921.py`.
It uses exact QQ arithmetic, including a separate Fraction-based matrix
implementation, positive grid cells, boundary/negative inputs and deliberate
incorrect-inference controls. Neither pi1 nor source topology is computed.

The only non-elementary topological import used above is Hattori's theorem
for affine lines in general position. Bibliographic source: A. Hattori,
*Topology of C^n minus a finite number of affine hyperplanes in general
position*, J. Fac. Sci. Univ. Tokyo Sect. IA Math. 22 (1975), 205--219,
DOI 10.15083/00039752. The repository landing page was located but its PDF
returned HTTP 429 in this session. The exact imported statement was checked
in Papadima--Suciu, arXiv:math/0002251v4, section 1.1, page 2, including the
rendered page: n affine hyperplanes in general position in C^ell, ell>1,
n>ell, have complement group Z^n. This is not a new review of Hattori's proof.

The PID module fact was checked in the Stacks Project, Tag 0ASU, Lemma
15.126.8 (finite submodules of finite free modules over a PID are free).
All adaptations and proofs specific to this packet are supplied above.
