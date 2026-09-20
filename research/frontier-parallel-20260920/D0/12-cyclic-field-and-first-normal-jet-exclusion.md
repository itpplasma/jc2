# D0-12: the cyclic field contains no plane coordinate; first-normal-jet exclusions

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, assigned D0 continuation.
Novelty: INDEPENDENT-REDERIVATION / NOVELTY-UNRESOLVED for the source adapter.
The injectivity-on-one-line theorem is CLASSICAL-IMPORTED, not our result.
No unrestricted JC2 proof or polynomial Keller counterexample is asserted.

## Checkpoint and contract

Initial live main: 1301534c0c05c21ef4069a14b618a2baed319dfa.
Pre-write main: a33366bfbadf4702cc4ad25a535e3544552613f8.
Comparisons from the previous continuation's 7d94bfdceac039dd85b029c986a94c402009bbec
and the initial head were read. They add other-lane packets/reviews and shared
PLAN/graph/ledger updates, but do not change D0/04 or D0/11. The current PLAN
was reread. Its new E finite-affine-symmetry consumer is not assumed here:
the finite FIELD symmetry used below is explicitly NOT regular on the source.
D0/11 was read, as was the previous high-multiplicity construction D0/09.
Only the assigned D0 directory is written.

CLAIM: remove whole arbitrary-support source families, not another transverse
degree cap. First prove that the fixed decoder field contains no polynomial
coordinate of A2. Then prove a source-exact first-normal-jet criterion excluding
arbitrary ORIGINAL polynomial mates, including mates not descending from R_n.

SOURCE, for every integer n>=2:

    D=1+x^n y, u=x^n, q=xD,
    r=sum_(j=1)^n binom(n,j)x^(n(j-1))y^j,
    K=C(q,D^n) subset C(x,y),
    R_n=C[u,q,r]/(q^n-u-u^2r) subset C[x,y].

The embedding and unique normal form F=sum_(i=0)^(n-1) q^i A_i(u,r) are
D0/04's AUTHOR-PROOF adapter. For the main no-coordinate argument only the
explicit field inclusion and substitutions above are needed; the full
intersection theorem is not a premise.

CONSUMER: narrow D0_PSEUDOPLANE_BRACKET_ONE / POISSON_COUNTEREXAMPLE by
excluding every character-homogeneous first coordinate, arbitrary invariant
nonlinear coordinates in C[u,r], and the larger first-jet family below.
No arbitrary-plane-to-R_n coverage is claimed. A0/B0/C0/E are not closed.

## 1. A field obstruction independent of every coefficient/support bound

THEOREM NC. No nonconstant element of C[x,y] intersect K is a polynomial
coordinate of C[x,y]. Here 'coordinate' means a polynomial P for which there
exists a polynomial T with C[x,y]=C[P,T].

Proof. Choose epsilon^n=1, epsilon!=1. There is an order-finite automorphism
sigma of the ACTUAL field C(x,y), defined by

    sigma(x)=epsilon^(-1)x,
    sigma(y)=epsilon y+(epsilon-1)/x^n.

Indeed sigma(D)=epsilon D, sigma(q)=q and sigma(D^n)=D^n. Its inverse is the
same formula with epsilon replaced by epsilon^(-1). Thus sigma fixes K.
This is a rational automorphism, not a polynomial source change: its second
coordinate has a genuine pole along x=0.

Suppose P belongs to C[x,y] intersect K and is a coordinate, and put
k=C(P). Then C(x,y)=k(T), with x,y in k[T]. The polynomial x in k[T] is
nonconstant: if x belonged to k, sigma would fix x, contradicting
sigma(x)=epsilon^(-1)x and x!=0.

On the projective k-line with coordinate T, the nonconstant polynomial x has
exactly one pole place, infinity. The equality sigma(x)=epsilon^(-1)x shows
that sigma preserves that place. Hence sigma preserves k[T], the ring of
rational functions whose poles are supported at infinity. In particular
sigma(y) lies in k[T]. But the displayed formula for sigma(y) would then give

    1/x^n = (sigma(y)-epsilon y)/(epsilon-1) in k[T],

