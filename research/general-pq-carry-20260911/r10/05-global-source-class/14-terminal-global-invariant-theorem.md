# Terminal theorem for R10-05: the additive source-class hypothesis is false, and the integral different is the exact global replacement

2026-09-15. Decision: INVENT A NEW PATH, then FOLLOW THROUGH to the exact
terminal theorem available in this lane. Status: AUTHOR PROOF synthesis of
results proved in 01--13 and the explicitly cited sibling controls; independent
review pending. This file does NOT claim unrestricted JC2 is proved.

The mission offered two legitimate terminal outcomes: a universal smash theorem,
or a rigorous rejection of the proposed invariant together with a better
universal invariant. This file proves the second outcome precisely. It also
identifies the exact single global invariant whose vanishing is equivalent to
JC2 for an actual polynomial Keller pair.

## 1. Setup

Let

    A=C[x,y], R=C[P,Q], L=C(x,y), K=C(P), q=Q,
    J(P,Q)=kappa in C^*.

Let N be the integral closure of R in L and N_K=N tensor_(C[P]) K. By 06b,
K is relatively algebraically closed in L and the smooth projective generic
P-fibre X/K is geometrically integral. By 11,

    U=Spec N_K = X minus the poles of q,

so U restores every finite-value boundary point omitted from the original
affine generic fibre C.

Define the finite torsion K[q]-module

    Diff(P,Q) := Omega_(N_K/K[q]).                                  (1)

This is the proposed replacement invariant.

## 2. The original additive/de Rham source-class proposal is rigorously false

Three independent exact statements rule out the proposed identification of
H9/H10/B16 with one nonzero ADDITIVE class built from the literal source
primitive or its ordinary principal parts.

### 2.1 The literal face source is exact in its own deck character

At every H6 auxiliary face satisfying

    W R E' - a R' E = -h R,

on the normalized cyclic cover v^W=R one has

    d(E/v^a)=-(h/W) du/v^a.                                         (2)

Both sides have the same deck character. Hence neither ordinary de Rham nor
its character summand can supply a universally nonzero class from this
literal source differential. This is the all-face theorem of 09, not an H5
extrapolation.

### 2.2 The bottom source moment is nonzero on genuine polynomial automorphisms

The bottom moment obeys

    M'(u)=h*kappa*tau^q.                                             (3)

The exact automorphisms P=x+y^N,Q=y realize this nonzero slope. Therefore a
class whose nonzero value itself certifies nonexistence of a polynomial mate
cannot be identified with this moment alone. File 03 proves the identity and
the controls.

### 2.3 B16 polynomial square descent cannot factor through a linear additive quotient

For V_d=C[y]_(deg<=2d), the linear span of all squares C(y)^2, deg C<=d,
is all of V_d, by polarization

    y^(a+b)=((y^a+y^b)^2-(y^a-y^b)^2)/4.                              (4)

Thus any C-linear functional which vanishes on every allowed square vanishes
on every candidate S in V_d, including nonsquares such as 1+4y. The B16
reconstruction additionally distinguishes the even from the odd square-root
character on z^2=1+4y. R10-11 note 04 proves this exact no-go theorem.

Together (2)--(4) prove:

**Theorem A (additive-unification no-go).** No invariant in the proposed
class -- an additive ordinary de Rham/principal-parts source class obtained
from the literal H6 source and required to treat the B16 square graph only
through linear coefficient data -- can simultaneously be the nonzero
universal obstruction requested by the mission. Any valid replacement must
retain an integral lattice/nonlinear descent condition, or use a different
global geometric object.

This theorem does not claim that every conceivable cohomology theory is
useless. It rejects the concrete Strategies A/B and their additive B16
extension at the exact scopes above.

## 3. Diff(P,Q) is finite and its local lengths are the H9 placewise source indices

At a finite-value boundary place s of X, choose a geometric uniformizer z
and write

    q-q(s)=z^e * unit, e>=1.

Characteristic zero makes the extension tame. Locally

    dq=z^(e-1)*unit*dz,

hence

    Omega_(N_K/K[q])_s ~= k[[z]]/(z^(e-1)) dz,                       (5)

and its length is e-1. At affine places the Keller identity makes dq a unit
multiple of the relative coordinate differential, so the local module is
zero. Therefore

    length_K Diff(P,Q)=sum_(finite boundary s)(e_s-1)=B_fin(Q).       (6)

Now take any place-preserving Laurent chart from 10 with

    J(F,G)=C t^(T-1), ord_s(t)=-b,
    j_s=-ord_s(F_u)-bT.

If the chart place lies above the original generic-fibre place with
ramification index ell, 10 proves

    e_s(G)=j_s/ell                                      (finite-value case).

Combining with (5) gives the exact comparison

    length_s Diff(P,Q)=j_s/ell-1.                                    (7)

Thus the positive H9 source index at a FINITE-value place is not merely
analogous to a global ramification obstruction: after the cover correction it
is literally one plus the local length of the single module (1). Root switches
are excluded from this statement because they change the place.

