# All-degree rational-time obstruction on the exact Danielewski surface

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Initial source: `9f978f7a148acc15d3d644db056768df38f4ac76`.
Pre-write refresh: `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.
The intervening commit was compared: the surface/decoder and the closest D0
parameter-onset proof were unchanged. This packet changes no authoritative
status, plan, graph, or another worker's files.

## Contract and result

Write `x` for the surface generator called `P` in the F endpoint, to avoid
confusing it with an arbitrary proposed first output. Put

    B_a = C[x,v,w]/(x^2 w-v(v-a)),  a != 0,
    {x,v}=x^2,  {x,w}=2v-a,  {v,w}=2xw.

The actual endpoint is `a=-4/27`. Every element has a unique normal form

    F = sum_(j=0)^M (b_j(x)+c_j(x)v) w^j,                (0.1)

because B_a is free over C[x,w] with basis 1,v.

**Theorem A.** Suppose M>=1 and the highest nonzero w-coefficient is either

    b_M(x)+c_M(x)v = lambda,                           (0.2)

or

    b_M(x)+c_M(x)v = lambda v+b_M(x),                   (0.3)

where lambda is a nonzero CONSTANT and b_M is any polynomial. Then there is
NO G in Frac(B_a) with {F,G}=kappa for any nonzero constant kappa.

There is no bound on M, the x-degrees of any coefficients, or the degree,
denominator, support, or algebraic complexity of G. In (0.3), b_M(0) may
be 0 or -lambda*a: repeated finite roots are explicitly INCLUDED.

Consequently no bracket-one pair in B_a has either member in this class.
The same exclusion applies if a polynomial target automorphism puts either
member into the class: such an automorphism only rescales the bracket by
a nonzero constant. No universal normalization into the class is asserted.

For M>=2 in (0.3), every geometric generic fibre of F has positive genus.
For M=1 the same holds if b_M(0) is neither 0 nor -lambda*a.

For the reviewed cubic map phi:A2 -> Spec(B_(-4/27)), Theorem A is stronger
than excluding descended second outputs: F composed with phi has NO
rational Jacobian mate in the original plane field. Section 5 proves this
by field trace, without assuming regularity of a trace.

### What changed relative to the closest proof

`../../frontier-parallel-20260920/D0/07-parameter-onset-and-all-degree-monic-obstruction.md`
proves the infinity parameter-onset estimate and uses it for monic native
constructors. Its Section 4 treatment of the old B_n surface assumes
`x^n F` is monic and its x=0 polynomial is squarefree. The present packet
allows every power w^M and removes the squarefree-finite-root requirement
for the exact quadratic surface. It also includes the variable w-leading
coefficient (0.3). The additional argument is the FINITE-place version of
parameter onset below. It controls escaping finite places rather than
assuming they remain on a smooth affine fibre.

This does NOT settle arbitrary bracket-one pairs on B_a or universal A1.
The still-uncovered case has genuinely variable x-dependent leading
coefficient after clearing denominators, or M=0. No assertion is made that
such a case cannot occur after all lawful target changes.

## 1. Parameter onset at both ends

Let H_0(x,z) in C[x,z] be monic of z-degree N>=1, m>=1, and let T be
transcendental over C. On a geometric component of

    H_0(x,z)=T x^m                                     (1.1)

work on its smooth projective normalization over k=overline(C(T)). The
coordinate x is nonconstant on each such component: for a fixed x value
the displayed monic polynomial admits only finitely many z values.
The polynomial in z is separable at the generic point in characteristic
zero. Thus the following time-form calculations apply componentwise,
even if the geometric generic fibre is disconnected.

**Lemma 1 (infinity).** At a place above x=infinity, write
x=tau^(-e), e>=1. If E is the leading x-exponent of H_(0,z) along that
branch, then

    E >= m(1-1/N).                                     (1.2)

**Proof.** A ramified local parameter permits an exact Puiseux expansion
of z with coefficients in k and x-exponents bounded above. At least one
coefficient is outside C; otherwise the left side of (1.1) would have
only C coefficients while its right side has coefficient T. Let lambda
be the largest exponent with a coefficient c outside C, and beta the
finite sum of preceding terms. Then

    z=beta+x^lambda(c+terms of smaller x-exponent).

All coefficients of beta lie in C. Since C is algebraically closed,
c outside C is transcendental over C. Expand the FINITE Laurent polynomial

    H_0(x,beta+x^lambda Z).

Its greatest x-exponent L has a nonzero coefficient polynomial P_L(Z) in
C[Z]. If L>m, substitution would give P_L(c)=0; if L<m, no T x^m term
could occur. Both are impossible. Hence L=m and P_m(c)=T. In particular
P_m is nonconstant and P_m'(c) is nonzero. Differentiating with respect to
z gives E=m-lambda. Monicity makes the coefficient of Z^N exactly
x^(N lambda), so m=L>=N lambda. This proves (1.2). QED.

**Lemma 2 (finite zero, including repeated roots).** Let a_0 be a root
of H_0(0,z) of multiplicity s>=1. At any place with x=0 and z=a_0, write
x=tau^e. If E_0=ord_x H_(0,z) along that branch, then

    E_0 <= m(1-1/s).                                   (1.3)

**Proof.** Monicity places z in k[[tau]], and its constant coefficient
is the constant a_0. Let lambda>0 be the SMALLEST x-exponent whose
coefficient c is outside C. Such a coefficient exists by (1.1). The
preceding finite prefix beta has coefficients in C and beta(0)=a_0.
Thus

    z=beta+x^lambda(c+terms of larger x-exponent).

In H_0(x,beta+x^lambda Z), let L be the SMALLEST x-exponent and P_L its
nonzero coefficient polynomial. Transcendence of c excludes L<m;
the T x^m term excludes L>m. Therefore L=m, P_m(c)=T and P_m'(c)!=0.
Differentiation gives E_0=m-lambda.

The coefficient of Z^s is

    x^(s lambda) * (1/s!) partial_z^s H_0(x,beta).

The second factor is a unit at x=0 because a_0 has multiplicity EXACTLY s
in H_0(0,z). Thus the smallest exponent satisfies m=L<=s lambda.
Consequently lambda>=m/s and E_0<=m(1-1/s), as asserted. QED.

These arguments use the first parameter-dependent coefficient of the FULL
exact generic-fibre equation. They impose no uniform jet cutoff, simple
leading-cluster condition, or termination of the entire Puiseux expansion.
An e-th root of a local unit in characteristic zero permits the displayed
exact choices x=tau^(+/-e).

## 2. A two-ended rational-time criterion

On C(x,z) use the bracket {x,z}=x^h, h>=2, and set

    F=H_0(x,z)/x^m,
    eta=x^(m-h) dx/H_(0,z) on F=T.                     (2.1)

Suppose

    m <= N(h-1),                                      (2.2)
    m >= s(h-1) for EVERY root multiplicity s
                       of H_0(0,z).                   (2.3)

**Theorem B.** Under (2.2)--(2.3), F has no rational mate G with
{F,G}=kappa in C*. If both inequalities are strict, eta is a nonzero
holomorphic differential on each smooth projective geometric generic
component; hence each such component has genus at least one.

### Proof

On a generic F-fibre, differentiating G at fixed F gives the exact identity

    dG=-kappa eta.                                    (2.4)

We examine EVERY place of the smooth complete curve, not just the places
represented by the original affine chart.

At a place above infinity, with x=tau^(-e), Lemma 1 gives

    ord_tau eta
      = e(E-m+h-1)-1
      >= e(h-1-m/N)-1 >= -1.                          (2.5)

At a place over zero, with x=tau^e and limiting root multiplicity s,
Lemma 2 gives

    ord_tau eta
      = e(m-h+1-E_0)-1
      >= e(m/s-h+1)-1 >= -1.                          (2.6)

No finite nonzero x place is omitted. Monicity makes z finite at such a
place. The rational function F is regular on G_m x A1, whose standard
bivector x^h partial_x wedge partial_z is nondegenerate. Its generic
fibre is smooth: a positive-dimensional component of its critical locus
has constant F in characteristic zero, and there are only finitely many
critical components and isolated critical values. The transcendental
value T avoids them. The unit-time form of the nonvanishing Hamiltonian
field is regular there. Formula (2.1) is that form up to sign, so its
apparent poles at H_(0,z)=0 are removable at these points.

Thus eta has only poles of order at most one on the complete curve. It is
nonzero, since x is nonconstant and H_(0,z) is nonzero in the separable
function field. A nonconstant rational function with a pole of order r
has differential with pole order r+1>=2 in characteristic zero. It follows
from (2.4) that G could have no pole anywhere. It would therefore be
constant on the complete curve, contrary to eta!=0. This proves the
no-rational-mate statement.

If the inequalities are strict, the right sides of (2.5)--(2.6) are
strictly greater than -1; the integral orders are consequently >=0.
This gives the holomorphic and positive-genus assertions. QED.

The signs in (2.4) can also be checked directly:
F_z=H_(0,z)/x^m and, on F=T,
G_x-G_z F_x/F_z= -{F,G}/(x^h F_z).

## 3. Application to all positive exponents on a Danielewski surface

A useful general form is

    B_(n,p)=C[x,v,w]/(x^n w-p(v)),
    n>=2, p monic and squarefree of degree d>=2.

It is smooth: away from x=0 the derivative in w is nonzero; at x=0 a
root of p has p'(v)!=0. Its nondegenerate bracket is

    {x,v}=x^n,  {x,w}=p'(v),  {v,w}=n x^(n-1)w.

Let

    F=sum_(j=0)^M b_j(x,v) w^j,  M>=1, deg_v b_j<d,    (3.1)

and suppose b_M has v-degree r<d and v-leading coefficient lambda in C*.
Constant rescaling allows lambda=1. Clearing the DISPLAYED denominator
in the function field gives

    H_0=x^(nM)F
       =sum_(j=0)^M x^(n(M-j)) b_j(x,v) p(v)^j.        (3.2)

This is a polynomial monic in v of degree N=dM+r. Every j<M term has
v-degree at most dM-1, so the highest coefficient cannot cancel. At zero,

    H_0(0,v)=b_M(0,v) p(v)^M.                          (3.3)

Since b_M(0,v) still has degree r and p is squarefree, each root
multiplicity s in (3.3) is at most M+r. With m=nM and h=n,

    nM <= (dM+r)(n-1)                                 (3.4)

always holds for n,d>=2. The finite inequality is satisfied whenever

    M >= (n-1)r.                                      (3.5)

More precisely, (3.5) can be replaced by the sharper directly computable
condition nM>=(n-1)s_max for the actual polynomial (3.3).

**Corollary C.** Under these hypotheses and (3.5), F has no rational
Poisson mate in Frac(B_(n,p)). The criterion with s_max is also sufficient.
This is an all-degree, all-lower-coefficient theorem, not a support search.

Proof: apply Theorem B to (3.2), using the literal function field and
bracket of B_(n,p). QED.

## 4. The exact quadratic endpoint and its removed finite-root guard

For B_a, n=d=2, p(v)=v(v-a). Normal form (0.1) has r=0 or r=1.
The coefficient premise of Corollary C is exactly (0.2) or (0.3), and
M>=r is automatic for M>=1. Therefore Theorem A follows.

In the linear-leading case r=1, N=2M+1, m=2M and s_max<=M+1. Thus

    m/N < 1,
    m/s_max >= 2M/(M+1).

For M>=2 both bounds are strict, giving positive genus. For M=1 and
b_M(0) neither 0 nor -lambda*a, all three roots of (3.3) are simple,
so strictness again holds. The equality case with a repeated root is NOT
lost: eta can have simple poles there, which still excludes a rational
primitive. There is no squarefree-H_0(0,v) hypothesis in Theorem A.

Examples of newly covered displays include

    (v+x+x^D) w^M
      +sum_(j<M) (b_j(x)+c_j(x)v) w^j,  D>=1, M>=1,

with completely arbitrary lower coefficients. For M>=2 the boundary
polynomial already has repeated roots; when b_M(0)=0 one multiplicity
is M+1. The finite-place lemma handles all of them.

This is an explicit finite-place argument, not an assertion that normality
makes x, its reciprocal, or an unknown first integral integral over the
literal target algebra. Polynomiality of the selected F and monicity of
(3.2) are checked hypotheses, not conclusions extracted from a Keller pair.

## 5. Transfer to the original plane, including non-descended mates

The reviewed decoder for a=-4/27 is

    k=1+s^2 t,
    x=s k(3k-2),
    v=k^2(k-1),
    w=t(3k+1)/27.

It embeds K=Frac(B_a) in L=C(s,t), with [L:K]=3, and pulls the surface
bracket back to the plane Jacobian. Its defining equation and all three
brackets are replayed by the companion checker.

For F in Theorem A, let P_0=F composed with this decoder. If any rational
Q_0 in L satisfied J(P_0,Q_0)=kappa, the derivation D=J(P_0,-) on L
would restrict to X_F on K. In characteristic zero derivations commute
with the trace of a finite field extension: extend to a normal closure,
use uniqueness of the extension of a derivation to an algebraic extension,
and sum over embeddings. Consequently

    X_F( Tr_(L/K)(Q_0)/3 ) = kappa,

contradicting Theorem A. This argument never asserts that the trace of a
polynomial is regular; it only needs a RATIONAL mate, already excluded.
It also proves the same no-mate statement after any finite separable
extension of this function field to which the derivation extends.

The two reviewed birational plane charts have the same function field,
so their pulled-back first coordinates likewise have no rational mates.
The surface/decoder and the maps in this section are the actual ones;
no Euler characteristic, missing-prime marking, or source property has
been transferred to a substituted carrier.

## 6. Sharp controls and limitations

### A. Finite equality really can mean a simple pole

On B_a take F=v w. Then H_0=v^2(v-a), m=N-1=2. At x=0,v=0 the
multiplicity is 2. Writing the generic parameter T=-a c^2 gives

    v=c x+c^2 x^2/(2a)+...,
    eta=dx/(3v^2-2av),
    residue_(x=0) eta=-1/(2ac) != 0.

Thus a claim of holomorphicity in the equality case would be false.
The at-most-simple-pole proof remains valid. Similarly F=w has a genuine
simple pole at infinity with residue -1/(2c), where T=c^2.

### B. The finite inequality cannot be removed from the larger family

For n=3 on x^3w=v(v-a), take

    F=v w=v^2(v-a)/x^3,   G=-x/(a v).

Directly {F,G}=1. Here N=m=3 and the root v=0 has multiplicity 2,
so m<s(n-1)=4. The rational parametrization of F=T is

    v=a/(1-T z^3),  x=a z/(1-T z^3),  G=-z/a.

The primitive has its pole at an escaping finite-x place. G is not regular
on the surface: near the retained line x=v=0 with generic w nonzero,
ord(v)=3 ord(x), hence ord(x/v)=-2 ord(x). This is an exact RATIONAL-mate
countercontrol, not a bracket-one pair in the coordinate ring or a plane
Keller counterexample.

### C. Constant leading coefficient is load-bearing

Already for n=2, F=x^2w=v(v-a) has the rational mate

    G=1/(x(2v-a)),  {F,G}=1.

Its highest w-coefficient is x^2, not a nonzero constant. The theorem
therefore cannot be extended to arbitrary leading coefficients by merely
dropping that guard. Again this mate is rational, not regular on B_a.

The M>=1 and infinity guards are also real: {x,v/x^2}=1, while
F=v/x^2 and G=-x give bracket one with H_0=v, N=1,m=h=2, violating (2.2).
These reproduce rational retained-pole behavior rather than a plane
polynomial counterexample.

### D. Actual C3, retained-pole, and finite-jet controls

`docs/control-normalization.md` supplies the actual three-dimensional
polynomial map with Jacobian -2 and its three-point collision. The checker
replays that determinant and all three images. Theorem B uses a smooth
complete CURVE with a nonzero time differential and exhaustive one-variable
places; the two-dimensional generic level surfaces of the C3 map do not
satisfy that contract. It proves no dimension-independent coframe theorem.

The retained-pole model itself has first surface coordinate x (M=0) and
rational mate v/x^2. It is not falsely excluded. Finite common-face norms,
all moments, and fixed-Jacobian-jet controls supply neither an exact rational
mate nor a universal constant-leading-coefficient producer. The proofs here
use the complete equation (1.1) and exact identity (2.4), not those weaker
conditions. No assertion of a new exhaustive replay of every historical
moment/jet script is made.

## 7. Provenance, reproducibility, and remaining task

The initial dossier included the root/research instructions, current PLAN
and strategy, `docs/control-normalization.md`, the rational-deformation
proof and scoped review, the two-chart proof and scoped review, the general
Danielewski construction, the C3 affine-slice proof, and D0/07. The infinity
argument is rederived above rather than treating an unreviewed author
extension as an imported theorem. Its finite-place analogue is also proved
in full. The closest author result is explicitly credited in the contract.
No historical priority or independent proof audit is claimed.

Ordinary authenticated Git was attempted but the execution environment could
not resolve github.com and had no gh binary. Live reads/refreshes and the
commit therefore use the connected GitHub API. The oversized graph returned
empty content through the available contents endpoint; the requested
proof_context invocation and a full dependency/review traversal were NOT
executed. This packet does not promote any graph node on that basis.

Run

    python3 research/autonomous-20260922/danielewski-all-degree-time-obstruction/check_exact.py

The author run used Python 3.13.5 and SymPy 1.14.0 and returned

    PASS: exact charts/decoder, cleared families, equality residues,
          sharp rational countercontrols, mutations, and actual 3D control

Checker SHA-256:
`4f5db5ba72362f9d1f9ef0fdea4d2872ee75122b43edc36641c04e7debe1a334`.
The examples do not prove universal nonexistence; Sections 1--5 do the
mathematical work. The chart checks use independent coordinate Jacobians
rather than only the intrinsic bracket routine. This is author validation,
NOT a fresh independent review.

The open continuation is precise: exclude arbitrary regular pairs with
nonconstant cleared leading coefficients, or prove lawful target descent
into the class above. Neither is established here. Universal A1 integrality,
the Hamiltonian global producer, the directional equality survivor, the
asymmetric degree-six reflection bridge, and unrestricted JC2 remain OPEN.
