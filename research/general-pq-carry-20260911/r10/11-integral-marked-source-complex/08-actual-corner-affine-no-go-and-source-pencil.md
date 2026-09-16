# Actual-corner affine no-go and the integral source-pencil replacement

2026-09-15. Decision: PIVOT from an impossible literal factorization to a
pointed two-column object and its honest kappa-proportional quotient.
Status: AUTHOR PROOF; independent review pending. Universal nonvanishing
on every admissible corner is NOT asserted.

## 1. The affine caveat is real on the ACTUAL corner, not just a toy

Freeze a smooth complex polynomial P in the actual rectangle of 07:
its corner is (mU,mV), its corner coefficient is nonzero, U,V>0. Let
1<m<n be coprime, M=M_n the full Q rectangle, and let Bq=d include the
actual top coefficient mark

    [x^(nU)y^(nV)]q=tau_n,    tau_n!=0.                    (1)

All other literal marks are retained. Let

    T=(D_P,B), E=coker T,
    c0=[(0,d)], c1=[(1,0)], [beta_kappa]=c0+kappa*c1.       (2)

### Theorem 1: no zero-source marked completion

Under these hypotheses c0!=0. Therefore the LITERAL full source class
[beta_kappa] in E[kappa] is NOT divisible by kappa.

Proof. A zero-source polynomial q in M is a combination of powers
1,P,...,P^floor(n/m), by 07. Since m does not divide n, every such power
has zero coefficient at (nU,nV). It cannot satisfy (1). Thus (0,d) is not
in im T. Evaluation at kappa=0 then proves nondivisibility. QED.

This is an actual-scope falsifier of the proposed equality
[beta_kappa]=kappa*c inside the UNCHANGED literal coker. It does NOT prove
that no useful quotient, source detector, or universal obstruction class
can exist. A quotient can kill c0 and retain a valid necessary obstruction;
the exact information lost must be recorded.

### Theorem 2: at most one source scalar for fixed P and fixed marks

The full affine-linear system D_P q=kappa, Bq=d has at most one scalar
kappa for which it is soluble. Zero is not such a scalar.

Proof. If q_i have sources kappa_i and the same marks, then
kappa_2*q_1-kappa_1*q_2 is homogeneous. Its top coefficient is
(kappa_2-kappa_1)*tau_n and must be zero by the same power bound.
Consequently kappa_1=kappa_2. The zero-source case is Theorem 1. QED.

Thus kappa and the nonzero face normalization must not be normalized
independently while holding P fixed. This is not a claim that an actual
Keller solution exists on any of these corner fibres.

## 2. The canonical source plane

Over the literal coefficient-parameter ring A of 01, define

    Gamma:A^2 -> E,    (s,kappa) |-> s*c0+kappa*c1.         (3)

This is a finite presented pointed-module object on the same coefficient
ring; it introduces no C(P) coefficients. The fixed normalization is the
line s=1. A complete marked polynomial solution necessarily gives
Gamma(1,kappa)=0, with kappa a unit. The full nonlinear graph equations
remain imposed on the same q variables, as in 04.

Over each smooth complex corner fibre, c0!=0 by Theorem 1. Hence the
following are exact alternatives for the affine-linear part:

- c0 and c1 are independent: no source scalar works;
- c1=0: no source scalar works, since c0!=0;
- c1=lambda*c0 with lambda!=0: exactly kappa=-1/lambda works.

These follow directly from (2). The last alternative asserts existence
only of a solution to the specified complete AFFINE-LINEAR matrix system;
any nonlinear H9 conditions must still be checked. Over nonreduced A do
not replace the source incidence by field rank conditions.

The canonical exterior class c0 wedge c1 in exterior^2 E detects the
first alternative on a field fibre. Its vanishing alone is insufficient:
it does not distinguish the second and third alternatives. This gives
a precise finite source-plane replacement, not an unproved claim that
one selected rank stratum covers all admissible corners.

## 3. A genuine kappa-proportional INTEGRAL quotient class

