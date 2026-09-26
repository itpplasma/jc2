# Marked monodromy and simultaneous adjunction defects

**Author result; independent review required.** Consumer: `B0_NEW_GLOBAL_INPUT`.
Result: a source-specific retained-prime lemma, followed by a scoped no-go for
using marked monodromy, ordered peripheral products, and that lemma alone to
exclude positive finite defects. No B0 or JC2 promotion is claimed.

The first control has a complete ambient realization and actual missing-prime
marks. A repair adds the necessary retained sheet over every target divisor.
An exact cubic control satisfies the repaired condition, has nonabelian
monodromy, and still has four positive defects. Its precise failure is the
extension to a polynomial plane source. The finite normalizer contains
nonconstant regular functions vanishing only on omitted primes.

## Frontier and scope

The terminal question is whether the full polynomial Keller source forces a
joint restriction eliminating the positive finite terms in

    H_i dz = kappa beta^(r-1) z^M eta_i,
    Delta_p = ord_p(eta_i)-ord_p(H_i) = e/gcd(e,I)-1.

The archived reviews establish this equality and its source-global sign gap.
The tests below concern additional group and peripheral information. Neither
parity nor total divisor degree is used to infer a sign. All marks are read
from explicit source open immersions; fixed cycles are never declared retained
without that source identification.

## The retained-prime lemma

Let `F=(P,Q):A²_C -> A²_C` be a dominant polynomial map with nonzero constant
Jacobian, and let `g` define an irreducible target divisor. Then `g(P,Q)` is
nonconstant: if it were constant, dominance would make `g` constant. Thus it
has a nonempty divisor in the source plane. No source divisor can map to a
point because `F` is étale and its fibers are zero-dimensional. Every source
component of this divisor therefore dominates `g=0`.

At a generic smooth point of `g=0`, the differential `dg` is nonzero and
`dF` is invertible. Consequently `g(P,Q)` vanishes simply along every source
component. Each such component is an actually retained prime of normal index
one in the normalized finite carrier. At a generic complex point of the target
divisor, its residue sheets give fixed points of the local meridian action.

**Conclusion:** every target divisor has at least one actually retained
unramified prime, hence at least one retained meridian one-cycle. A fixed
one-cycle may still be missing; the converse is not asserted. This is a
source-specific restriction, not an inference from a permutation tuple.

## The quadratic control with every peripheral mark

Use the archived polynomial factor

    f=x^12 y²/4-(1-x²)^3,
    p0=x^-2-1, q0=-x³y/2.

On `X'=Spec C[x,x^-1,y]`, `J(p0,q0)=1` and
`q0²-p0³=x^-6 f`. Put `t=1/x`, `u=q0`. Then

    X'=D(t) in Y=A²_(t,u),
    Y -> A²_(p,q): (p,q)=(t²-1,u).

This is the exact finite normalizer of the degree-two function-field cover.
The missing prime `t=0` lies over `p=-1` with normal index two. No retained
prime lies over that target line. Thus this control fails the retained-prime
lemma, even though its Jacobian is one on its localized source.

The cusp pullback `(p,q)=(z²,z³)` is the smooth projective conic

    t²=z²+1.

Its affine source normalization omits four points. The points `t=0,z=±i`
are both missing, of index two over finite `z`. The two points over `z=∞`
are missing and unramified. The two points `z=0,t=±1` are retained cusp
normalization points. These are all points of the three special strata.
The common missing divisor `t=0` supplies both finite missing points; they
are not independent labels on an anonymous cover.

Take base meridians `a,b` around `+i,-i`; both act by `(12)`. Their ordered
product is identity, as required by the two separate infinity one-cycles.
The index-two subgroup has free basis

    A=a², B=b*a^-1, C=a*b.

An oriented peripheral system for the four source punctures is

    A, B*C, C^-1, B^-1*A^-1,

