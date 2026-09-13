# Active gcd two: complete gap-two shapes and an actual Keller reduction

13 September 2026. PROVED HERE at the displayed family scopes; independent
Astra/max audit PASS. Source inputs were frozen at
`1f414a95d157b598a5f718825de0e6132bea8f3e`; see
`source-reduction-wave-independent-review.md`. Unrestricted JC2 remains OPEN.

## Working packet

TERMINAL CLAIM: original unrestricted polynomial JC2 over C, with all four
inverse identities. This wave supplies a uniform higher-root family theorem
and a genuine Keller reduction on its stated immersed coefficient stratum.

ESTABLISHED: the literal source chart of a globally degree-sum-minimal
counterexample; arbitrary p,q with q>p>=2, p not dividing q; Delta=beta-alpha,
coprime 0<alpha<beta; the actual active gcd g; the complete source divisor
budget; the full maximal-face classification at Delta=2; the actual polynomial
root R=(P^(g/p))_+ and both source integrality directions; pure leading x edges
when alpha>1 or g>1; and the independently proved monic immersed cyclic
reduction. All signs use J_xy(P,Q)=kappa!=0.

FIRST GAP ADDRESSED: obtain actual higher-root models without assuming that R
is linear in x or that a rational source chart is polynomial.

FALSIFIERS: a missing Type II l=0 stratum; an additional source monomial in
either claimed full root form; a nonzero pole when the produced coefficient
a is zero; or an unjustified inference of immersion from the root form.

FORBIDDEN INFERENCES: a source-projection drop is a Keller reduction; a corner
power makes an entire root polynomial; chart polynomiality follows from a
function-field isomorphism; an auxiliary cyclic invariant is in the original
plane; a cusp can be removed by a generic target change.

CHECK: full symbolic proof below, exact root-extraction and source-substitution
controls, and independent review. The predicted new behavior is that g=2 and
Delta=2 leave exactly two slopes; in the first slope one scalar coefficient
is the entire chart pole; in the second an original birational symplectic
chart leaves exactly one constant simple pole in R. Surviving these bounded
controls is not a proof of either universal claim or unrestricted JC2.

## 1. A source-restriction bound on the actual maximal face

Let w=(-e,h), 0<h<e, gcd(e,h)=1, be the actual maximal nonmonomial face
containing the source corner. Put K=beta*h-alpha*e, so w(P)=p*K. Let
N=p/g and deg P(0,y)=N*ell0, with ell0>=1 from the actual divisor budget.
The zero-x term gives

    h*ell0 <= g*K.                                           (1)

If the full face is divisible by x, that term cannot have maximal weight,
so the inequality is strict. This argument uses the original P, not an
approximate-root face. It includes repeated factors and a vanishing
coefficient elsewhere.

For general Delta, K<=Delta-1 and alpha*(e-h)=Delta*h-K. Consequently

    alpha*(e-h) <= (Delta*g-1)*K
                  <= (Delta*g-1)*(Delta-1).                  (2)

Only (1) is needed below. Neither bound asserts a Keller degree decrease.

## 2. Complete slope and face classification for g=2, Delta=2

Assume now the ACTUAL active gcd is g=2 and Delta=2. Thus p,q are even,
N=p/2, and the residual restriction g<gcd(p,q) is retained. The established
Delta=2 classification gives K=1 and an odd delta=e-h dividing g. Therefore

    delta=1, e=h+1, alpha=2*h-1, beta=2*h+1.

Equation (1) gives h<=2. The two face types now give exactly these necessary
alternatives.

Type I: l=(h-1)*p, r=(e-1)*p, S=p. If h>1 the face is divisible by x,
and (1) would give h*ell0<2, impossible. Hence h=1, e=2, and

    (alpha,beta)=(1,3),
    P_w=(x*y^3-c*y)^p, c!=0,
    R_w=(x*y^3-c*y)^2.                                  (3)

Type II: the established conditions retain 0<j<p, h*j>=p, and N|j.
Thus j=p/2, whence h>=2. With h<=2 this forces h=2,e=3,l=0, and

    (alpha,beta)=(3,5),
    P_w=(y*(x^2*y^3-c)^2*(x^2*y^3-4*c))^N, c!=0,
    R_w=y*(x^2*y^3-c)^2*(x^2*y^3-4*c).                  (4)

Here the first and second nonzero levels are c and 4c; they are distinct
because c!=0. The l=0 stratum is essential. It is exactly why the tempting
claim that only alpha=1 survives is false. In Type II ell0=1; in Type I
ell0=2, since the restrictions of the displayed R faces give nonzero y and
y^2 terms, respectively, and the corresponding face-weight bounds allow
no higher zero-x degree.

Thus all other coprime slopes are excluded for this entire arbitrary-p,q
active-gcd-two family. This is not a fixed component-degree calculation.

## 3. Root identities used to reconstruct the full polynomials

