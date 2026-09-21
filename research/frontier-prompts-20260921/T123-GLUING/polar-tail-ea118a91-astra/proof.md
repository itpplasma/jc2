# Arbitrary Puiseux depth with minimal source polar loss, and a cap-index cutoff

21 September 2026. AUTHOR-PROOF / independent review PENDING.
Initial research pin: ea118a912e1cfb950374ce3def51fba4cc0391b9.
Publication status is recorded separately; presence of this file is not review.

## EXACT TARGET

Test the proposed local implication that the actual inverse-line polar loss
must grow with the number of characteristic levels, the target-branch Milnor
number, or the order of the cyclic normalization singularity. Refute it by
actual finite analytic germs, not permutation records. Then prove a positive
same-prime cap bound for those germs and compose it into the existing T123
whole-Seifert cap consumer.

The main assertions below are (R), an explicit finite-map construction with
an arbitrary convergent critical-image tail, and (C), a cutoff on the ACTUAL
quotient order when that germ also supplies the ACTUAL cap equation. Together
they show why a local polar-complexity bound cannot close the universal node,
while removing all unbounded tail escape in one explicit multi-Puiseux class.
No universal membership theorem for that class is asserted.

## FIRST UNSUPPORTED BRIDGE

The previous PL identity is valid for any branch type, but it does not imply
that its source-line Milnor number increases with the complexity of the
TARGET branch. The constructions below have a node as source inverse line,
even when the target has arbitrarily many Puiseux pairs and the surface has
arbitrarily large cyclic quotient order. This is a genuine failure of the
suggested local bridge, not a failure of PL.

The positive consumer still requires the same finite normalization, the
identification of its local quotient order H with its finite-tail determinant,
and the actual transported cap equation. These are not supplied by a chosen
sphere filling. They remain the separately owned endpoint/collar inputs.

## 1. Explicit finite-map theorem with arbitrary higher tail

Let n >= 2, ell >= 2, eta >= 1 be integers, with n NOT dividing ell.
Put D=(n-1)ell. These assumptions imply D>n. Let

    g(t)=sum_{d>=D} c_d t^d

be any convergent power series with c_D != 0. Define

    B_j(d)=n^j binom(d/n,j)=1/j! prod_{i=0}^{j-1}(d-ni),
    P(s,t)=t^n+n s^eta t,
    Q(s,t)=sum_{d>=D} c_d sum_{j=0}^{ell}
                  B_j(d) s^(eta j) t^(d-(n-1)j).          (1)

An empty product is one. Every exponent of t is nonnegative, since
D >= (n-1)j for j <= ell. The inner coefficient B_j(d) is a polynomial
in d of fixed degree j. Termwise differentiation of a convergent series
therefore proves convergence on a smaller polydisc. A polynomial g gives
polynomial P,Q. The conclusion is nevertheless about the finite GERMS;
global finiteness and global etaleness are not asserted.

**Theorem R.** The germ Phi=(P,Q):(C^2,0)->(C^2,0) is finite, with

    N = eta n ell,        e = eta(ell+1),
    Jac(P,Q)=s^(e-1) U(t),       U(0) != 0.               (2)

Its unique reduced critical branch is M={s=0}, its critical image is
parametrized by (t^n,g(t)), and the degree of M to the normalization of
that reduced image is

    f = gcd(n, {d : c_d != 0}).                           (3)

The inverse image of the transverse target line P=0 is reduced and has

    mu_line=(eta-1)n+1.                                  (4)

This value is unchanged for a generic target line P+lambda Q=0.

### 1.1 Exact Jacobian, including the unit and the excluded resonance

For one summand Q_d in (1), direct differentiation and

    (j+1)B_{j+1}(d)=(d-nj)B_j(d)

cancel all terms except the last one. Thus

    Jac(P,Q_d)=K_d s^(eta(ell+1)-1) t^(d-D),
    K_d=(n eta/ell!) prod_{j=0}^{ell}(d-nj).              (5)

Consequently U(t)=sum c_d K_d t^(d-D). The number D is divisible by n
exactly when ell is divisible by n. Our hypothesis makes every factor
of K_D nonzero, so U(0)=c_D K_D != 0. Shrink the germ to avoid its other
zeros. No additional local critical branch has been deleted artificially.

The omitted resonance is essential: when n divides ell and g=t^D,
Q=P^(D/n), the Jacobian vanishes identically, and the map is not finite.

### 1.2 Finiteness and exact local degree by intersection