whose product is one. The first two are the two finite missing points. The
last two are the separate missing infinity points. The actual inclusion in
`X'` maps this group to `pi1(X')=Z` by `A->1,B->0,C->1`; the four meridians
have `t`-winding `1,1,-1,-1`. This records the full peripheral lifts and the
ambient map, beyond the cycle count.

The archived differential and complementary factor restrict to

    eta_f=t^7 z^-3 dt, H_f=t^6,

so both finite missing defects are `7-6=1`. The polynomial controls of archive
49 have exactly the same marked normalized factor for every finite jet order,
and their complete complementary product restricts to `H_(f,n)=x^-6`.
It is nowhere zero on the affine factor, so no complementary factor meets
that factor there. Their other factors and full ambient covering are not
determined here. Those polynomial pairs have `J(0,0)=0`; this calculation
makes no claim about their whole-source monodromy.

## Repair with retained sheets and nonabelian monodromy

Set `h(t)=t³-3t`, `h'=3(t²-1)`, and use the single localized source

    X'=Spec C[t,(t²-1)^-1,y],
    P=h(t), Q=y/h'(t), J_(t,y)(P,Q)=1.

With `u=Q`, its finite normalizer and map are

    X'=D(t²-1) in Y=A²_(t,u),
    (p,q)=(h(t),u).

The complete branch-prime decomposition is

    h(t)-2=(t-2)(t+1)²,
    h(t)+2=(t+2)(t-1)².

Over `p=2`, `t=-1` is missing of index two and `t=2` is retained of index
one. Over `p=-2`, `t=1` is missing of index two and `t=-2` is retained of
index one. Every other target divisor also has retained preimages: the only
omitted source primes are the two specified vertical lines. Thus the repaired
retained-prime condition holds everywhere in this example.

Label the three sheets by increasing real roots over `p=0`. The meridians
around `p=2,-2` act by `a=(12),b=(23)` and generate `S3`. This follows
directly from the two displayed double-root factorizations and continuation
of the three real roots. The cover is connected since `C(t)/C(h(t))` has
degree three. Its only other projective branch is infinity, with index three.

The cover over the twice-punctured `p`-plane has subgroup basis

    A=a², B=b, C=a*b*a*b^-1*a^-1, D=a*b²*a^-1.

Here `B,C` are precisely the retained meridian lifts and `A,D` are the missing
ones. The infinity lift is `B^-1*A^-1*D^-1*C^-1`. Filling the retained lifts
gives `F(A,D)=pi1(X')`; in this example the missing meridians are actual free
generators. This is an explicit ordinary-generation statement for the model,
with one connector frame. No normal-generation implication is used.

## The entire cubic cusp pullback

The full cancellation polynomial in the localized source is

    T=Q²-P³=H*f,
    f=y²-h'(t)² h(t)³, H=h'(t)^-2.

The factor `f` is irreducible because `h` is squarefree and is not a square
in `C(t)`. It is the only factor up to units in this localized ring. The unit
`H` must be retained; it carries the boundary orders of the complementary
coefficient. This accounts for the entire cancellation divisor in this source,
although the source is not the polynomial plane required by B0.

