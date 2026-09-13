# The gcd-16 corner: normalization gap, conditional opposite restrictions and controls

13 September 2026. **PROVED HERE at its explicitly conditional scope:
Astra one-shot, self-audited (83 behavioral checks), independent Sol audit
PASS with 36 fresh oracle checks (lane R7, recorded in
`chris-wave-independent-reviews-20260913.md`).** Outcome of worker
packet MC-6: no gcd(N,M)=16 exclusion and no smaller Keller pair. Durable
content: (i) the GGV Corollary 7.13 shape cannot yet be attached to the
repository chart, because the calibration note quotes it without its
quantified hypotheses and GGV minimize the degree gcd while the repository
minimizes the ordinary degree sum; the exact missing coordinate/quantifier
bridge is recorded in Part II; (ii) if both quoted faces hold in literal
repository coordinates, the highest-x coefficient of P is the pure power
y^(3p), which at the finite-cubic scope forces the triple-root stratum, so
the shape cannot be attached unchanged to the thirteen squarefree d=4
strata, while the g=2 Type I model with its pole a/w survives the corner
arithmetic; (iii) conditional on the literal polygon, every opposite pole
on generic P=s has res(xy^4)=lambda0 and v(R)=-v(y), the trace-forced
missing place lies over that first cluster, and the finite-target norm
budget gives sum_B b_B*d_B*k_B<=2; (iv) two exact hostile controls: the
composition pair (H^2+1,H^3+1), H=r^4-3r^2v+3v^2-x, with both polygons but
terminal residues of P-degree two (first-face multiplicity does not fix the
terminal residue degree), and a near-Keller pair of degrees (32,48) with
both faces, polynomial descent in both charts, integrality over C[x,r],
both field identities, a source cusp with derivative gcd r, multiplier
L=1 and the full row-one cusp congruence, whose determinant first fails
at w^2 with coefficient -1683/8 at r=0. The first remaining bridge is to
use the full determinant with the actual trace/global coefficients to
constrain later cluster splitting or L. JC2 remains OPEN.

Frozen member SHA256: candidate `46cc980f484238dc198cc15a9ddd02e2dfc1354f7b17ff1703573d45326078b5`, dictionary `7a528b6fb1e4f0a1cf520f7174ceb862bbbc05f662745dda28c2a07aab7bb732`. Companion
checker: `check_gcd16_corner_controls.py`.

Started 2026-09-13 17:38 UTC. Read-only repository base: chris,
`b48be233c12c782a7749afa31aa955003c475d46`. This file is an incremental
working record, not a promoted repository claim. Sole researcher; no delegation.
All mathematical source citations below refer to this frozen repository.

## Working packet

TERMINAL CLAIM: Original unrestricted plane JC2 over C, with all four
polynomial inverse identities. The bounded proposed family target is exclusion
of polynomial Keller counterexamples of degree gcd 16. The asserted equivalence
with every literal cubic d=4 chart must itself pass the normalization audit.

ESTABLISHED: Only the audited scopes of the repository facts, to be loaded:
the actual cubic R=x(y^3+Ay+B)-cy+d0, c nonzero; source-end field and
integrality facts; immersed-stratum reductions; the triple-root trace obstruction;
the local cusp identity with polynomial multiplier L; the thirteen d=4
squarefree leading strata. GGV statements are QUOTED input only, from
literature-calibration-20260913.md; there is no external source verification.

FIRST GAP: Prove the coordinate and quantifier dictionary between GGV's
standard (m,n)-pair and this literal cubic chart before transferring any face.
If that succeeds, determine whether the opposite repeated face controls the
trace-forced missing place and the polynomial cusp multiplier.

FALSIFIER: A purported exclusion that applies to the rational Keller control,
the strengthened non-Keller field control, composition pairs, or triangular
automorphisms after its essential hypotheses are removed is invalid. Test an
explicit opposite-face cusp control if the proposed bridge permits one.

FORBIDDEN INFERENCES: No unproved identification of Newton polygons, no
normalization-as-polynomial-automorphism assumption, no N=X, no right factor
from ring membership/valuations alone, no simple-cluster assumption, no
zero-stratum deletion, no finite-computation-to-proof promotion.

CHECK: Re-read the specified local sources; prove exact transformation formulae
and boundary implications; use SymPy on actual explicit functions as an
independent differentiation oracle. Freeze final candidate with SHA256 in
report.md. Modify no repository file and use no state-changing git command.

## Predictions recorded before computation

