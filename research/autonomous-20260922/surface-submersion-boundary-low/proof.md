# Quadratic-in-x checkpoint for the submersion proposal

2026-09-22. AUTHOR-PROOF; fresh independent review required. No claim of
unrestricted S, a bracket-pair exclusion, or JC2 completion.
Source base: dd6f65e5a781ef523952dc18635db448064e4171.
Owner: surface_submersion_boundary_low. Only this directory is written.

## Exact implication and consumer

Let S=Spec C[x,v,w]/(x²w-v(v-1)), with retained lines L_i={x=0,v=i}.
If F belongs to C[x,w], has degree at most two in x, and is a regular
submersion on S, then deg_w F(0,w)≤1. The w-degree is unrestricted.
Both retained restrictions are F(0,w).

This removes affine separation as a hypothesis on this x-degree-bounded
class. For example the family (1+4x²w)(w²+w+1)+xw is not affine-separated
A(x)H(v)+B(x): after substituting w=v(v-1)/x², its distinct Laurent-x
coefficients have nonproportional nonconstant v profiles. It is covered
here. We do NOT claim the entire new class is outside prior results.
The reviewed retained-line consumer would exclude a bracket-one pair
having a member in this class. It cannot use this as an arbitrary-F
producer. The earlier constant-odd-part family has genuine v dependence
and is a different scoped exclusion.

The decisive property is the explicit double cover of a plane branched
along x²w=-1/4, followed by a quadratic-in-x critical-value calculation.
There is no dimension-free coframe argument and no transfer to the C3
control or arbitrary Keller sources.

## Reduction from the actual surface

Write D=1+4x²w and z=2v-1, so S is z²=D. Off D=0 the map
S→A²_(x,w) is etale. On D=0 its tangent image is the tangent line to
that smooth curve. Therefore a necessary and sufficient submersion test
for F∈C[x,w] is: its plane gradient has no zero and
R(x)=F(x,-1/(4x²)) has no derivative zero on C*. A Laurent polynomial
with this latter property is R=A x^n+B, A≠0, n∈Z\{0}.
Indeed R' is a unit of C[x,x^-1]; its exponent cannot be -1 because it
is a Laurent derivative. This criterion is also derived in the earlier
mixed-surface report; the argument above is self-contained.

Put F=a(w)x²+b(w)x+c(w), and suppose d=deg c≥2. On the branch curve,

    R=c(w)-a(w)/(4w)+x b(w),  w=-1/(4x²).

The first part contains only even powers of x, the second only odd.
If n is even then b=0. At x=0 a root of c' is a plane critical point,
and hence lifts to a surface critical point. Thus only n odd remains.
Parity and injectivity of C[w]→C[x,x^-1] give

    F=B+D p(w)+β xw^k,  β≠0, k≥0, deg p=d≥2.

Here a=4wp, c=B+p and b=βw^k. The additive B is immaterial.
If k≥1 and p'(0)=0, then (x,w)=(0,0) is already critical.
Hence assume p'(0)≠0 when k≥1.

## Rational critical value and exhaustive root count

Set γ=β²/16≠0 and m=2k-1. At w≠0 with p(w)≠0, the equation F_x=0
has the unique solution

    x=-β w^(k-1)/(8p(w)).

Its critical value is H(w)=p(w)-γ w^m/p(w). Differentiating the
restriction gives F_w=H'(w), because F_x=0 on this section. It suffices
to show H' has a zero away from w=0 and the roots of p.

Case k=0 (m=-1). Clear the denominator:

    H'=N/(w²p²),
    N=w²p²p'+γ(p+wp').

N has degree 3d+1. At zero its multiplicity equals r=ord_0 p
(including r=0). At any nonzero root of p of multiplicity e its
multiplicity is exactly e-1. Thus all forbidden points together account
for at most d roots of N, counted with multiplicity. A permissible zero
exists.

Case k≥1. By the boundary check p'(0)≠0, so r=ord_0 p is zero or one.
Now

    H'=N/p²,
    N=p²p'+γw^m p'-γm w^(m-1)p.

