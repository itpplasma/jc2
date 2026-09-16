# Universal Jacobian-kernel rank and an exact marked minor cover

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF relative to the explicitly
quoted CMW centralizer theorem. Universal H10 remains OPEN.**
Base main: 2eee20e8262c66033c8242ba76061f175d71436d.
Decision: INVENT NEW PATH inside determinantal fallback B, rather than
attempting more fixed degree families or another unmarked local dual.

## 1. One published input, at exactly its proved scope

Use Cheng--McKay--Wang, *Younger mates and the Jacobian conjecture*,
Proc. Amer. Math. Soc. 123 (1995), 2939--2947, Theorem 1,
DOI 10.1090/S0002-9939-1995-1257100-4:

    P,Q,H in C[x,y], J(P,Q) in C^*, J(P,H)=0
        imply H in C[P].                                             (CMW)

A nonunit source is not covered. The theorem does not assert that (P,Q)
is an automorphism. It is an established centralizer result, not JC2.

Provenance check on 2026-09-15: the author-deposited full text of the
original paper was read, including Theorem 1 and its proof on page 2940,
via the ResearchGate author full-text record. The publisher endpoint
returned HTTP 403. The precise statement was independently corroborated
by V. Moskowicz, *The two-dimensional Centralizer Conjecture*,
arXiv:1802.04685v2, abstract and introduction. CMW is QUOTED-CHECKED here;
its derivation-extension/Bass input is NOT reproved in this note.

The general integral-domain centralizer conjecture mentioned by Moskowicz
is NOT assumed. The nonreduced finite-module statement in section 5 is
proved below using the actual unit leading corner and a finite minor
cover; it is not advertised as that broader conjecture.

## 2. Raw source rectangle and an actual polynomial kernel frame

Let A0 be a finitely generated C-algebra carrying all stated F/face
parameters and explicit inverses for prescribed nonzero face scalars.
It may be reducible or nonreduced. Work first in the original source
coordinates, where P has support in

    [0,mU] x [0,mV],

and the coefficient tau of x^(mU)y^(mV) is a unit. The H6 markings give
this complete top-corner coefficient, not just separate x/y degree bounds.
The raw G module is

    E=A0{ x^i y^j : 0<=i<=nU, 0<=j<=nV },
    N=(nU+1)(nV+1).

It is exactly the module of note 01 through the full translated binomial
dictionary. No source mark is deleted by using these source coordinates.
Put

    d=floor(n/m), c=d+1, r=N-c.

Every P^k for 0<=k<=d belongs to E and satisfies J(P,P^k)=0.
These are ACTUAL global polynomial columns, not formal root modes.

**Lemma 1 (global split power frame).** The vectors 1,P,...,P^d extend
to a basis of E over A0, without a coefficient fraction field.

Proof. The monomial x^(mU)y^(mV) is the unique highest total-degree
monomial in P, with unit coefficient tau. For k=0,...,d select the
pivot monomial x^(kmU)y^(kmV). The matrix of the indicated powers on
these pivot rows is upper triangular: an exponent of total degree
km(U+V) cannot occur in P^l when k>l. Its diagonal is 1,tau,...,tau^d.
Replace those c monomials in the raw monomial basis by 1,P,...,P^d and
keep every other monomial. The resulting N-by-N change matrix S has
unit determinant (up to sign, tau^(d(d+1)/2)). Thus it is invertible
over A0. QED.

Write S=[Kpow|Vraw], where the first block has those actual powers.
Let L be the COMPLETE raw Jacobian coefficient matrix. It is exactly
L_F from note 01 after the source inverse and its nonzero monomial
Jacobian multiplier; these injective coefficient changes preserve its
kernel and rank. Then

    L S = [0 | Cmat],                                                 (1)

where Cmat has exactly r columns. Keep all the source and zero rows.

## 3. Universal exclusion of extra Jacobian-kernel rank drops

**Theorem 2.** At EVERY complex fibre of the complete source system with
J(P,Q)=kappa!=0 and these raw bounds,

    ker L = span_C{1,P,...,P^d},
    rank L = rank Cmat = r.                                          (2)

Proof. CMW gives H=p(P) for any H in ker L. If deg p=k, then the
x-degree of p(P) is k*mU: P has exact x-degree mU and its leading
x coefficient is nonzero, so different powers cannot cancel that
highest x-degree. Since H has x-degree at most nU, k<=floor(n/m).
The converse is the actual power frame from Lemma 1. Its independence
proves (2). The proof uses every coprime 1<m<n at once; coprimality is
not needed for this particular lemma. QED.

Let D be the ideal of all r-by-r minors of Cmat. The theorem excludes
EVERY stratum D=0 from the nonzero-source incidence. This is not a
claim about a generic rank. Every potential complete Keller fibre lies
in the union of ALL the explicitly specified minor opens D(delta_I).

For a fixed finite polynomial presentation I_complete of all source,
mark and H9 equations, with the other scalar inverses adjoined, it follows
that for some finite exponent N0

    kappa^N0 in I_complete + D.                                      (3)

This statement concerns the EXTRA-KERNEL rank-drop sector only.
Proof: I_complete+D has no geometric point with kappa!=0 by (2);
apply the elementary localization/Nullstellensatz argument of note 02.
This does not imply kappa^N belongs to I_complete alone.

The proof gives an all-label theorem that the extra-kernel sector is empty.
It does not provide a small exponent, a printed polynomial certificate for
(3), or an exclusion on the remaining maximal-rank locus.

## 4. Exact elimination on every surviving minor open