1. Packet prediction (unverified): an opposite cluster xy^4=lambda0 has
residue P-degree 3m; Q is finite or polar, and m divides 3m if the cited
finite-Q chart theorem applies. Test whether repeated face multiplicity
alone actually determines the first bounded residue degree.
2. Packet prediction (unverified): the missing place supplied by the
triple-root trace lies on that cluster. This requires a compatible literal
coordinate dictionary and must not be extrapolated to squarefree strata.
3. Packet prediction (conditional): finite Q in the applicable first-bounded
constant-prefix chart makes the full chart regular and yields a polynomial
boundary parametrization with degree ratio m:n. Its hypotheses and its
compatibility with a cusp remain to be audited.
4. Audit prediction: the opposing covector pair in the quoted GGV faces
may transform to the repository's cubic covectors by a unimodular monomial
map that is birational rather than a plane polynomial automorphism. If so,
constant Jacobian and ordinary degree require independent checks.

## Incremental record

Source loading and dictionary audit in progress. No exclusion or smaller
Keller pair has been established.

### Dictionary audit checkpoint

The degree identity is elementary: N=4p, M=4q, so d=gcd(p,q)=4 gives
(N,M)=(16m,16n) and A0=(4,12). This does not identify source coordinates.
GGV's B in calibration item 7 is the minimum degree gcd over all
counterexamples, not a notation for every pair's degree gcd. The quoted
B>=16 does imply that a counterexample of gcd 16 realizes B=16.

The only allowed Corollary 7.13 source is a compressed shape bullet; it
does not reproduce the corollary's quantified introductory sentence or
its full normalization procedure. Definition 4.3 does retain a separate
standardness inequality at the lower endpoint of the right vertical face.
A literal rectangular cubic chart does not automatically satisfy it.
The front-end note explicitly proves degree-sum-minimal existential
coverage and explicitly disclaims a gcd-restricted induction (§8).
No unquoted universal normalization assertion will be inserted here.

Conditional observation: if BOTH displayed GGV faces and directions hold
in the literal polynomial coordinates, then the rightmost support is only
(p,3p), so [x^p]P is pure y^(3p); the horizontal root is y^3 and the actual
cubic is triple-root. Thus applying those full data unchanged to all
thirteen squarefree normal forms needs an additional coordinate theorem.
This is not an exclusion of any actual squarefree stratum.

### Discovery prediction for a hostile polynomial family (before execution)

Set a=c=1, r=xy^3-y, v=xy^2, and

    H=r^4-3r^2 v+3v^2-x,
    h(r)=H(r,0 in the w chart)=r^4-3r^2+3.

Prediction: H lies in C[x,y] intersect C[r,w], with w=1/y and
x=w^2(1+rw), and its two faces are exactly x(xy^4-1)^3 and r^4.
Consequently (H^2,H^3) has both claimed GGV polygons (up to adding
constants), p=8,q=12,d=4, but Jacobian zero.

In y=t^3, x=t^(-12)+t^(-10)Z, predict

    H=t^(-6)(Z^3+2+O(t)),
    H^2+x=t^(-12)((Z^3+2)^2+1+O(t)).

Both Z^3+2 and (Z^3+2)^2+1 have only simple roots. Therefore H has
first-bounded terminal residue degree one after its constant prefix,
so (H^2,H^3) has terminal residues (T^2,T^3), an actual cusp of ratio
2:3 and residue P-degree 2, rather than the first-face multiplicity 6.
The perturbation H^2+x should instead have terminal P-degree one.
These are explicit non-Keller tests of the edge-to-terminal-degree
inference, not claimed realizations of the actual Keller hypotheses.

### Confirmed first control and a sharper pre-computation test

Direct differentiation and substitution confirm the displayed H identities.
For (H^2,H^3), the terminal cusp has residue P-degree 2, although its
first opposite face has nonzero-root multiplicity 6. Thus the assertion
that a repeated first face alone determines terminal residue degree is
REFUTED. It is not yet refuted under the full Keller hypothesis.

A stronger control will test whether the two GGV faces, original polynomial
descent, primitive boundary field, and the local multiplier congruence
already force L=0. Keep H above, put h=r^4-3r^2+3 and choose boundary data

    f=h^2, g=h^3+r^3, delta=gcd(f',g')=r,
    U=f'/r, V=g'/r, epsilon=-3/4.

Predict gcd(U,V)=1, C(f,g)=C(r), and S(0)=108 for S=U'V-UV'.
Prescribe the first chart rows A=(epsilon*r+1)U, B=(epsilon*r+1)V.
Then row zero vanishes and the first-row Wronskian at r=0 equals 108,
so kappa=-108. After the common depression the multiplier is L=1.
The cusp has consecutive boundary orders 2 and 3.

Start from P=H^2, Q=H^3+r^3. Correct their first w rows using the actual
polynomial generators rw=xy^2-1 and xy=w+rw^2. These corrections are
strictly inside the two faces. Predict that the remaining row-one
forcing, divided by r, has degree at most 15, so Bezout with deg U=6,
deg V=10 permits corrections to the second rows of degrees at most 5
and 9, again strictly inside both faces. Lift those rows using (rw)^2
and x=w^2+rw^3. This would yield original polynomials with

    J_rw(F,G)=-kappa*w+O(w^2),

