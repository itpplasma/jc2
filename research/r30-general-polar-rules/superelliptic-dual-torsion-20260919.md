# Source-linked dual and torsion: arbitrary rank and moving prefixes

19 September 2026. **AUTHOR-PROOF. Independent Luna review pending.**
This is an all-parameter theorem for the explicit family below, NOT unrestricted
JC2 or a reduction of every RNS source to this family. It includes arbitrarily
large r and source degrees and does not assume a mate-degree bound. No historical
novelty claim is made. The result extends the earlier quadratic smooth-family
mechanism; the proof below independently constructs both kinds of obstruction.

CLAIM: compute the exact distinguished time annihilator for the displayed sources,
with canonical duals in the rationally incompatible sectors and an unavoidable
finite-fiber pole in the compatible sectors. SOURCE: the original P in (1),
including every coefficient of q. INPUTS: elementary field/valuation arguments
proved below; the matrix interpretation additionally uses the native-pencil
AUTHOR theorem and target-annihilator bridge. FIRST OPEN IMPLICATION: arbitrary
minimal-source coverage. CONTROLS: exact source differentiation, cyclic trace,
ODE systems, pole coefficients and nonconstant-prefix shears. CONSUMER: root-free
nonvanishing mechanisms that handle all exceptional strata of a source family.

## 1. Family and complete result

Fix integers r>=2, n>=1, b>=1, a scalar d in C*, and ANY polynomial q(y) with
q'(0)!=0. Set

    W=x*y^(b+1)+q(y),
    P=y^(r*n)*W^r+r*d*W,
    T=y^(r*n)*W^(r-1),
    c=r*d*q(0).                                         (1)

Then P is a submersion. Moreover

    a rational R with J(P,R)=1 exists
      iff n divides b AND r does not divide b/n.        (2)

No member has a polynomial mate with nonzero constant Jacobian. More precisely,
for M_P=C[x,y]/J(P,C[x,y]),

    Ann_(C[p])([1]) = (0)                  if (2) fails,
    Ann_(C[p])([1]) = ((p-c)^b)            if (2) holds. (3)

Here p acts as P. Thus this theorem identifies the distinguished class, not just
some nonzero torsion elsewhere in M_P. It is independent of the unreviewed
finite-pencil cutoff; only its translation into a finite matrix uses that cutoff.

All coefficients of q are allowed. One may remove its quotient by y^(b+1) using
the polynomial source shear x->x-floor(q/y^(b+1)); q(0) and q'(0) are preserved.
The resulting remainder has degree <=b, and the source has an attained rectangle
[0,r] x [0,r(n+b+1)]. This is a restricted rectangular family (u=1), not a
certificate that an arbitrary minimal RNS source lies here. Large numerical
weight sum alone is never claimed to supply such a certificate.

## 2. Source geometry and an exact cyclic field

The source derivatives give

    delta y = r*y^(b+1)*(T+d),
    delta W = -r*n*y^(r*n+b)*W^r,
    delta T = r*n*y^b*T*(T+r*d),     delta=J(P,-).       (4)

At y=0, P_x=0 and P_y=r*d*q'(0)!=0. At y!=0, a zero of P_x forces
T=-d, so W!=0 and

    P_y = r*n*y^(r*n-1)*W^r !=0.

This proves submersion for ALL stated parameters, not generic coefficients.
If q'(0)=0, y=0 instead is a critical line. The restrictions d!=0 and b>=1
are also genuine: d=0 gives a composite power, and b=0 gives a critical point
on y=0. Those excluded loci are not silently absorbed into a generic argument.

Over K=C(p), the original source function field is exactly

    L=K(T)(y),
    y^(r*n)=T*(T+r*d)^(r-1)/p^(r-1),
    W=p/(T+r*d),
    x=(p/(T+r*d)-q(y))/y^(b+1).                        (5)

The binomial in (5) is Eisenstein at T=0: its constant term has valuation one
and all intermediate coefficients vanish. This remains true over the algebraic
closure of K. Thus the degree is r*n, the generic curve is geometrically
integral, and its rational constant field for delta is K. For the last assertion,
a nonconstant delta-invariant transcendental over K would make L algebraic over
a two-dimensional constant field and force delta=0 in characteristic zero;
any remaining algebraic constant belongs to K by geometric integrality.

