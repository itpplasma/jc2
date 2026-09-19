# Polynomial target multipliers and the primitive 2:3 semigroup gap

20 September 2026. **AUTHOR-PROOF CANDIDATE; fresh independent review required.**
Initial actual main: `7a95d6fa56a9d797146cbadccfc70ccadcf69f5c`.
Concurrent main `96256c37c01e6df8c4595fb2229d4ce1ffa002a7` was inspected before this
checkpoint, including the multiboundary control. No review, CAS receipt,
repository-wide gate, universal JC2 closure, or historical novelty is claimed.

This continues `../frontier-essential-jets-20260920/07-all-branch-weighted-periods-and-blind-endpoint.md`.
It attacks its first genuine numerical-semigroup gap, not another fixed
finite jet. All lower signed-weight source terms are retained.

## 0. Contract and scope

CLAIM: extend the all-branch obstruction from monomials in P,Q to arbitrary
POLYNOMIAL target multipliers; then derive a compulsory cubic target pencil
for a Keller pair with primitive nonmonomial highest parts H^2, beta H^3
at signed weights with deg H=b-a.

SOURCE: the SAME polynomials P,Q in C[x,y], J(P,Q)=kappa!=0. The common face,
polynomial primitives, Laurent completion, and all fibre branches retain
these original coordinates. No rational multiplier is declared polynomial.

INPUTS: the proof of the all-branch identity is repeated below; the one
external geometric input is polynomial parametrizability of nonproper-value
components of a generically finite polynomial map of the complex plane.
Theorem 3.2 of Jelonek--Lason, arXiv:1411.5011v2, was read in primary HTML.

FIRST OPEN IMPLICATION: the cubic reduction below is not itself impossible.
Its exceptional critical-value configurations and other signed degrees/root
powers still need exclusion. No statement below says every JC2 survivor
has the primitive 2:3 face assumed here.

## 1. The multiplier need not be a monomial

Fix coprime a,b>0 with b>a. Write wt(x)=a, wt(y)=-b and c=b-a.
For a polynomial Psi(U,V), put

    M(x,y)=Psi(P(x,y),Q(x,y)),
    L(x,y)=integral_0^y M(x,s) ds,
    A(U,V)=integral_0^U Psi(u,V) du.

Then

    alpha=(1/kappa) A(P,Q) dQ,
    d alpha=M dx wedge dy,
    d(L dx)=-M dx wedge dy.

Therefore alpha+L dx is a closed POLYNOMIAL one-form and is the
differential of a polynomial on A2. On every normalized branch of the
actual fibre P=0, alpha vanishes. Consequently Res(L dx)=0 on each such
branch, including ones at which Q is meromorphic rather than regular.

**Multiplier exclusion.** Suppose

    P_top=A0 H^r,      M_top=C0 H^n,
    wt(H)=D>0,        nD=c,

where A0,C0!=0, r,n>=1, and H is nonmonomial and weighted homogeneous.
Then a polynomial Keller pair with these data is impossible.

Proof: write H=x^alpha y^beta f(t), t=x^b y^a, with f(0)!=0 and f
nonconstant. The equation nD=b-a implies

    ell=(n beta+1)/a=(n alpha+1)/b in Z_{>0}.

The highest part of L is C0 x^-1 B(t)/a, where

    B(t)=integral_0^t s^(ell-1) f(s)^n ds.

For every root zeta of f, Newton--Puiseux factorization of the ACTUAL
polynomial P=0 gives a branch x=z^(-a h), y=lambda z^(b h)+higher,
lambda^a=zeta, h>=1. Lower-weight terms contribute strictly higher orders
and cannot alter Res(L dx)=-h C0 B(zeta). Thus B vanishes at every root
of f. Since B(0)=0 and B'=t^(ell-1)f^n, all critical points of B lie over
zero. Counting derivative multiplicities shows B has only one distinct
zero, hence B is a monomial, contrary to f(0)!=0 and deg f>0. QED.

This uses the ACTUAL highest part of Psi(P,Q) after all cancellations.
It does not infer that part from the nominal weight of Psi, or from a
negative-exponent Bezout representation. It includes the prior monomial
semigroup criterion, but is stronger when target cancellations fill a gap.