both GGV polygons and a source cusp with L=1, while their FULL original
Jacobian should be nonconstant. This is a discriminator for a finite-row
or multiplier-only argument, not an attempt to solve the full determinant.
If the prescribed forcing does not fit, record that failure rather than
altering the prediction post hoc.

## Conditional consequences of a literal GGV opposite polygon

Assume the full literal polygon in dictionary.md, plus the actual triple-root
Keller hypotheses of the trace note. This section does not import the
missing normalization theorem.

On P=s with s transcendental, normalize a place by v(y)=b>0 and suppose
x has a pole. Put theta=-v(x)/b>0. For 0<theta<4 the unique lowest-weight
vertex of P is (m,0), of negative weight -m*theta. For theta>4 it is
(4m,12m), again of negative weight. Neither unique leading term can cancel
in P-s. Thus theta=4, and the face equation forces

    res(x*y^4)=lambda_0, v(x)=-4b, v(R)=-b.            (1)

The axis sector supplies m finite x roots: P(x,0)-s has degree m and is
generically separable. The other 3m roots lie in the nonzero first cluster.
There is no additional x-polar sector on this generic P fibre. This proves
packet prediction (ii) **conditional on the literal dictionary**: the
trace-forced missing place must be over that first cluster. It does not
identify a unique terminal place or prove Q finite there.

Substitution in the audited trace restriction (T3) of
`dc2-full-moment-boundary-transfer.md` §6 gives, for a contributing nonconstant
Q term of order ell,

    ell <= (p-3)*b.                                   (2)

A finite Q has 0<ell<=(4m-3)b; a polar Q has ell<0. Both remain possible.
The exact residue equation retains the subleading index j>=0:
`-(p-3)b+ell+j=0`. No Laurent-order equality is inferred from a leading
D-degree or from the first-face multiplicity.

Packet prediction (iii) survives at exactly the hypotheses in
`opposite-terminal-cluster-and-simple-face-exclusion.md` §2. In a supplied
first-bounded finite constant-prefix chart, if Q is finite on one generic
P=s root then every negative chart coefficient of Q vanishes: otherwise
its nonzero polynomial coefficient would be evaluated at a transcendental
residue root and could not vanish. Both complete chart transforms are
therefore polynomial. The cited QUOTED/CHECKED Nguyen input gives the
boundary degree ratio m:n and m dividing the residue P-degree. It does
not imply immersion, primitiveness of that chart parametrization, or
that the residue P-degree equals 3m.

There is a small conditional sharpening of the primitive-y norm budget.
Write delta_B=[C(Gamma_B):C(P)] for each finite-target opposite prime B,
b_B=v_B(y)>0, and d_B its residue degree over its reduced target image.
Nguyen plus the function-field tower gives delta_B=k_B*m for a positive
integer k_B. The original axis image Gamma_0 has P-degree m: its
parametrization has degrees m,n, whose coprimality makes it primitive.
The actual primitive-y equation in `cubic-actual-field-trace-polynomial.md`
§§4–5 gives the exact constant-term factorization and degree bound

    deg_Q A_mu = m + sum_B b_B*d_B*k_B*m <= 4m-1.

This remains additive when distinct B have the same target image. Hence

    sum_B b_B*d_B*k_B <= 2.                           (3)

The sum concerns finite-target primes missing from the two-chart surface;
Q-polar points of the projective P fibre are not silently inserted into it.
The weighted sum may be zero. If nonempty, its positive summands form
only [1], [2], or [1,1]. This excludes no entire cuspidal model and does
not bound a covered chart's degree without its retained residue-cover
index. It explains why the axis factor and the full first cluster cannot
simply be treated as an exhaustive finite-Q parametrization.

## Exact opposite-face cusp control

PROVED HERE at the non-Keller control scope. For any coprime integers
m,n>1, use

    r=xy^3-y, v=xy^2,
    H=r^4-3r^2*v+3v^2-x,
    P_c=H^m+1, Q_c=H^n+1.                            (4)

Each term is an original polynomial. In the source chart,

    H=r^4-3r^3*w+3r^2*w^2-3r^2-r*w^3+6r*w-w^2+3,

so both components also belong to C[r,w]. The highest (4,-1) form of
H is x(xy^4-1)^3; its highest (-2,1) form is r^4. Taking powers proves
both quoted faces for P_c,Q_c, and their complete polygons follow from
the support of H and the added constants. Their x degrees are 4m,4n,
ordinary degrees 16m,16n, and the degree gcd is 16.

Use y=t^3, x=t^(-12)+t^(-10)Z. Exact substitution gives

    H=t^(-6)*M(t,Z), M(0,Z)=Z^3+2.

Choose any simple root zeta of Z^3+2. The formal implicit equation
M(t,Z)=0 has a unique constant-coefficient solution Z_0(t) with that
initial value. Let c(t) be its truncation through t^5. The literal finite
prefix chart Z=c(t)+t^6*T has

    H=A(T)+t*I(t,T), I in C[t,T], deg A=1.

