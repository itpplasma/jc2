# Horizontal idempotents classify the polynomial-descent kernel

2026-09-15. Decision: FOLLOW THROUGH; strengthen 03's injection to an exact
classification. Status: AUTHOR PROOF, independent review pending.
This is an all-polynomial theorem under the explicit smoothness/constants
hypotheses below, NOT universal H9/H10 source nonvanishing.

## 1. Frozen hypotheses

Let B=C[x,y], P nonconstant, R=C[P], K=C(P), and D=J(P,-). Assume

    (P_x,P_y)=B,      ker(D:B_K->B_K)=K.                         (1)

Put E=B/DB. For a in C let f=P-a and let pi_a be the finite set of
irreducible components of the smooth fibre P=a. They are disjoint, and

    B/fB = product_(C in pi_a) O(C),
    ker(D:B/fB->B/fB)=C^{pi_a}.                              (2)

The second equality was proved in 03 by the nonzero curve-derivation
argument. Write V_a=C^{pi_a}/C*1, the reduced component-constant space.
Its dimension is (#pi_a)-1, without any arbitrary sheet selection.

## 2. Canonical horizontal idempotents on every infinitesimal fibre

For k>=1, each component idempotent e_C in B/fB lifts UNIQUELY to an
idempotent e_C^(k) in B/f^kB. These lifts are compatible as k decreases,
are mutually orthogonal and sum to one. They satisfy

    D(e_C^(k))=0 in B/f^kB.                                 (3)

Here are elementary proofs, including an effective lifting procedure.
Starting with any polynomial representative e, replace it repeatedly by

    Phi(e)=3e^2-2e^3.

The exact identities

    Phi(e)-e=-(2e-1)(e^2-e),
    Phi(e)^2-Phi(e)=(e^2-e)^2*(4e^2-4e-3)                  (4)

double the f-adic accuracy at each step. Thus a finite number of polynomial
operations gives an idempotent modulo f^k. If two commuting idempotents
have nilpotent difference, their products e(1-e') and e'(1-e) are
nilpotent idempotents, hence zero; therefore e=e'. This proves uniqueness.
Products and sums of the lifted orthogonal component idempotents then
have their required values by the same uniqueness. Differentiating e^2=e
gives (2e-1)De=0, and (2e-1)^2=1, proving (3). No rational function of P
is used to construct these polynomial jets.

### Theorem 1: exact horizontal-jet algebra

For every k>=1, there is a canonical R/f^kR-algebra isomorphism

    ker(D:B/f^kB->B/f^kB)
       = direct_sum_(C in pi_a) e_C^(k)*(R/f^kR)
       ~= (R/f^kR)^{pi_a}.                               (5)

Proof. The displayed right side is horizontal by Df=0 and (3). For the
reverse inclusion, reduce a horizontal element modulo f and use (2).
Subtract the corresponding scalar combination of e_C^(k). The remainder
is f*v. Since f is a nonzerodivisor in B, D(f*v)=0 modulo f^k implies
Dv=0 modulo f^(k-1). Induction gives the required polynomial in f on each
component. The same induction proves uniqueness, or compare the first
nonzero coefficient in f and use the independent component idempotents
modulo f. QED.

This is stronger than merely choosing independent constants on local
sheets: all constants are lifted through the ACTUAL nilpotent fibre
algebra B/f^kB, and horizontality is proved there.

## 3. Exact finite-pole-order source quotient

There is a canonical isomorphism

    E[f^k] ~= ker(D:B/f^kB->B/f^kB)/(R/f^kR).              (6)

It sends a horizontal numerator g modulo f^k to [Dg/f^k] in E. The
quotient on the right is by the DIAGONAL copy of R/f^kR.

Proof. Dg/f^k is polynomial by horizontality. Changing the polynomial
lift g by f^k h changes the source by Dh. Every class killed by f^k has
a representative beta with f^k beta=Dg, so the map is onto.
If Dg/f^k=Dh, then D(g-f^k h)=0. By (1), g-f^k h belongs to B intersect K,
which equals R: a nonpolynomial rational function of P has a pole on some
nonempty fibre divisor and cannot be a plane polynomial. Thus the kernel
is precisely the diagonal R/f^kR. Conversely every such diagonal
polynomial is killed by D. QED.

Combining (5)--(6) yields the promised strengthening of 03:

    E[f^k] ~= (R/f^kR) tensor_C V_a.                      (7)

In particular dim_C E[f^k]=k*(#pi_a-1), not just an upper bound.
The successive principal-part map in 03 is SURJECTIVE. Its surjectivity
is supplied by the horizontal idempotent lifting above, which 03 did not
assume or establish.

Under (7), the inclusion E[f^k] -> E[f^(k+1)] is multiplication by f on
the first factor: a primitive g/f^k is represented at the next level by
f*g/f^(k+1), and the idempotent lifts are compatible. All these statements
are R-linear, not just identities of dimensions.

## 4. The global localization kernel as explicit local cohomology

The direct limit of R/f^kR under multiplication by f is R[1/f]/R, via
[g] at level k -> g/f^k mod R. The R-torsion of any R-module decomposes
canonically into its (P-a)-primary pieces: factor an annihilating polynomial
and apply Bezout identities to its coprime factors. Each element has only
finitely many nonzero primary parts. Consequently

    ker(E -> B_K/D(B_K))
       ~= direct_sum_(a in C) (R[1/(P-a)]/R) tensor_C V_a.           (8)

The quotient R[1/f]/R is exactly H^1_(f)(R), computed by the two-term
Cech complex R -> R[1/f]. Thus (8) is a CONCRETE local-cohomology
identification with coefficients in reduced fibre-component constants.
There is no appeal to a hypothetical infinity cover or to ordinary
nonvanishing of dQ. The support is the VERTICAL divisor over the P-line.

The sum may be written over the disconnected fibres only. No finiteness
of their number is needed for this theorem or asserted without proof.
Every supplied rational primitive has finite denominator support and
finite order, so its own obstruction lies in a finite-dimensional piece
(7). Under a relabeling of fibre components the vector space V_a and the
idempotent description transform together; (8) is independent of labels.

### Corollaries

(a) Under (1), the localization kernel is zero if and only if EVERY finite
    fibre of P is connected. The reverse implication, not proved in 03,
    follows by choosing a nondiagonal component idempotent modulo f.
(b) If one smooth fibre is disconnected, E is NOT a finite R-module:
    its f-primary torsion has elements of every exact order f^k by (7).
(c) Generic de Rham exactness can lose an entire divisible primary module,
    not merely one finite-dimensional constant correction. A finite bounded
    coefficient model must therefore be kept on its literal parameter base;
    it cannot claim to encode this whole ambient kernel as a finite R-module.

## 5. Exact source computation and a finite residue dual

For P_b=x(1+x^b y), put Z=1+x^b y. The fibre P_b=0 has components x=0
and Z=0. The rational source primitive is

    q=1/(b*x^b)=Z^b/(b*P_b^b),       Dq=1.

Modulo P_b^b, the horizontal numerator Z^b/b equals 1/b on the formal
x=0 component and 0 on the formal Z=0 component. To see this without
assuming an unproved expansion: on the first component Z is a unit,
x=P_b/Z, hence Z-1=x^b y is divisible by P_b^b; on the second x is a
unit, hence Z=P_b/x. These equalities hold in the corresponding factors
of B/P_b^b. The source class is therefore exactly

    [1] <-> (1/(b*P_b^b) mod R) tensor [(1,0)]              (9)

under (8). This reproves its annihilator (P_b^b) with the FULL horizontal
jet algebra, not merely its leading component vector.

For a fixed pole bound k, the principal-parts pairing

    <q(f),w(f)> = Res_(f=0) q(f)*w(f) df,
    q in f^-k C[f]/C[f], w in C[f]/f^k,                   (10)

is perfect: f^-j pairs with f^(j-1), for 1<=j<=k. Pair V_a with its
ordinary finite dual. For (9), the test w=f^(b-1) and the component
difference functional (c1,c2)->c1-c2 gives 1/b, or kappa/b for the
source kappa. The pole/jet order b is explicit. No free sheet selector
with an unaccounted pole budget has been introduced.

## 6. Marked-complex compatibility and the actual remaining gap

The finite literal quotient in 01--02 maps to E, and (8) identifies the
part of its source obstruction lost on passage from B to B_K. The other
kernel layers in 02 still matter: removing all vertical poles may produce
a polynomial primitive OUTSIDE the allowed support/face marks. Neither
horizontal idempotent lifts nor their polynomial representatives are
asserted to lie in M_allowed. Their support cost must be retained in any
such use. Thus this theorem does not replace the finite marked complex by
an enlarged primitive lattice.

The original H6/R7 chart-chain identification transports the literal map,
not all independent local component choices. The bottom cochain and H5
row quotient remain the comparison maps in 05; B16 additionally retains
its nonlinear square graph. Equation (8) explains one global integral
layer precisely but does not assert every calibration lives only in that
layer.

For a universal contradiction one still needs to force either a nonzero
component principal part in (8), or a nonzero remaining bounded-mark class,
on EVERY actual nontrivial corner. An actual Keller mate Q makes both
obstructions vanish. No statement in (5)--(10) already proves they cannot
vanish under the full H9/H10 marks.

## 7. Frozen predictions for the next exact checker

Verify the polynomial lifting identities (4). For b=1,2,3 and pole orders
k=1,...,4, start at the actual component separator Z=1+x^b y, whose error
Z^2-Z=x^(b-1)*y*P_b is divisible by P_b. Iterate Phi until accuracy >=k.
The resulting polynomial e must satisfy e^2-e in (P_b^k) and De in
(P_b^k). Its residues must be 1 on x=0 and 0 on Z=0. The source De/P_b^k
must be polynomial and be killed modulo DB by P_b^k. Its top nondiagonal
component values prove exact pole order k by the written theorem.
The implementation must check polynomial divisibility, not merely cancel
fractions and label the outcome polynomial. Finite tests are controls for
the all-k proof above, not the proof itself.
