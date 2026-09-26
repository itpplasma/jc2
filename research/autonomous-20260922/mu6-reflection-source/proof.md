# The common target reflection cannot lift to the degree-six normalizer

22 September 2026. **AUTHOR-PROOF; independent review required.**
Conditional on the joint quadratic theorem at the source revision below.
This note is for an independent reviewer of the residual degree-six source.
It proves a new obstruction to a lift on the finite normalizer, without
assuming that a lift preserves the original plane or its whole missing set.
It does not exclude the residual source itself.

## Statement and original source

Let `F:X=A2 -> T=A2` be an actual polynomial Keller map of field degree six.
Let `pi:Y -> T` be its finite normalization, with the given open immersion
`X -> Y`. Assume the reviewed profile

    D=C1 union C2,       missing indices ((2,1),(1,1)),

with both components immersed, A1-normalized, and nodal, and with their two
mutual intersections smooth and transverse. All missing residue degrees
are one. Write `E` for the index-two missing prime over C1 and `M` for its
index-one missing prime. The two index-one missing primes over C2 remain
part of the source; none is removed from this contract.

The reviewed immersed-source extension gives the following facts about
this same `Y`. It is smooth, its four missing primes are disjoint affine
lines, and each maps isomorphically to the normalization of its labelled
target component. The only branch divisor of `pi` is C1. At an intrinsic
node of C1 the fibre consists of exactly four points:

    e_plus,e_minus in E,       m_plus,m_minus in M.

The first two have local degree two, ramified respectively along the two
different target branches. The other two are unramified. In particular,
there are no additional unramified points in that fibre. These conclusions
use the complete profile: its missing sheet count at such a node is
`2*(2+1)=6`. Local inertia on a nearby six-sheet fibre consists of two
disjoint transpositions.

Assume now the conclusion of the joint quadratic theorem. Thus there are
actual target coordinates `x,y` and an actual target involution

    r(x,y)=(x,-y),        R={y=0},

preserving each Ci. On the normalization of C1, choose its supplied
parameter t, so that

    x=P(t^2),       y=t H(t^2),

where `H(0)!=0`, all roots of H are simple and nonzero, and C1 has at least
one intrinsic node. Its nodes identify the opposite nonzero parameters
over roots of H. The point with `t=0` is smooth. No replacement of the
original source by the quadratic quotient is made.

**Theorem.** Under these assumptions there is no automorphism `sigma` of
the finite normalizer Y satisfying

    pi o sigma = r o pi.                                  (1)

Equivalently, the target field automorphism r does not extend to the
original source field `C(X)`. This conclusion does not have a further
missing-boundary-preservation hypothesis.

For the full monodromy representation

    rho: pi_1(T minus C1) -> S6,

choose a base point on `R minus C1` and a labelling of its six sheets.
Then `ker(rho)` is not invariant under `r_*`. More precisely,

    image (rho, rho o r_*)
      = {(a,b) in S6 x S6 : sign(a)=sign(b)}.              (2)

Consequently the fibre product of `pi` with its reflected cover has
connected degree-36 restriction over `T minus C1`; its normalization is
irreducible. A proof of invariance of the full monodromy kernel would
therefore exclude the actual degree-six profile. No such invariance is
claimed here.

## The fibre over the fixed line

The decisive global fact is

    Y_R=pi^(-1)(R) is a smooth irreducible affine curve.    (3)

The proof controls the points above x-infinity. A smooth affine fibre alone
would not justify its connectedness.

First, the polynomial `Q=y o F` on the original plane has no critical
point: postcomposition by the actual target coordinate change preserves
the Keller condition. Its general fibre is connected. Here is one way to
justify the primitivity used in this assertion. Take the algebraic closure
of `C(Q)` inside `C(X)`, and normalize `C[Q]` in that finite function-field
extension. Its ring B is contained in `C[X]`: its elements are integral
over `C[Q]`, hence over the normal ring `C[X]`. Thus there is a dominant
map `A2 -> Spec B`. Restricting to a suitable affine line gives a
nonconstant map `A1 -> Spec B`.

The smooth projective completion of this normal affine curve is rational,
since it is dominated by P1. Its complement has at most one point: the
extension of the map from A1 to P1 can have the preimages of omitted
points only at infinity. The complement is nonempty because B is finite
over the affine line. Hence `B=C[h]` for a polynomial h on X, and
`Q=p(h)` for a polynomial p. If `deg p>1`, a root c of p' has a nonempty
fibre `h=c`, and dQ vanishes there. This is impossible. Therefore
`C(Q)` is algebraically closed in `C(X)`, so the general Q-fibre is
geometrically connected. Passing from X to its finite normalizer does not
change this function-field assertion.

The normalization of C1 is finite over the y-line, because
`y(t)=t H(t^2)` is a nonconstant polynomial. Above zero its derivative is

    y'(0)=H(0)!=0,
    y'(t)=2 t^2 H'(t^2)!=0 when H(t^2)=0.