impossible for nonconstant x in the one-variable polynomial ring k[T].
This contradiction proves NC. No assumption on a hypothetical mate is used.

This argument also explains the scope of the new PLAN symmetry consumer:
fixing K by a finite rational field symmetry does not make that symmetry an
automorphism of the generic AFFINE fibre of a function in K. Polynomial
coordinates would force preservation of that affine fibre and expose the
pole; arbitrary high-genus affine fibres need not do so.

## 2. Imported theorem, verified at the actual source and field

J. Gwozdziewicz, 'Injectivity on one line', arXiv:alg-geom/9305008v1,
19 May 1993, Theorem 1.1, p. 1; proof on p. 2.
Primary URL: https://arxiv.org/pdf/alg-geom/9305008

The theorem says: over an algebraically closed characteristic-zero field, a
polynomial map of the plane with constant nonzero Jacobian is a polynomial
automorphism if its restriction to one affine line is injective.

Read depth in this continuation: both pages' parsed text and rendered PDF
pages, including the exact theorem and its proof inputs, were inspected.
Our instance uses C, an actual globally polynomial pair, and the literal
source line x=0. Neither a rational pair, an abstract boundary curve, nor an
injective finite jet is substituted for these hypotheses. No new proof of
this classical result or novelty credit for it is claimed.

Proposed literature registry addition, confined here because shared records
are outside write scope: GWO93-LINE, primary-text checked at Theorem 1.1.
The repository code search for 'Injectivity' returned no matches, which is NOT
proof that a prior bibliographic record is absent; coordinator should merge
with any existing Gwozdziewicz/source-line entry rather than duplicate it.

## 3. Exact native first-normal-jet theorem

For F=sum_(i=0)^(n-1) q^i A_i(u,r), set

    f_0(t)=A_0(0,t),  f_1(t)=A_1(0,t).

There are no bounds on the u- or r-degrees, or on the remaining A_i.
Directly in the ORIGINAL polynomial ring,

    F(phi_n(x,y)) = f_0(ny)+x f_1(ny) modulo (x^2).       (1)

This follows because u is divisible by x^2, q=x modulo x^2, and r=ny
modulo x^2, also for n=2. This is a polynomial congruence, not a formal
coordinate substitution or a putative complete Keller identity.

THEOREM J1. If any of the following holds, F(phi_n) has no polynomial mate
Q in C[x,y] with J(F(phi_n),Q) in C*:

    (a) f_1=0;
    (b) deg f_0 <= 1, including constant/zero f_0;
    (c) f_0' divides f_1 in C[t], with f_0' nonzero.

Proof. Write P=F(phi_n), J(P,Q)=kappa!=0 and restrict the FULL identity to
x=0. Formula (1) gives

    f_1(ny) Q_y(0,y)-n f_0'(ny) Q_x(0,y)=kappa.          (2)

In case (a), both factors f_0'(ny) and Q_x(0,y) are units in C[y], hence
f_0 is affine linear with nonzero slope. The map y -> (P(0,y),Q(0,y)) is
then injective because its first coordinate is affine linear.

In case (b), if f_0 has degree one the same injectivity is immediate. If it
is constant, (2) makes f_1(ny) and Q_y(0,y) nonzero constants. The second
coordinate of the line restriction is affine linear, so it is injective.

In case (c), (2) is divisible by f_0'(ny), forcing f_0' to be a nonzero
constant, and reducing to case (b).

In every case Gwozdziewicz's theorem makes (P,Q) a polynomial automorphism.
In particular P would be a coordinate, contradicting NC. This proves J1.
Scaling P or the Jacobian by a nonzero constant changes none of the arguments.
No polynomiality of a field trace, and no descended-mate assumption, occurs.