## 2. A homogeneous centralizer lemma with the needed primitive hypothesis

Call a nonconstant polynomial H primitive here if the gcd of multiplicities
of ALL its irreducible factors is one. Equivalently H is not a constant
times a proper polynomial power. This is an explicit hypothesis, not
inferred merely from gcd(a,b)=1 or from coprimality of 2 and 3.

If wt(H)=D>0, R in C(x,y) is nonzero homogeneous of weight j, and
J(H,R)=0, then

    D divides j,       R=lambda H^(j/D), lambda in C*.

Indeed contraction of dH wedge dR=0 with a x d/dx-b y d/dy gives
D H dR=j R dH. Hence R^D/H^j is constant. At each irreducible factor h_l
of H of multiplicity m_l one has D ord_(h_l)(R)=j m_l. Their gcd is one,
so D|j; all other prime orders of R are zero. The assertion follows.
This argument permits negative j and rational R, but only inside this
formal bookkeeping lemma.

## 3. The primitive 2:3 gap forces a polynomial cubic pencil

Assume now c=D=b-a and

    wt(P)=2D,       P_top=H^2,
    wt(Q)=3D,       Q_top=beta H^3, beta!=0,

with H primitive as in section 2 and nonmonomial. Scaling the chosen
highest form by a constant is harmless; the displayed normalization is
part of the statement.

**Theorem.** There exist constants A,B,C,E and a legal target shear

    q=Q-A P-C,

such that

    T=q^2-g(P) in C[P,Q],
    g(U)=beta^2 U^3+2 beta B U^2+(B^2+2 beta E)U,
    wt(T)=0.

Write

    H=x^alpha y^beta0 f(t), t=x^b y^a, f(0)!=0.

Then ell=(beta0+1)/a=(alpha+1)/b is a positive integer, the weight-zero
part of T is a nonconstant polynomial S(t), and

    S'(t)=(kappa beta/D) t^(ell-1) f(t).                 (3.1)

This is a compulsory actual polynomial relation, not an assumed low-order
ansatz. All terms below the stated P,Q faces remain unrestricted.

### 3.1 Formal expansion with a finite stopping order

Use the descending signed-weight completion of C[x,y,H^-1]. The series

    h=H (1+(P-H^2)/H^2)^(1/2)

is well defined, satisfies h^2=P, and has highest term H of weight D.
It is NOT a polynomial source coordinate, nor is h asserted to be in C(x,y).
It is used only to compare a finite number of highest coefficients.
The bracket extends continuously and J(P,h)=0.

Starting with Q-beta h^3, consider its highest nonzero weight j. Whenever
j>-3D, the putative highest bracket with P has weight 2D+j+D>0.
Since J(P,Q)=kappa and every subtracted function of h brackets to zero,
this leading bracket must vanish. The homogeneous centralizer lemma applies
to the rational homogeneous coefficient, so j is a multiple of D and that
coefficient is a constant times H^(j/D). Subtract that multiple of h^(j/D).
There are only finitely many integer weights above -3D to consider.
This yields constants A,B,C,E,F and a formal remainder of weight at most
-3D such that

    Q=beta h^3+A h^2+B h+C+E h^-1+F h^-2+O_wt(-3D).    (3.2)

Each rational homogeneous coefficient lies in the localized graded source
ring. The primitive hypothesis on H is what rules out intermediate rational
powers; without it, this six-term conclusion has not been proved.

### 3.2 A cancelled multiplier fills the gap, unless its coefficient vanishes

With q as above, square (3.2) and subtract the displayed cubic g(P):

    T=2 beta F H+O_wt(0).

If F!=0, T is an ACTUAL polynomial in P,Q whose highest part is a nonzero
multiple of H, of weight D=c. Section 1 excludes it. Hence F=0 and
wt(T)<=0. This is where the previously missing weight is addressed; it
uses a polynomial cancellation, not the rational multiplier Q/P.

On the other hand the exact identity

    J(P,T)=2 kappa q