Indeed M(t,c(t)) is divisible by t^6 and M_Z(0,zeta)=3*zeta^2!=0.
Every Taylor term of order k>=2 has t power at least 6k before division
by t^6. This proves complete polynomiality, not a truncated approximation.
After an affine change of T, the residues of (4) are

    (T^m+1,T^n+1).

For (m,n)=(2,3) their image is the ordinary cusp
`(Q_c-1)^2=(P_c-1)^3`, and their residue P-degree is 2 rather than 6.
Its parametrization is primitive since T=(T^3)/(T^2) in the function
field. This is a cusp on the opposite finite-value boundary of an actual
polynomial map with the prescribed faces. Its Jacobian is identically
zero, by differentiation of (4), so it is not a Keller counterexample.
It refutes only the inference from face, descent, and boundary degree
ratio to cusp impossibility or fixed terminal multiplicity.

For a second exact separation, P_*=H^2+x has the same two faces. In the
same first chart,

    P_*=t^(-12)*N(t,Z), N(0,Z)=(Z^3+2)^2+1.

This polynomial has six simple roots: at a root, Z^3+2=+/-i and Z!=0,
so its derivative 6Z^2(Z^3+2) is nonzero. Truncating the implicit constant
prefix through t^11 and replacing Z=c(t)+t^12*T gives a first-bounded
residue P-polynomial of degree one. This proves that later constant
splitting can reduce the multiplicity further. No polynomial Keller
mate for P_* is asserted; finite Q would trigger the known exclusion.

## A source-polynomial control retaining the cusp multiplier

PROVED HERE as a construction of necessary-data controls through the first
two Jacobian rows. This is not a full Keller construction. Unlike (4), its
explicit instance below has both primitive field identities and a source
cusp satisfying the local multiplier congruence with L nonzero.

Here is a uniform construction for coprime n>m>1; put p=4m,q=4n. Write
h=r^4-3r^2+3, f=h^m, g=h^n+r^3, U=f'/r and V=g'/r. Their derivative gcd
is exactly r: a zero of h or a nonzero zero of h' makes the extra 3r^2
term of g' nonzero, and h'/r=4r^2-6 has nonzero value at zero. Therefore
U,V are coprime, of degrees p-2,q-2. At r=0,

    S=U'V-UV', S(0)=6m*3^m,
    ord(f-f(0))=2,
    ord(g-g(0)-(n*3^(n-1)/(m*3^(m-1)))*(f-f(0)))=3.

The boundary field is C(f,g)=C(r). To prove this directly, any conjugate
z over C(f,g) has h(z)=zeta*h(r), with zeta^m=1. If zeta^n!=1, the
identity z^3-r^3=(1-zeta^n)h(r)^n is impossible at a place over r=infinity:
the first equation makes z and r have the same pole order, whereas the
right side has order 4n times that order. Hence zeta^n=1 and coprimality
makes zeta=1. Then z^3=r^3, so z=omega*r for a cube root omega; comparing
h(omega*r)=h(r) forces omega=1. Characteristic zero gives field degree one.

For any polynomial a(r), set a0=a(0), a1=a'(0), and define the following
ORIGINAL polynomial lifts (divisions by r below have polynomial numerators):

    T1(a)=(xy^2-1)*(a(r)-a0)/r + a0*xy,
    T2(a)=(xy^2-1)^2*(a(r)-a0-a1*r)/r^2 +(a0+a1*r)*x. (5)

Their complete chart expressions are

    T1(a)=w*a(r)+a0*r*w^2,
    T2(a)=w^2*a(r)+r*(a0+a1*r)*w^3.                 (6)

Start with H^m,H^n+r^3, and correct their first rows by T1 to prescribe

    F_1=(1-3r/4)U, G_1=(1-3r/4)V.

The corrections have r degrees at most p-2,q-2: the leading r^(p-1)
and r^(q-1) terms agree before correction. Each correction is strictly
inside both faces. The resulting row zero is identically zero, and row
one has value S(0) at r=0. Put kappa=-S(0).

Let J_old,1 be that first Jacobian coefficient and
T=(J_old,1-S(0))/(2r). It is a polynomial. Its degree is at most p+q-5:
the homogeneous top chart forms are powers of r(r-w)^3, whose bracket
vanishes, eliminating the possible r^(p+q-3) coefficient of J_old,1.
After division by r the claimed bound follows. Since U,V are coprime,
there are unique polynomials E,D with

    EV-UD=T, deg E<=p-3, deg D<=q-3.

Existence follows by taking E as (V inverse modulo U)*T modulo U and
D=(EV-T)/U; the degree bounds follow directly. Add T2(E),T2(D) to the two
components. Row one changes by 2r(UD-EV), so the complete result satisfies

    [w^0]J=0, [w^1]J=-kappa.

