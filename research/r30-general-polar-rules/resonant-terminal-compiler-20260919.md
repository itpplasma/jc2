# Beyond leading resonance: exact terminal classes and the first native moment

19 September 2026. **AUTHOR-PROOF; independent Luna review pending.**
Inspected research base: c8cebf26fc7aad20590a7df24eae6c2c629856d1.
This continues the reviewed `terminal-mate-resonance-20260919.md`; it does not
re-prove the primary polar formula or claim unrestricted JC2. Companion:
`check_resonant_obstruction_compiler.py`.

## 1. Exact quotient, not a guessed mate-degree cutoff

Work over a characteristic-zero field. Put f0=t^b+v^r, b>=1, r>=2, and
D0=J(f0,-)=b*t^(b-1)*partial_v-r*v^(r-1)*partial_t. The quotient

    M0=K[t,v]/D0(K[t,v])

is a K[z]-MODULE, with z acting by f0. It is not a quotient ring: D0(K[t,v])
is generally not an ideal. For b>=2 it has the free basis

    e_(i,j)=[t^i v^j], 0<=i<=b-2, 0<=j<=r-2.

For b=1 the quotient is zero. Here is an elementary constructive proof and an
explicit normal-form map Pi, suitable for direct certificate verification.

For I=b*A+i, J=r*B+j, 0<=i<b, 0<=j<r, set

    Pi(t^I v^J)=0                         if i=b-1 or j=r-1;
    Pi(t^I v^J)= ((alpha)_A (beta)_B)/(alpha+beta)_(A+B)
                 * z^(A+B) e_(i,j)       otherwise,
    alpha=(i+1)/b, beta=(j+1)/r.                         (1)

The rising factorial has value one at index zero. All denominators are
positive rationals and therefore nonzero; no parameter stratum is divided out.
Extend Pi linearly, retaining coefficient parameters as scalars.

For I,J>=0, let a=r*(I+1), c=b*(J+1). The polynomial identity

    D0(t^(I+1)*v^(J+1))
       = (a+c)*t^(I+b)*v^J-a*f0*t^I*v^J                 (2)

reduces a t exponent by b. The analogous v reduction is

    t^I*v^(J+r)=c/(a+c)*f0*t^I*v^J
                -D0(t^(I+1)*v^(J+1))/(a+c).            (3)

Boundary terms have explicit primitives:

    t^(b-1)*v^J=D0(v^(J+1)/(b*(J+1))),
    t^I*v^(r-1)=D0(-t^(I+1)/(r*(I+1))).                (4)

These formulas construct, for every polynomial g, an explicit polynomial S(g)
with

    g=Pi(g)|_(z=f0,e_(i,j)=t^i*v^j)+D0 S(g).           (5)

Different reduction orders agree by the rising-factorial formula. Pi kills
every D0(t^p*v^q): for p,q>0 the two terms in (2) have the cancelling ratios
specified by (1); p=0 or q=0 uses (4). Also Pi(f0*g)=z*Pi(g), by (2)/(3),
so Pi is the identity on the displayed normal basis. Thus

    Pi(g)=0  <=>  there is a POLYNOMIAL q with D0 q=g.   (6)

This is a full exactness criterion for the principal homogeneous operator,
not a bounded sample or a generic-rank statement. It is a concrete instance
of the classical Brieskorn/Petrov-module framework; no novelty of that framework
is claimed. The explicit identities above supply the proof used here.

## 2. A complete formal obstruction recursion

Give t weight r and v weight b. Suppose

    B=f0+sum_(d>0) B_d,
    wt(B_d)=rb+d,

and prescribe a formal RHS A(t,v). The bracket D0 shifts weight by
s0=rb-r-b. At each target weight W solve

    D0(q_(W-s0)) = A_W - sum_(d>0) J(B_d,q_(W-s0-d)).    (7)

The exact right side is already known from lower weights. Apply (1): a nonzero
class is an obstruction; when it is zero, (5) supplies an exact polynomial
correction. No unknown polynomial mate degree appears in this procedure.

