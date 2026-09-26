# Uniform quartic A_(2a)+2A2 anchors and source exclusion

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Base: 0df867a136eb4ff95f2f330bd777eaf9b320e15d. Mode REPAIR.
Owner: quartic_high_cusp_strips; no authoritative state is changed.

## Theorem and scope

For every integer a>=3 and every odd s>=2a+3, let p,q in C[t] have
degrees (4,s), with three simple p-critical points whose images are
distinct isolated cusps A_(2a),A2,A2. Assume every other finite singularity
has exactly two smooth branches. Under the reviewed original-plane
branch-separation and saturated-source contracts, this curve cannot be
the sole irreducible active support of a noninvertible plane Keller map.
Inactive decorations admitted by those contracts and repeated critical
values of p are allowed. No arbitrary source-admission assertion follows.

On the nodal subcarrier, the unconditional conclusion is one generating
four-meridian full-complement frame whose cusp groups are consecutive
pair subgroups, with the high cusp on the middle pair. Every transitive
finite action therefore satisfies mu<=w+sum_i delta_i.

The reviewed minimal-degree seed covers s=2a+3; the reviewed arbitrary
profile theorem covers s>=2a+13. The new source coverage is precisely
the four intervening odd strips. The anchor mechanism works for all
s=2a+3+2k, k>=1, so the proof states that uniform mechanism directly.

## Frozen reviewed inputs

Paths below are relative to `research/coord-20260924/`; freeze.json pins
each proof and its independent review at the stated base.

1. `quartic-other-low-degree/seed-extension.md` and
   `seed-review-luna-low/review.md`: all-a seed nodality, triangular
   high-cusp jet rank, and its marked/source consumer at minimal degree.
2. `quartic-low-degree-a4/proof.md` and `review-luna-low/review.md`:
   varying-p,q contact deformation and the original-action quotient.
3. `quartic-unbounded-marked-transport/proof.md` and its Luna Low review:
   real corridor, full-fibre generation and simultaneous marked transport.
4. `quartic-arbitrary-cusp-profile/proof.md` and its Luna Low review:
   arbitrary even cusp exponents in that corridor and source consumer.
5. `quartic-all-contact-source/proof.md` and its Luna Low review:
   original-normalizer branch-separation and positive saturated defect.

Their anchor degree bounds are replaced by the theorem below; the local
transport and source interfaces retain all their hypotheses.

## 1. Structured family and exact collision equations

Fix a>=3, k>=1, m=2a+1, n=m+2k and s=n+2. Set

    p=t4-2t²,
    Q_j(t)=4t^(j+2)/(j+2)-4t^j/j,
    q_e=Q_m+e Q_n,
    H_e=q_e'/p'=t^(m-2)+e t^(n-2).

For e!=0, deg q_e=s. At zero the cusp remains A_(2a): the first odd
q term is -4t^m/m and p=-2t²+O(t4). At ±1 the A2 condition is
m-2+e(n-2)!=0. The two outer cusp images are distinct exactly when

    1/[m(m+2)]+e/[n(n+2)] !=0.

The only possible regular extra preimages of the middle cusp are
±sqrt(2). Write

    A(y)=y/(m+2)-1/m, B(y)=y^k(y/(n+2)-1/n),
    q_e(t)=4t^m [A(t²)+e B(t²)].

Excluding A(2)+e B(2)=0 removes those preimages. B(2)!=0. Thus degree,
exact cusp type, and cusp isolation exclude only finitely many e.

Every off-diagonal equal-p pair lies on one of

    X_o: z=-t,             X_c: t²+z²=2.

Restrict each curve to the open set X where t!=z and p'(t)p'(z)!=0.
They are smooth irreducible curves; their intersection consists of
critical pairs t²=1 and is removed. The function x=p(t)=p(z) is a local
coordinate on each X. Set d_j=Q_j(t)-Q_j(z). Then

    equal image: d_m+e d_n=0,
    tangency:    t^(m-2)-z^(m-2)+e(t^(n-2)-z^(n-2))=0.

The second equation is exactly the derivative of the first with respect
to x. On X_o the first equation is A(t²)+e B(t²)=0, and tangency is
1+e t^(2k)=0. On X_c, for t,z!=0 put r=z/t and t²=2/(1+r²).
With

    N_j(r)=(j-2)-(j+2)r²+(j+2)r^j-(j-2)r^(j+2),

