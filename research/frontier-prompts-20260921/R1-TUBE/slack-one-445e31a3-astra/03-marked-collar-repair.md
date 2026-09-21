# Relative marked collar and disk cap: replacement of the failed SC bridge

21 September 2026. GPT-6 Astra Pro. **AUTHOR REPAIR; NOT INDEPENDENTLY REVIEWED.**
This supplies two explicit lemmas requested by the incoming review
`source-equality-04b870fa-astra/boundary-retained-f08caaf8/review-luna-79b4c117/review.md`,
blob 8f7b6076b9ab66ce5d34dbe9b58b4e302a3a77cf, read at
41a2251af436807b7227b9a41a3c5834eb3d6bbe. That review FAILS the old SC producer
at the marked collar and cap attachment. Its valid local algebra is retained;
its failed implication is not treated as a reviewed premise here.

## Contract and unchanged geometric objects

Assume SP1--SP4 from the original `one-smooth-prime-cap.md`, blob
d0e458e2b18374ae5333b21acf825d74c21951d4: the ORIGINAL finite normalization
pi:Y->A2 has Y smooth, X=Y minus M=A2, one missing M=A1, complete irreducible
nonproper C with coprime normalization degrees 2<=r<s, residue degree one,
normal index e>=2, and a subgroup of the actual connected sheet action
with exactly one common fixed sheet. All source maps and fields stay fixed.

Keep the compactification S and the exact corner algebra audited in the
review. Namely B=S minus Y is SNC, Mbar=P1 meets B transversally once,
pi extends to S->P2 with inverse image of the finite target exactly Y,
and all other retained curve ends have been separated from Mbar and from
SNC crossings by resolving only outside Y. Near the Mbar crossing

    Mbar={w=0}, B={u=0}, Mbar^2=-b,
    Q=u^(-s), P=u^(-r)(A0(u)+u^k w^e),
    A0(0)!=0, k=e*b+r+s-1.                              (0)

Here b is any integer. The review passes compactification/properness,
source-boundary S3, exterior inclusion surjectivity, trivial regular-fibre
monodromy from SP4, and (0)'s volume/adjunction calculation. It does NOT
identify (0) with the actual marked cap. The constructions below do that.
They use no minimal finite-tail model and create no modifications inside Y.

## Lemma A: an actual Q-preserving target isotopy with labelled eta fixed

Set A_t(u)=(1-t)A0(u)+t A0(0), 0<=t<=1, and

    T_t(u,eta)=(u^(-r)(A_t(u)+eta),u^(-s)).              (1)

Choose a small epsilon and restrict |u|=epsilon. Use the actual positive
homogeneous target exhaustion

    f(P,Q)=|Q|^2+chi(|P/Q|^2)|P|^2,

where chi is smooth, zero near zero and one outside a slightly larger
interval; extend by |P|^2+|Q|^2 near Q=0. It is positive and degree-two
homogeneous, with radial derivative 2f. For small epsilon all tubes below
lie where f=|Q|^2, on the fixed star-shaped sphere Sigma={f=epsilon^(-2s)}.

For fixed Q, its s roots u are distinct. At epsilon=0 their P centres,
after multiplication by u^r, are separated by the nonzero numbers
A0(0)(1-zeta^(-r)), zeta^s=1, zeta!=1. Let D be the minimum of their
absolute values. Because gcd(r,s)=1, D>0. Choose epsilon so the two A_t
errors total less than D/4 and choose an outer eta-radius delta_+ with
2 delta_+<D/4. These bounds are uniform in t. Consequently the s moving
closed P-disks in each Q-fibre are disjoint for every t. Take inner
radius delta<delta_+/3.

On their union there is a unique smooth inverse label u(P,Q,t). Choose a
smooth cutoff beta(|eta|), equal to one for |eta|<=2 delta and zero near
|eta|=delta_+. Define a time-dependent REAL vector field on Sigma by

    dP/dt = beta(|eta|) u^(-r)(A0(0)-A0(u)),
    dQ/dt = 0,                                         (2)

where eta=P u^r-A_t(u). Its complex P coefficient means the corresponding
real two-coordinate vector field. It is well-defined: permuting root
labels does not change the unique disk containing (P,Q). It extends by
zero outside these disks and remains smooth because beta vanishes on a
collar of their boundary. Its support lies in f=|Q|^2, so it is tangent
to Sigma. Compactness gives its time-t flow Phi_t for all t in [0,1].

For |eta|<=delta, differentiation of (1) shows that the curve T_t(u,eta)
solves (2). Uniqueness of ODE solutions therefore gives the EXACT identity

    Phi_t(T_0(u,eta))=T_t(u,eta).                         (3)

