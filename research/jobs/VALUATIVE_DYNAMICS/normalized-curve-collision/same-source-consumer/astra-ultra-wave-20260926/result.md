# Same-source terminal consumer: exact stabilization alternative

Status: worker proof and narrowing; fresh independent Luna review is pending.
Consumer: VALUATIVE_DYNAMICS. Job: same-source-consumer.
Frozen base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
This artifact does not admit siblings or promote mathematical/shared state.

VERDICT: PASS for the conditional stabilization theorem below;
FAIL WITH SCOPE for a terminal exclusion from normalization and conductor
alone. The missing source producers are stated explicitly in Sections 4–6.

## 1. One source and the dependencies actually reconstructed

Fix the original polynomial F=(P,Q):X=A2_C -> T=A2_C with det DF=κ∈C*.
The identical coordinate planes permit iteration; no new source is chosen.
Let C=C_0 be a reduced irreducible closed curve with normalization A1 and
C_n=F^n(C), with reduced closed images. When invoking nonproperness, require
additionally that this very C is an actual component of S_F and μ>1.
Neither extra hypothesis is required for Sections 1–3.

I read all six frozen sibling results in full and reconstructed the needed
proofs, rather than treating their review labels as premises:

**Normalization.** If γ:A1 -> C is its normalization, then a nonconstant
coordinate of Fγ makes C[t] finite over the target curve algebra. Thus the
normalization map h is finite. In the full reduced étale pullback E -> D,
normalize by E×_D Dν: this is normal, finite over E, and generically an
isomorphism on every component. Components dominate D because an étale
map is open. There is therefore no additional vertical component, and one
selects Cν only after normalization. Its h is étale. The finite map from
A1 extends to P1; Riemann–Hurwitz makes the target completion rational,
and all omitted target points have their preimages in the one source
infinity point. Hence Dν=A1, and h' has no zero, so h is affine linear.
The argument only needs F étale along the entire C. It never establishes
point injectivity of the singular quotient C -> D.

**Actual algebra and contacts.** Set γ_n=F^nγ_0 and

    A_n = C[a_n(t),b_n(t)] ⊂ T_0=C[t],   γ_n=(a_n,b_n).

The preceding normalization proof says these are primitive normalization
parametrizations at every step. Polynomiality gives actual inclusions
A_(n+1)⊂A_n in this one T_0. All quotients T_0/A_n are finite dimensional.
Write δ_n=dim_C(T_0/A_n). The exact sequence

    0 -> A_n/A_(n+1) -> T_0/A_(n+1) -> T_0/A_n -> 0

gives c_n:=δ_(n+1)−δ_n=dim_C(A_n/A_(n+1))≥0.
To identify strictness with a collision, use the full branch partition
at a target point: target branches correspond bijectively to source
normalization parameters, partitioned by source basepoint. Ambient
étaleness preserves each branch germ and all contacts within a block.
The exact sequence for products of disjoint branch equations g,h,

    0 -> C[[u,v]]/(gh) -> C[[u,v]]/(g) ⊕ C[[u,v]]/(h)
      -> C[[u,v]]/(g,h) -> 0,

adds precisely all cross-block intersection multiplicities. They are
positive when there are two source basepoints. Thus c_n>0 exactly when
F identifies distinct points of C_n. A zero quotient means equality of
actual coordinate rings, hence an isomorphism C_n -> C_(n+1); it does not
use the false general implication “finite bijective means isomorphic.”
This proof needs the contact identity but not the conductor-exponent
formula or the periodic determinant refinement.

These are author-level independent checks, not the required fresh Luna
admission. The six scoped dependency findings appear in `evidence-table.md`.

## 2. Exact stabilization theorem and the conditional exclusion

For this one orbit the following conditions are equivalent:

(i) sup_n δ_n is finite.
(ii) Only finitely many indices n have c_n>0.
(iii) There is N such that A_n=A_N for every n≥N.
(iv) There is N such that every F:C_n -> C_(n+1), n≥N, is an
     isomorphism, equivalently identifies no distinct source points.

Proof: δ_n=δ_0+Σ_(j<n)c_j and each c_j is a nonnegative integer. A bounded
sum has only finitely many positive terms, giving (i)⇒(ii). After their
last index, each finite-dimensional quotient A_n/A_(n+1) is zero, proving
(ii)⇒(iii). Equality of the actual algebras gives (iv); conversely (iv)
gives eventual constant δ and hence (i). This proves all four implications.
A bound on any cofinal subsequence of indices already implies (i), by
monotonicity. No numerical upper bound on the last collision index follows.