Retain the FULL mark block B and source vector (b_marks,b_J), including
both endpoints. Write in the actual raw basis from Lemma 1

    B S=[Bpow | Braw],
    Q=Kpow*a+Vraw*z,

where a has c entries and z has r entries. The complete affine-linear
system is exactly

    Cmat*z=b_J,
    Bpow*a+Braw*z=b_marks.                                           (4)

Choose any r-row minor delta_I=det(C_I) and adjoin its explicit inverse.
This is an open of the coefficient scheme, NOT its fraction field.
All opens are retained, and their omitted common closed stratum was
excluded by Theorem 2 using kappa!=0. Put

    z_I=adj(C_I)*(b_J)_I.

Then (4) is exactly equivalent on this open to

    Cmat*z_I-delta_I*b_J=0,
    delta_I*Bpow*a=delta_I*b_marks-Braw*z_I,                           (5)

with reconstruction

    Q=Kpow*a+Vraw*z_I/delta_I.                                       (6)

Every row of the first equation is retained, not just the pivot rows.
Every original mark occurs in the second equation. Any nonlinear H9
relations are imposed on the SAME reconstructed Q in (6), with powers
of the named delta_I cleared and its inverse variable retained. This
preserves source parameters depending nonlinearly on P; it does not
replace them by independent constants.

**Theorem 3 (all-strata finite compression).** Over every actual nonzero
Keller fibre, (5)--(6) replace the N raw G coefficients by at most
floor(n/m)+1 polynomial-composition parameters, on a finite cover with
no missing Jacobian rank-drop stratum. Conversely every solution of a
covered system (5), all its marks and its exact H9 equations reconstructs
a solution of the original complete system.

Proof. C_I is invertible on its stated open, so z=z_I/delta_I is forced.
Substitution in all remaining rows gives precisely (5). Theorem 2 ensures
that every original nonzero-source point lies on at least one open.
The converse follows by substitution into (4) and then the unimodular
source inverse. QED.

In particular, over a field

    rank T = r + rank(Bpow).                                         (7)

Any remaining rank variation of the full marked T is exactly that of
the SMALL composition-mark matrix Bpow, not an unexplained extra
Jacobian kernel. Bpow is not assumed constant rank. Its zero/minor
strata must still be covered or retained in incidence form.

## 5. Why the construction also retains nonreduced strata

Let A be the complete finite-type source incidence algebra with kappa
inverted, including every retained mark and H9 relation. If it is zero,
the following module assertions are vacuous. Otherwise, at each maximal
ideal its residue field is C, and Theorem 2 says that some delta_I is
nonzero. Therefore the ideal of all delta_I is the unit ideal in A,
not just an ideal whose generic fibre is nonzero. Choose finitely many
alpha_I in A with sum alpha_I*delta_I=1. Let P_I select the rows I and put

    Left=sum alpha_I*adj(C_I)*P_I.

Then Left*Cmat=Id_r, by direct multiplication. Hence Cmat is a split
injection over A, its cokernel is projective, and

    ker(L:E_A -> target_A)=A{1,P,...,P^d}.                            (8)

These assertions follow from the literal matrices and hold with all
nilpotents present. No theorem about arbitrary ring centralizers was
smuggled in. Equations (5)--(6) already give explicit finite open charts
for the same assertion without needing the global alpha_I coefficients.

This proof does not assert Rees-image flatness at its X=0 or Y=0 boundary.
The saturation/base-change issue of note 02 remains a separate question.

## 6. Filtration warning and the link back to the raw Rees target

S is an exact A0-linear change among actual global columns. It is not
asserted to be a simultaneous diagonalizing basis for the two filtrations
of note 01. Transport BOTH filtrations through S, or reconstruct (6) in
the original raw basis before homogenizing. Giving each P^k a guessed
single degree and deleting its lower homogeneous components would lose
the legal-cancellation information that the primary Rees strategy needs.

The same rule applies to the new source block of 03: it may be appended
to (5), but is a consequence of the full source, and cannot replace those
rows. The descended control of 04 explicitly forbids that shortcut.

## 7. Controls and predictions before execution

A checker will independently build coefficient matrices, actual power
columns and all retained marks, then verify these predictions:

1. For F=x^2+s*y and the exact source mate Q=-x, kappa=s, the generic
   nonzero-source kernel in a bounded rectangle has only the allowed
   powers. At s=0 it acquires extra commuting x columns; kappa is then
   zero, so this is a required rank-drop control, not a counterexample.
   This control is not claimed to be an H6 minimal counterexample corner.
2. The zero-source composition F=(xy)^2,Q=(xy)^3 has extra raw kernel
   beyond 1,F. The nonzero-source hypothesis must not be erased.
3. For F=x+eps*y^2,Q=y over eps^2=0, the exact matrix kills every
   retained F power and the complementary matrix has a unit minor;
   there is no new nilpotent kernel. This is a base-change control,
   not an H6 corner realization.
4. Adding a mark must change the full rank exactly through Bpow, and
   the recovered Q must satisfy every row, not just the chosen minor.
5. A constant actual source can lie in the image on these calibration
   opens. Maximal rank and a smaller presentation do not prove H10.

## Exact new boundary

The raw Jacobian EXTRA-KERNEL rank-drop sector is now excluded uniformly,
relative to the published CMW theorem. The remaining H10 task is the
maximal-rank source compatibility on the complete marked minor charts
(5), including every Bpow rank stratum and the exact H9 equations.
No source-survival theorem on those opens, no marked complexity decrease,
and no universal kappa^N certificate for I_complete itself is proved here.