Why it is also a formal existence criterion: at each finite weight there are
finitely many monomials. Differences between two principal solutions belong
to ker D0=K[f0], as proved in the existing resonance note. Replace such a
homogeneous invariant by the corresponding exact invariant B^j and subtract
it. This changes no bracket and fixes the chosen gauge at that weight. The
induction therefore loses no formal solutions. If all obstruction classes
vanish, the corrections converge in the positive-weight formal topology and
solve J(B,q)=A. Conversely any formal solution can be put in this gauge and
must pass every test (7).

The implementation returns a FINITE tested weight and the first nonzero
class, or a truncated solution. It never turns a finite PASS into an infinite
formal solution, a rational primitive, or an original polynomial Q.
For b=1, (1) has no basis and every row is solvable; see section 5.

## 3. Closed formula for the first obstruction AFTER leading resonance

For h=b*q-1, q>=1, the principal RHS t^h has the polynomial primitive

    Q_q=sum_(j=0)^(q-1) c_j*t^(b*(q-1-j))*v^(r*j+1),
    c_0=1/b, c_j=r*(q-j)*c_(j-1)/(r*j+1).              (8)

Let B_d be the first nonzero higher weighted part and suppose the RHS is
exactly t^h (or its specified higher rows are separately retained). The next
necessary condition is

    Pi(J(B_d,Q_q))=0.                                  (9)

For a monomial F=t^A*v^B with A>=1, it is explicitly

    Pi(J(F,Q_q))=(A/b+q-1)*Pi(t^(A+b*(q-1)-1)*v^B).     (10)

Proof without a hypergeometric guess: write Q_q as the integral
(1/b)*integral (z-v^r)^(q-1) dv, evaluated at z=f0. Its derivative with
respect to z is (q-1)Q_(q-1), interpreted as zero for q=1. The product rule
modulo D0(K[t,v]) gives (10); the discarded term is the explicit derivative
-D0(F*partial_z Q_q). Formula (1) evaluates the remaining class.

If A is not divisible by b and B is not r-1 modulo r, this monomial class is
NONZERO for every q>=1. Its coefficient is a product of nonzero rationals.
For sums of monomials, combine coefficients in the SAME normal-basis slot;
terms can cancel. Do not declare each coefficient separately zero when two
terms project to the same slot. Terms with A=0 contribute zero and should be
handled directly rather than using a negative t exponent in (10).

Equation (10) is stronger than the leading divisibility test b|(h+1): even
when that test passes, higher source coefficients can forbid every formal
mate. It is not merely a first-order deformation argument with an auxiliary
epsilon; it applies at the first actual higher WEIGHT of the given source.
Later weights use (7), including all nonlinear effects of earlier corrections.

## 4. An original-source consequence on the full canonical coefficient kernel

Use the exact source family from the reviewed primary theorem:

    H=y^k*(x^a*y^b-1), P=H^r+lambda*x+Delta,
    lambda!=0, a,b,k>0, r>=2,
    Delta(t^b,t^-a+t^(a*(k-1))*w) in t^(b+1)K[t,w].

Assume b>=2. No arbitrary RNS source is asserted to belong to this family.
The chart x=t^b, y=t^-a+t^(a*(k-1))*v/b has Jacobian t^h,

    h=b+a*(k-1)-1,
    P_hat=v^r+lambda*t^b+mu*t^(b+1)+terms of weight > rb+r,
    mu=sum_(b*i-a*j=b+1) [x^i y^j]Delta.               (11)

Here the terms between principal weight rb and rb+r vanish. Indeed Delta's
terms have t exponent >b, so at the first possible weight rb+r only the
v^0 term t^(b+1) occurs. The sparse H^r corrections have first excess at
least r*a*k+b>r. This argument does not require ak>b.

An original polynomial mate pulls back with only finite t poles. The reviewed
regularity lemma removes those poles. Nonresonance already excludes the source
unless b divides a*(k-1). In the resonant case h=b*q-1, rescale t by a nonzero
constant to normalize lambda and apply (9)/(10) to F=mu*t^(b+1).
Its class is a nonzero scalar times mu*z^q. Therefore:

    EVERY polynomial Keller mate for this canonical source requires

       sum_(b*i-a*j=b+1) [x^i y^j]Delta = 0.             (12)

