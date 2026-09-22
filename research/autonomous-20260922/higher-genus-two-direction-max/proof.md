# Two complete higher-genus polar families and the boundary class gap

22 September 2026. Astra Max continuation after the Low checkpoint.
Author input base `c0543bc10febd93180a422ae7bdc968cfc4346c0`; writing base
`dd6f65e5a781ef523952dc18635db448064e4171`. **AUTHOR-PROOF; independent
review required.** No authoritative status, commit, or push is changed.
No historical novelty is claimed.

## 1. Frontier packet and exact result

The terminal target remains all four inverse identities for every plane
Keller pair, or an exact characteristic-zero polynomial counterexample.
The proposed producer is a contradiction from the two completed polar
families on the same original source, using the integral boundary class
map in a common smooth completion. The decisive affine-plane property is

    Z^{components(D)} -> Pic(W) is an isomorphism,       (1)

where `W-X=D` and `X=A2`. A source unit other than a constant would give
a nonzero kernel element and contradict (1).

The cheapest stronger falsifier asks whether the two complete polar
families already force a contradiction on a rational surface with a
rational boundary tree. **They do not.** For every integer `g>=2`, the
same explicit rational surface below has two transverse output coordinates
such that both source fibrations are nonsingular, every fibre in both
directions is irreducible, and both complete polar families have generic
genus `g` and exactly two polar sections. The nonproper support is one
polynomially normalized non-affine-line cusp, finite over both coordinates.
The actual finite normalizer is smooth and finite free. This is a surface
control with a genuine common field and common covering, not separate
one-coordinate models or a module-only construction.

Its boundary class map has a rank-one kernel. Thus the control refutes
the producer after replacing (1) by merely rationality and a rational
boundary tree. It does **not** refute a producer using (1), the full
original plane, or a proved minimal target presentation. The missing
affine-plane implication is stated precisely in Section 6.

Inputs reused at their reviewed scopes: the Low checkpoint; the directional
ramification proof and review; the all-genus polar-family/logarithmic-module
proof and review; the rational-fibre literature audit; the Kaliman adapter;
and the three-dimensional normalization control. No old genus or polar data
are transported through the Kaliman target change.

## 2. One surface, one finite cover, two actual directions

Fix an even integer `n=2g>=4`. On `Y=A2_(s,t)` put

    a=s,                    b=t^n+s*t,
    r=s+n*t^(n-1),          X={r!=0} subset Y.           (2)

The coordinates `(r,t)` identify the retained surface with
`G_m x A1`. Let

    pi:Y -> A2_(a,b),       (s,t) |-> (s,t^n+s*t).

It is finite free of rank `n`: its full source algebra is

    C[a,b,T]/(T^n+a*T-b),

with basis `1,T,...,T^(n-1)`. This polynomial is irreducible over
`C(a,b)`, since its quotient before passing to the fraction field is
the domain `C[a,T]` and it is primitive. Consequently the field degree
is `mu=n`. The normal ring `C[s,t]` is the entire integral closure of
`C[a,b]` in this field, not merely a finite order.

The exact differential identity is

    da wedge db = r ds wedge dt.                       (3)

Therefore `F=pi|X` is etale everywhere on the retained source. Its sole
missing prime is `E={r=0}`. It has generic ramification index two and
residue degree one. Indeed, at a general point of E the first nonzero
derivative of `T^n+a*T-b` after the first derivative is the second;
the parametrization of its image is

    a=-n*z^(n-1),          b=-(n-1)*z^n.               (4)

The two coprime exponents give the same rational parameter field. This
image is a singular cusp and hence is not isomorphic to A1. Its
normalization is A1. The complete nonproper set of `F` is exactly this
image: off it `F` agrees with the finite etale map `pi`; at every point
on it a point of the removed E is approached by points of X, so properness
fails. There are no further missing primes or nonproper components.

Use the polynomial target automorphism

    U=a+b^2,                V=a+b^2+b.                 (5)