The cyclic automorphism y->zeta*y, zeta^(r*n)=1, fixes p,T and acts on x via
the displayed actual source formula. This is a FUNCTION-FIELD action, not a
claimed polynomial source automorphism.

## 3. Complete rational-time classification via one scalar operator

Put rho=b/n. By (4) the time differential on (5) is

    eta = dT/(r*n*y^b*T*(T+r*d)).

It has cyclic character -b. Projecting any primitive to that character gives
R=y^(-b)*H(T), H in K(T). Conversely any such H solving the induced equation
supplies an actual source rational primitive. The equation is

    L_rho(H) := T*(T+r*d)*H' - rho*(T+d)*H = 1/(r*n).  (6)

Every rational H solving (6) is POLYNOMIAL. At an ordinary finite pole of order
m, the derivative term has an uncancellable pole of order m+1. At T=0 the leading
coefficient for a pole T^-m is -d*(r*m+rho), nonzero. At T=-r*d it is
+d*(r*m+rho*(r-1)), also nonzero. These exhaust possible finite poles, so H is
polynomial. There is no positivity assumption on d: the integer/rational factors
are nonzero and d itself is nonzero.

If H has degree k, its top coefficient in (6) is multiplied by k-rho. Thus
k=rho must be a positive integer. Write H=sum_(j=0)^k a_j T^j. The exact recurrence
is

    a_0=-1/(b*r*d),
    d*(r*j-k)*a_j = (k-j+1)*a_(j-1),  1<=j<=k.        (7)

If r divides k, the equation at j=k/r has zero left coefficient and a nonzero
right side: all preceding coefficients are nonzero. If r does not divide k,
all denominators are nonzero and (7) constructs a degree-k solution; the next
coefficient equation terminates because k-j+1=0. This proves (2).

The proof is uniform in the degree of a possible mate. It does not assume the
primitive belongs to a guessed finite ansatz: the absence of poles and the
infinity leading term force its exact polynomial degree.

## 4. A canonical dual functional in every nonexact sector

This section supplies an actual structural left functional, rather than only
an inconsistent linear system. Let

    B=K[T,T^-1,(T+r*d)^-1].

Each rational function g in B can be uniquely written as

    g=L_rho(H_pole)+g_pol,

where H_pole is a sum of strictly negative powers at T=0 and T=-r*d, and g_pol
is polynomial. Indeed (6)'s nonzero pole diagonal coefficients successively
eliminate the highest pole; the operation is K-linear. Let red(g)=g_pol.
For H in B, red(L_rho H)=L_rho(H_pol), by uniqueness of this pole elimination.

If rho is not an integer, define moments

    m_0=1,
    m_(j+1)=d*(rho-r*j)/(j-rho)*m_j   (j>=0).           (8)

If rho=k is an integer divisible by r, use (8) through j<k/r and set all
moments with index >k/r to zero. In both cases the functional

    ell(sum g_j T^j)=sum g_j*m_j

satisfies ell(L_rho H)=0 for EVERY polynomial H and ell(1)=1. This follows
by applying it to

    L_rho(T^j)=(j-rho)*T^(j+1)+d*(r*j-rho)*T^j.

No convergence is involved: every evaluated polynomial has finite degree.
The integral divisible sector has a finite-support jet functional.

Let Pi_0 be the normalized cyclic trace L->K(T). For an ORIGINAL source
polynomial G, Pi_0(G) belongs to B by (5). For a polynomial F, its character -b
part has the form y^-b H(T) with H in B; (4) gives

    Pi_0(delta F)=r*n*L_rho(H).

Consequently

    Lambda_P(G)=ell(red(Pi_0(G)))

is a C[P]-linear map C[x,y]->K with

    Lambda_P(delta F)=0 for every polynomial F,
    Lambda_P(1)=1.                                     (9)