forces wt(T)=0: if it were negative, the left side would have weight
strictly less than 3D, unlike the right side. Every weight-zero source
polynomial lies in C[t]. Comparing highest parts gives

    J(H,S(t))=kappa beta H^2.

Since J(H,t)=D x^(b-1)y^(a-1)H, equation (3.1) follows. QED.

## 4. All branch values are constrained by the SAME target cubic

For every nonzero root zeta of f, put v=S(zeta).

**Corollary.** The irreducible curve

    C_v: V^2=g(U)+v

is a component of the actual nonproper-value set of (P,q). In particular,

    Disc_U(g(U)+S(zeta))=0                             (4.1)

for every root zeta of f. Thus S takes at most two distinct values on
those roots, since a cubic has at most two finite critical values.

Proof: for any p in C, Newton--Puiseux at that same nonzero face root
supplies a branch of P=p with x tending to infinity and t tending to zeta.
The weight-zero relation implies T tends to S(zeta); all strictly negative
weight terms tend to zero. Consequently q^2 tends to g(p)+v, and q has a
finite limit q0 with q0^2=g(p)+v. Such a limit is an actual nonproper value.
As p varies, these points are Zariski dense in C_v, which is irreducible
because a degree-three polynomial cannot be a square in C[U]. The
nonproper set is closed and has dimension at most one, so it contains C_v
as a component.

Jelonek--Lason's polynomial-parametrizability theorem applies: (P,q) is a
generically finite polynomial map of the COMPLEX PLANE. A squarefree cubic
would give a smooth projective genus-one completion of C_v; it admits no
nonconstant map from P1 by Riemann--Hurwitz. Thus g(U)+v has a repeated
root, proving (4.1). The affine target shear preserves nonproperness.
No assertion identifies C_v with the ENTIRE nonproper set. Other source
faces, components and valuations remain possible. QED.

This supplies a concrete source-face exclusion: if the polynomial primitive
of t^(ell-1) f has three or more distinct values at roots of f, the stated
primitive 2:3 Keller face is impossible. Constant rescaling and adding the
unknown constant of S do not change that count.

## 5. Explicit evidence boundary and controls

* Triangular automorphisms are not discarded: the nonmonomial primitive
  2:3 face and c=D are simultaneous hypotheses; no theorem says all pairs
  have them.
* The old coherent blind-endpoint family is non-Keller. Its approximation
  order cannot be used to justify (3.2) through all needed coefficients.
* Constant-Jacobian Laurent charts have rational source functions, whereas
  T and every multiplier in section 1 must lie in the original C[P,Q].
* Proper powers of H are a real omitted case. Do not silently replace H by
  a root and leave the exponents 2 and 3 unchanged.
* Two critical values can occur for genuine nonconstant polynomials.
  Therefore (4.1) is a restriction, not a universal contradiction.
* This argument has no dependency on the generic-to-special normalizer
  adapter, disjoint missing lines, or the Euler boundary budget.

## 6. Primary background and next obligations

The all-branch polynomial primitive is related to the exact-form/Newton--
Puiseux argument in Guccione--Guccione--Valqui, arXiv:1605.09430v2, section 1.
https://arxiv.org/html/1605.09430v2

The external geometric input is Jelonek--Lason, *Quantitative properties of
the non-properness set of a polynomial map*, arXiv:1411.5011v2, Proposition
3.1 and Theorem 3.2. The primary HTML statement and its complex-field proof
were read. Only polynomial parametrizability and the escaping-sequence
criterion are used, not its quantitative degree bound.
https://arxiv.org/html/1411.5011v2

Fresh independent review must check the completion and centralizer scope,
the exact stopping order -3D, the cancelled coefficient 2 beta F, the
polynomial multiplier identity, and the all-fibre-to-nonproper-component
argument. No old independent review certifies these new steps.

Next: use the source line y=0, which T sends to the single value S(0), to
constrain the exceptional cubic fibres and the remaining two-critical-value
profiles. Then confront proper-power faces and general semigroup gaps.
A classification of every actual source face or a full JC2 contradiction
has NOT been obtained at this checkpoint. The repository gate was not run
in this connector-based author checkpoint; no verification receipt is added.
