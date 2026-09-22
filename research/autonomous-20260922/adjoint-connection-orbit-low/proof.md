# Connection orbits: exact reductions and the remaining base-denominator gap

22 September 2026. Astra Low bounded continuation. AUTHOR-PROOF, not reviewed.
Original carrier S=C[x,y], B=C[u], K=C(u), delta=Jac(u,-).
For an actual normalized Keller pair use epsilon=Jac(-v,-),
H=S/delta(S), nabla[a]=[epsilon(a)], and the reviewed full fixed marked
space U_D. The proposed producer is that

    N=sum_(n>=0) B nabla^n[U_D]

is nonzero and finite over B. Nonzero follows from the reviewed generic
exact-image avoidance when U_D is nonzero. Finiteness is NOT proved here.
The first checkpoint below computes genuine quotient obstructions, not
raw derivative poles or degrees. The separate finite-N consumer is owned
by another worker and is not duplicated.

## 1. Canonical source connection without a mate

For every nonsingular polynomial u, choose a polynomial vector field
E=P partial_x+Q partial_y with E(u)=1. Such P,Q exist because the two
partial derivatives of u have no common zero, so generate S. Write
c=div(E)=P_x+Q_y and T(a)=E(a)+c a. Then

    [E,delta]=-c delta,   T(delta h)=delta(Eh).

These identities follow either by direct differentiation or by Lie
interior contraction in du wedge alpha=dx wedge dy. Thus T defines a
connection on H, with nabla(fa)=f' a+f nabla(a) for f in B.
If E is replaced by E+h delta, the operator changes by

    h delta(a)+delta(h)a=delta(ha),

so the connection on H is independent of lift. Any two polynomial lifts
differ this way: the syzygies of the unimodular pair (u_x,u_y) are the
multiples of (-u_y,u_x). For an actual mate epsilon has divergence zero,
and this is exactly the proposed connection [epsilon(a)].

After localization, H_K identifies with affine-curve de Rham cohomology:
alpha trivializes its relative differentials, and d h=delta(h) alpha.
The connection above is Lie differentiation of relative forms. A rational
horizontal lift regular on the generic affine curve yields the same
localized connection. This supplies a lawful comparison with both controls
below; it never supplies a missing polynomial mate.

## 2. What the local ramification checkpoint does and does not prove

A finite missing ramification point can have v=b(u)+z^e. The previous
reviewed derivative packet showed higher poles under epsilon or delta.
In H these raw poles are not obstructions: every polar differential term
c_j z^j dz with j<=-2 is the derivative of
c_j z^(j+1)/(j+1), locally. Only its residue term resists local integration.
To cancel all such terms by delta(S), however, the local primitives must
be realized simultaneously by a function regular on the entire source.
Local integration proves neither that global lifting nor a uniform bound
on denominators in u for global reductions.

The actual constant-residue theorem removes the local residue variation
of U_D. At a moving geometric puncture, residues commute with the base
connection: in a parameter z, differentiating the coefficient of dz/z
gives the derivative of its residue, while changes of horizontal lift
are exact and contribute zero. Initial residues are constant at mate poles
and zero at other omitted points. Hence all positive connection iterates
of [U_D] have zero residues at EVERY omitted generic point.

Over Kbar, the residue-zero subspace of the affine curve's H1_dR is the
image of the complete curve's H1_dR, of dimension 2g. One can see this
from the meromorphic de Rham complex: higher polar terms are locally
exact and the only quotient classes are the simple-pole residues, with
one total-residue relation. It follows that the positive generic orbit
lies in this compact-curve cohomology sector. In particular it has generic
rank at most 2g, and the full generic orbit has rank at most 2g+k-1.
This is a generic dimension bound; it does not establish a finite B-lattice.
Special-parameter degeneration of this sector remains uncontrolled.
Also localization can hide B-torsion, so even a generic denominator bound
would require a justified global torsion argument before proving N finite.

## 3. Rational primitive / proper source ideal: exact eigenconnection

Use the reviewed full-space family, without adding the unit-ideal property:

    g>=1, j=2g+1, z=x^(g+1)y-1,
    u=x z^2+x^j, v=z/(j u x^g),
    U=span_C{x^(g+1),...,x^(2g)}.

Here delta(v)=1, v is rational, and the full lattice has proper ideal
(x^(g+1)). Both v and epsilon are regular on the generic affine curve:
x is invertible in S_K, and u is a base unit there. For a_n=x^n,
g+1<=n<=2g, set lambda_n=(n-j)/j, a nonintegral number in (-1,0).
There is the EXACT identity

    epsilon(a_n)=lambda_n a_n/u + delta(a_n v/u).       (1)

The primitive belongs to S_K. Thus (1) is a reduction modulo delta(S_K),
not an inference from ramification growth. One derivation uses the Euler
lift E(x)=x/(ju), E(z)=g z/(ju), E(u)=1. Since E(v)=-v/u,
epsilon=E+(v/u)delta; applying delta(a_n v)=a_n+v delta(a_n)
gives (1). Equivalently, the complete hyperelliptic curve has
Y^2=x(u-x^j), and a_n alpha=-(1/2)x^(n-g-1)dx/Y. Rescaling
x=u^(1/j)X, Y=u^((j+1)/(2j))Y0 gives this differential the base
weight (n-j)/j. This is an independent geometric check of the coefficient.