The exact complementary alternative is

    ∀N≥0 ∃n≥N ∃p,q∈C_n: p≠q and F(p)=F(q).                 (R)

Condition (R) is equivalent to nonexistence of an isomorphic tail and to
δ_n tending to infinity. Thus the following is a complete conditional
consumer, with both open adapters visible:

    For every F,C in a specified actual-source class with μ>1,
    (U) derive a finite B(F,C) with δ_n≤B(F,C) for all n, and
    (R) derive collisions arbitrarily late on this same orbit.
    Then that class is empty.

Indeed (U) bounds Σc_n by B−δ_0, while (R) supplies infinitely many
positive integer summands. The class can be narrowed before proving U
and R, but its membership must come from the original source.

One collision gives only δ_(n+1)≥δ_n+1. It does not contradict a finite
bound. A finite certificate is sufficient if it instead proves
Σ_(j<m)c_j>B−δ_0; otherwise infinitely recurring collisions are needed.
There are at most floor(B−δ_0) collision indices under U, but their
locations and individual positive contact weights are not bounded here.
Neither U nor R has been proved for the unrestricted nonproper orbit.

## 3. Periodic, eventually periodic, and wandering cases

If C_m=C_0 for m>0, then δ_m=δ_0 and every c_0,...,c_(m−1) is zero.
The orbit repeats, so all increments vanish. In this genuinely periodic
case a single collision anywhere would refute periodicity. If periodicity
begins only at C_N, every later increment vanishes; earlier collisions
are allowed and do not contradict eventual periodicity.

The periodic sibling correctly adds, conditionally on such a return:
the affine normalization automorphism preserves the complete finite
singular parameter set; at least two parameters force finite return
order. For a singular curve with one parameter, infinite scaling makes
the actual normalized algebra C[u^p,u^q] and gives κ^m=a^(p+q).
Thus root-of-unity κ also forces finite return order in that case.
I checked the Vandermonde decomposition, cotangent dimension two, and
determinant calculation. None constructs a periodic source curve or
an ambient inverse. A smooth periodic curve has no finite-order conclusion.

A wandering orbit can have an isomorphic tail and unbounded plane degrees:
the Hénon cusp is an exact example, with A_n=C[t²,t³], δ_n=1 and
D_n=3d^n. A translating cusp supplies an even simpler wandering example.
Both are entire Keller automorphisms, with μ=1 and S_F empty; neither
settles the actual μ>1 nonproper class. Wandering alone does not give R.

One equality A_n=A_(n+1) does not furnish a fixed algebra endomorphism
whose iterates propagate equality: C_n and C_(n+1) are differently
embedded curves, and their plane relations need not coincide. A precise
polynomial algebra control is H=(x²,y), γ_0=(t,t²+t). Then A_0=A_1=C[t],
whereas H²γ_0=(t⁴,t²+t) identifies t=(-1+i)/2 and (-1−i)/2, so A_2 is
proper. Its normalization is still C[t], since generically

    t=((t²+t)²+(t²+t)−t⁴)/(2(t²+t)+1).

H is not Keller. This control rejects only a purely algebraic propagation
argument, not a stronger statement using entire étaleness. The theorem
in Section 2 requires zero increments at every index of the tail.

## 4. Actual-source guards and exact first missing bridge

The strongest rejected local producer is the sibling's single polynomial
G=(x,xy²+y): μ=2, S_G={x=0}, this curve is fixed pointwise, and G is étale
on every point of its whole orbit. The other generic sheet escapes at
x=0. Its off-diagonal closure is u=x, x(v+y)+1=0, disjoint from C×C but
meeting the diagonal precisely at 1+2xy=0. This verifies the exact missing
hypothesis: G has critical points away from the orbit. It is not Keller.
Entire polynomiality, actual nonproperness and orbit étaleness do not
produce even one collision, let alone R. No component of this control
is combined with the Hénon control to manufacture a source.

For an actual Keller F, the diagonal is both open and closed in X×_T X,
so the off-diagonal E_F is closed in X×X and disjoint from the diagonal.
When μ>1 it is nonempty. These are global data absent from G. Nonemptiness
and dimension two do not force intersection with C_n×C_n.

