# Upper-shear selection: exact subgroup normal form and a degree-descent control

24 September 2026. AUTHOR-PROOF / scoped no-go control for SOURCE_AUTOMORPHISM.
No graph, PLAN, queue, or promotion state is changed.

## Result

In the literal chart t=xy, B=x^3*y^2, combining the reviewed all-length
D0 Jung-word exclusion with the short-word residue audit gives the exact
stabilizer of the named D0/E/M0/M1 data inside Aut(C^2):

    H = { phi_h(x,y)=(x+h(y),y) : h in y*C[y] }.

The task here is the residual H action, not another Jung-word census.

The established coefficient-division rule gives a unique representative in
each coset of H_N={phi_h : h in y^N*C[y]} and is lawful for the displayed
local residues and any fixed finite chart jets after N is chosen large
enough. Intrinsic target-normalizer marks transport under the source
isomorphism and therefore do not distinguish representatives in an H orbit.
Any additional coordinate-bound global mark needs its own definition and
transport check.

The rule does not strictly decrease the proposed whole-pair integer

    D(F)=deg_tot(P)+deg_tot(Q)

at every legal normalization step. The exact Keller automorphism below has
D=4 both before and after the quotient normalization, while preserving the
named residues and all intrinsic target data. This refutes strict D descent
under the currently specified marks. It does not refute every possible
normalization or a conditional rule on a narrower, fully specified source
class.

## 1. Local and intrinsic marks along H

For h(y)=sum_(n>=N) c_n*y^n, with c_N nonzero and N>=1, put
epsilon=h(y)/x. Since x=B/t^2 and y=t^3/B,

    epsilon = sum_(n>=N) c_n*t^(3*n+2)/B^(n+1),
    t'=xy after phi_h = t*(1+epsilon),
    B'=x^3*y^2 after phi_h = B*(1+epsilon)^3.

Near the finite nonzero B part of D0, B is a unit and
ord_t(epsilon)>=3*N+2. On E, B=1+t*s, and on M_i, s=i+t*w_i for
i=0,1. The exact chart formulas give

    s'-s = O(t^(3*N+1)),
    w_i'-w_i = O(t^(3*N)),
    t'/t = 1+O(t^(3*N+2)).

Thus every h in y*C[y] fixes the named D0 B-residue, E s-residue, and
the separately labelled M0 and M1 w-residues. Given any fixed finite list
of further coefficients in these charts, every h in y^N*C[y] preserves
that list once N is sufficiently large. This is finite-jet preservation;
it says nothing about an unbounded or complete coordinate-bound marking.

For any polynomial Keller pair F=(P,Q), phi_h is an automorphism with
Jacobian one. Therefore F composed with phi_h is polynomial on the entire
source and has the same constant Jacobian. The source-field isomorphism
over the unchanged target identifies their finite target normalizers and
transports every intrinsic target-labelled prime, ramification/residue
degree, P/Q valuation, active label, and target component. Such intrinsic
marks are carried by the isomorphism; they do not choose one source
coordinate presentation.

Coordinate-bound data can change. Under the induced identification from
the new source to the old one, the new coordinate xy corresponds to the
old expression xy-y*h(y). The selected D0/E/M valuations above are
unchanged, but valuations or signs of xy at other primes need not be.
A full coordinate-bound mark can be imposed, but only its exact definition
can determine whether a given h remains legal.

For example, fixing the entire formal D0 coordinate germ pointwise,
including t'=t, forces epsilon=0 and hence h=0. This is an extra
coordinate-bound mark that kills H; it is not among the named finite
residues or the intrinsic normalizer marks. It also makes every nontrivial
coefficient-recentering move illegal.

## 2. Exact quotient normal form, with its legal scope

Let P=a_d(y)*x^d+a_(d-1)(y)*x^(d-1)+..., with d>=1 and a_d nonzero.
Divide in C[y]:

    a_(d-1)=d*a_d*q+r,  deg(r)<deg(a_d).

When a_d is constant, take r=0. Write q=q_low+q_high, where
deg(q_low)<N and q_high is the sum of the terms of q of degree at least N.
Precompose both outputs by x -> x-q_high(y). The coefficient of x^d stays
a_d, and the coefficient of x^(d-1) becomes

    a_(d-1)-d*a_d*q_high = d*a_d*q_low+r.

If the current pair is first sheared by any h in y^N*C[y], its quotient
changes from q to q+h and its remainder stays r. Removing the high-degree
part then applies total shear -q_high, independent of the representative
used in the coset. This proves uniqueness of the pair in that H_N coset
with no quotient terms of y-degree at least N. The division occurs in
C[y]; the source-coordinate substitution uses the polynomial q_high and
never divides by a nonunit.

For N=1 this is lawful for the named D0/E/M0/M1 residues. For a finite
larger jet package, choose N large enough using the preceding local orders.
It is also lawful for intrinsic target-normalizer data under its transported
marking convention. It is not certified for an unspecified extra
coordinate-bound global mark. In particular, the quotient argument proves
a canonical representative only inside a specified H_N coset; it is not a
canonical representative for the full marked source orbit.

## 3. Exact whole-pair degree control

Consider the actual polynomial Keller pair

    P = x+2*y,
    Q = (x+2*y)^3 + (x+2*y)^2 + 3*x+2*y.

It is a polynomial automorphism: write T(x,y)=(x+2*y,3*x+2*y) and
G(u,v)=(u,v+u^2+u^3), so F=G composed with T and det(DT)=-4. Direct
differentiation, with s=x+2*y, gives

    P_x=1, P_y=2,
    Q_x=3*s^2+2*s+3, Q_y=6*s^2+4*s+2,
    J(P,Q)=P_x*Q_y-P_y*Q_x=-4.