Again both corrections lie strictly inside both faces: for degree k>=2
the opposite degree of (rw)^2*r^(k-2) is k+2; constants and linear terms
are lifted by x and rx. The source-face degrees are smaller still. The
small cases m>=2 ensure those degrees are strictly below p or q.
This proves the uniform construction through row one, without asserting
that subsequent rows vanish.

The common depression is u=r-3w/4. Its first rows become U,V, so its
polynomial multiplier is exactly L=1 and

    kappa+S=2r(F_depressed,2*V-U*G_depressed,2).       (7)

Thus original polynomial lifts and both opposite faces are compatible
with a nonzero L and this entire congruence. Any successful use of L
must impose further consequences of the full determinant, not only (7).

### Explicit complete non-Keller instance

For m=2,n=3, the following formulas specify exact original polynomials
without a large expanded coefficient list. Use (5) and put

    U=4h(2r^2-3), V=6h^2(2r^2-3)+3r,
    a=(1-3r/4)U-2h(-3r^3+6r),
    b=(1-3r/4)V-3h^2(-3r^3+6r),
    E=-(144r^5-115r^4-432r^3+276r^2+216r-117)/4,
    D=-3*(960r^9-860r^8-5760r^7+4704r^6+13824r^5
           -9996r^4-15552r^3+9504r^2+5169r-3108)/32,
    P_s=H^2+T1(a)+T2(E),
    Q_s=H^3+r^3+T1(b)+T2(D).                         (8)

They have degrees (32,48), gcd 16, both exact GGV polygons, boundary
f=h^2,g=h^3+r^3, derivative gcd r, and kappa=-108 in (7). In particular
the source cusp has orders (2,3) and nonzero transverse vector (-36,-162).
The determinant is 108w+w^2*J_2(r)+... with J_2(0)=-1683/8. Thus near the
source boundary the critical divisor is reduced and is precisely w=0;
(8) still has additional critical behavior in the original plane.

The full field identity C(r,P_s,Q_s)=C(x,y) also holds. Work over k=C(r).
Their w degrees are 6 and 9, so a proper intermediate polynomial field
would have degree three. The one-variable polynomial-right-factor
argument reconstructed in `cubic-actual-field-trace-polynomial.md` §4
then gives a degree-three D0(w) with P_s quadratic in D0. Completing the
square and matching its leading coefficient writes P_s=D1^2+constant,
with D1 cubic having the same leading term as H. Since P_s-H^2 has w
degree at most three, D1-H is constant, so P_s-H^2 must be linear in H.
But at r=1,

    H=1+3w+2w^2-w^3,
    P_s-H^2=-7w-29w^2-(99/4)w^3.

The latter is not linear in the former: its w^3 coefficient would require
a multiplier 99/4, incompatible with its w^2 coefficient. This exact
coefficient certificate rules out degree three and proves the field identity.
It is separate from the primitive boundary-field proof above.

Finally, differentiating the ACTUAL original polynomials on y=0 gives

    P_s=x^2+(117/4)x-60,       P_s,y=18x-48,
    Q_s=-x^3+(2331/8)x-1707/2, Q_s,y=(10323/32)x-4113/4.

Consequently J_xy(P_s,Q_s)(0,0)=-257445/16 and
J_xy(P_s,Q_s)(1,0)=-1715265/128. These unequal exact values prove that
(8) is non-Keller. The first failed chart equation is row two, not the
local multiplier congruence. This control defeats the attempted bridge
“both faces + polynomial descent + both primitive fields + cusp row-one
identity imply L=0”; it does not defeat a proof using the full Keller
identity. It is not claimed finite-Q on the opposite generic P branch.


The control also preserves the forward source integrality premise.
Writing z=xy^2-1, one has z^3+z^2-xr^2=0 and (xy)^2=x(z+1).
Every expression in (8) belongs to C[x,r,z,xy], hence is integral over
C[x,r]. In C(x)((1/y)), H-r^4 has y-degree at most eight, so the positive
part of H^(1/4) is r. The T1 and T2 corrections to P have y-degree at
most 3p-7, so their contribution to P^(1/p) has negative y-degree.
Consequently (P_s^(1/8))_+=r as well. No full scalar Magnus window or
actual Keller trace is claimed for this control.

## Required hostile controls and the precise first failures

The strengthened max-branch control is checked at p=8,q=12,c=1:
P0=r^8+rw, Q0=x-r^12. The identities y=r/(P0-r^8) and
x=Q0+r^12 prove C(r,P0,Q0)=C(x,y). Its source ring membership and the
monic equation for rw are exact. On r=t^-3, w=t^-11/z, where
z^3-t^14*z=1 and z(0)=1, one has Q0=0, v(y)=11, v(x)=-36.
Here P0=t^-24+t^-14/z is polar. This control is NOT on a generic finite
P=s fibre, and Q0 has no nonconstant term to which the trace's ell could
be assigned. It guards valuation/ring/field-only reductions, not (1).