Both the complex Q coordinate and the labelled eta coordinate are fixed,
not merely the isotopy class of the core or the Q angle. There is no
unrecorded normal twist. At t=1 the positive weighted circle action is
(P,Q)->(exp(ir theta)P,exp(is theta)Q); it preserves f and acts on this
monomial tube by u->exp(-i theta)u with eta constant. Pull its fibration
back by Phi_1. By (3), its regular fibre on the ORIGINAL tube is exactly
one negative u-turn with eta fixed. The positive eta-circle is the same
original complex normal meridian throughout. This proves the required
marked-fibre comparison, not just an ambient isotopy of knots.

## Lemma B: the actual pulled-back level and the source disk cap coincide

We give the relative collar rather than infer it from a filling determinant.
Let W=pi^(-1)(Sigma). For sufficiently small epsilon it is compact and
smooth. Outside M this follows from etaleness; at M's end the nonzero
radial derivative of Q on M gives regularity. It is a cross-section of the
actual end of Y because pi is finite/proper. Every finite E intersect M
point lies strictly inside it once epsilon is small. Here E denotes the
retained reduced pullback, and these finite points are NOT resolved away.

At an SNC chart of B, write the pulled-back projective infinity section as
s0=u_1^(a_1)...u_j^(a_j) times a unit, j=1 or 2. Every a_i>0 because
pi_bar^(-1)(A2)=Y. The other two projective sections do not vanish together
on B. Since f is also invariant under complex scalar phase,

    log(f composed with pi)=-2 sum a_i log|u_i|+H,         (4)

where H is smooth with bounded derivatives on a smaller chart. This is
an exact local expression, not an asymptotic replacement along one curve.

For completeness fix a plumbing comparison as follows. Choose Hermitian
norms on the normal line bundles of B's components, with product norms in
the crossing bidisks. The negative logarithm of the squared norm of the
effective section sum a_i B_i gives a plumbing exhaustion h0 with the
same logarithmic terms as (4) and a smooth remainder. Norms can be chosen
so h0=-2s log|u| in a full smaller corner around Mbar intersect B. This
agrees there with h=log(f composed with pi), by (0) and f=|Q|^2.
Their difference q=h-h0 is smooth and is zero in that corner.

The whole-corner assertion uses the morphism hypothesis explicitly:
P/Q=u^(s-r)A0(u)+u^(k+s-r)w^e is regular at (0,0), since the corner
maps to [0:1:0]. Its second term has unit coefficient and cannot cancel
a negative u-power against the first term, so k+s-r>=0. Shrinking the
product corner now makes |P/Q| uniformly small, including when k+s-r=0.
Thus f=|Q|^2 on that full corner, not merely on M or one torus. This is
the clarification requested by review-marked-cap-3bacfcbf/review.md, blob
85a88990c735966c2bc6f7b3afc312080229e74a; it adds no new hypothesis.

Large h0-levels are rounded plumbing boundaries: along a single component
they are its small normal-circle bundle; in a crossing bidisk, in variables
x_i=-log|u_i| their radial boundary is a_1 x_1+a_2 x_2=constant.
This is a monotone rounding of the two intersecting disk-bundle pieces.
Changing that radial arc to any other monotone rounding leaves both angles
fixed and matches the single-component collars at its two ends. This gives
the usual disk-bundle plumbing after gluing the normal transition functions.
It also proves the comparison relative to any region where the chosen
norms and rounding were already prescribed, in particular the M corner.

Here is an explicit isotopy from this plumbing level to W. In a boundary
chart the fields -|u_i| partial_(|u_i|) give positive derivative on both
h0 and h0+tq when |u_i| is small: the leading contribution is 2a_i>0,
and the smooth-error derivative is O(|u_i|). Choose them tangent to all
marked curve ends and choose just the u-radial field in the M corner.
A partition of unity gives a common field V with

    d(h0+tq)(V)>0, 0<=t<=1,

on a sufficiently small punctured neighborhood of B. On a compact annular
collar containing the large levels, integrate the time-dependent field

    Z_t = - q V / d(h0+tq)(V).                           (5)

Along its flow the function h0+tq is constant. The levels thus correspond
by a diffeomorphism. The field is identically zero in the entire M corner
because q=0 there. Hence this diffeomorphism fixes its u and w coordinates
POINTWISE, not just their angles or a slope up to an unspecified twist.
Cutoffs outside that collar make the ambient flow defined without changing
the level identification. Compactness supplies a uniform collar for t in
[0,1]. Tangency to the marked ends preserves the other lifted links as well.

Now fix the small epsilon already used in Lemma A. Choose a positive
integer m so k+em>0 and set rho=epsilon^m. Choose target inner radius

    delta=epsilon^k rho^e.

