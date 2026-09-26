# Full-cusp period detector for an arbitrary-jet RNS family

**Worker result: genuine narrowing; independent review pending.**
Consumer: `B0_NEW_GLOBAL_INPUT`. Job: `sign-countercontrol`.
Initial read base: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Review base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3` (shared HEAD advanced).

The same-source normalized area primitive is strictly stronger than the
selected-factor, arbitrary-finite-Jacobian-jet controls. An explicit modified
RNS family passes those controls and has a polynomial primitive on the selected
factor, but has nonzero area residues on two actual complementary branches.
The common primitive remains only a necessary Keller-source condition; no sign
theorem follows. A separate finite non-Keller control satisfies that condition.

## 1. Exact whole-plane premise and normalized consequence

Use `J(P,Q)=P_x Q_y-P_y Q_x`. If `P,Q` are polynomials and `J=κ≠0`, then

    d(Q dP+κ x dy)=(κ-J) dx∧dy=0.

Polynomial integration gives one `R∈C[x,y]` with `dR=Q dP+κ x dy` on the
whole plane. On every normalized factor of the actual reduced cusp pullback
`T=Q^r−β^rP^s`, use `P=z^r,Q=βz^s`. Then

    Q dP = (r/(r+s)) d(PQ),
    x dy = dW,    W=(R−r PQ/(r+s))/κ ∈ C[x,y].             (1)

Thus the same source polynomial `W` supplies the primitive on every factor;
all normalized periods and puncture residues vanish. Source-polynomial
membership also supplies conductor-compatible branch values. The premise is
whole-plane closedness, not an independently chosen primitive on each branch.

Ambient exactness of `QdP+κxdy` is equivalent to `J=κ`. Its normalized
consequence (1) is weaker. We claim a separation from finite jets, not a
condition logically stronger than the complete global Jacobian identity.

## 2. One polynomial source family, retaining literal RNS

For every integer `n≥1`, put

    f=x^12 y^2/4−(1−x^2)^3,
    A=x^10 y^2/4+3−3x^2+x^4,
    B_n=A Σ_{j=0}^n (−f)^j−1,
    h_n=4^(n+1) x^10 y^2 f^(n+1),
    a_n=B_n+h_n,              b_n=−x^3 y/2+h_n,
    P_n=h_n^2+a_n,
    Q_n=h_n^3+(3/2)h_n a_n+b_n,
    T_n=Q_n^2−P_n^3.                                          (2)

These are actual polynomials over `Q`. Only the exponent of the initial `x`
in archived49's padding is changed, from `1` to `10`. Both target outputs,
the selected factor and the complete complementary product come from (2).
No factor or branch from another source is substituted.

The northeast monomial of `h_n` is
`L_n=x^(12n+22)y^(2n+4)`. That of `B_n` has exponents
`(12n+10,2n+2)`, strictly lower in both coordinates. Consequently

    (P_n)_NE=L_n^2, (Q_n)_NE=L_n^3, (T_n)_NE=(5/4)L_n^4.

The last coefficient follows by expanding
`2h^3b−(3/4)h^2a^2+3hab+b^2−a^3`; its first two northeast terms give
`2−3/4=5/4`. Here `gcd(12n+22,2n+4)=2`; hence the primitive-monomial
exponents have `d=2,k=8`, inside `d+1≤k≤6d−1`. This is the literal
`(r,s,β)=(2,3,1)` rectangular support and allowed central cancellation.

Set `p0=x^(−2)−1,q=−x^3y/2` in `C[x,x^(−1),y]`. The exact identities

    x^2 A=1+f,
    x^2(B_n+1)=1+(−1)^n f^(n+1),
    J(p0,q)=1,                 q^2−p0^3=x^(−6)f

give `P_n−p0,Q_n−q∈(f^(n+1))`. Therefore

    J(P_n,Q_n)=1 mod f^n,
    f divides T_n simply,       (T_n/f)|_f=x^(−6).             (3)

Contraction from the localization is valid since `f(0,y)=−1`, so `gcd(x,f)=1`.
The complementary product is a unit on the entire affine factor `f=0`.
The pair is non-Keller: `J(P_n,Q_n)(0,0)=0`.

## 3. Selected-factor primitive, conductor descent and positive defect

The irreducible factor `f` has normalization

    x^2+w^2=1,  x≠0,  y=2w^3/x^6,  z=−w/x.

Irreducibility follows because `(1−x^2)^3` is not a square in `C(x)`.
Its complete projective normalization is a conic. The four removed points are
the two points `x=0` (where `z=∞`) and the two conic infinity points
(where `z=±i`). The two `w=0` cusp points are retained. On this whole factor,

    P_n=z^2, Q_n=z^3, z^2+1=x^(−2),
    y dx=(2/5)d(z^5),
    x dy=d(xy−(2/5)P_nQ_n).                                  (4)

Thus the primitive is the restriction of one polynomial, not only a rational
primitive after normalization. It passes conductor descent and multiplication
membership automatically. Equivalently, `Q_n dP_n+xdy=d(xy)` on this factor.
In fact `P_nQ_n=(x^3−x)y/2` modulo `f`, so the primitive simplifies to
`W=xy(6−x^2)/5`, independently of `n`.
An independent algebraic certificate is
`J(W,f)+x f_x=(6/5)x^2 f`, which verifies the normalized differential identity.

At either finite missing point use `t=1/x`; then

    dz=(t/z)dt,  eta_f=t^7 z^(−3)dt,  H_f=(T_n/f)|_f=t^6.

Hence `ord(eta_f)−ord(H_f)=1` at both points, exactly the reviewed
ramification defect with index two. The unchanged identity is
`H_f dz=z^2 eta_f`. Equations (3) and (4) show that selected-factor polynomial
exactness, conductor membership and arbitrarily deep Keller jets still do
not imply the sign.

## 4. Substantive repair: full-cusp exactness detects complementary branches

Keep the entire same `T_n`; do not discard `T_n/f`. Work in the boundary
chart with `q=−x^3y/2`, so the original source is recovered by
`y=−2q/x^3` for `x≠0`. Here all of (2) become polynomials in `x,q`, and

    f=−1+3x^2−3x^4+(1+q^2)x^6,
    A=3−3x^2+(1+q^2)x^4,
    B_n=m+C x^2+O(x^4),
    m=3n+2,  C=−(3/2)(n+1)m,
    h_n=4^(n+2)x^4q^2 f^(n+1)=O(x^4).

The formula for `B_n` follows from
`Σ(−f)^j=(n+1)−(3/2)n(n+1)x^2+O(x^4)`, uniformly in `q`.
Therefore `P_n=m+C x^2+O(x^4)` and `Q_n=q+O(x^4)`.

For each `c=±sqrt(m)`, solve `P_n=z^2,Q_n=z^3` near
`x=0,z=c,q=c^3`. The derivative in `(z,q)` is invertible (`2c≠0`), so
the formal/analytic implicit function theorem gives an actual normalized
branch, with local parameter `x`, and

    z=c+(C/(2c))x^2+O(x^4),
    q=c^3+q2 x^2+O(x^4),
    q2=(3/2)cC=−(9/4)(n+1)m c.

These are two genuine branches of `T_n=0`: at `x=0` its chart equation is
`q^2−m^3=0`, with nonzero `q` derivative. They have multiplicity one there.
Since `f=−1+O(x^2)` is a unit, both belong to the actual complementary
product. Since `y=−2c^3x^(−3)+O(x^(−1))`, both are missing source points.
Their target cusp coordinates are finite and nonzero. No marking is chosen
after a permutation; it comes from this explicit source-coordinate pole.

Direct differentiation, with no adjunction or degree identity, gives

    x dy=(6q/x^3−2q'/x^2)dx,
    Res(x dy)=2q2=−(9/2)(n+1)(3n+2)c ≠ 0.                    (5)

The two residues are opposite, so their scalar sum vanishes. The obstruction
is their individual nonzero values. Neither a rational primitive on either
of these normalized components nor a common source-polynomial primitive can
exist. Exhaustive factorization of the complement is unnecessary for this
negative universal test: one certified branch defeats (1), and both branches
are certified here. No claim that all other factors/branches are enumerated
or that all of `T_n` is squarefree is needed or made.

Thus the all-factor repair detects this entire modified arbitrary-jet RNS
family. It uses information absent from the selected-factor tests.

## 5. Reverse control: the necessary condition is not sufficient

Take one different, explicitly identified finite non-Keller source
`P=x^2,Q=y^2`, with `J=4xy`. Its complete reduced pullback is

    T=(y^2−x^3)(y^2+x^3).

The two normalized factors are `(x,y)=(t^2,ζt^3)`, for `ζ=1,i`. On both,
`xdy=d((3/5)xy)`. The single polynomial
`R=(2/5)PQ+(3/5)xy` consequently satisfies `QdP+xdy=dR` on both
normalizations and has compatible branch values at their affine intersection.
The independent polynomial certificate is
`J((3/5)xy,T)+x T_x=(12/5)T`.
This verifies the normalized all-factor/common-polynomial condition despite
nonconstant `J`. It does not assert equality in the torsion-sensitive Kähler
module of `S/(T)`, or ambient exactness. The map is finite; there are no finite
missing points and no positive finite-defect claim for this reverse control.

## 6. Verdict, first gap and next distinct test

**Scoped no-go:** selected-factor normalized period vanishing, even with a
polynomial primitive, conductor compatibility, literal RNS and any fixed
Jacobian jet order, cannot establish the sign. Equation (2) is the witness.

**Surviving repair:** one polynomial primitive on all normalized factors is a
valid necessary Keller condition and rejects this control family by (5).
The first open implication is from that full-cusp primitive condition,
together with the remaining complete source hypotheses, to an effective sign
or boundary balance. This packet supplies no such implication. The reverse
control shows that the primitive condition alone does not recover global `J`.

**Next distinct test:** derive the actual obstruction class for a complete
candidate cusp pullback and test whether it can vanish while retaining a
positive finite missing defect under all remaining source conditions. Do not
replace it by the sum of residues or by finite jets on the selected factor.

Strategic implication: full-cusp period data remain a concrete nonlinear
source-admission discriminator worth testing; the all-factor sign route stays
open. No consumer, B0 node or JC2 claim is promoted here.

## 7. Evidence and freeze

`check.py` independently checks rational-parametrization exactness, the cusp
branch coefficient equations and area residues over exact number fields for
`n=1,2,3,5`. The proof above, not those four cases, establishes all `n≥1`.
Positive control: identity Keller pair on its cusp. Negative control: (5).
Mutations: reverse the primitive coefficient sign; assert zero residue. Both
are rejected. `check-output.json` records the run. Computation took under one
second; no degree sweep or numerical integration was used.

Archived42/43, both archived49 controls, both archived50 reviews, archived51
and archived52 were read only through commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. The job contract, relevant
low-first packets and the unreviewed bank were also read. Exact input hashes,
artifact hashes and the review-patch digest are in `freeze.json`. This is an
uncommitted but reproducibly frozen worker packet, pending fresh Luna review.