The rational control P=x^3*y^6-x^2*y^3, Q=1/(xy^2) has full Jacobian
one and produces finite Q on its simple opposite branch. Its missing
hypothesis is global original polynomiality. The exact cusp chart
F=r^2+w, G=r^3+(3/2)rw has full Jacobian -(3/2)w and a primitive cusp,
but its original first component contains 1/y. The normalized field
control (w,rw) has Jacobian -w and recovers r only rationally. Finally
P=x+y^3, Q=y+P^2 is an actual automorphism; the checker verifies its
constant Jacobian and all four inverse identities. None is excluded by
a claim made here.

## Final scope and frozen outcome

LITERATURE-DICTIONARY: the corner/degree dictionary is proved; the full
coordinate/quantifier dictionary is OPEN. A further coverage audit found that (alpha,beta)=(1,3), d=4 also permits
the banked g=2, Delta=2 Type I sector: its primitive cubic root and finite
effective root are different, and the latter can carry an a/w pole.
Dictionary.md cites the exact base note and retains that coefficient.
The first unsupported implication
in the proposed gcd-16 proof is that the quoted shape applies unchanged
to the literal model under the required form of minimality. The available
calibration excerpt does not contain the corollary's full hypotheses or
normalization procedure. It cannot authorize an unqualified transfer to
the thirteen squarefree strata or silently replace active gcd two by one.

DISCOVER, conditional on literal faces: all opposite generic-P places
lie over xy^4=lambda_0, with v(R)=-v(y); the trace bound is (2), and the
finite-target norm budget is (3). These are necessary conditions, with
Q-polar branches and every missing-prime multiplicity retained.

FALSIFY: first-face multiplicity 3m does not determine terminal residue
degree from the face and polynomial descent alone. The opposite cusp
control (4) realizes that failure exactly. Construction (5)–(8) shows that
the two faces, original polynomial descent, both primitive fields and the
complete local multiplier congruence can coexist with L=1. Its full Keller
identity first fails at w^2, with coefficient -1683/8 at r=0. The remaining
mathematical bridge, even if the dictionary is supplied, must exploit the
full determinant and actual trace/global coefficients to control later
cluster splitting or L. It is not supplied by another use of row one.

NON-CLAIMS: no gcd-16 exclusion, no exclusion of a squarefree stratum, no
genuine smaller Keller pair, no finite normalization N=X, and no terminal
JC2 progress is asserted. The composition and finite-row controls are
not actual Keller counterexamples. The uniform first-two-row construction
rests on the written algebra; the finite checker only verifies explicit
controls and identities. No other agent or model was invoked.

Verification uses check_candidate.py with Python 3 / SymPy 1.14.0, direct
differentiation of the actual original polynomials, exact polynomial
substitution, and independent field-factor checks. The final execution
count and the SHA256 of this frozen candidate are recorded in report.md.

The working tree advanced externally during the run, reaching 808bb34
at the read-only check. The permitted literature calibration and all core
transfer notes were compared against the requested b48be23 and are
unchanged. The two newly requested notes were read at b48be23; their later
changes are audit-status clarifications and do not alter the formulas used.
The calibration at b48be23 has SHA256
49f87fb0969b63deebe55412ae9c0dcb542c359ad02668af8dc65d585209713c.
No repository file was modified by this lane, and no state-changing git
command was run. All four deliverables are confined to the requested
scratch directory.

# Part II: the missing GGV normalization bridge

MC-6; repository `chris` at `b48be233c12c782a7749afa31aa955003c475d46`.
Reader: the controller auditing a proposed gcd-16 exclusion. All GGV/GGHV
input below is **QUOTED**, solely from
`research/general-pq-carry-20260911/literature-calibration-20260913.md`,
items 7, 9 and 23 at this base. Its historical FT labels are not a claim
that this lane consulted the primary papers. No network was used.

## The available quotation

Item 7 records Definition 4.3 as follows:

> Let m, n in N be coprime with n, m > 1. A pair (P,Q) of
> elements P, Q in L^(l) (respectively P, Q in L) is called an (m,n)-pair
> in L^(l) (respectively in L), if [P,Q] in K^x,
> v_{1,1}(P)/v_{1,1}(Q) = v_{1,0}(P)/v_{1,0}(Q) = m/n and
> v_{1,-1}(en_{1,0}(P)) < 0. An (m,n)-pair (P,Q) is called a standard
> (m,n)-pair if P, Q in L^(1) and v_{1,-1}(st_{1,0}(P)) < 0.

The same item defines `L^(l)=K[x^(1/l),x^(-1/l),y]`. Thus membership in
`L^(1)` alone is Laurent polynomiality, not original plane polynomiality.
It also defines B as the minimum ordinary degree gcd over counterexamples,
with B=infinity if none exists, and calls a pair realizing B minimal.
Corollary 7.9 is quoted for a standard pair **in L**; its corner has
integral coordinates and their gcd is greater than two. Corollary 7.12
is quoted as “We have B = 16 or B > 20.”