A separate immediate test is gcd(f_0',f_1)=1, which is necessary by (2).
It is NOT sufficient for a mate. In particular a unit f_1 with nonlinear
f_0 survives this gcd test and is not excluded just by J1.

## 4. All-support cyclic-character exclusion

COROLLARY CH. For every 0<=i<n and every A(u,r) in C[u,r],

    F=q^i A(u,r)

has no arbitrary original polynomial mate after native substitution. Constants
can be added without changing this conclusion. All polynomial degrees in
u and r are unrestricted.

For i=0, f_1=0. For i=1, f_0=0. For i>=2, both first-jet components vanish,
so already dP vanishes along x=0. Apply J1 or the critical-line identity.

Thus, in particular, EVERY F in C[u,r] is excluded, even with arbitrary
nonlinear transverse dependence u^j r^k. This supersedes the polynomial-mate
scope of the scalar affine-r family in D0/09, while it does not replace that
packet's stronger rational-mate statements on its smaller families.

The finite polynomial symmetry tau(q)=epsilon q, tau(u)=u, tau(r)=r is
DIFFERENT from sigma in section 1: tau lifts to x->epsilon x,y->y. It scales
the bracket by epsilon^(-1), rather than preserving it. If an invariant F
had a surface mate G, projection to the q-character 1 would give a mate
q A_1(u,r). This alternate explanation agrees with CH but is not needed
for arbitrary original mates. Do not confuse these two cyclic actions.

The exclusions remain valid after any genuine polynomial source automorphism:
a mate can be pulled back by its polynomial inverse and the Jacobian scales
by a nonzero constant. No rational source change is included in that claim.

## 5. Boundary restrictions every remaining construction must satisfy

For a putative pair F,G in R_n with bracket kappa!=0 define f_0,f_1 and
similarly g_0,g_1. The source-exact boundary equation is

    f_1 g_0'-f_0' g_1=kappa.                            (3)

Every nonzero constant linear combination aF+bG is again a component of a
regular constant-bracket pair after a suitable invertible linear target
change. Applying J1 to all those combinations gives NECESSARY conditions:

- every nonzero a f_0+b g_0 has degree at least two;
- a f_1+b g_1 is not identically zero for every (a,b)!=(0,0);
- gcd(a f_0'+b g_0', a f_1+b g_1)=1.

The image curve parametrized by (f_0(t),g_0(t)) must be noninjective.
Otherwise the ORIGINAL native pair is injective on x=0 and hence an
automorphism, contradicting the decoder's exact collision. This is an
actual one-line condition, not a claim that every immersed polynomial
curve is embedded.

Exact surviving boundary control:

    f_0=t^2, g_0=t^3-t, f_1=-1, g_1=-3t/2.

Then (3) is identically one. Every nonzero constant combination of f_0,g_0
has degree two or three, and f_1,g_1 are linearly independent. The boundary
map has the exact collision t=1 and t=-1, with independent tangent vectors
(2,2) and (-2,2), and has no vanishing derivative. This is NOT a surface or
plane Keller pair: it only passes the first-normal-jet tests. It is the
starting point for the materially changed nonlinear constructor.

## 6. Scope, controls and finite Luna obligations

Theorems NC and J1 use the original x,y throughout. They do not prove that
the remaining mixed-character functions have no mates. They do not assert
rational-mate impossibility: the original decoder has genuine rational
mates with poles, and Gwozdziewicz's hypothesis would fail for them.
No red A0/B0/C0/E parent is removed. The whole character-homogeneous family
and all J1 boundary strata are removed from the sufficient R_n producer.

Finite fresh-review tasks:
1. Verify sigma, its inverse, fixed field inclusion and its genuine x=0 pole.
2. Rebuild NC using the unique pole place of a polynomial in one variable;
   explicitly check why x is nonconstant over C(P).
3. Verify (1) for n=2 and arbitrary n, then derive (2) from the ORIGINAL
   Jacobian, with the factor n retained and Q unrestricted.
4. Check GWO93-LINE's field, polynomiality and actual-line hypotheses; do not
   replace it by the unproved general JC conclusion.
5. Check all scalar and degree-zero cases in J1/CH; replay the nodal control
   and the necessary pencil conditions without inferring sufficiency.
6. Compare with existing repository source-line/symmetry lemmas; retain only
   the new source adapter and correct scope, not duplicate novelty credit.

Executed: live GitHub reads/comparisons, primary-text and rendered-PDF source
inspection, and the written proofs. NOT executed: CAS, repository gate,
Lean, independent Luna or cross-model review. This file is a mathematical
candidate for review, not a fabricated computation or promotion receipt.