Choose a small complex disc Delta about zero containing no critical value
of this polynomial. All C1 nodes lie over zero. Over Delta the
normalization of C1 is a disjoint union of analytic sections, and their
x-coordinates remain uniformly bounded after shrinking Delta slightly.
Indeed their parameters t lie in the inverse image of a bounded closed
disc under a fixed nonconstant polynomial.

At every point of `pi^(-1)(A1_x x Delta)`, the map `y o pi` is a
submersion. Away from the ramification divisor this follows from
etaleness. At a ramified point over a smooth branch, the reviewed local
model is

    (u,v) -> (a,b)=(u^2,v),

with the branch `a=0`. The restriction of y to that branch has nonzero
v-derivative, so the pullback of y also has nonzero v-derivative at u=0.
At a node the two ramified points have separate models of this same form;
the unramified points have local degree one. This is where disjoint local
transpositions, rather than a double cover branched along both branches,
are used.

Choose L large enough that C1 has no point in

    {|x|>L} x Delta.

The finite cover pi is etale over this product. Its connected covering
components correspond to subgroups of

    pi_1({|x|>L} x Delta)=Z.

Writing `z=1/x`, each component is analytically the cyclic cover

    (w,s) -> (z,y)=(w^e,s)

of a punctured disc times Delta, for some positive integer e. The
topological covering isomorphism is holomorphic because it is locally the
inverse of holomorphic covering charts. Adding `w=0` in every component
therefore supplies smooth disjoint sections over Delta. Gluing these
filled ends to the given cover constructs a finite holomorphic map

    barY_Delta -> P1_x x Delta.

It is proper over Delta. This is a completion of the actual cover, not a
new sheet action or a compactification chosen by an unspecified infinity
passport. Its projection to Delta is a submersion in the affine part by
the preceding local argument and at every added point by its displayed
coordinates `(w,s)`.

The compact fibres of this proper smooth submersion are locally
diffeomorphic. For completeness, choose a smooth horizontal splitting of
its differential, lift the two real coordinate directions of Delta, and
integrate along short coordinate paths. Properness traps the lifted paths
over a compact closed smaller disc, so their flows exist for the whole
path. The reverse paths give inverse identifications of fibres. This is
the usual proof of local triviality for a proper submersion, applied only
after the explicit filling at infinity.

A general compact fibre is connected by the primitivity already proved.
Hence the compact fibre over zero is connected. Removing its finitely many
added infinity points preserves connectedness of the smooth real surface.
Thus Y_R is connected and smooth, and hence irreducible. This proves (3).

## The marked prime forces a contradiction

Suppose an automorphism sigma satisfying (1) exists. It preserves Y_R and
the ramification divisor E. Take one intrinsic node of C1. Its two target
branches are exchanged by r, because their normalization parameters are
opposite nonzero numbers. Consequently sigma exchanges `e_plus` and
`e_minus`: each is ramified along just one of the two different branches.

At an unramified fixed point q of sigma over R, pi is a local analytic
isomorphism. The equation (1) identifies sigma locally with the target
reflection. Its fixed locus therefore contains a neighbourhood of q in
Y_R. Since Y_R is irreducible, sigma must then fix the entire curve Y_R
pointwise. This contradicts the exchange of `e_plus,e_minus`. We have
proved that sigma cannot fix any unramified point over R.

There are exactly two unramified points above the chosen node,
`m_plus,m_minus`, both on the same marked missing prime M. Sigma must
exchange them. The germ of M at `m_plus` maps isomorphically to one target
branch. Its image under sigma maps to the opposite branch at `m_minus`.
Because pi is a local isomorphism there, the unique germ over that branch
is precisely the germ of M at `m_minus`. Thus sigma(M) and M share a
nonempty analytic germ, and, as irreducible algebraic curves, they are equal.

The isomorphism `M -> C1^nu=A1_t` now identifies the restriction of sigma
with `t -> -t`. Its point m0 over t=0 is fixed by sigma. It is unramified
for pi: it lies on the index-one missing prime above the smooth point of
C1 with parameter zero. The reviewed local model at m0 has degree one.
This is the unramified fixed point over R that the preceding paragraph
forbids. The contradiction proves the theorem.

Only preservation of E was automatic. Preservation of M was deduced at
one node using all four points of that exact fibre. No permutation of the
two missing primes over C2, no invariance of the original X, and no
uniqueness of an A2 open in Y was assumed.

## Consequence for full monodromy

The reviewed source profile supplies full monodromy S6, generated by
transpositions. Put `Gamma=pi_1(T minus C1,b)` with `b in R minus C1`,
and let `rho'=rho o r_*`. Both representations are onto S6. Their sign
characters agree: a meridian of the irreducible curve C1 has sign -1 for
both representations, and meridians normally generate Gamma. Normal
generation suffices here because the target group for this assertion is
the abelian group of order two.