Its inverse is `b=V-U`, `a=U-(V-U)^2`, and its determinant is one.
On the source, `dU wedge dV=r ds wedge dt`; both actual output functions
are submersions on X. This is a coupled etale pair, not merely two
nonsingular polynomials chosen separately.

Both projections of the complete cusp support are finite. Under (4),

    U(z)=-n*z^(n-1)+(n-1)^2*z^(2n),
    V(z)=U(z)-(n-1)*z^n,                               (6)

and each polynomial has degree `2n`. Thus the full exterior-cover
argument applies in both directions, with every sheet and the sole
missing prime accounted for. In particular each direction has constant
polar-end count on all source fibres, not just on a generic fibre.

## 3. Irreducibility, genus and all polar ends

Treat both directions simultaneously. Put

    u_epsilon=a+b^2+epsilon*b,       epsilon=0 or 1.

The other coordinate of the pair (5), on a `u_epsilon` fibre, differs
from `b` by a sign and a constant; its poles are exactly the poles of b.
For any `c in C`, the full affine fibre in Y has equation

    t*b^2+(epsilon*t+1)*b-t^n-c*t=0.                  (7)

This is an equality of its entire coordinate ring after eliminating s.
Viewed as a quadratic in b over `C(t)`, its discriminant is

    H_(c,epsilon)(t)
      =4*t^(n+1)+(4*c+epsilon^2)*t^2+2*epsilon*t+1.   (8)

Its degree `n+1` is odd, so it is not a square in `C(t)`, for every c.
The coefficients of (7) are primitive in `C[t]`, since t and
`epsilon*t+1` are coprime. Gauss's lemma therefore proves that every
affine fibre in Y is irreducible. No fibre is contained in E, since
`u_epsilon|E` is the nonconstant degree-`2n` polynomial (6). Every
retained fibre in X is consequently nonempty and irreducible. It is
smooth because `F|X` is etale.

For a general c, (8) is squarefree. One explicit reason it has only
finitely many exceptional c is the following. At a repeated root t,
t cannot vanish because `H(0)=1`. Eliminating c from `H=H'=0` gives

    2*(n-1)*t^(n+1)-epsilon*t-1=0,                   (9)

a nonzero polynomial with finitely many roots; each root determines c.
The smooth projective generic fibre is thus the hyperelliptic curve

    w^2=H_(c,epsilon)(t),
    w=2*t*b+epsilon*t+1.                             (10)

The double map to P1_t ramifies at the `n+1` distinct finite roots of
H and at infinity. Riemann--Hurwitz gives genus `n/2=g`.

The pole accounting is also exact. At t=0 the two points have `w=1`
and `w=-1`. Since

    b=(w-epsilon*t-1)/(2*t),                         (11)

the `w=1` point has finite b; it is the affine point `(t,b)=(0,0)`.
The `w=-1` point has a simple pole of b. At the unique infinity point
of the odd-degree hyperelliptic model, t has pole order two and w has
pole order `n+1`; hence b has pole order `n-1`. There are no other
poles in (11). The total b-pole degree is `1+(n-1)=n=mu`, with exactly
two poles. Both marked points are smooth and remain distinct for every
c: `H(0)=1`, and the leading coefficient in (8) is the fixed nonzero
constant four. They yield the two sections of the completed family.

Finite singularities of special completed fibres occur away from the
marks and lie in the removed ramification divisor. They are allowed;
the source fibres remain smooth. The complete-support argument in
Section 2, or the same two smooth local marks in (10), proves that the
two-polar count holds for every source fibre.

This supplies, for each `g>=2`, BOTH actual directional data

    mu=2g,       R_U=R_V=4g,       k_U=k_V=2,
    g_U=g_V=g,
    every source fibre irreducible.                  (12)

Here `R=4g` is independently obtained from the single prime's
`(e-1)f=1` and (6). It agrees with
`R=mu+2g+k-2`. In particular the first instance, `n=4`, has two
genus-two fibrations with constant two-polar families, correcting
precisely the polar-count defect in Low's original-plane control.

## 4. Exact plane failure in the boundary lattice