the two equations become

    N_m/[m(m+2)]+e (2/(1+r²))^k N_n/[n(n+2)]=0,
    1-r^(m-2)+e (2/(1+r²))^k(1-r^(n-2))=0.

These are exact equations; the geometric pencil argument below handles
their denominators and exceptional parameters on the original curves X.

## 2. Exact pencil lemma, including base points and infinity

Lemma. Let X be a smooth irreducible complex affine curve and f,g regular
functions, neither identically zero. Suppose all zeros of f on X are
simple. Then f+e g has only simple zeros on X outside a finite set of
parameters e, provided the rational function -f/g is nonconstant.

Proof. A common zero P of f,g is one of finitely many zeros of f.
In a local coordinate, d(f+e g)(P)=df(P)+e dg(P); df(P)!=0, so at most
one e gives a multiple zero there. Away from those base points and g=0,
the zero equation is e=-f/g. Complete and normalize X to its smooth
projective curve. The nonconstant rational map -f/g to P1 has finitely
many ramification points in characteristic zero: its nonzero rational
differential has a finite zero divisor. Its finite critical values
therefore exclude finitely many more e. Poles map to infinity, and
omitted boundary points contribute at most finitely many additional
values. This proves the lemma; no bounded scan or near-zero limit is used.

Apply it with f=d_m, g=d_n to each of X_o,X_c. The reviewed all-a seed
proves every zero of d_m on these regular collision curves is simple.
For completeness, opposite zeros have t²=(m+2)/m and unequal slopes.
On the complementary curve tangency would give r^(m-2)=1; its equal-q
equation N_m=0 then gives (m-2)(1-r4)=0. Since gcd(m-2,4)=1, r=1,
the removed diagonal. Critical and zero parameters are absent from X.

The rational maps -d_m/d_n are nonconstant. On X_o, with parameter t,
d_j=2Q_j(t), so -d_m/d_n has a zero of order 2k at infinity and is not
the zero function. The projective closure of X_c is the smooth conic
t²+z²=2w², with two infinity points [1:i:0],[1:-i:0]. At either point
t and z have simple poles and z/t tends to r=±i. Since j+2 is odd,
1-r^(j+2)!=0, so d_j has pole order j+2 with nonzero leading term.
Again -d_m/d_n has zero order 2k at both infinity points. Consequently
the lemma applies on both components, and tangencies occur for only
finitely many e.

This also addresses all collision-curve boundary points explicitly.
Infinity contributes e=0, already excluded; for every e!=0, d_m+e d_n
has a genuine pole of order n+2 at each infinity point, with nonzero
leading coefficient, so it has no collision zero there. The finite
boundary consists of finitely many diagonals or critical pairs. At
t=z=±1 the exact A2 condition above keeps the first odd coefficient
nonzero. At t=z=0 on X_o the exact A_(2a) coefficient is fixed nonzero.
All other critical pairs are excluded by the two cusp-image conditions
in section 1. Thus removing X's boundary hides neither an additional
singular branch nor a collision at a cusp. The exceptional set is finite
for each m,k even though new nodes can move out toward infinity as e->0.

## 3. Triple images are generically absent

A nondegenerate p-fibre is {t,-t,z,-z}, with y=t², z²=2-y. Any three
of those parameters contain an opposite pair. Since q_e is odd, a triple
image forces both q_e(t)=0 and q_e(z)=0. Thus

    A(y)+e B(y)=A(2-y)+e B(2-y)=0.

A and B have no common zero: A's root (m+2)/m is nonzero and differs
from B's nonzero root (n+2)/n. Hence every solution determines

    e=F(y)=F(2-y),  F(y)=-A(y)/B(y).

The rational functions F(y),F(2-y) are not identical. F has a pole of
order k at y=0, whereas F(2) is finite because B(2)!=0. Their difference
is therefore a nonzero rational function and has finitely many zeros on
P1. Only finitely many finite e can cause a triple image. This argument
includes every possible finite y and needs no degree-dependent cutoff.
The point y=infinity maps to e=0, excluded, and the degenerate fibres
y=0,1,2 have already been addressed by the cusp conditions. An e outside
this finite set admits no triple or higher-multiplicity image.

Combining sections 1--3 gives a finite exceptional set E_(a,k) in C.
Every real nonzero e outside it gives a degree-(4,s) real polynomial
anchor with exactly A_(2a)+2A2 and only ordinary nodes elsewhere.
Such an e exists because a finite set cannot exhaust R or Q. In fact
one can choose rational e arbitrarily close to zero; no explicit value
is needed. This is the uniform nodal-anchor theorem.

