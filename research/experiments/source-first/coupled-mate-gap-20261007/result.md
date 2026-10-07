# A polynomial-mate gap in the actual missing-prime degree bound

2026-10-07. Read base: `4800f3e17c01347dbd38102f1acf55aac91345c9`.
Status: AUTHOR-PROOF; independent reconstruction pending. The exact checker is
supporting evidence, not independent review. No shared theorem is promoted.
The unrestricted target remains open in this packet.

## 1. Question, prior evidence and mathematical delta

Fix the actual carrier `R=C[P,Q] subset A subset S=C[x,y]`, with A the full
normalization of R in `L=C(x,y)`, `J(P,Q)=kappa in C*`, and an actual missing
height-one prime E of `Spec A` outside `Spec S`. Write v for its normalized
valuation, e for its NORMAL ramification index, and

    M=max(0,-v(x),-v(y))>0.

Do not assume every missing prime is ramified: e=1 is included. The first
question from the supplied analysis is whether the two lifted Hamiltonian rows
produce an additional local determinant constraint. Section 2 reconstructs
why the determinant-only continuation is automatic, as the older lattice
packet already showed. This is not counted as a new source exclusion.

The new source-forced question is narrower: can equality hold in the reviewed
marked Hamiltonian estimate `e <= M(deg G-2)` when G has a GLOBAL POLYNOMIAL
Keller mate? The answer is no. For each G among P, Q, or a constant target linear
combination with nonconstant residue at E, the argument below gives

    e <= M(deg G-2)-1.                                      (1)

There is a stronger bound retaining an adapted source direction and its
multiplicity; see (8). This excludes the entire equality stratum of the old
numerical estimate, not all missing primes. No realization of an old numerical
profile as a Keller counterexample is asserted. This is a restriction on any
hypothetical realization, not an inverse criterion with an unproved premise.

Evidence read at the frozen base:

- `research/jobs/W16/normalization-exact-j-defect/derivation-boundary-lattice/result.md`:
  the exact paired lattice, determinant identity, and localized countercontrol.
- `research/experiments/source-first/marked-hamiltonian-degree-bound-20261005/result.md`
  and `review.md`: the general degree bound, actual-Keller adapter, and sharp
  non-Keller finite hosts. The review explicitly leaves Keller sharpness open.
- `research/coord-20260922/bb4-r8c-am-reduction-twig/proof.md`, section 3:
  the archived primitive-leading-form/mate-subtraction mechanism in its scoped
  weighted setting. We reprove the elementary ordinary-degree version below;
  none of that packet's row-8c or twig hypotheses is imported.

The ordinary leading-form mechanism is not claimed to be new. The delta here
is its combination with the marked derivative estimate to produce (1) and (8).
The focused repository search found the original bound and its review; no
literature-wide novelty claim is made.

## 2. Screen of the proposed coupled determinant

In a completed generic chart with uniformizer t and separating residue
parameter z, put

    T=[[P_t,P_z],[Q_t,Q_z]], Delta=det T,
    B=[[D_P x,D_Q x],[D_P y,D_Q y]].

The inverse-function rule gives exactly

    B=[[x_t,x_z],[y_t,y_z]] T^(-1),
    det B=(x_t*y_z-x_z*y_t)/Delta.                        (2)

Thus `det B=kappa^(-1)` is precisely the original volume identity. Merely
rewriting it tropically, or differentiating that identity with the commuting
fields, is not a second independent local constraint. Combining its
consequences with genuinely global polynomial membership remains legitimate;
(2) does not refute that stronger possibility.

Here is an all-parameter control with BOTH source coordinates having poles,
all four B entries nonzero, and arbitrarily deep cancellation. For integers
e>=1 and r>=2, set in `C(t,z)`

    x=t^(-1), y=t^(-r)+t^(e+1)z,
    P=t^e+z, Q=z,
    D_P=(1/e)t^(1-e) partial_t, D_Q=partial_z-D_P.

Then `dx wedge dy=-t^(e-1)dt wedge dz` and `J_xy(P,Q)=-e`. With

    a=-(1/e)t^(-e-1),
    c=-(r/e)t^(-r-e)+((e+1)/e)zt,

we obtain

    B=[[a,-a],[c,t^(e+1)-c]], det B=-1/e,
    v(B)=[[-e-1,-e-1],[-r-e,-r-e]].

Both determinant products have valuation `-r-2e-1<0`, but their difference
is the displayed constant. The commuting derivations preserve the exact
identity under every further differentiation. The local finite normalization
is `C[t,z]` over `C[t^e+z,z]`; t=0 is an index-e prime.

The failed source adapter is explicit. In x,y,

    Q=x^(e+1)(y-x^r), P=x^(-e)+Q,
    D_P x=-x^(e+1)/e,
    D_P y=((e+1)/e)x^e y-((r+e+1)/e)x^(r+e),
    D_Q y=x^(-e-1)-D_P y.

