# Canonical source of the same complete global binomial defect

Status: AUTHOR PROOF, unreviewed. Universal H9 remains OPEN.
This extends 001--002: the low-degree reference-pair construction suggested
there can in fact be performed for EVERY defect. Its nonzero-source
assertion on every globally marked defect is the remaining issue.

## 1. A division operator with no rank-drop stratum

Use 001's contact data and put d=deg B, gamma_j=(S-j)/M<1 for j>=1.
Define

    L_j(W)=B W'+(1-gamma_j)B'W.                        (28)

**Lemma 9.** There is a direct sum, over the actual coefficient field K,

    K[z] = L_j(K[z]) direct-sum K[z]_(<d-1).           (29)

Both the preimage and the remainder can be computed by finite leading-term
division. There is no exceptional leading column here.

Proof. If W has degree ell, (20) shows that L_j(W) has degree ell+d-1
with leading scalar lc(B)*(ell+(1-gamma_j)d), which is nonzero for every
ell>=0. Given a polynomial r of degree n>=d-1, subtract the unique multiple
of L_j(z^(n-d+1)) cancelling its highest coefficient. Degree drops, so this
algorithm terminates with degree <d-1. A nonzero image cannot have that
small degree, proving uniqueness and directness. QED.

All denominators are lc(B) and the displayed nonzero rational numbers.
Repeated roots of an earlier H6 face and missing contact coefficients are
irrelevant to these divisions: Theorem 1 derived the needed properties of
B from the actual contact source, on each coefficient stratum.

## 2. Complete canonical reconstruction without prescribing the lower source

Fix the contact record h,k,D,m,n,Lambda,C and ANY series

    Delta=t^M(B+sum_(j>=1) d_j(z)t^(-j)), d_j in K[z].  (30)

**Theorem 10.** There exists a UNIQUE formal pair with the fixed leading
contact, with binomial defect EXACTLY (30), and with complete source

    J(F_can,G_can)=t^(S-1)(C+sum_(j>=1) rho_j(z)t^(-j)),
    deg rho_j < d-1 for every j>=1.                   (31)

Zero polynomials satisfy the degree condition. The construction is exact
coefficient by coefficient, with all nonlinear earlier-row terms retained.
It produces a formal pair, not automatically a rational pair, a finite
Laurent pair, a descended polynomial pair, or an H6 solution.

Proof by construction. Suppose earlier pair rows have been constructed;
compute their exact R_j,T_j using (6)--(7). Set e=d_j-T_j. Since B' is a
unit in K[z]/B, choose

    U0=rem_B(e*(B')^(-1)),
    V0=(e-B'U0)/(M B).                                (32)

The latter is an exact polynomial quotient. This row satisfies the defect
equation. Its actual normalized source coefficient is

    r0=R_j/C+U0'+(S-j)V0.                             (33)

Use Lemma 9 to divide r0=L_j(W)+r with deg r<d-1. Set

    U=U0-BW,       V=V0+B'W/M,                       (34)
    f_j=h'U+alpha*h V, g_j=k'U+beta*k V.

Equation (34) leaves B'U+MBV=e unchanged. Its source changes by exactly
-C L_j(W), so rho_j=C r has the prescribed degree. This constructs every
row, using only earlier rows and d_j; all equations are formal
coefficient identities, so induction gives (30)--(31) to every order.

For uniqueness, let two such pairs first differ at index j. Their defect
rows agree and their source difference is a polynomial of degree <d-1.
Theorem 7 says any nonzero such difference has degree >=d-1, a
contradiction. Theorem 6 then gives equality of their pair row. Induction
proves uniqueness. This proof also includes j=S and every kernel constant;
(32)--(34) never divide by S-j. QED.

## 3. The exact obstruction is now attached to ONE global Delta

Define, at this FIXED marked terminal contact record,

    SourceClass(Delta)=(rho_1,rho_2,...).              (35)

This is a canonical construction from the complete Delta and the fixed
contact. It is NOT asserted invariant under unrelated choices of terminal
coordinates. Adapters and deck images must be transported explicitly.

**Corollary 11.** A formal pair with this contact and this SAME Delta has
the exact source C*t^(S-1) if and only if SourceClass(Delta)=0. When it
exists it is exactly the unique canonical pair of Theorem 10.

Proof. If every rho_j vanishes, the constructed pair has the desired full
source. Conversely a pair with exact monomial source satisfies the
canonical degree condition and must equal the unique canonical pair.
QED.

This is an exact all-order equivalence in the formal polynomial-coefficient
category. It does NOT turn formal existence into original polynomial
existence. Those finite inverse-image constraints are imposed in 004.

The canonical obstructions need not be nonzero for arbitrary Delta: the
homogeneous contact itself has Delta=t^M B and SourceClass=0. It is a
necessary hostile control. The sought theorem must use the complete H6
markings, not this formal construction alone.

## 4. The full R9-02 control is already canonical

For the exact global Delta0 and the complete reference pair in 002, d=16.
Its entire source, reconstructed in (26), is

    C*t^6*(1+z*t^(-5)+t^(-16)).

Every positive-index source coefficient has angular degree <15. Therefore
Theorem 10 identifies this ENTIRE finite reference pair as the canonical
pair of its complete Delta0, not merely as a match through a finite jet:

    rho_5=C z, rho_16=C, every other rho_j=0.           (36)

This is a complete evaluation of SourceClass on that specific descended
global polynomial defect. It confirms that the nonlinear support-image
control is separated from a Keller pair by the coupled global source
invariant, rather than by support alone.

## First gap and route decision

FOLLOW THROUGH on the same downstream mission via the defect-only consumer
in 004. The reference-pair existence part is now proved for every Delta.
What is NOT proved is that every candidate satisfying the exact global H6
marks has a nonzero SourceClass, or that its zero-class canonical pair
necessarily fails finite support or original marked polynomial descent.

Thus the earlier sufficient producer in 002 section 4 has been sharpened:
no arbitrary reference-pair choice remains, but a universal nonvanishing
or marked-descent-failure theorem is still required. Neither the positive
contact theorem nor UniversalCollapse has been supplied.
