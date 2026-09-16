# Integral different and a single logarithmic source-trace invariant

2026-09-15. Decision: INVENT A NEW PATH.
Status: AUTHOR PROOF of the constructions, identities and equivalences;
independent review pending. The universal regularity assertion in section 7
is NOT proved. This does not claim a closed JC2 theorem.

This continues the all-place budget of 06a/06b and the placewise sign
calculation in 10. It is NOT a new presentation of the finite marked
linear system Tg=b. It uses the integral normalization of the actual
polynomial target ring. The finite generation and differential facts were
checked in primary HTML sources, Stacks tags 032L, 0BIE, 0C1B, on this date;
the trace and local calculations needed here are written out below.

## 1. A genuinely integral global module

Let A=C[x,y], R=C[P,Q], L=C(x,y), J(P,Q)=kappa!=0. Let N be the integral
closure of R in L. Put K=C(P) and write q=Q when it is the base coordinate
of the q-line. Define

    delta=J(P,-)/kappa, delta(P)=0, delta(Q)=1.

R is a polynomial ring because P,Q are algebraically independent. L is
finite separable over Frac R. The trace-dual argument proves N finite over
R: choose an integral field basis; trace against its elements puts N
inside a finite free dual fractional R-lattice. Normality of R ensures
these traces lie in R. Moreover

    R subset N subset A,                                (1)

since an element of N satisfies a monic equation over R subset A and lies
in Frac A, while A is integrally closed.

Choose finitely many R-algebra generators n_i of N, with Q included. The
POLYNOMIAL Hamiltonian derivation sends every n_i to A. Define

    Pcal_delta(N)=(N + sum_i N*delta(n_i))/N subset A/N.   (2)

This is a finite N-module, hence a finite R-module. It is independent of
the generators: the product rule expresses delta(n), for every n in N,
as an N-linear combination of their derivatives and delta(Q)=1. Thus

    Pcal_delta(N)=0 iff delta(N) subset N.               (3)

No coefficient field replaces N in (1)--(3). In particular delta(N)
subset A is known, whereas delta(N) subset N is NOT automatic.

There is a natural surjection

    Omega_(N/R) -> Pcal_delta(N), dn |-> delta(n) mod N. (4)

To check the relative relation, delta(r) belongs to R for r in R, so its
class is zero; multiplication by an element of N preserves N. The
product-rule relations are also preserved.

## 2. Generic-fibre realization includes EVERY finite-value place

Localize ONLY to analyze the already defined integral object (2):

    N_K=N tensor_(C[P]) K.

Integral closure commutes with localization here. Explicitly, if z is
integral after localizing, multiply z by a common denominator s(P) in its
monic equation to obtain an element integral over R. The converse is
immediate. Hence N_K is the integral closure of K[q] in L. It is finite
free of rank d=[L:K(q)] over the PID K[q].

Let X be the smooth projective generic fibre. By 06b it is geometrically
integral with constant field K. Let U=X minus the poles of q. Then

    U=Spec N_K.                                         (5)

Indeed q extends to a finite morphism X -> P^1; its inverse image of A^1
is normal finite over K[q] with fraction field L, which identifies it
with that integral closure. The original smooth affine generic fibre C
is the open subset obtained by ALSO deleting its finite-value infinity
points. Thus (5) restores exactly those missing points rather than
selecting one root chart or one component.

Since N_K is a smooth characteristic-zero curve algebra, evaluation on
the nonzero rational vector field delta identifies its invertible module
Omega_(N_K/K) with the fractional N_K-module sum N_K*delta(n). Under this
identification dq maps to 1. The exact differential sequence yields

    Pcal_delta(N) tensor_(C[P]) K
      ~= Omega_(N_K/K)/(N_K*dq)
      ~= Omega_(N_K/K[q]).                              (6)

The first equality also follows by localizing (2); delta annihilates K.
The generic-fibre isomorphism does not assert that (4) is an isomorphism
at singular points of the two-dimensional normalization N.

At a geometric point over q=c, choose a uniformizer s with q-c=s^e*unit.
Then dq=s^(e-1)*unit*ds. The local relative differential module has
length e-1, and evaluation on delta has image s^(1-e)*unit*k[[s]].
Therefore

    dim_K(Pcal_delta(N) tensor K)
       = sum_(finite q places) (e_s-1)
       = B_fin(Q).                                     (7)