Three entries are source polynomials; the fourth and P are not. This is NOT
a polynomial Keller pair on the whole plane and does NOT refute a theorem
using all four polynomial entries. It only makes the already-known local
cancellation failure explicit in the valuation matrix proposed by the analysis.

## 3. Global input: a nonlinear Keller component has a proper-power top

LEMMA. If `G,H in C[X,Y]`, `J(G,H) in C*`, and `d=deg G>=2`, the highest
ordinary homogeneous form G_d is a scalar times a proper power. In particular
each of its linear factors over C has multiplicity at least two.

Proof. Suppose instead that the gcd of the multiplicities of the irreducible
factors of G_d is one. Among all polynomial mates of this FIXED G choose H of
minimal total degree n. This set is nonempty by hypothesis, and n>=1.
Since d+n-2>0, the highest Jacobian equation is `J(G_d,H_n)=0`.
Homogeneity and Euler's formula give

    H_n^d = c G_d^n, c in C*.                            (3)

For completeness, both partial derivatives of the rational function
`H_n^d/G_d^n` vanish: the numerator of its X-logarithmic derivative is
`d G_d (H_n)_X-n H_n (G_d)_X = -Y J(G_d,H_n)`, and the Y version is
`X J(G_d,H_n)`. In characteristic zero the rational function is constant.

If the G_d factor multiplicities are a_i, (3) implies `d | n a_i` for all i.
Their gcd is one, so d divides n, and unique factorization yields
`H_n=c' G_d^(n/d)`. Consequently

    H'=H-c' G^(n/d)

is a polynomial mate of the same G with degree strictly less than n. Its
Jacobian with G is unchanged and nonzero, so it cannot be constant. This
contradicts minimality. QED.

This is the precise extra use of the mate: a finite-degree polynomial H exists
on the same whole source, and subtraction preserves its CONSTANT Jacobian
with G. A nonsingular G alone does not supply H. Formal or localized mates
need not have an ordinary polynomial degree to minimize. No general degree
comparability of arbitrary Keller pairs has been assumed or proved.

## 4. The pole direction is a constant source direction

First work in the slightly more general setting of a divisorial valuation of
`C(x,y)` with

    dx wedge dy=t^k sigma dt wedge dz, sigma a unit, k>=0,
    M=max(0,-v(x),-v(y))>0.                              (4)

Assume G is a polynomial, regular at the divisor with nonconstant residue,
and has a polynomial Keller mate H. For an actual missing Keller prime,
`k=e-1`; the reviewed adapter proves (4) with no assumption e>1.

A CONSTANT invertible linear source change yields coordinates X,Y with

    v(X)=-M, v(Y)=-n, n<M.                              (5)

Indeed, if the orders already differ, choose the more polar coordinate as X.
Otherwise write `x=a(z)t^(-M)+...`, `y=b(z)t^(-M)+...`. The coefficient of
`t^(-2M-1)dt wedge dz` in the volume is `-M(a b'-a' b)`. It must vanish
because k>=0. Thus `(b/a)'=0` in the residue function field. The constants of
this separating derivation are C, so `b/a=c in C`. Taking `Y=y-cx` strictly
raises its valuation. This is a genuine linear automorphism of S, not a
rational/formal source replacement. It preserves M, ordinary degrees, and the
volume order. The integer n may be zero or negative; it is not assumed to be
a pole order of a polar coordinate.

Let d=deg G. In the X,Y coordinates, the coefficient of X^d in G_d is zero.
Otherwise that monomial is the unique term of valuation -Md: every Y factor
increases valuation since n<M, and every lower-degree term also has larger
valuation. This would contradict v(G)=0. Hence `Y | G_d`. Let r be its exact
multiplicity. The lemma in section 3 gives

    r>=2.                                              (6)

The old degree bound already rules out d<=2 in the setting (4), so using the
lemma for d>=2 introduces no missing low-degree case.

## 5. Multiplicity-sensitive derivative bound

The Hamiltonian field in the X,Y coordinates is
`H_G=G_Y partial_X-G_X partial_Y`. The chart expression from (4) is, up to
the nonzero constant from the linear change,

    H_G=t^(-k) sigma^(-1)(G_z partial_t-G_t partial_z).

Here G_z is a unit, while G_t is regular. The leading normal derivative of
`X=a(z)t^(-M)+...` has order -M-1 and nonzero coefficient -Ma. The competing
tangential contribution has strictly greater order. Therefore, exactly as
in the reviewed bound,

    v(G_Y)=-M-k-1.                                     (7)