The projective normalization is the smooth elliptic curve

    E: z²=h(t), y=h'(t) z³,
    (P,Q)=(z²,z³), eta_f=dt/(2h'(t)z³), H=h'(t)^-2.

Since `2z dz=h' dt`, one has exactly `H dz=z² eta_f`. The complete relevant
marking and divisor table is:

| Stratum | Count | Mark | z-index | ord eta | ord H | Delta |
|---|---:|---|---:|---:|---:|---:|
| t=±1, z²=h(t) | 4 | missing | 2 | -1 | -2 | 1 |
| t=±2 above the same branch values | 4 | retained | 1 | 0 | 0 | 0 |
| z=0, t=0,±sqrt(3) | 3 | retained | 1 | -2 | 0 | -2 |
| projective infinity | 1 | missing | 3 | 10 | 8 | 2 |

At the first stratum, `h'` has a simple zero and `z` is a unit, giving the
orders directly. At zero use `eta=H z^-2 dz`. At infinity `v=t/z` is a
uniformizer, with `t~v^-2,z~v^-3`; the leading coefficients are
`eta~-(1/3)v^10 dv` and `H~v^8/9`. Every other point has zero orders and
zero defect. Thus `R_fin=4` survives the complete simultaneous calculation.

The actual monodromy of `E->P1_z` can be obtained without assigning a free
tuple. Add a meridian `s` around `p=0`, where cubic monodromy is identity,
and pull back by `p=z²`. The index-two kernel has generators
`s²,a,b,s*a*s^-1,s*b*s^-1`. Filling the unbranched point `z=0` kills `s²`.
The lifted infinity word is `(s*a*b)^-2`, which yields a peripheral ordering
with finite actions `a,b,a,b`. Their product is a three-cycle and the infinity
action is its inverse. Each finite transposition has its specified retained
fixed sheet, while its two-cycle is missing; infinity is wholly missing.

The exact Schreier computation in `check.py` uses this ordered tuple and all
peripheral lifts. Before filling it gives a free group of rank ten. Filling
the four actual retained points gives integral `H1=Z^6` without torsion.
Filling also the four missing finite points and infinity gives `H1(E)=Z²`.
The Smith forms and all lift words are in `certificate.json`. These equalities
are checks of a fully specified cover and filling, not a sign argument.

## The first failed source implication

The quadratic test defeats ordered-product and peripheral-lift exclusion.
The cubic test defeats its repair by actual retained sheets, nonabelian
monodromy, and integral retained filling. Neither tests the full plane-source
condition, so neither refutes a theorem that uses that condition.

Filling the omitted primes in either normalizer produces `A²_(t,u)`, but its
map has Jacobian `2t` or `h'(t)` and is ramified there. The coordinates making
the localized Jacobian one do not extend as plane coordinates across that
filling. Equivalently, `t` in the first model and `t±1` in the second become
nonconstant units on their sources. This cannot happen in `C[x,y]`.

More generally, let `A` be the finite integral closure of `C[P,Q]` inside the
source function field. Then `A` is contained in `S=C[x,y]`: an element integral
over `C[P,Q]` is integral over the normal ring `S`. In the actual open
immersion `X=Spec S -> Y=Spec A`, no nonconstant `g in A` can have a nonzero
effective divisor supported entirely on missing primes. Its restriction
would have no zero in `X`, hence would be a unit of `S`, hence a constant.
The two explicit models fail exactly this necessary condition.

**Missing adapter:** derive such a principal effective missing-boundary
divisor, or another incompatible global boundary class, from the actual
Keller cover while preserving all factors and both outputs. Marked
permutations and peripheral products do not construct this regular function.
Simple connectivity or plane polynomial extension has not been discharged by
the localized models. Combining them with the separate polynomial finite-jet
controls would not produce one source.

## Handoff and verification

The surviving conditional consumer is: a nonconstant normalizer function with
effective zero divisor supported entirely on omitted primes contradicts the
plane source. The next distinct test is to compute that divisor-class or
regular-function obstruction on one actual complete source boundary, including
every cancellation factor, and relate it to the simultaneous positive defects.
Further enumeration of permutation tuples does not address this adapter.

`check.py` uses exact arithmetic over `Q`, with geometric markings over `C`
and the stated localization only. It verifies both cubic outputs, Jacobian,
complete cancellation identity, divisor leading terms, peripheral closure,
and integral fillings. Controls reject a moved sheet marked as retained, an
incorrect infinity product, omission of `H`, and replacing `Q` by `y`.
The identity map supplies an unramified positive control. The script passes.
No numerical, cutoff, or modular inference is used.

`freeze.json` records the exact base commit, SHA-256 of every input read, and
the reproducible uncommitted addition-patch digest. Archived evidence is read
only at commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, including packets
42, 43, 49, 50, and 52. The current topology-compare packet supplies the
earlier missing-adapter boundary. The controller alone decides integration;
fresh independent review is still required.