Write Y=P^(1/p), D=Y_+, and R=(Y^2)_+, selecting their actual monomial
leading terms. The Delta=2 strict-slope theorem proves D in C[x,y], with
degrees in x,y at most alpha,beta. The all-polar theorem separately proves
R in C[x,y], with degrees 2*alpha,2*beta. Its use is essential.

Since Y-D=O(y^-1),

    deg_y(R-D^2)<=beta-1,
    D=(R^(1/2))_+.                                      (5)

The second identity follows because R-Y^2 has strictly negative y degree;
division by the sum of the selected roots preserves strictly negative
degree. These are formal Laurent identities, applied only after original
polynomiality is available.

Pure opposite leading edges imply that the complete highest x coefficients
of D and R are y^beta and y^(2*beta), respectively. Indeed the finite root
recursion starts from the highest x coefficient y^(beta*p), and all other
x terms have strictly smaller degree. Thus no lower y terms accompany
x^alpha in D or x^(2*alpha) in R.

In a maximal-face chart x=t^e,y=t^-h*Z, finite monic root extraction gives
t*D(t^e,t^-h*Z) in C[t,Z]. Hence w(D)<=1, and its t=0 coefficient is the
polynomial part of the selected p-th root of P_w. This does not assume
that every later primitive-root face is a power.

## 4. The actual full Type I root and its sole chart pole

There are constants c!=0,d0,A,B,C,a,b such that the complete actual roots are

    D=x*y^3-c*y+d0,
    R=D^2+A*x*y^2+B*x*y+C*x+a*y+b.                     (6)

To see exhaustiveness, R has degree at most two in x, its coefficient of
x^2 is exactly y^6, and its maximal (-2,1) face is (3). The x coefficient
can therefore have y powers only 0,...,4, with the y^4 coefficient fixed
as -2c. Its y^3 coefficient is 2d0. The zero-x row has degree at most two,
with quadratic coefficient c^2. This lists every coefficient and gives
(6). Equation (5) identifies D. No generic coefficient is assumed nonzero.

Use the ORIGINAL birational source chart

    r=x*y^3-c*y, w=1/y,
    x=c*w^2+r*w^3, y=1/w.

Direct substitution gives the exact full expression

    R=(r+d0)^2+A*c+b+a/w
       +(A*r+B*c)*w+(B*r+C*c)*w^2+C*r*w^3.             (7)

Thus a=0 is precisely regularity of R along the generic w=0 divisor of
this chart. When a!=0 the pole is simple and its coefficient is the
nonzero complex constant a. This is an explicit retained coefficient
stratification, not a saturation or an assumption about chart regularity.

## 5. A produced higher-root Keller reduction on the a=0 immersed stratum

Assume Type I, a=0, and let F,G be the literal transforms of P,Q in (r,w).
They initially lie in C[r,w,w^-1]. Both x and R are regular at w=0 by
(7). Since the actual P,Q are integral over C[x,R], their valuations there
are nonnegative: a root of a monic polynomial over the valuation ring
cannot have negative valuation. A finite Laurent polynomial in r,w with
no generic w pole belongs to C[r,w]. Therefore

    F,G in C[r,w],
    deg_r F=p, deg_r G=q, both monic,
    J_rw(F,G)=-kappa*w.                                (8)

This PRODUCES the polynomial-chart premise. The source field change alone
would not prove it. The monic assertions follow from the actual pure
leading x edges, and the determinant follows by the chain rule.

The additional family hypothesis is exactly

    gcd(partial_r F(r,0),partial_r G(r,0))=1.             (9)

Apply the independently proved monic immersed cyclic theorem, beta=3.
For clarity, its construction is as follows. Put eta=[r^(p-1)]F/p, depress
F by r=u-eta(w), and let E be the odd part of eta. The first hypothetical
odd nonzero row of the depressed pair has the form (L*f',L*g'), because
of (9). Its first component has degree at most p-2 while f' has degree
p-1, so L=0. Induction excludes every odd row of the COMPLETE pair.
Thus

    F=F0(r+E(w),w^2), G=G0(r+E(w),w^2),
    F0,G0 in C[u,h], J_uh(F0,G0)=-kappa/2.              (10)

Original polynomiality bounds deg E<=3. Explicitly, if k is its highest
odd exponent, the involution on the source gives at its most polar scale
two distinct affine orbit points, each carrying the source initial zero
of multiplicity at least ceil(D/(3+k)). Since D>=k*p and the initial
polynomial has degree at most p, 2k<=3+k, so k<=3. Assigning weights
wt(r)=3,wt(w)=1 bounds every original x^i*y^j term in (8) by 6i-j<=6p.
The substitution of E preserves this bound. Every quotient u^A*h^B
therefore has 3A+2B<=6p, so

    deg F0<=3p<4p=deg P,
    deg G0<=3q<4q=deg Q.                               (11)

If E has no cubic term, the sharper banked bounds floor(5p/2) and
floor(5q/2) apply, but they are not needed here.