Now retain the factor multiplicity (6), instead of bounding every monomial
using M alone. In `(G_d)_Y` the possible monomials are `X^(d-j)Y^(j-1)` with
j>=r. Because n<M, their maximal weighted pole bound is
`M(d-r)+n(r-1)`. Every term from lower homogeneous parts of G has derivative
degree at most d-2 and pole bound at most M(d-2). Cancellations can only
increase valuation, so

    v(G_Y) >= -max{M(d-r)+n(r-1), M(d-2)}.

Combining with (7) proves

    k+1 <= M(d-2)-min{M,(r-1)(M-n)}.                    (8)

The subtracted quantity is a positive integer. Thus

    k+1 <= M(d-2)-1.

For the ACTUAL Keller prime substitute k+1=e to obtain (1). More particularly,
when n<=0, or when `(r-1)(M-n)>=M`, we obtain `e<=M(d-3)`.
The bound applies to each varying output, and to each varying constant target
linear combination, using its own degree and root multiplicity in the SAME
adapted X,Y coordinates. Any such combination has a complementary polynomial
mate. This proof does not require the original individual residues both to vary.

Before: the previous numerical bound allowed every equality profile
`e=M(d-2)>0`. After: no actual missing Keller prime with a varying output can
have that profile; (8) removes a larger strip when its multiplicity data are
known. This is a strict refinement of that bound, not a claim that the removed
profiles had already survived every other theorem in the repository.

## 6. Sharp controls and the exact hypothesis consumed

The prior whole-plane family

    G=x^a+x^(2a)y, x=t^(-1), y=t^(2a)z-t^a

has G=z, M=1, d=2a+1 and k=2a-2, so `k+1=M(d-2)` for every a>=1. Its top
form is `x^(2a)y`, with a simple y factor. Section 3 proves that this G has
NO polynomial Keller mate whatsoever, not just that the previously chosen
mate candidate y has nonconstant Jacobian. This explains precisely why the
general bound's sharpness does not survive the Keller conjunction.

For a>=2 the cited earlier packet and audit establish the full finite
normalization. For that chosen finite map `(G,y)` its ACTUAL missing index
is a, not 2a-1:

    J(G,y)=a x^(a-1)(1+2x^a y),
    v(J(G,y))=1-a, e_map=k+1+v(J)=a.

Never substitute k+1 for this non-Keller index. Our checker also uses a=1
as an elementary algebraic control; it does not extend the earlier audited
finite-free-algebra proof to an unreviewed parameter by assertion.
At a=1, G=x+x^2 y is itself nonsingular, since

    (1-2xy)G_x+4y^2 G_y=1.

Thus even unimodularity of a single gradient row is not the missing input.
The second GLOBAL polynomial with constant Jacobian is essential.

Genuine unrestricted-degree sanity controls are
`P=x+y^m`, `Q=y+(x+y^m)^ell`, m,ell>=2. Their tops are proper powers and
the mate subtraction `Q-P^ell=y` is valid. They do not refute the lemma.
The inverse is `y=Q-P^ell`, `x=P-(Q-P^ell)^m`; both compositions are
polynomial identities for every such m,ell. There are no actual missing
primes to test (1) on in these automorphisms; we do not treat this vacuous
case as experimental proof of the missing-prime theorem.

## 7. Execution, review and first remaining gap

Run `python3 check.py` in this directory. `check.log` records the actual run,
Python/SymPy versions and SHA-256 of the executed source. All arithmetic is
exact over Q and its rational function fields. No source polynomial in a
positive theorem is localized; rational controls are explicitly identified.

The checker reconstructs the local inverse matrix and bracket, verifies the
four inverse identities on two-shear samples, checks sharp non-Keller chart
orders and their Jacobian defect, tests one no-mate control by an independent
coefficient-equation linear system through degree 6, and checks (8)'s support
arithmetic on a finite grid including n<0. The negative no-mate test is a
bounded regression oracle only; the proof in section 3 covers all degrees.
Likewise the all-parameter determinant and support assertions are proved above,
not inferred from the sampled parameter ranges. Mutating away the mate, all
four polynomial entries, or constant Jacobian is detected by the controls.

What remains is NOT another request to prove finite transport or determinant
cancellation impossible. The surviving region in (8) still permits positive e;
no argument here eliminates it, makes either derivation preserve A, or supplies
four polynomial inverse identities for the original map. In particular the
proper-power residual is not itself contradictory: shear automorphisms already
have it. No further root removal, degree descent or infinite cascade is assumed.

Concrete continuation condition: a new relation from the same polynomial mate
must constrain the lower homogeneous terms or adapted multiplicities enough
to remove a profile still admitted by (8). Reiterating (7), differentiating
(2) alone, or observing proper-power tops again supplies no such gain. First
independently reconstruct sections 3--5 before relying on (8) downstream.