In the coordinates `(t,r)`, compactify X inside
`W=P1_t x P1_r`. Its boundary is

    D=T_infinity + R_zero + R_infinity.

These are three smooth rational curves with a tree as dual graph:
`R_zero -- T_infinity -- R_infinity`. In this order, its intersection
matrix and class relation are

    [ 0  1  0 ]
    [ 1  0  1 ],        [R_zero]-[R_infinity]=0.
    [ 0  1  0 ]

The class map has rank two, a rank-one kernel generated by `(1,0,-1)`,
and zero cokernel. The relation is the divisor of the nonconstant unit r
on X. Thus `O(X)^*=C^* r^Z`; also `H1(X,Z)=Z` and `chi(X)=0`.

For an actual plane source and any smooth projective boundary completion,
the divisor restriction sequence instead gives

    0 -> O(X)^*/C^* -> Z^{components(D)}
      -> Pic(W) -> Pic(X) -> 0.

Both end terms vanish for `X=A2`, proving (1). Since W is rational, its
intersection form on Pic(W) is unimodular; the boundary classes therefore
form an integral basis and their full intersection matrix has determinant
`+1` or `-1`. The control fails exactly this stronger assertion even
though its boundary is already a rational tree. Resolving the two maps
by further boundary blowups preserves the rank-one kernel: blowups add
one boundary component and one Picard generator. Hence passing to a
common resolution of the two polar families does not remove the failure.

Filling in `r=0` changes the retained surface to the original full plane
Y, removes the unit relation, and restores the affine-plane topology.
It also introduces the genuine ramification divisor in (3). One cannot
combine the full-plane lattice with the etale open by changing carriers.

## 5. A same-source shear fact: large genus is not a target invariant

The following conditional fact concerns the actual original Keller source.
It does not create a counterexample or an upper bound. Suppose such a
noninvertible map exists, in target coordinates `(A,B)`.
Write the normalization of each ramified image curve as
`(a_i(z),b_i(z))` and its weight as `w_i=(e_i-1)f_i`.
By the reviewed complete-support theorem, each `b_i` is nonconstant.
For every integer d satisfying

    d>1 and d*deg b_i>deg a_i for every ramified i,

the target coordinate pair

    U_d=A+B^d,       V_d=A+B^d+B                      (13)

is an automorphism, with inverse obtained as in (5). Exact leading-degree
comparison gives

    R_(U_d)=R_(V_d)=d*R_B.                           (14)

Each polar count is between one and mu, since the mate map on the
complete generic curve has degree mu. The reviewed directional identity
therefore gives in BOTH directions

    g >= (d*R_B-2*mu+2)/2.                           (15)

The positive `R_B` is guaranteed by the reviewed noninvertible-source
bound. Thus every hypothetical noninvertible source has presentations
with two arbitrarily large generic genera. This explains why the pair
of genera, without a specified minimality or new coupled constraint,
cannot itself serve as a decreasing invariant. No equality of the two
polar counts is needed for (15), and no old polar sections are asserted
to survive (13).

For the explicit control, (5) can of course be undone; the original
coordinate a has rational fibres. Consequently the control says nothing
against a theorem requiring a genuinely minimal target presentation or
against a nonmonotone descent that uses original-plane information.

## 6. Unimodular numerical profiles do not restore the volume identity

There is a separate exact control for the proposed numerical replacement
of the Keller condition by

    U_infinity^2=V_infinity^2=0, U_infinity.V_infinity=mu,
    K.U_infinity=2g_U-2, K.V_infinity=2g_V-2,
    K+2U_infinity+2V_infinity effective on the boundary. (16)

Even together with a unimodular rational boundary tree and actual marked
polar sections, these divisor-class conditions allow positive genus.
This second control is on the full original A2, but is ramified there;
it must not be combined with the etale open from Sections 2--4.

For any `d>=4`, take

    U=x^d+y^d,              V=x^d+2*y^d.              (17)