This is a new explicit source-coefficient condition at AUTHOR-PROOF scope,
uniform in the possible mate degree. The existing kernel does not impose it:
a monomial of weight b+1 is allowed. For primitive a,b such a monomial exists
inside the rectangle with i<=a+1, j<b; choose bi=b+1 modulo a and increase i
by a if needed. Thus (12) removes a genuine coefficient hyperplane complement,
not an empty or already-forbidden source slice.

In signed-weight basis notation, the d=b+1 group now also needs R_d(1)=0.
This is an actual extra (Z-1) factor, not an unsupported assertion that ALL
higher groups acquire that factor. Iterate (7) for subsequent restrictions.

### Exact weight-21 example in the previously surviving resonant sector

Take a=2,b=9,k=10,r=2 and

    P=(y^10*(x^2*y^9-1))^2+x+c*x^2*y^4.

The source is in [0,4]x[0,38], and Delta is in the canonical kernel:
Delta pulls back to c*t^10*(1+t^20*v/9)^4. In the displayed chart,

    P_hat=v^2+t^9+c*t^10+terms of weight >20,
    J_(t,v)(x,y)=t^26.

The leading resonance passes: 9 divides 27. The next exact class is

    Pi(J(c*t^10,Q_3))=(42560/134937)*c*z^3,
    Q_3=t^18*v/9+4*t^9*v^3/27+8*v^5/135.              (13)

Hence c!=0 excludes EVERY polynomial Keller mate, without a mate-degree
cutoff. This is a necessary-condition theorem, not a new submersion theorem;
the sources need not be critical-free, and no arbitrary-counterexample sector
is excluded by choosing these numerical weights. At c=0 the new test is
silent; do not label that source a genuine survivor without subsequent tests.

## 5. Why b=1 requires a global idea, not more local equation solving

There is an elementary stronger statement. Let B in K[[t,v]] satisfy
B(0,0)=0 and B_t(0,0)!=0. For EVERY A in K[[t,v]] the equation

    J(B,q)=A

has a formal solution q. Use coordinates p=B(t,v), v, with formal inverse
t=T(p,v). Then it is

    partial_v q_tilde(p,v)=A(T(p,v),v)/B_t(T(p,v),v).

The RHS is a formal series, integrable termwise in characteristic zero.
All solutions differ by K[[B]]. If B and A are convergent analytic germs,
the same integral is convergent locally.

Thus an arbitrary b=1 terminal source has no unrestricted formal-local mate
obstruction whatsoever. This proves a LIMIT OF METHOD, not a JC2 falsifier:
a formal local q need not be rational, lie in the native polynomial image,
or glue across the actual finite-fiber components. Fixed native support,
global exactness and componentwise principal-part descent can still obstruct.
No resource should be spent trying to disprove formal solvability here while
silently dropping those global restrictions.

## 6. What is solved, and what is not

Solved by the written author arguments: principal cokernel with explicit
certificates; formal obstruction recursion; closed first post-resonance class;
necessary native moment (12); and the b=1 formal-local surjectivity theorem.
The companion script supplies regression data and original-source checks;
fresh independent Luna review must inspect the proofs, not only rerun it.

Still OPEN: source coverage for arbitrary RNS inputs; simultaneous vanishing
of ALL native obstruction classes; rational/polynomial realization when a
formal solution exists; global non-diagonal pole vectors on arbitrary sources;
and the unrestricted inverse theorem. The coefficient hyperplane mu=0 is a
real residual locus, not a reason to claim generic reasoning settles JC2.

Provenance: the terminal kernel-removal argument and no-pole lemma are already
in `terminal-mate-resonance-20260919.md` and review 87. The quotient above is a
classical Brieskorn-module calculation; the exact elementary reductions and
native moment application are derived here. Literature orientation (not a
substitute for these proofs): Movasati, arXiv:math/0407064, abstract inspected
for the Brieskorn-module/basis framework; Garay, *An isochore versal deformation
theorem*, DOI 10.1016/S0040-9383(03)00088-0, publisher discussion of the
quasihomogeneous infinitesimal quotient inspected. No novelty claim is made.