In the fixed original normalization factorization

    X --j--> Y=Spec(A) --π--> T,    A=integral closure of C[P,Q] in C(x,y),

j is the actual open immersion and π is finite. Keep every missing prime
of Y\j(X) and every residue map. A missing sheet above a target point
of C is not a second retained source point of C_n. The required terminal
incidence is two retained points in the same C_n with equal F-image.
Replacing missing/retained labels, or identifying target membership in
C with source membership in C_n, is the first invalid carrier transfer.

C_n belongs to the nonproper set of F^(n+1), using the escaping sequence
for C and applying F^n to its finite target limit. No membership in the
fixed S_F follows. A boundary estimate for F^(n+1), with degree μ^(n+1),
is not a uniform B(F,C). Finitely many divisors on a fixed completion do
not place the moving C_n in a finite invariant set of curves.

## 5. Exact next discriminator; no additional computation is required

Use the same primitive γ_n and define in C[s,t]

    I_n=(a_n(s)−a_n(t), b_n(s)−b_n(t)),
    K_n=I_(n+1):I_n^∞.

Then K_n is proper exactly when E_F meets C_n×C_n. Saturation removes
all pre-existing source equivalences, including old singular point pairs;
saturating only by s−t answers the wrong question. The no-stable-tail
producer R is exactly: for every N, some n≥N has K_n proper.

The next distinct geometric test is whether avoidance of all these
incidences on a proposed stable tail is compatible with the actual
missing sheets of π AND with E_F being nonempty, closed and disjoint
from the diagonal throughout the entire finite source. Track the same
retained/missing branches when taking a completion or a limit; a limit
consisting only of missing points is not the required collision. G must
fail precisely at its off-orbit critical/diagonal locus, and a Hénon map
must fail μ>1/nonempty E_F. This is a proposed discriminator, not a proved
intersection theorem. No source-specific compatibility obstruction or
uniform finite search bound has been supplied.

A source-derived uniform U would need a relation on this same marked
geometry controlling the full affine normalization algebra for every n.
The equality δ_aff(C_n)+δ_infinity(C_n)=(D_n−1)(D_n−2)/2 merely rewrites
the required estimate. Hénon has δ_aff=1 and unbounded infinity delta,
so it refutes degree/genus growth forcing collisions, but does not refute
all finite affine-delta bounds, particularly bounds using μ>1 and C⊂S_F.

## 6. Archive, line theorem, and exact boundary of the result

The immutable archive was read only via its exact commit and path in
`evidence-freeze.json`, final section “A bounded curve repair and its own
endpoint.” Its derivative-gcd identity a(C)=r a(F(C)) gives bounded
products and eventual normalization degree r=1. The reconstructed A gives
r=1 at EVERY step. Neither version controls newly glued source points.
Derivative-gcd growth or increasing coordinate degrees cannot replace R.

The local primary PDF, Gwoździewicz arXiv:alg-geom/9305008v1 (19 May 1993),
was read on pages 1–2, Theorem 1.1 and proof. It gives an ambient inverse
from injectivity on an actual affine line for the entire Keller map.
Accordingly, an isomorphic tail containing an actual line is incompatible
with μ>1. A supplied polynomial source automorphism carrying a line to a
tail curve also supplies the adapter, by precomposing F and transporting
the inverse. No such adapter is available for a singular tail; a
normalization A1 -> C is not an ambient polynomial automorphism. Finite
return or pointwise fixation of a singular curve does not invoke that
theorem. The primary theorem is not used in Sections 1–5.

Classification: **NARROWED**. The exact terminal alternatives and conditional
exclusion are proved; the original source exclusion is **BLOCKED** at U
and R (or an alternative source-wide inverse consumer). This is a research
block, not a claim that no further mathematics is possible. No fresh Luna
review, controller admission, JC2 proof, counterexample, inverse, periodicity
producer, collision producer, or uniform affine-delta producer is claimed.

`input-evidence.patch` freezes all listed uncommitted input evidence,
including full untracked additions. `candidate.patch` freezes the result
and compact evidence table; their byte hashes and both scoped patch hashes
are in `evidence-freeze.json`. No Git mutation, shared-state change,
protected-host action, or extra-agent delegation was performed.