The classes [a_n] are K-independent by the reviewed exact-image avoidance
for the entire logarithmic space. Therefore

    nabla^r[a_n]=lambda_n(lambda_n-1)...(lambda_n-r+1)
                   u^(-r)[a_n].                      (2)

No scalar in (2) vanishes. The B-module spanned by the orbit is not finite:
in the fixed independent generic basis its u=0 denominator orders are
unbounded. A finite collection of rational vectors has a common finite
pole bound, and multiplication by B cannot increase that bound.
This tests the rational-primitive hypothesis with its FULL geometric
marked space, but it lacks source unit ideal and polynomial mate.
It is not a failure under the combined actual-source hypotheses.

## 4. Full-space source unit ideal / no rational primitive: residue oracle

Use the separately reviewed Briancon double cover, with its notation

    X=x^2, s=Xy+1, p=Xs+1,
    u=p^2(s^2+y)-5ps/3-s/3,
    w^2=(8p^2-4p-1)^2+36u p^3(p-1),
    alpha=-3 dp/(2xw).

Its FULL source-boundary fixed space is
U_E=span_C{p,p^2,X,x,xp,xh}, h=6p^2s-8p+4.
The entire B-lattice is saturated, its source ideal is S, and it avoids K.
There is no rational primitive of alpha. Section 1 nevertheless defines
its canonical connection on H using a polynomial horizontal lift.

Choose a=xp in this full space. Its differential is

    a alpha=-(3/2)p dp/w.

At each of the two old infinity branches w~+/-sqrt(64+36u)p^2,
and at each of their unramified lifts to the double cover, its residue is

    r(u)=+/-3/(2 sqrt(64+36u)).                         (3)

Indeed the local parameter 1/p changes dp/p to minus dz/z. Pullback at
these generic infinity points has ramification index one. Put c=-16/9.
Expression (3) is a nonzero constant times (u-c)^(-1/2). Residues kill
all delta-exact terms; compatibility with connection gives

    Res(nabla^n[a])=d^n r/du^n,

whose nonzero coefficient has valuation -n-1/2 at u=c in the algebraic
extension of K. Every finite B-module of cohomology classes has residue
images with a uniform lower valuation bound, since polynomial scalars
have nonnegative valuation. These unbounded valuations prove that this
full-space connection orbit is NOT finite over B.

This is already an exact quotient obstruction. It is not based on raw
poles of polynomial representatives or a finite degree ansatz. It preserves
source nonsingularity, fullness, constant coefficient basis, saturation,
unit ideal, and base-field avoidance, but lacks a rational primitive and
has nonconstant residues. In particular the actual constant-residue theorem
excludes precisely this witness. Do not join its unit ideal to the other
control's primitive and call that an actual source.

## 5. Actual surviving information and first bad bridge

For an actual source, U_D injects into H_K, so the proposed orbit is nonzero
when r=g+k-1>0. Its positive generic orbit lies in the residue-zero sector
of dimension at most 2g. The raw local ramification defect is locally exact
and the separate residue-growth obstruction in Section 4 is absent.

FIRST UNSUPPORTED IMPLICATION: constant marked residues, polynomial mate,
and source-unit-ideal generation imply a uniform base valuation bound for
the positive orbit inside compact-curve de Rham cohomology, with global
control of any localization kernel. Neither local integration nor finite
generic rank proves this. Section 3 demonstrates unbounded denominators
in the residue-zero sector when the source-unit-ideal hypothesis is dropped.
Section 4 demonstrates a different unbounded quotient orbit with that ideal
retained but primitive and actual constant-residue hypotheses dropped.

The useful next map is therefore the connection on the compact-curve
cohomology sector across finite exceptional u-values, together with its
literal image in H. A new source argument must bound those integral
lattices uniformly or force the relevant sector to vanish. This packet
proves no such adapter and supplies no universal nonfiniteness theorem
under all actual hypotheses. The first bounded checkpoint is complete.

## Evidence and scope

Reused exact proofs/scoped reviews: adjoint-constancy-max,
constant-adjoint-residues-low, adjoint-hamiltonian-stability-low,
log-module-exact-image-low, cas-rational-slice-full-space-low,
briancon-double-cover-low, unrestricted-producer-next. Source/coefficient
transfer follows the local mathematical contract. No new external theorem
or novelty claim is imported. The residue-zero statement is explained by
local meromorphic de Rham reduction, not a source inverse assertion.

check.py directly differentiates the original rational expressions over Q
for g=1,2,3 and checks (1), the primitive's sign mutation, and the explicit
residue derivatives. These are bounded replay checks; the universal identity
and valuation argument above are their mathematical justification.
The complete-curve dimension and residue calculations concern a plane
source; the C3 control has surface fibres and receives no inverse claim.
No authoritative file, index, commit, push, or previous frozen packet changed.
AUTHOR-PROOF only; independent review required before promotion.