Suppose first that their kernels agree. They then differ by an
automorphism phi of S6, and phi sends a transposition to a transposition.
Such an automorphism is inner. To see this without invoking the exceptional
outer-automorphism classification, transpositions commute exactly when
their edges in the complete graph on six vertices are disjoint. The
six maximal sets of five pairwise noncommuting transpositions are exactly
the vertex stars; every other pairwise intersecting edge set has size at
most three. Phi therefore permutes these six stars. Intersections of two
stars recover their unique transposition, so this star permutation gives
phi by conjugation.

Thus rho and rho' are equivalent six-sheet covering representations. Their
covering isomorphism gives a lift of r over `T minus C1`, and the lift
extends uniquely to Y. Algebraically, an isomorphism of these finite etale
covers gives the corresponding function-field automorphism; it preserves
the integral closure of the target ring and hence the same normalizer Y.
This contradicts the theorem. In particular `ker(rho)!=ker(rho')`.

Let J be the joint image in `S6 x S6`. Both projections of J are
surjective. Its two projection kernels define normal subgroups of S6.
Equal signs make them subgroups of A6. By simplicity of A6, each is either
trivial or A6. The two kernels have the same order, by counting J using
either projection. If they were trivial, J would be the graph of an
automorphism and the two representations would have equal kernels. Hence
both are A6. J contains `A6 x A6` and an odd-odd element; it is exactly the
group in (2).

This group acts transitively on the 36 ordered sheet pairs: permutations
carrying a specified point to another can have either parity, since a
point stabilizer in S6 contains a transposition. Therefore the reflected
fibre product is connected over the complement. Its normalization is
irreducible. This establishes (2) on the full original cover, with no
substitution of an Orevkov quotient or local contact group.

## Controls and consumer

The properness of the branch projection in the proof of (3) cannot be
dropped. The explicit smooth surface and finite flat double cover

    Z={w^2=x^2 y+1},       Z -> A2_(x,y)

have connected general y-fibre and a smooth disconnected zero fibre:
`y=0` is the disjoint union `w=1` and `w=-1`. Smoothness follows at once
from the derivatives of `w^2-x^2 y-1`: a singular point would have x=w=0,
which does not satisfy the equation. The branch curve `x^2 y+1=0`
escapes to x-infinity as y tends to zero. It is not finite over the
y-line. Thus smoothness of the finite cover and transversality at the
finite points of a special fibre alone would give an invalid argument.

The disjoint-transposition condition is also essential to the local
submersion proof. The double cover `w^2=ab` branched over a node has a
singular source. Along the transverse line `a+b=0`, its fibre is two
intersecting lines. Its two branch meridians are the same transposition,
so it fails the actual source's branch-separation condition.

The earlier geometric `(6,9)+(2,3)` control remains valid. It supplies the
target reflection but no finite degree-six Keller normalizer with the
marked profile, so the present theorem does not make a claim about a
nonexistent cover attached to that control.

The new consumer is narrower than an unrestricted exclusion and stronger
than the old source-symmetry consumer: invariance of the full monodromy
kernel, or a lift to the actual finite field alone, would now suffice.
There is no additional obligation to prove preservation of all missing
primes before reaching a contradiction in this profile. The producer of
that kernel invariance is still open. Conversely, a surviving source must
have the complete joint monodromy (2), rather than merely fail some
chosen boundary marking.

## Source revision and review scope

Base commit inspected before writing:
`4bf6992e6c5577dfd34301ce336bffeda775a045`. Other shared-checkout changes
were preserved. This worker changed only this owned proof directory and
made no Git, authoritative-state, or formalization changes.

The source-pinned dossier consists of:

| Source | SHA-256 |
|---|---|
| `research/autonomous-20260922/mu6-joint-quadratic/proof.md` | `a5a660541fbb4f13fbc3ae3cb150dd15429bedff8af919e7b2760b28abd1c0f1` |
| `research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/01-target-and-bridge.md` | `ed940c84b9bad46c4ac993087be519e738ee8ce6057e08b504db487b30b18974` |
| `research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/02-result.md` | `bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d` |
| Its `review-luna-20260922/review.md` | `9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549` |
| `research/frontier-global-20260920/C/immersed-source-extension-20260921.md` | `d74d8cf2be6751ae8bb0208108bbdb21deb7e140a0bdeb9a13077fb172dc6573` |
| `research/frontier-global-20260920/C/299-luna-review-immersed-source-extension.md` | `4425574b50598d5951f4529431087f9ece9b330e3ff9b6e191c1548aea179bb4` |

The actual-source hypotheses and local prime markings are consumed at the
scopes of those independent reviews. The common reflection remains
conditional on its joint-theorem review. The completion at infinity,
irreducibility of Y_R, marked-prime contradiction, and full monodromy
consequence require a new independent review. No computation, literature
novelty determination, or independent pass is claimed for this note.