Here is the entire Corollary 7.13 bullet supplied by that provenance:

> Corollary 7.13 (the `B = 16` shape): `Dir(P) = Dir(Q) =
> {(4,-1),(-2,1),(-1,0),(0,-1)}`, `l_{4,-1}(P) = lambda_P R_0^m` with
> `R_0 = x(xy^4 - lambda_0)^3`, `l_{-2,1}(P) = lambda_P R_1^{4m}` with
> `R_1 = y(xy^2 - lambda_1)`, `en(F) = (3,9)`.

This is a compressed record, not the full corollary: its quantified
introductory sentence, any further hypotheses or coordinate changes, and
the definition of F in `en(F)` are absent. In particular it does not say
whether the displayed pair is the input pair or an existentially chosen
further normalization. The packet's stronger universal reading cannot be
confirmed from the permitted source. No deduction here uses `en(F)`.
The nonzero lambda_0 and lambda_1 strata are necessary for the displayed
four edges and their lengths; setting either to zero changes the polygon.

Item 7 also quotes an automorphism in Proposition 4.7 preserving the two
ordinary degrees of a minimal pair, and Corollary 5.21's existence of a
standard minimal pair with `st_{1,1}(P)=en_{1,0}(P)`. Neither recorded
statement supplies that automorphism explicitly or identifies it with the
repository's normalization. Remark 7.14 is expressly “submitted without
proof”; its corner list is not a substitute for the missing normalization.

## The degree and minimality dictionary

The literal rectangle and nonzero corner give

    N=(alpha+beta)p, M=(alpha+beta)q,
    d=gcd(p,q), m=p/d, n=q/d,
    A0=(alpha*d,beta*d), gcd(N,M)=(alpha+beta)d.

This arithmetic is PROVED HERE once the same top corner is identified.
For (alpha,beta)=(1,3), d=4, it becomes

    p=4m, q=4n, A0=(4,12), (N,M)=(16m,16n).

It is not a source-coordinate transformation. If a gcd-16 counterexample
exists, the QUOTED B>=16 makes B=16, so that pair is GGV-minimal in the
recorded sense. Conversely B=16 is attained by such a pair. Thus the
family target really is equivalent to B!=16 and, using the QUOTED
Corollary 7.12, B>20. The statement about the global minimum does not by
itself forbid individual gcds 18 or 20 when B=16.

The repository front end, `unrestricted-minimal-source-front-end.md`
§§1–8, chooses a minimum degree-sum counterexample among ALL counterexamples.
It excludes strict source/target degree decreases using that minimality.
Its surviving transformations are source affine linear maps, translations
and shears explicitly proved degree preserving at that stage, and target
scalings/interchange. Its positive-weight polynomial source transformation
and a target shear are used to contradict global degree-sum minimality.
The note explicitly disclaims gcd-restricted induction (§8).

The degree-preserving monomial normalization recorded in GGV Proposition
4.7 can replace the first part of the front end at its quoted scope;
once that top is supplied, the rectangle theorem and the explicit affine
changes in §§5–6 do not require degree-sum minimality. This does not identify
the resulting depressed coordinates with the corollary's standard coordinates.

One cannot select a gcd-minimal pair and silently use every
consequence whose proof invokes global degree-sum minimality. A smaller
Keller counterexample need not have degree gcd 16. No preservation of that
gcd is supplied for the immersed quotients. This lane proves no equivalence
between emptiness of all literal d=4 models and emptiness of all gcd-16
counterexamples without an additional gcd-16 normalization theorem.

## Standardness in literal coordinates

For a literal cubic pair let A_p(y)=[x^p]P, of degree 3p, and let
nu=ord_(y=0) A_p. The top endpoint of the right vertical face is (p,3p),
so its (1,-1) value is -2p<0. Its bottom endpoint is (p,nu), so the
extra standardness inequality is exactly

    nu>p.                                             (D1)

The rectangle, degree ratios and polynomiality supply the other displayed
conditions when m,n>1. They do not supply (D1).

For the triple-root chart A_p=y^(3p), (D1) does hold. Among the thirteen
squarefree normal forms as printed, only H2b, H4d and H4j have (D1): their
zero-root multiplicities are respectively 2p, (5/2)p and (3/2)p. The other
ten do not. Every squarefree triple nevertheless has a root rho with
lambda_rho>1, since the three lambdas sum to three and none equals one.
The explicit source translation y=Y+rho makes that root zero and makes
(D1) hold, preserving both ordinary degrees and the constant Jacobian.
It generally changes the depressed literal chart and its opposite divisor.
Thus even a standard representative is not automatically the same literal
representative used for the cusp and trace statements.