Here d=1, a_d=1 and a_(d-1)=2*y, so q=2*y, r=0. For N=1 the quotient
rule chooses q_high=2*y and precomposes by phi_(-2y). The resulting pair is

    P' = x,
    Q' = x^3+x^2+3*x-4*y.

Both pairs have the same total-degree sum:

    D(F)=deg_tot(P)+deg_tot(Q)=1+3=4,
    D(F')=deg_tot(P')+deg_tot(Q')=1+3=4.

This is an equality control against the claimed strict-decrease step, not
just an absence of a proof. The legal shear has h=-2*y, so h(0)=0. In the
literal m=2 chart its epsilon is -2*t^5/B^2. Hence s'-s=O(t^4) and
w_i'-w_i=O(t^3); it fixes all named D0/E/M residues. Because F is an
automorphism, the target normalizer has degree one and no missing primes;
its intrinsic target data is transported over the same target. Thus the
strict D decrease fails even for an actual Keller pair under the marks
specified here.

This control uses H_1 and is not an S17 split source; it has no nonproper
target components. It retires only the claim that this quotient
normalization strictly decreases D on every pair in the full named-residue
stabilizer. It does not test H_N for N>=2. A theorem conditional on a
higher jet cutoff or additional split-source hypotheses would need a
separate argument using those hypotheses.

## 4. What can select a representative

The named finite chart residues do not select one representative: for
example (x,y) and (x+y^2,y) are distinct polynomial automorphism pairs
with the same constant Jacobian, the same target image, identical
intrinsic target-normalizer data, and the same named D0/E/M residues.
Replacing y^2 by y^N for large N preserves any prescribed finite chart
jet. Transported intrinsic global marks alone have the same limitation.

Additional coordinate-bound global marks may shrink H or make it trivial.
Without their exact definitions, neither their stabilizer nor the legality
of a quotient-recentering move is determined. If they are included in a
mark package, define the legal transformations as a subgroup K_M only
after verifying closure under composition and inverse.

A viable well-founded whole-pair value, once that legal subgroup is fixed,
is

    D_M(F)=min { deg_tot(P composed with phi)+deg_tot(Q composed with phi)
                 : phi in K_M }.

The identity makes the set nonempty, and it is a subset of the
nonnegative integers, so the minimum exists. It is constant on each
K_M orbit. From any representative whose D exceeds D_M, some legal
move reaches a lower value; group closure lets the same statement be made
from any representative of that orbit. This is an abstract orbit-minimum
argument, not a computable coefficient rule. It gives no numerical bound
and need not have a unique minimizing pair. The analogous lexicographic
minimum of (W(P composed with phi),W(Q composed with phi)) is available
for a specified nonempty legal orbit, as in the S02 scope audit; raw width
itself remains shear-sensitive.

## Package boundary

- Exact output: H_N-coset normal form and a countercontrol to strict
  decrease of total pair degree under the existing coefficient rule.
- First missing bridge: specify every additional coordinate-bound global
  mark used by the source consumer and prove its mark-preserving shears
  form the stated legal subgroup.
- Surviving suffix: the coefficient quotient is a valid local canonical
  form whenever its H_N moves preserve the explicitly fixed marks.
- No-go: total pair degree D is not strictly decreased by every such
  normalization step, as the exact J=-4 automorphism demonstrates.
- Viable invariant: the orbit-minimum D_M (or the pair-width orbit minimum)
  exists abstractly after the legal subgroup is fixed; no constructive rule,
  unique representative, numerical estimate, or downstream source exclusion
  follows.
- Closest controls: the marked-shear proof/review; the D0/E/M survivor
  proof/review; the reviewed one-affine, affine-triangular-affine, and
  longer-Jung-word D0 packets; and the S17 shear-width proof/review.
- Independent review: unavailable in this turn because the agent thread
  limit rejected the sole Luna Max reviewer request. This remains author
  evidence only; no independent verdict or promotion is claimed.

No full source-coordinate stabilizer beyond the listed global-mark
transport convention, terminating all-word normalization, actual S17
source, or JC2 conclusion is proved here.

## Exact evidence references

- research/connector-20260924/marked-shear-normal-form/proof.md
- research/coord-20260924/marked-shear-normal-form/review-luna-max/review.md
- research/coord-20260924/queue/source-normalization/full-marked-short-survivors/result.md
- research/coord-20260924/queue/source-normalization/full-marked-short-survivors/review-luna-low/review.md
- research/coord-20260924/queue/source-normalization/short-words/result.md
- research/coord-20260924/queue/source-normalization/short-words/review-luna/review.md
- research/coord-20260924/queue/source-normalization/one-affine-factor/result.md
- research/coord-20260924/queue/source-normalization/one-affine-factor/review-luna/review.md
- research/coord-20260924/queue/source-normalization/aff-tri-aff/result.md
- research/coord-20260924/queue/source-normalization/aff-tri-aff/review-luna/review.md
- research/coord-20260924/queue/source-normalization/longer-words/result.md
- research/coord-20260924/queue/source-normalization/longer-words/review-luna-low-rerun/review.md
- research/coord-20260924/row8c-shear-width-control/proof.md
- research/coord-20260924/row8c-shear-width-control/review-luna-low.md
- research/coord-20260924/strategy-round2/S02-shear-scope/audit.md