Closed-point residue degrees are included before extension to Kbar;
after extension (7) is the displayed sum over all geometric places.
Affine places contribute zero, since J(P,Q)=kappa makes dq nowhere zero
there. The finite-value UNRAMIFIED boundary points are included with
zero contribution, not erased from C.

## 3. One polynomial records the whole obstruction

Choose an INTEGRAL K[q]-basis b_1,...,b_d of N_K. Its trace Gram matrix and
normalized discriminant are

    H_ij=Tr_(L/K(q))(b_i*b_j),
    Delta_N(q)=det H in K[q], Delta_N!=0.                (8)

The determinant is nonzero by separability. Replacing the integral basis
by another multiplies Delta_N by det(U)^2 with U in GL_d(K[q]); det U is
in K^*. Thus the divisor of Delta_N, its q-degree and its logarithmic
derivative are canonical for N_K.

Here is a local proof of its order. Complete at q=c and extend constants
to split all residue fields. The finite algebra is a product of rings
k[[s_i]], with q-c=s_i^(e_i) after absorbing a unit into s_i. This unit
root exists by elementary characteristic-zero power-series recursion.
For one factor the basis 1,s,...,s^(e-1) has trace discriminant a nonzero
constant times (q-c)^(e-1), as follows either by its trace matrix or by
the product of pairwise differences of the roots of Z^e-(q-c). For a
product the trace matrix is block diagonal; changing an integral local
basis has unit determinant. It follows that

    ord_(q=c) Delta_N=sum_(s over c)(e_s-1),
    deg_q Delta_N=B_fin(Q).                             (9)

This uses the FULL normalization, not a possibly nonnormal monogenic
order. For an order O with integral basis obtained from a basis of N_K
by a polynomial matrix U of nonzero determinant,

    disc(O)=det(U)^2 Delta_N.                           (10)

Consequently the discriminant of a raw minimal polynomial may contain
extra square factors that are not boundary ramification.

## 4. A canonical logarithmic class proportional to kappa

In the integral basis write

    delta(b_j)=sum_i A_ij(q)*b_i,
    A(q) in Mat_d(K(q)).                                (11)

The field trace commutes with delta: after a separable splitting, it is
the sum of embeddings, and each embedding commutes with the unique
extension of d/dq. Differentiating H gives

    H'=A^t H+H A,
    tr A=(1/2)*Delta_N'/Delta_N.                         (12)

For the UNNORMALIZED derivation D=J(P,-)=kappa*delta the corresponding
matrix is kappa*A. Define the single rational differential on the q-line

    Theta_(P,Q)=tr(kappa*A) dq
                =(kappa/2) d log Delta_N(q).             (13)

Every finite geometric residue is

    Res_(q=c) Theta_(P,Q)
      =(kappa/2) sum_(s over c)(e_s-1).                  (14)

In particular its sum over all finite poles is

    Lambda_fin(Theta)=(kappa/2) B_fin(Q).                (15)

The coefficients in the sum are nonnegative INTEGERS. They cannot cancel
one another through different sheets. The infinity residue is the
negative of (15), as the total-residue theorem requires. No contradiction
is obtained by forgetting that infinity contribution.

Under an integral-basis change the connection matrix changes by
A -> U^-1 A U+U^-1 U'; its trace changes by (log det U)'=0. Therefore
Theta is basis independent on the stated integral lattice. Under an
affine change of q with coefficients in K, the differential transports
by the ordinary chain rule.

If B_fin>0, Theta has a nonzero finite residue and is not d of a rational
function. Thus this LOGARITHMIC determinant-line class is genuinely
nonzero in the ordinary de Rham group of the punctured q-line. Unlike the
literal source form of 09, it is not forced exact by dQ=kappa*eta.
It is a different object: a trace of the integral-lattice connection,
not a trace of the source differential across a character cover.

## 5. The exact all-Keller equivalences

For a polynomial Keller pair the following are equivalent:

    (a) (P,Q) has all four polynomial inverse identities;
    (b) B_fin(Q)=0;
    (c) Delta_N belongs to K^*;
    (d) Theta_(P,Q) has no finite pole;
    (e) delta(N_K) subset N_K;
    (f) Pcal_delta(N)=0.