The pair in (10) is genuinely noninvertible. A polynomial inverse would
express h as a polynomial in F0,G0. Pullback to the original source would
make 1/y^2 a polynomial in P,Q, hence in x,y, which is impossible. Thus
(10)-(11) construct a strictly smaller polynomial Keller counterexample.
A globally degree-sum-minimal counterexample cannot satisfy a=0 and (9).

This extends the produced chart reduction beyond g*Delta=2: here g=2,
Delta=2, so g*Delta=4. It retains the nonimmersed a=0 stratum and every
a!=0 stratum. No claim that the roots force immersion is made.

## 6. The actual full Type II root and a symplectic simple-pole model

There are constants c!=0,a0,a1,a2,a3,b0,b1,d0 such that

    D=x^3*y^5-3*c*x*y^2
       +x^2*(a3*y^3+a2*y^2+a1*y+a0)+x*(b1*y+b0)+d0.   (12)

Indeed w(D)<=1 for w=(-3,2), its leading x coefficient is exactly y^5,
and the polynomial part of the square root of (4) is
x^3*y^5-3cxy^2. Enumerating the remaining nonnegative monomials gives
exactly (12).

The level relation in (4) supplies the exact identity

    y*(x^2*y^3-c)^2*(x^2*y^3-4*c)
       =(x^3*y^5-3*c*x*y^2)^2-4*c^3*y.               (13)

Consequently the complete actual R has the form

    R=D^2-4*c^3*y+E(x,y),
    deg_x E<=5, deg_y E<=4,
    2j-3i<=1 for every nonzero coefficient [x^i*y^j]E.  (14)

Equation (5) gives the y bound; cancellation of the common pure highest
x row gives the x bound. After (13), every remaining monomial has weight
strictly below two, giving the last inequality. Conversely these support
bounds retain every lower coefficient allowed by these root/edge inputs;
they do not assert that arbitrary choices admit Keller mates.

Now use the ORIGINAL birational symplectic chart

    u=x*y^2, v=1/y, x=u*v^2, y=1/v,
    J_xy(u,v)=-1.                                     (15)

Every term of D in (12) becomes a polynomial, with restriction
D(u,0)=-3c*u+d0. Every E term also becomes a polynomial: its v exponent
is 2i-j>=0 by (14), including i=0. Therefore

    R=-4*c^3/v+H(u,v), H in C[u,v],
    H(u,0)=(-3c*u+d0)^2+e12*u+e00.                    (16)

Here e12=[x*y^2]E and e00=E(0,0); zero values are retained. These are the
only E monomials with j=2i, because 2j-3i<=1 then gives i<=1. The quadratic
leading coefficient 9c^2 cannot vanish. Unlike the Type I a=0 case, (16)
does not give regularity of P,Q in this chart: R has a compulsory simple
pole. The chart preserves the nonzero constant Jacobian, but its literal
P,Q are only known to be Laurent polynomials in v.

## 7. Exact scope and next first gap

PROVED HERE: the source-face inequality; exclusion of all
but two slopes for the complete g=2,Delta=2 family; full original root
normal forms for both survivors; a produced polynomial chart and genuine
smaller Keller counterexample on Type I a=0 with immersed restriction; and
an explicit symplectic constant-simple-pole model for all Type II survivors.

FIRST REMAINING GAP: use the exact nonzero simple polar coefficient in
Type I a!=0 or in Type II to construct a full polynomial Keller quotient,
or obtain a contradiction from the actual determinant and full retained
Magnus expansion. No subtraction of a/v from a target component is allowed.
For Type I a=0 without immersion, the previously recorded cusp obstruction
still prevents the all-row cyclic construction.

The exact composition controls R^6+1, R^9+R^4 retain the source shapes,
active g=2<gcd(12,18)=6, active negative modes and infinite later tails,
but have Jacobian zero. Thus the root/edge restrictions alone do not kill
the simple-pole models. These controls do not refute a theorem using the
nonzero Keller determinant.

No unrestricted JC2 theorem, all-g higher-root reduction, target-field
membership of R, full-P power, or unproved immersion is asserted.

## 8. Frozen source dependencies and verification

At the stated base use `PLAN.md`, `docs/target.md`, and proof-graph nodes
direct-actual-target-magnus-contact-budget, direct-delta-two-complete-face-types,
direct-all-polar-effective-root, direct-gap-two-polynomial-root-and-cubic-slope,
direct-horizontal-corner-contact, and direct-immersed-source-cyclic-reduction.
The corresponding source proofs are respectively
`universal-finite-contact-active-gcd.md`, `full-window-left-face-power.md`,
`all-polar-window-and-effective-root.md`, `universal-left-face-slope-obstruction.md`,
`horizontal-corner-comparison.md`, and `immersed-source-cyclic-keller-reduction.md`
under `research/general-pq-carry-20260911/`.

The companion checker is `check_g2_delta2_higher_root_reduction.py`.
It uses independent binomial root extraction, literal source substitutions,
Jacobian identities and exact non-Keller sharpness controls. It is not a
finite proof of the universal classification or an independent proof review.