Introduce ONE scalar s which scales ALL affine mark values together.
It is not a polynomial in P and does not enlarge the monomial support M.
Define the finite complex

    K_proj: M direct-sum A --T_proj--> F direct-sum N,
    T_proj(q,s)=(D_P q, Bq-s*d),
    E_proj=coker T_proj, alpha=[(1,0)].                   (4)

Then

    E_proj=E/(A*c0),
    image([beta_kappa])=kappa*alpha.                      (5)

Every actual marked completion q gives

    T_proj(q,1)=(kappa,0),

so kappa*alpha=0 is a NECESSARY condition for every actual polynomial
Keller mate. If alpha survives on every admissible fibre with kappa a
unit, that is a valid universal contradiction. No denominator in P,
independent endpoint scale or artificial root-sheet selector was added.

There is an exact sequence

    0 -> A*c0 -> E -> E_proj -> 0,                       (6)

where A*c0 means its actual cyclic IMAGE submodule, not an assumed copy
of A on a possibly nonreduced parameter base. The rightmost presentation
commutes with arbitrary coefficient base change, exactly as in 01.

### Information deliberately not hidden

Vanishing of alpha permits Bq=s*d with arbitrary s; it is not by itself
equivalent to the fixed normalization s=1. To restore the EXACT original
system retain the graph equations

    T_proj(q,s)=(kappa,0), s-1=0,
    all nonlinear marks, all required unit relations.     (7)

Their incidence algebra is isomorphic to 04's R_inc by eliminating s.
The corresponding Koszul complex therefore has the same exact source
certificate criterion. There is no silent projective closure or discarded
s=0 stratum in the exact object.

The toy P=x, mark [y]Q=1 has full source class kappa-1 but E_proj=0;
the missing equation s=1 is exactly what selects kappa=1. For P=x with
mark [y^2]Q=1, the complete raw primitive Q=kappa*y has s=0 only; c1=0,
c0!=0 and no fixed normalized source exists. These controls distinguish
the valid necessary quotient test from a false equivalence.

## 4. Functoriality and calibrations

The binomial chart maps of 01 carry the extra column (0,-d) to that SAME
column with transported mark coordinates, and carry (1,0) by the actual
Jacobian multiplier. Therefore (4)--(6) are functorial under the literal
plane-to-chart isomorphisms. The Rees construction can homogenize the
extra column along with every other column, retaining saturation on each
coefficient fibre. The original raw Rees class maps to this quotient;
it is NOT falsely identified with it as an isomorphism.

The H5 reduced discrepancy already has zero constant source part and
retains its kappa*(-1/9) class. Its reduction is a necessary obstruction
map and may legitimately kill a nonzero full affine class c0. The bottom
cochain retains its actual affine defect. B16 homogenization, if used,
must be done on the original plane-Q presentation BEFORE its nonlinear
square/residual graph; one cannot rescale the residual coefficients as
though all their weights were equal. The full graph of 04 retains these
constraints. The positive-contact calibration still retains both failed
source rows; adding a mark-only column cannot remove those Jacobian rows.

For the smooth P_b controls of 02, the unmarked source [1] is nonzero,
so alpha remains nonzero even after (4): a mark-only auxiliary column
cannot produce D_P q=1. This supplies an actual nonzero kappa-proportional
integral quotient source class on the whole proved calibration family.

## 5. Exact terminal obligation after the repair

A successful universal proof may now establish alpha!=0 on every actual
corner; or, on any fibre where alpha=0, establish c1=0; or use the exact
normalization/nonlinear incidence (7) to exclude the remaining nonzero
collinear case. Theorem 1 alone is NOT that contradiction: c0 can cancel
kappa*c1, and the third alternative above is precisely the unsolved
possibility. No finite computation or the word cohomology closes it.

This note proves the impossibility of the unmodified affine factorization,
constructs its precise integral replacement and shows its source-vanishing
implication. It does not claim impossibility of every conceivable universal
class, nor that H9/H10 have been closed.