Its degree is max(3d-1,m+d-1). Indeed m is odd, so m≠2d; if the second
term has the larger degree its leading coefficient is γ(d-m) times the
leading coefficient of p, and d-m≠0. At each nonzero root of p of
multiplicity e, ord N=e-1.

If m≥3 and r=0, N(0)=p(0)²p'(0)≠0. If m≥3 and r=1, ord_0 N=2.
In both cases deg N≥3d-1 exceeds the combined multiplicities at all
forbidden points (at most d-1 in the former case, at most d in the
latter). Thus there is a permissible zero.

It remains m=1, where deg N=3d-1. If r=0, H is regular at zero and

    H-H(0)=(p²-p(0)p-γw)/p.

The numerator has degree 2d, is nonzero, and vanishes at zero. Hence
ord_0 H'≤2d-1, and ord_0 N has the same bound. The other forbidden
zeros have combined multiplicity at most d-1, giving at most 3d-2.
If r=1, write p=wq with q(0)≠0, deg q=d-1. Then

    H=wq-γ/q,
    H-H(0)=(wq²-γ+γq/q(0))/q.

This numerator has degree 2d-1 and vanishes at zero, so ord_0 H'≤2d-2.
Consequently ord_0 N≤2d. The nonzero roots of p are the roots of q,
whose excess multiplicities sum to at most d-2 (q is nonconstant).
Again the forbidden total is at most 3d-2. This proves existence of a
permissible zero in every case, and completes the claimed implication.

## Actual-chart and boundary checks

For a permissible zero w=t, the reconstructed x above is nonzero. Choose
any v with v(v-1)=x²t. It gives an actual surface point; no localization
root or denominator exception is lost. Since the plane gradient vanishes,
the surface differential does too. Both actual polynomial charts are

    v=x²u,       w=u(x²u-1),
    v=1+x²q,     w=q(1+x²q).

For x≠0 the reconstructed point belongs to both via u=v/x² and
q=(v-1)/x². The chain rule makes both partial derivatives vanish in
each chart. At boundary points used earlier, the charts give w=-u on L_0
and w=q on L_1; their x derivatives of w vanish at x=0. Thus the plane
critical points used in the proof also yield actual critical points on
both retained lines. No implicit chart completion is being used.

## Exact stopping bridge for Max

The requested unrestricted v-free assertion is NOT proved. For arbitrary
x-degree the branch condition has the complete description

    F = B + T_n(x,w) + (1+4x²w) H(x,w),

where H is arbitrary polynomial and T_n is any polynomial representative
of A x^n in C[x,w]/(1+4x²w)≅C[x,x^-1]. Such representatives exist for
all integer n because x^-1=-4xw in this quotient. The missing implication
is that deg_w F(0,w)≥2 forces a common zero of F_x,F_w for every such H.
In the quadratic case F_x is linear in x and its unique critical section
has the rational value H(w) counted above. With higher x-degree F_x=0
is an arbitrary algebraic curve; its critical-value map can have several
components and infinity points. No root count above controls their
ramification, and assuming these curves rational or all plane
submersions coordinates would be invalid. This is the precise escalation
point. Arbitrary odd v-part has not been attempted because the assigned
v-free checkpoint did not close.

## Dossier and evidence scope

Read PLAN, compact frontier tree, strategy round 1 proposal S, the earlier
mixed-surface report and its fresh constant-odd-part review, the reviewed
affine-separated and retained-line scope, and the computation/carrier
contract. Prior unchanged reviews remain intact. This is a new author
proof and cannot inherit their independent-pass labels. check.py provides
finite independent chart checks, not a proof of the unbounded theorem.
No authority, index, commit, push, or formal repository was changed.

Validation run: python3 check.py, exit 0; eight negative cases in both
actual charts, two positive submersion controls in both charts, and one
mutated plane-submersion/branch-failure control. The initial run exited 1
only while serializing SymPy integers after all assertions passed; its
traceback is retained in check-failed.log. The serializer was corrected
and the complete run repeated successfully.