This is the desired distinguished-source dual, in every sector where (2) fails.
The prefix q is retained in the trace map (5); it has not been set to zero.
For a source-normal finite matrix, evaluate Lambda_P on the actual row basis
(after undoing any monic shear) and clear p-denominators. This constructs a left
row annihilating C_P but not e0, conditional only on that matrix's exact source
construction. The direct functional proof itself needs no finite-pencil theorem.

## 5. Rationally compatible sectors: exact nonzero torsion

In the sectors where (2) holds, (7) gives H polynomial and

    R=H(T)/y^b,      J(P,R)=1,
    H(0)=-1/(b*r*d)!=0.                                (10)

Thus R has precisely a pole of order b along y=0, and no other affine poles.
Set w=P-c. Since

    w=y*S(x,y),      S(x,0)=r*d*q'(0)!=0,

the fiber P=c contains the line y=0 and at least one other component S=0.
The polynomial S is nonconstant because P genuinely has degree r in x.
Smoothness makes all its components reduced and disjoint from y=0. R is regular
on all of them. The highest principal-part coefficient on the line is

    alpha = -(r*d*q'(0))^b/(b*r*d) != 0,                (11)

while it is zero on every other component of the same fiber. Any rational
function of P shifts all those components by the same principal part, so this
mismatch cannot be removed.

For completeness, (3) follows without assuming the full R28 module theorem.
Multiplying R by w^b gives the explicit POLYNOMIAL

    U=S^b*H(T),       J(P,U)=(P-c)^b.                  (12)

If h(p) is not divisible by (p-c)^b, h(P)R retains a nonzero line pole while
remaining regular on every other c-fiber component. If delta Q=h(P) with Q
polynomial, h(P)R-Q would belong to the rational constant field K. Such an
invariant cannot remove that mismatch. Thus exactly the multiples of (p-c)^b
annihilate [1], proving the second case of (3).

## 6. Exceptional parameters are covered, not omitted

The scalar (11) never vanishes on the entire stated source locus. This remains
true when q(0)=0, when higher q coefficients vanish, when q loses degree, or when
the other factor S changes its irreducible factorization. The proof only needs
one additional component, supplied uniformly by the nonconstant S and S(x,0)!=0;
it does not assume a generic number of roots or select generic simple residual
roots. The special q(0)=0 cases include the previously studied three-component
quadratic controls, while generic q(0) need not have that same factorization.

This is a concrete replacement for unsupported exceptional-rank descent IN THIS
FAMILY: the source equations supply a nonvanishing scalar on the full parameter
locus. There is no claim that every arbitrary RNS degeneration has this form.
The missing all-source step is precisely production of an analogous trace/pole
or other nonzero target invariant outside the family (1).

## 7. Reproducibility and handoff

`superelliptic_source_certificates.py` implements the exact cyclic projections,
two-pole reduction, moments, rational-time recurrence, and the source pole
coefficient for rational coefficients. The proof above is over C. The checker
uses direct ORIGINAL-plane Jacobians, not only the transformed ODE. It checks
both nonintegral and integral-divisible dual sectors, resonant rational times,
nonconstant prefixes and center values, and polynomial source shears.

Execute:

    python3 research/r30-general-polar-rules/check_superelliptic_source_certificates.py

The committed receipt gives versions, counts, actual elapsed time and hashes.
Finite tests corroborate but do not replace the all-integer/all-parameter proof.
No independent Luna review, full repository gate, arbitrary RNS coverage,
q3 collision closure, or full inverse theorem is claimed.

Luna should independently check the field isomorphism/Eisenstein step, the
character sign, the two pole coefficients, the scalar recurrence, all-prefix
transport, and the exact annihilator argument. Then map Lambda_P to the native
row basis on a feasible instance as an independent constructor test. Do not
increase a Q-degree cutoff or turn this solved family into another enumeration
campaign. Use the proof to identify what an arbitrary source lacks: a complete
trace decomposition with controllable finite poles and a target coefficient
that cannot disappear on a valid exceptional stratum.

Provenance: R28 02-native-polar-torsion.md supplies the existing global torsion
interpretation; the earlier R30 smooth-family-global-mate-obstruction note gives
the quadratic control. The present all-rank field, moment dual and scalar
nonvanishing proofs are written above; no literature novelty claim is made.