Write P=t C with C=t^(n-1)+n s^eta. Both factors are reduced and they
have no common component. On t=0, Q has leading term

    c_D B_ell(D) s^(eta ell),

with nonzero coefficient. Hence I(t,Q)=eta ell.

On C=0 away from t=0 one has s^eta=-t^(n-1)/n, and hence

    Q|_C = sum_{d>=D} c_d S_d t^d,
    S_d=sum_{j=0}^{ell}(-1)^j binom(d/n,j)
       =(-1)^ell binom(d/n-1,ell).                       (6)

Again S_D != 0 because D/n is not an integer. This equality extends
on every normalization branch of C. Therefore

    I(C,Q)=D I(C,t)=eta D.

The additivity is valid even when C has several branches; each is counted
with its actual parametrization multiplicity. Thus

    I(P,Q)=eta ell+eta D=eta n ell.

In particular (P,Q) has finite colength and defines a finite germ. Its
source and target are smooth surfaces; the two parameters form a regular
sequence, so the finite local degree is this colength. This proves N.
The transverse normal ramification index is e by the exact Jacobian (5).

### 1.3 Normalization degree, without keeping a stale f under degeneration

For t != 0, equal first coordinates mean t'=zeta t, zeta^n=1. The identity
g(zeta t)=g(t) holds identically exactly when zeta^d=1 for every nonzero
coefficient. Otherwise its first nonzero Taylor coefficient shows that
it has no nonzero solutions in a sufficiently small punctured disc.
There are only n possibilities for zeta. Thus the generic identifying
group has order f in (3), and the primitive parameter is z=t^f.
This proves (3) for the same actual map, not for its leading truncation.

### 1.4 Source inverse-line Milnor number

The target line with equation P=0 is transverse to the critical image:
its orders along the critical normalization are n/f and D/f with D>n.
The source curve P=t(t^(n-1)+n s^eta)=0 is reduced. Its Jacobian ideal is

    (s^(eta-1)t, t^(n-1)+s^eta).

Intersection additivity gives

    mu(P)=(eta-1) I(s,t^(n-1)+s^eta)
                         +I(t,t^(n-1)+s^eta)
         =(eta-1)(n-1)+eta=(eta-1)n+1.                  (7)

When eta=1, the first generator is t and the same calculation gives one.
All intersections in (7) are at the origin; they do not count other
critical points of a polynomial representative.

For generic P+lambda Q the same value follows directly with positive
weights wt(s)=n-1, wt(t)=eta. P has weight n eta, while every term of Q
has weight at least D eta>n eta. The two initial partial derivatives of
P have an isolated common zero, as their displayed ideal shows. They
form a regular sequence. The associated-graded Koszul calculation (or
successive division in increasing weight) then preserves their colength
under these strictly higher-weight perturbations. No generic-target
Milnor number is replaced by the target branch's Milnor number.
This completes the proof of R.

## 2. A genuine cyclic quotient pair, not an abstract filling order

Take H=f from (3), and assume gcd(eta,H)=1. Then H divides n and D,
hence also ell because gcd(H,n-1)=1. Write

    n=Hm, ell=Hk,       m>=2, k>=1, m NOT dividing k.    (8)

The action of mu_H on the smooth source is

    (s,t) -> (zeta s, zeta^(-eta)t).                     (9)

It is free off zero. P is invariant, since H|n. Each monomial of Q is
invariant: its character exponent is eta(nj-d), divisible by H because
H divides n and each d in the support of g. Thus Phi descends to a finite
normal germ

    pi:Y=(C^2,0)/mu_H -> (C^2,0).

Finiteness also follows algebraically: the source local algebra upstairs
is finite over the target, and its invariant subalgebra is a finite
submodule. The quotient q:C^2->Y has degree H and is unramified in
codimension one. Its restriction to the critical axis has degree H.
The missing curve downstairs is smooth, with coordinate z=t^H, and maps
with normalized degree ONE to the discriminant.

All degrees and losses are therefore actual:

    n_local = N/H = eta H m k,
    e       = eta(Hk+1),
    r       = n_local-e = eta[Hk(m-1)-1],
    kappa   = (mu_line+H-1)/H = m(eta-1)+1.              (10)

The last equality also verifies the predecessor's PL defect identity
r=(m-1)(e-1)-kappa exactly. No flatness over the singular intermediate
surface is assumed. For H=1 this is the smooth-source case.

## 3. Arbitrarily many characteristic levels with kappa=1