It tends to zero even when k is negative. Decrease epsilon so Lemma A's
root-separation bounds hold for an outer radius larger than 3 delta, and
so rho is inside the exact corner chart. Finite-map local uniqueness and
properness let us shrink delta further if necessary; equivalently multiply
rho by a small positive constant. The missing component of pi^(-1)(T_0)
then has the EXACT equations

    |u|=epsilon, |w|<=rho,
    eta=u^k w^e.                                        (6)

It has degree e over the target tube. No other component is identified with
it: they are the d retained degree-one components. Their separation follows
on the compact core circle from the finite map and persists for small delta.
The common boundary torus is T_M={|u|=epsilon,|w|=rho}. By (5), precisely
this solid torus and its coordinates identify with the M-end solid torus
of the chosen B plumbing.

Let Delta be Mbar minus the interior of its infinity disk in that plumbing.
Since Mbar=P1 has exactly this one end, Delta is a CLOSED DISK. Its smooth
normal disk bundle can be chosen to agree with (6) on a boundary collar;
choose its positive radius function to equal rho there. The union of this
bundle with the B plumbing is a regular neighborhood of B union Mbar.
On the boundary this union removes S1 times int(D2) from W and inserts
D2 times S1 on the SAME torus T_M. This is the required single solid cap.
The cap may be knotted in the compact part of Y; knotting does not change
its disk-bundle boundary or its attaching map, which was fixed by (6).

All retained neighborhoods are restored before this replacement. Thus any
finite E intersect M points are inside Delta's bundle and are not removed
from the filled manifold. They do not puncture the cap. There are finitely
many such points because E and M have no common component, so the earlier
choice of epsilon puts them in its interior. No finite tangency, splitting
or contact order in E changes this boundary construction.

Finally B union Mbar is the full SNC boundary of the ORIGINAL X=A2.
Its plumbing boundary is S3. One can verify this relative to X by a common
smooth resolution with P2_source: the birational morphisms factor into
point blowups outside X, and a blowup with the full reduced boundary changes
the interior of a plumbing neighborhood, not its oriented outer boundary.
Compare with the neighborhood of the source line at infinity. The classical
factorization used here is Stacks Project 54.17, Lemmas 54.17.1--2, tag
0C5Q; the primary statements and proofs were read in this continuation.
This identifies the result of the SPECIFIED surgery as S3, not some other
filling of an abstract exterior with the same homology order.

## 3. The actual slope and its orientation

Let h0 be the positive w-circle and d0 the positive u-circle on T_M. Lemma A
and (6) identify the positive regular fibre with

    h=(k/e)h0-d0.                                        (7)

Its one-turn lift is closed because the already-audited exterior fibre
monodromy is trivial. Therefore e divides k. The normal loop h0 maps to the
positive target meridian to power e, so h0=m_M in the primitive lifted basis.

A finite-disk frame of the normal bundle of Mbar, of degree -b, has transition
w_f=u^b w near the infinity disk, up to a nonzero factor of winding zero.
Such a factor has a logarithm on the collar and does not change any slope.
The disk in the inserted D2 times S1 with w_f of fixed argument bounds

    lambda=d0-b h0.                                      (8)

Its coefficient of d0 is one, so it is primitive. Equations (0),(7),(8) give

    lambda=((r+s-1)/e)m_M-h,  a=(r+s-1)/e in Z_(>0).      (9)

Neither sign was chosen from a determinant. Reversing lambda globally gives
the same unoriented meridian; reversing only its fibre coefficient does not.
This proves SC as an AUTHOR REPAIR under SP1--SP4. The new geometric steps
are (2)--(6) and the relative disk attachment, not the already passed local
adjunction algebra.

## 4. Controls, review request and nonclaims

An extra eta twist eta->u^j eta would change the fibre by a meridian multiple;
(3) rules it out by literal equality. A collar that only preserves the core
would not suffice; (5) is the identity on the full M corner. Two ends of a
missing curve would give an annulus, not Delta; SP1 and its one-end use are
essential. Multiple missing primes or singular Y are outside this repair.
The numerical (3,4) exterior filling with mu=10,e=6 remains valid; this
repair is consumed with the separate mu=2e theorem, not against that control.

Fresh review must reconstruct the moving-disk vector field, the global
logarithmic collar including its pointwise fixed corner, proper component
separation in (6), the relative normal-bundle surgery, and (8)'s sign. The
old FAIL-WITH-SCOPE review is not superseded by the author's own verdict.
An incoming independent review, review-marked-cap-3bacfcbf/review.md,
accepts these two constructions at SP1--SP4 scope and requests the explicit
whole-corner clarification now given in Lemma B. It does not establish the
new contact adapter or the complete source-dependency closure. Paper 02
uses this cap at that exact scope; source promotion still requires those
remaining checks.
No checker or algebraic calculation certifies these topological steps.