Proof. The implication (b)->(a) is the budget/constant-field/birational
argument of 06a/06b: 0=2g-2+d+r forces g=0,d=r=1; the same d is the full
plane-map field degree; coprime target polynomials pull back coprimely
under a Keller map, so rational inverse denominators are constant. The
two left inverse identities then imply the two right inverse identities
by injectivity of C[U,V] -> C[x,y]. Conversely (a) makes N=R=A and (b).
Equations (7),(9),(12)--(14) give (b)<->(c)<->(d)<->(e). Equations
(2),(3) give (f)->(e), while (a) gives (f). QED.

Hence a hypothetical nonautomorphism forces a nonzero logarithmic class
(13), with total finite residue c*kappa where c=B_fin/2>0, and a nonzero
finite integral module (2). This proves NONVANISHING conditional only on
nonautomorphy, but it does not prove the opposite regularity assertion
needed to exclude such a pair.

## 6. Exact hostile controls

For P_b=x+x^(b+1)y and q_b=1/(b*x^b), b>=1, J(P_b,q_b)=1 but q_b is not
a plane polynomial. On its generic fibre put z=1/x. Then

    N_K=K[z], q=z^b/b, delta=z^(1-b)*d/dz,
    Omega_(N_K/K[q])=K[z]/(z^(b-1))*dz,
    A=diag(0,1/(bq),..., (b-1)/(bq)),
    Delta_N=nonzero_constant*q^(b-1),
    Theta=(b-1)/(2q) dq.                                (16)

These give exact nonzero tests of (7),(9),(12)--(15) when b>1. For b=1,
Theta=0 but C=Gm still has a missing finite-value unramified point; the
plane conclusion (a) cannot be applied because q_b is not polynomial.

For q=z^3, a RATIONAL frame change diag(q^-1,1,1) changes tr A from
1/q to zero. It is not an integral-basis change of K[z], and the cover
remains ramified. Therefore a field-linear trace computation in an
unmarked basis can falsely erase (13). The integral basis requirement
is load-bearing, not merely a preference of notation.

For q=z^2, the order K[z^2,z^3] has basis (1,z^3), while its normalization
K[z] has basis (1,z). The index determinant is q. Their discriminants
are 4q^3 and 4q, respectively, verifying the extra square in (10).

## 7. The remaining universal assertion and a failed shortcut

The new exact target is one of the equivalent statements

    delta(N_K) subset N_K,
    tr A has no finite pole IN AN INTEGRAL BASIS,
    Delta_N(q) is constant in q.                        (17)

All three would finish the original job, with no H9 root-chart coverage
hypothesis. None is a consequence merely of delta(A) subset A. The
inclusion N subset A need not be an equality; regularity on the smaller
affine open Spec A_K does not imply regularity at the points restored
in Spec N_K. The rational-mate controls exhibit precisely this loss on
an affine open, but are not counterexamples satisfying the polynomial
Keller contract.

A theorem that derivations preserve normalization in THEIR OWN fraction
field is also insufficient: here one extends d/dq from K[q] across a
possibly ramified finite FIELD EXTENSION. The model q=z^b explicitly
shows the distinction.

Next attempt: force a finite delta-stable lattice spanning L from the
full polynomial source system, or obtain a sublinear degree-growth bound
for the polynomial delta-orbits. The placewise growth law in the next
checkpoint will test these mechanisms before using them universally.

## 8. Predictions before computational replay

For b=1,...,8 independently compute the multiplication trace Gram matrix,
its discriminant and the connection matrix; verify (12),(16). Verify
integral unimodular frame invariance, the q=z^3 rational-frame erasure,
and the nonnormal-order index square in (10). Separately verify the
plane-rational source identities and actual automorphism inverses.
No finite list of these controls is claimed to prove (17).

Primary references consulted: https://stacks.math.columbia.edu/tag/032L
(normalization finiteness), https://stacks.math.columbia.edu/tag/0BIE
(nondegenerate separable trace), https://stacks.math.columbia.edu/tag/0C1B
(relative differentials and ramification length). The mathematical
content borrowed here is standard; no priority claim is made for the
classical discriminant, different, or trace-connection identities.