Set eta=1. Then the quotient is 1/H(1,-1), the source inverse line is
a node (mu_line=1), and kappa=1 for EVERY H. This is the smallest possible
positive kappa for H>1 in PL. It can coexist with arbitrary Puiseux depth.

More explicitly, for any integer r0>=2 set

    m=2^r0, k=2^(r0-1),
    b_1=(Hm-1)k,
    b_j=b_(j-1)+2^(r0-j),       2<=j<=r0,
    G(z)=z^b_1+...+z^b_r0,       g(t)=G(t^H).             (11)

These exponents strictly increase. Their successive gcds with m are

    2^r0, 2^(r0-1), 2^(r0-2), ..., 1.

Hence (z^m,G(z)) is primitive and has exactly r0 characteristic levels.
The original f is H, not one; the DOWNSTAIRS normalized degree is one.
Theorem R and (10) provide actual finite germs for every r0,H, with
mu_line=kappa=1. Arbitrarily large odd multiples may replace the indicated
increments, preserving the gcd drops and increasing the characteristic
exponents without changing N,e or kappa at fixed n,ell,H.

For a particularly transparent depth-two family, m=4,k=2 gives

    B_H : (z^4, z^(8H-2)+c z^(8H-1)),       c != 0,
    n_local=8H,       e=2H+1,        r=6H-1,
    mu_line=kappa=1.                                    (12)

The actual quotient order H is unbounded. Thus there is no local lower
bound on kappa tending to infinity with H, target Milnor number, or the
number of characteristic levels. This statement is refuted by actual
finite holomorphic quotient pairs satisfying normalized degree one and
e>H, not by freely selected values in an Euler equation.

At c=0 in (12), the degree of the upstairs critical-curve map becomes 2H;
the degree downstairs becomes two. Keeping f0=1 after this specialization
would be an invalid control. The checker includes this mutation.

## 4. What remains true when the ACTUAL cap equation is added

Now assume a germ in Section 2 is supplied by an actual missing prime,
and the order H is its actual finite-tail determinant. Let A>=1 be the
intersection of its actual filling meridian with the regular fibre and
let L=p+q be the sum of the coprime infinity normalization degrees. The
same-prime canonical equation of actual-gluing/04--05 is

    e A = H L - 1.                                      (13)

Here e=eta(Hk+1). This is an ADDITIONAL actual-source input. We never
obtain it by assigning a longitude to the local model.

**Theorem C (no unbounded tail escape for this class).** Equations (8),
(10), and (13) imply

    Hk+1 divides L+k,
    L = (Hk+1)u-k for a positive integer u,
    (H-1)k+1 <= L.                                      (14)

For H>=2 in particular,

    H <= 1+floor((L-1)/k) <= L,
    k <= L-1,                 e <= L^2-1.               (15)

For an empty tail H=1, directly e A=L-1 and e<=L-1.

Proof. The integer Hk+1 divides HL-1 by (13). Multiply by k and
subtract L(Hk+1): it then divides -(L+k). Since L+k>0, its positive
quotient u is at least one. This proves (14), and all bounds follow.
No finite search or target one-Puiseux-pair assumption is used. QED.

Equivalently the full scalar compatibility is

    eta A = Hu-1,       L=(Hk+1)u-k.                    (16)

This is sufficient for the SCALAR equation when the displayed positive
integers exist, but is not sufficient to realize the local germ in a
polynomial Keller source or to construct the transported meridian.

Thus every H> L and every (H-1)k+1>L record in this explicit multi-Puiseux
class is excluded by actual-cap applicability. The infinite high-index
residual is removed, not just enumerated to a larger cutoff.

### 4.1 A control that even the scalar cap equation does not force polar growth

For eta=1 choose any H>=2, A=H-1 and L=k(H-1)+1. Then u=1 in (16),
so (13) holds exactly while kappa remains one and the arbitrary-depth
construction (11) still applies. Also H<e, gcd(H,e)=1, A<=L-1, and the
cyclic character equals -e modulo H.

These are actual LOCAL quotient germs together with compatible scalar
cap numbers. They are NOT actual global cap collars or a Keller source.
In type 1/H(1,-1), the actual resolution is the chain of H-1 (-2)-curves:
its negative continued fraction H/(H-1)=[2,...,2] and its determinant is H.
One explicit toric verification uses the lattice
Z^2+(1/H)(1,-1)Z and rays (i/H,(H-i)/H), i=0,...,H.
Adjacent cones have lattice determinant one and adjacent rays satisfy
v_(i-1)+v_(i+1)=2v_i, giving self-intersection -2. The critical coordinate
axis meets an endpoint transversely. The complementary minor is H-1=A.
Thus this control does not falsify endpoint quotient/continuant identities.
It exposes the remaining GLOBAL gluing/source condition.