The map is finite of degree `mu=d^2`. Each pencil has d distinct simple
basepoints on the line at infinity, and the two sets are disjoint.
At each point, local coordinates put that pencil in the form `z/t^d`.
Its resolution requires d successive blowups, at a smooth point of the
last boundary component each time. Thus a common completion W has
`2d` disjoint arms of length d attached to the strict infinity line.
The line has self-intersection `1-2d`; every arm has weights
`-2,...,-2,-1`. This is a rational boundary tree whose classes form an
integral basis of Pic(W).

In the total-transform basis, let H be the pullback of a line and
`E_(j,k)` the exceptional basis vectors, with `1<=j<=2d`, `1<=k<=d`.
The first d arms belong to the U pencil. Then

    U_infinity=d*H-sum_(j<=d,k) E_(j,k),
    V_infinity=d*H-sum_(j>d,k) E_(j,k),
    K=-3*H+sum_(j,k) E_(j,k).                         (18)

The basis is diagonal with `H^2=1`, `E_(j,k)^2=-1`.
Consequently the squares in (16) vanish, the mutual intersection is
`d^2`, and both canonical intersections equal `d(d-3)`.
Each generic fibre has genus `(d-1)(d-2)/2>0`.

Write L for the strict infinity line and `B_(j,k)` for the strict arm
components. Then

    H=L+sum_(j,k) B_(j,k),
    sum_(j,k) E_(j,k)=sum_(j,k) k*B_(j,k).

It follows that `K+2U_infinity+2V_infinity` is represented by the
effective boundary divisor with coefficient `4d-3` on L and
`4d-3-k` on `B_(j,k)`. The full intersection matrix is unimodular:
these boundary classes are an integral basis obtained from the
diagonal blowup basis. Each U-arm endpoint is a section of U, with V
having pole order d; the V-arm endpoints have the opposite marking.
Both directions have d polar ends on every fibre, including the zero
fibre. This verifies all the numerical conditions and incidences in (16).

The missing coefficient equality is visible at every marked endpoint.
The actual divisor of the source form `dx wedge dy` is

    -3*L + sum_(j,k) (k-3)*B_(j,k).                   (19)

Thus its coefficient at an endpoint is `d-3`. For a Keller pair, a
polar section with mate pole order m must instead have source canonical
coefficient exactly `-m-1`: in local coordinates `(u,z)` with the section
`z=0`, writing `v=z^(-m)h(u,z)` gives that coefficient in
`du wedge dv=kappa dx wedge dy`. For (17), m=d and the required value
would be `-d-1`, not `d-3`.

The discrepancy is accounted for by the actual Jacobian
`d^2*x^(d-1)*y^(d-1)`, which has pole order `2d-2` at these endpoints
and zeros inside A2. Its interior ramification divisor can be replaced
by a linearly equivalent boundary divisor in (16), but its support
cannot be changed in the differential identity. Hence effectivity of
the class in (16) loses precisely the information needed to distinguish
this map from a Keller map. The zero fibres are also singular inside
the source, unlike the etale control above.

This refutes a count/intersection/effectivity-only inequality. It does
not refute an argument retaining the canonical coefficients at every
marked polar section and every finite ramification component. Those
equalities must be part of the next full-source producer.

## 7. First unproved bridge and surviving consumer

The next producer would have to establish the following precise kind of
implication on the SAME original source:

    hypothetical noninvertible plane Keller map
      + the two complete polar families
      + the whole boundary map (1)
      + the coefficient-level source volume identity
        => a nonzero integral boundary divisor with zero Picard class,
           or a target-coordinate direction in an excluded class.       (P)

A nonzero divisor with zero class would be principal on W. Its rational
function restricts to a nonconstant unit on X, impossible for A2. This
consumer is valid. The construction of that divisor in (P) is **OPEN**.
Polar sections, rationality, etaleness, complete support, smooth finite
normalization, all-fibre irreducibility, and a rational boundary tree do
not construct it: Sections 2--4 realize all of these simultaneously.
Unimodularity with only the numerical conditions (16) is defeated
separately by Section 6. Neither control has all original-source
hypotheses, and they are not combined into a synthetic source.
Neither the separate Riemann--Hurwitz identities nor the reviewed
logarithmic coefficient-module properties supply the missing relation.