There is a useful conditional warning. If Corollary 7.13 really applied
without further changes to EVERY standard polynomial B=16 pair, this
translation would force every squarefree A_p to have only one root by the
next section, contradicting squarefreeness. Under that unverified universal
reading all thirteen leading strata would be excluded already. The
calibration bullet does not establish that reading, so this is a diagnostic
of the missing hypothesis audit, not a new squarefree exclusion.

## Exact consequences in coordinates carrying both quoted faces

Assume explicitly that P,Q are original polynomials and that the full
quoted directions and faces hold in these very coordinates, with nonzero
face constants. Normalize the top coefficient by constant target scaling.
Elementary support geometry then gives the polygon of P

    (0,0), (m,0), (4m,12m), (0,4m),

and the analogous n-scaled polygon for Q. Here Q's common top monomial
follows from highest ordinary Jacobian commutation and its standard degree
ratio; the shared directions fix its edge intersections. Weighted leading
Jacobian commutation then supplies the analogous powers for Q, up to
constant target scaling. These are algebraic deductions, not extra words
attributed to the compressed quotation. The two positive face inequalities
are 4i-j<=4m and -2i+j<=4m. In particular

    deg_x P(x,0)=m, [x^m]P(x,0)=(-lambda_0)^(3m),
    [x^(4m)]P=y^(12m), [y^(12m)]P=x^(4m),
    [y^(12m-1)]P=0.

The last identity follows because i<=4m-1 would imply j<=12m-2;
i=4m occurs only at j=12m. The support also satisfies j-i<=8m.
Hence x=z^3,y=z^(-1)t is literally the monic depressed source chart,
with Jacobian multiplier 3z and no source-dependent multiplication of P.
This map is a source cover, not a polynomial plane automorphism.

If the repository's actual cubic root theorem is applicable to this pair,
its horizontal root A_p^(1/p) is y^3, so the positive part C is y^3 and

    R=xy^3-lambda_1*y+d0.

The left face determines c=lambda_1. At that actual finite-cubic scope, the full displayed GGV shape
forces the triple-root stratum. It does not literally
carry any of the thirteen squarefree C's. Matching only the corner cannot
transport the opposite face to those models.

The first opposite face, in x=y^(-4)Z, is

    y^(-4m) Z^m(Z-lambda_0)^(3m).

It has one NONZERO first cluster, of multiplicity 3m. The root Z=0 has
multiplicity m; it denotes a different, possibly further-splitting axis
sector. A first cluster is not necessarily a single terminal chart, and
its multiplicity is not a terminal residue degree. The explicit control
in candidate.md falsifies that inference.

## The active gcd is an additional source hypothesis

The corner (1,3), d=4 does not itself assert that the active Magnus gcd g
is one. Since the banked source conditions give g|d and 1<=g<d, both g=1
and g=2 must be considered. At the requested base,
`g2-delta2-higher-root-reduction.md` §§2,4–5 explicitly retains Type I with

    (alpha,beta)=(1,3), P_left=(xy^3-cy)^p,
    D=xy^3-cy+d0,
    R_eff=D^2+A*xy^2+B*xy+C*x+a*y+b.

In r=xy^3-cy, w=1/y its effective root has the term a/w. For a!=0, the
regularity of P,Q in C[r,w] is not supplied by this route. For a=0 it is
supplied, but the cusp still remains. This note is a repository input at
b48be23, not additional GGV literature.

Thus the primitive cubic root D and the degree-six finite effective root
R_eff cannot be identified from corner arithmetic. Nor does the quoted
source face distinguish these active-gcd sectors. The packet's stronger
finite-cubic assumptions may be used at their stipulated scope, but their
coverage of every gcd-16 pair is an additional obligation. No exclusion
of the Type I coefficient a or of g=2 is asserted here.

## The GGHV map is a separate operation

Items 9 and 23 quote the (8,28) case and the later substitution

    X=u^(-1), Y=u^4 v.

A monomial X^i Y^j becomes u^(-i+4j)v^j, and the source determinant is
-u^2. An input determinant kappa becomes -kappa*u^2 (a sign can be absorbed
in a target scaling). Although the exponent matrix is unimodular on the
torus, this is not a polynomial automorphism of the plane. It changes
ordinary degrees, the affine boundary and the Jacobian. The quoted reduced
Prop. 4.3 polygons with bracket x^2 therefore cannot be used as polynomial
Keller polygons in this lane. This operation is not needed to read a pair
already carrying the Corollary 7.13 faces.

## First unresolved dictionary implication

OPEN: a full, correctly quantified version of Corollary 7.13, together
with its applicable degree-gcd-minimal normalization and the transformation
of the literal cubic root and both boundaries. The permitted source gives
the face formulas but not that bridge. All later use of the GGV face in
candidate.md is conditional on its being literal; no unquoted literature
hypothesis or squarefree-to-triple-root descent is asserted.