As an optional numerical budget check, in (12) the semigroup is
<4,8H-2,16H-3>, with conductor 24H-8 and delta 12H-4. This follows by
using (G(z))^2-(z^4)^(4H-1), whose first order is 16H-3; the Apéry
representatives modulo four are {0,8H-2,16H-3,24H-5}. Indeed, with
x=z^4, y=G(z), w=y^2-x^(4H-1), the four elements 1,y,w,yw are a
C[[x]]-basis of C[[x,y]]: they are a triangular change of the monic
Weierstrass basis 1,y,y^2,y^3. Their valuations have distinct residues
modulo four, so no leading cancellation can create an omitted value.
For H>=27, the coprime numbers p=H-1,q=H satisfy p+q=L=2H-1, and

    (p-1)(q-1)/2 - delta = (H^2-27H+10)/2 >= 5.

So even this numerical finite-genus budget, with room for a collision,
does not force kappa>1. No polynomial curve of those global degrees, its
actual exterior action, or a source realizing that ledger is asserted.

## 5. Original-source consumer: a finite degree bound at fixed (p,q)

Assume precisely the actual-source category of T123/actual-gluing/02--07:
a complete irreducible divisor with coprime normalization degrees p<q;
the actual connected whole-Seifert exterior with fibre degree one;
actual retained and missing tori; the same-prime cap equations; and the
actual plane-source S3 filling. Put L=p+q, c>=1 for the number of missing
primes and M=sum e_j. Preserve the original finite map degree mu.

Additional scope hypothesis: at the exceptional point of EVERY nonempty
finite tail, the actual smooth uniformizing composite is analytically
one of the germs (1), with the normalized critical-curve degree H used
in Section 2. No such form is imposed on empty-tail primes. These are local analytic
coordinate choices only; the global normalization degrees p,q, the original
sheet action and the transported cap meridian are not replaced.

Theorem C bounds every e_j by L^2-1. The existing actual six-pattern
consumer gives c<=C=floor((L+2)/2) and the actual orbifold identity

    mu L/(pq)=M-c+2-t+sum_i 1/A_i,       A_i>=2.

The inherited-cone contribution -t+sum_i 1/A_i is nonpositive. Hence

    mu <= (pq/L) [ C (L^2-2) + 2 ].                    (17)

Also H_j<=L for every nonempty tail. This proves a uniform finite bound
on the degree AND tail indices for every fixed (p,q) in this source
class, irrespective of higher Puiseux tails or continuous coefficients.
It discharges the unbounded semilinear-tail-escape issue for this class
in every projection multiplicity, not only p=3. Equation (17) is a
conditional composition of explicit actual-source interfaces, not their
independent review.

The argument does not decide all bounded records, bound p,q, or put every
multi-Puiseux source into (1). Arbitrary sources outside this class still
require another control of their actual inverse-line germs. No red universal
producer is promoted and none of the four unrestricted inverse identities
is asserted here.

## 6. Checks, review and provenance

The construction extends the n=4,ell=2,eta=3 polynomial control in the
predecessor multi-puiseux-control.md, but does not consume its false
first-pair extension. Its Jacobian, degree, quotient action, and Milnor
number are proved here. The arbitrary-depth eta=1 quotient family and
cap cutoff are the new results; the old PL identity is a consistency
check and downstream interface, not a newly claimed formula.

Primary comparison: Orevkov, arXiv:2512.07986v1 (8 December 2025),
Sections 1 and 4, specifically A1--A2 and Theorem 2. The primary HTML
was read in this session. That theorem assumes a monomial discriminant
and bijectivity on every inverse-image component. Neither is silently
imposed on our multi-Puiseux germs. No theorem from that paper is needed
for (1)--(17). Historical novelty remains UNRESOLVED.

Independent review must reconstruct the cancellation at (5), the nonzero
coefficients in (6), finite degree versus polynomial degrees, normalized
critical-curve degree under specialization, quotient descent, the source
Milnor-number computation, and the SAME-prime use of (13). The global
consumer needs its separately owned source/collar/Seifert applicability
review. Numerical checks do not establish those hypotheses.