Kaliman's all-irreducible-fibre presentation and the Friedland genus-at-
least-two consumer remain valid at their reviewed hypotheses. The new
control already has all fibres irreducible, so that condition alone does
not repair the relaxed source statement. Any Kaliman change on the actual
source requires recomputing its directions and polar families; (15) is
not a degree descent preserving a previous presentation.

The dimensional calibration is explicit. All genus calculations and
the boundary class sequence here concern curves on rational surfaces.
They do not exclude the actual C3 normalization control, whose
one-coordinate fibres are surfaces. No argument from a volume coframe,
finite freeness, or smooth normalization to invertibility is used.

MODE / RESULT: FALSIFY the rational-tree replacement for the plane
boundary class condition and the divisor-class replacement for the volume
identity; prove two infinite exact controls and a conditional actual-source
shear fact.

FIRST GAP: (P), with no boundary relation or excluded direction produced.

SURVIVING CONDITIONAL SUFFIX: a nonzero boundary class relation contradicts
the original plane; the earlier excluded-direction consumers remain valid.

NON-CLAIMS: no new excluded class of actual Keller maps, no unrestricted
inverse theorem, no Keller counterexample, no minimal-degree theorem,
no canonical-module stability or unit-section producer, and no novelty.

NEXT DISTINCT ACTION: derive a relation using the full integral boundary
map, both polar-section markings and their exact canonical coefficients,
or produce a concrete falsifier of that stronger proposed implication.
Repeating one-coordinate genus budgets, irreducibility, rational-tree
counting or canonical divisor-class effectivity cannot resolve it.

## 8. Verification and frozen inputs

The infinite statements above are proved algebraically and geometrically.
The bounded [oracle](./check_control.py) supplies an independent genus
calibration: the proof uses the degree-two t-projection, whereas the
oracle computes the degree-n b-projection's ramification resultant and
its Newton polygon at infinity. It checks `n=4,6,8`, both directions,
at `c=1`, verifying simplicity of those branch values. It also constructs
the boundary intersection forms by successive blowups for `d=4,5` and
checks their intersections, unimodularity, section incidences and failed
canonical matching. Negative controls fill the source ramification
divisor, use a singular special fibre, and change the parity of n.
These are finite calibration checks, not a cutoff or a universal CAS proof.

Executed with exit code zero:

    /Users/ert/code/infra/.venv/bin/python -B research/autonomous-20260922/higher-genus-two-direction-max/check_control.py

Environment: Python 3.14.6, SymPy 1.14.0. Output:

    PASS: 6 independent finite-projection genus checks; source, special-fibre, parity and boundary mutations; 2 unimodular blowup profiles.

SHA-256 values at the author freeze:

    higher-genus-two-direction-low/checkpoint.md
      2593b37b2aade80dac92872168c910e16fc04bb1ca0b128bc25212ea5f7297ef
    universal-two-map-geometry-max/01-directional-ramification-bound.md
      aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
    universal-two-map-geometry-max/review-astra/review.md
      3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70
    unrestricted-producer-next/proof.md
      e9907bf6f9b11879eb5dd3bd9142f74433e5284fbe0a79865b430daaa631517f
    unrestricted-producer-next/review-astra/review.md
      e87ff4c68b03272c7565ee9fcdf4076853eff3f968879b1a8ab41eb958282be9
    literature-rational-fibres/audit.md
      b349967c50bf0eaded4ee1b7ce49b24921d670d1876621bf3a559569eb2dcd36
    research/a1-20260922/w16-kaliman/adapter.md
      be3770e4b7069b4123a12e8c1d77a35dd9b0429ef74738742356bc508d42605b
    docs/control-normalization.md
      6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5
    check_control.py
      f85d0cc0be8fbd661a729d0b18af72c7f60403c628bd072ae043f1820d6c0ed4

Short paths above are relative to `research/autonomous-20260922`, except
the explicitly rooted repository paths and the local checker. No new
external theorem is needed for either control. There has been no independent
review or formal verification of this candidate.