At terminal positive contacts, 10 proves j_s=-nD<0 on every finite-angular
branch, so those branches are poles of Q and contribute no local summand to
(1). This explains exactly why the existential root-switching H9 theorem
cannot by itself compute (6).

## 4. Determinant-line shadow: one logarithmic class with positive local weights

Choose an integral K[q]-basis of N_K and let Delta_N be its trace
discriminant. File 11 proves

    ord_(q=c) Delta_N=sum_(s|c)(e_s-1),
    deg_q Delta_N=B_fin(Q),                                           (8)

and for the extended Hamiltonian derivation delta=J(P,-)/kappa,

    Theta_(P,Q)=(kappa/2) d log Delta_N,
    Res_(q=c) Theta=(kappa/2) sum_(s|c)(e_s-1).                       (9)

The finite residues have nonnegative integral weights and therefore cannot
cancel each other. Their total is

    sum_finite Res Theta=(kappa/2) length_K Diff(P,Q).                (10)

A rational change of frame can erase tr(A); an integral unimodular change
cannot. Hence the integral lattice is load-bearing. Formula (9) is the
single logarithmic class sought by the original philosophy, but it arises
from the determinant of the normalization different, not from the exact
source form dQ.

Over the PID K[q], the zeroth Fitting ideal of Diff(P,Q) has local valuation
length_s Diff at every finite prime. Consequently its generator has the same
divisor as Delta_N and differs from Delta_N by a unit of K. This gives an
intrinsic module formulation of the discriminant class independent of a
chosen integral basis.

## 5. Exact equivalence with the four polynomial inverse identities

By 06a and 06b,

    B_fin(Q)=2g(X)-2+d+r,                                             (11)

where d=[L:K(q)] and r is the number of poles of q. Thus B_fin=0 forces

    g=0, d=1, r=1.                                                    (12)

The degree d is the full plane function-field degree, because 06b proved the
constant-field/geometric-integrality input. Hence L=C(P,Q). File 06a then
proves polynomial denominator removal directly: coprime target polynomials
remain coprime after pullback under a Keller map, so x,y in C(P,Q) actually
belong to C[P,Q]. This constructs g1,g2 and then, by injectivity of
C[U,V]->C[x,y], proves all four identities

    g1(P,Q)=x, g2(P,Q)=y,
    P(g1,g2)=U, Q(g1,g2)=V.                                          (13)

Conversely an automorphism has d=1 and no different. Combining (6) and
(11)--(13) yields the terminal equivalence:

**Theorem B (single global invariant criterion).** For every polynomial
Keller pair over C,

    Diff(P,Q)=0
      <=> B_fin(Q)=0
      <=> Delta_N in K^*
      <=> Theta_(P,Q) has no finite pole
      <=> all four polynomial inverse identities hold.               (14)

No genus-zero, properness, genericity, boundary or component hypothesis is
left implicit in (14).

This is a genuine universal invariant replacing H9/H10 as a *criterion*.
It does not prove its own vanishing for an arbitrary Keller pair.

## 6. Why the obvious regularity proof cannot be inserted

The inclusion N subset A is proved. The derivation delta preserves A because
it is a polynomial Hamiltonian derivation. But

    delta(A) subset A  does NOT formally imply  delta(N_K) subset N_K. (15)

Spec A is the etale affine open inside the finite normalization Spec N.
The points removed from that open are precisely where the finite extension
may ramify. Locally q=z^e gives delta=(1/e)z^(1-e)d/dz, which fails to
preserve the integral local ring when e>1. The rational-mate controls in 11
and 12 realize this exact mechanism while deliberately failing the polynomial
mate requirement; they are controls on the inference (15), not Keller
counterexamples.

Similarly, the stable-lattice theorem of 12 says that a finite full-rank
K[q]-lattice M spanning L and satisfying delta(M) subset M would force
Diff=0, but finite U1 support or K[q] itself does not construct such a
full-rank lattice. R10-04 and R10-09 independently compress the complete raw
Jacobian system while retaining precisely this surviving maximal-rank source
compatibility problem. R10-07 exhibits one fixed contact where the complete
source incidence has an explicit unit certificate, but its finite labels do
not cover all corners.

Therefore promoting (15), a first-source diagnostic, a root-switching contact,
or a generic-rank statement to (14) would be an unsupported proof of JC2.
This lane records that boundary explicitly rather than hiding it.

## 7. Mission completion status

The original working hypothesis -- a single nonzero additive
principal-parts/de Rham source class proportional to kappa that directly
unifies H9/H10/bottom/B16 -- is rigorously rejected by Theorem A.

The better universal invariant required by the fallback is (1), equivalently
its determinant class (9). Theorem B proves that its vanishing is EXACTLY the
original unrestricted JC2 conclusion with all four inverse identities. Local
H9 finite-value source data map to it by the exact length formula (7).

Thus R10-05 reaches the second terminal outcome allowed by the mission:

    proposed additive invariant ruled out;
    better single integral invariant constructed and proved equivalent to JC2.

It does NOT claim the stronger first outcome (a proof that Diff(P,Q)=0 for
every Keller pair). That remaining assertion is the Jacobian conjecture in
this exact invariant language, not an omitted algebraic manipulation in this
packet.