## 4. Connected coefficient space and full marked frame

Fix a and odd s>=2a+3. Over the labelled simple-critical quartic base,
write q'=p'H with deg H=s-4 and label c as the high cusp. In the
normalized Morse coordinate u=t-c=u(z)=z+O(z²), p-p(c)=Kz², K!=0,

    d q(c+u(z))/dz=2Kz H(c+u(z)).

The high-cusp vanishing equations are the a-1 odd coefficients
z¹,z³,...,z^(2a-3) of H(c+u(z)). They have triangular unit pivots in
the H Taylor coefficients of those degrees. The rank is constant a-1
because s-4>=2a-1. The kernels form a smooth irreducible vector bundle.
The next odd H coefficient, the two outer H' values, and the leading
coefficient are required nonzero. These are open conditions realized
by the reviewed seed when k=0 and by section 3 when k>=1.

Every parametrization of the theorem lies here. It is finite because p
is polynomial, and birational because its field degree divides gcd(4,s)=1.
The nodal isolated-cusp locus is Zariski open, as in the pinned reviews:
regular diagonals are excluded by local injectivity of p; critical
diagonals by fixed nonzero odd cusp coefficients; mixed critical limits
by distinct cusp images; infinity by the distinct leading q-values on
the four p-sheets. The anchor proves this open locus nonempty, hence
dense and path connected over C.

At a real anchor, -1<x<0 gives the ordered real p-roots -b,-a,a,b.
All q-values are real. Every collision along this corridor is a node,
whose actual commutator kills the pair-supported half-twist conjugation.
The endpoint disks therefore acquire outer cusp groups <g1,g2>,<g3,g4>
and the middle high-cusp group <g2,g3> in one based frame. The reviewed
corridor permits arbitrary odd cusp exponent. The generic four-punctured
fibre generates the full affine complement, with all node relations kept.

The reviewed simultaneous marked resolution transports that entire frame
along the connected nodal locus. Finite embedded types are fixed and the
unique infinity branch has coprime pair (s-4,s) and line contact s.
Thus the three actual subgroup inclusions, not independently conjugated
abstract groups, retain the path frame. Their support union gives
mu<=sum|supp K_i|-2w=w+sum delta_i in every transitive finite action.

## 5. Original-source smooth contacts

An original smooth-contact member belongs to the same exact-cusp space.
Density gives an arbitrarily small nodal deformation varying p and q,
with a short analytic arc nodal away from its centre. The simple critical
points and exact cusp types retain their local Morse projections and
based cusp braids. Every remaining original branch is a graph over x.
An order-h contact splits into h nodes with the same boundary braid.
Disjoint pair disks handle coincident x-values. Exterior and infinity
transport and the diagonal checks prevent additional changes.

The pinned varying-p,q quotient consequently gives, in one common F4,

    G_near=G_original / <<[r_j,s_j] for original contacts j>>.

Original-normalizer branch separation makes each pair of branch
permutations commute. The same original transitive action factors
through G_near, preserving the generic meridian and all cusp groups.
Section 4 gives nonpositive defect for this action. The ORIGINAL
saturated normalizer gives mu-w-sum delta_i=1+u>0, including every
index-one omission; smooth branch contacts contribute zero defect.
The contradiction uses one unchanged action and source ledger.

## Checks, controls, and remaining scope

The small exact script checks a=3,4 and k=1,2,3,4 at e=1/100 over QQ.
Full opposite/complementary collision gcds and triple-resultant checks
pass; projective genus minus infinity and cusp deltas independently
matches the node count. A deliberately changed parameter giving an
outer higher cusp is rejected. These checks test formulas only; the
finite-exception pencil and reflection arguments prove all-a,k coverage.

The closest controls are the seed's infinity warning and the dirty-basis
control `research/coord-20260922/w4r3-gen-p-shelling/proof.md`, section 4.
Here a compactified rational-map argument handles infinity, and one
full-complement corridor and simultaneous marked transport handle bases.
The dimension-two input is the plane complement and original-plane
saturated source contract, unavailable for `docs/control-normalization.md`'s
three-dimensional control. No general quartic admission, multiple-active
support exclusion, nonsimple-critical case, row 8c, or JC2 is claimed.
Independent review is required; the author found no first bad bridge.
