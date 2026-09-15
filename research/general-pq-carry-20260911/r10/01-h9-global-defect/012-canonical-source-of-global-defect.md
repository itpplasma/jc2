# Canonical source of the same complete global binomial defect

Status: AUTHOR PROOF, unreviewed. Universal H9 remains OPEN.
This extends the one-defect source-compatibility machinery already present on
this branch: the low-degree reference-pair construction can be performed for
EVERY complete defect. Its nonzero-source assertion on every globally marked
defect is the remaining issue.

## 1. A division operator with no rank-drop stratum

Use the branch contact data and put `d=deg B`,
`gamma_j=(S-j)/M<1` for `j>=1`. Define

    L_j(W)=B W'+(1-gamma_j)B'W.                         (1)

**Lemma 12.1.** Over the actual characteristic-zero coefficient field K,

    K[z] = L_j(K[z]) direct-sum K[z]_(<d-1).            (2)

Both the preimage and the remainder are obtained by finite leading-term
division. There is no exceptional leading column.

Proof. If `W` has degree `ell`, then `L_j(W)` has degree `ell+d-1` with
leading scalar

    lc(B)*(ell+(1-gamma_j)d)*lc(W),                     (3)

which is nonzero for every `ell>=0`. Given a polynomial of degree at least
`d-1`, subtract the unique multiple of `L_j(z^(n-d+1))` cancelling its top
coefficient. Degree drops, so the algorithm terminates with degree `<d-1`.
A nonzero image cannot have that small degree, proving uniqueness and the
direct sum. QED.

The only denominators are `lc(B)` and the displayed nonzero rational numbers.
Repeated roots of an earlier H6 face and missing contact coefficients are
irrelevant to this division: the branch theorem deriving `(B,B')=(1)` and
`deg B=(mn-m-n)E+1` uses the actual nonzero terminal contact source.

## 2. Complete canonical reconstruction without prescribing lower source

Fix the contact record `h,k,D,m,n,Lambda,C` and ANY bounded-above series

    Delta=t^M(B+sum_(j>=1) d_j(z)t^(-j)), d_j in K[z].   (4)

**Theorem 12.2.** There exists a UNIQUE formal pair with this leading
contact, complete binomial defect exactly (4), and complete source

    J(F_can,G_can)=t^(S-1)(C+sum_(j>=1) rho_j(z)t^(-j)),
    deg rho_j < d-1 for every j>=1.                     (5)

Zero polynomials satisfy the degree bound. The construction is exact row by
row and retains every nonlinear contribution from earlier rows. It produces
a formal pair; it does not by itself imply a finite Laurent pair, a rational
pair, original polynomial descent, or an H6 solution.

Proof. Suppose rows below `j` have been constructed and compute the exact
nonlinear defect and source contributions from those earlier rows. Let `e`
be the desired defect row minus the already determined defect contribution.
Choose `U0` modulo `B` from

    B' U0 = e mod B,                                     (6)

using the inverse of `B'` in `K[z]/(B)`, and define

    V0=(e-B'U0)/(M B).                                   (7)

This quotient is polynomial. The normalized source remainder produced by
`U0,V0` is a polynomial `r0`. By Lemma 12.1 write uniquely

    r0=L_j(W)+r,       deg r<d-1.                        (8)

Replace

    U=U0-BW,          V=V0+B'W/M.                       (9)

Then `B'U+MBV=e`, while the source changes by exactly `-C L_j(W)`.
Consequently the new source coefficient is `rho_j=C r`, of degree `<d-1`.
The usual invertible contact matrix reconstructs the unique pair row from
`U,V`. This constructs all rows recursively.

For uniqueness, suppose two pairs satisfying (4)--(5) first differ at row
`j`. Their defect-row difference is zero, and their source-row difference
has degree `<d-1`. The fixed-defect source-rigidity theorem on this branch
says any nonzero such difference has degree at least `d-1`; hence it is zero.
The fixed-source/fixed-defect row uniqueness then forces the pair rows equal,
a contradiction. This includes the resonance `j=S`; no division by `S-j`
is used. QED.

## 3. Canonical source class of ONE global defect

Define at this fixed marked terminal contact

    SourceClass(Delta)=(rho_1,rho_2,...).               (10)

This is canonical for the chosen terminal contact coordinates. It is not
asserted invariant under unrelated coordinate choices; actual adapters and
deck actions must be transported explicitly.

**Corollary 12.3.** A formal pair with this contact and this SAME complete
`Delta` has exact monomial source `C*t^(S-1)` iff

    SourceClass(Delta)=0.                               (11)

When it exists it is the unique canonical pair of Theorem 12.2.

Proof. If all `rho_j` vanish, the constructed pair has the desired source.
Conversely any pair with exact monomial source satisfies the degree condition
in (5), hence equals the unique canonical pair. QED.

This is an exact all-order equivalence in the polynomial-angular formal
category. It does not turn formal existence into source polynomial descent.
The complete finite inverse-image constraints remain separate.

The canonical obstructions cannot be nonzero for arbitrary unmarked defects:
the homogeneous contact itself has `Delta=t^M B` and SourceClass zero. Thus
any universal H9 contradiction must visibly use the complete H6/U1 marks.

## 4. Evaluation on the descended R9-02 hostile control

For the explicit `(m,n,E,D)=(3,4,3,1)` descended control, `deg B=16` and its
complete transformed Jacobian is

    C*t^6*(1+z*t^(-5)+t^(-16)).                         (12)

Every positive-index source coefficient has angular degree `<15`. Therefore
Theorem 12.2 identifies the entire displayed finite pair as the canonical
pair of its complete global defect, with

    rho_5=C*z,   rho_16=C,   rho_j=0 otherwise.          (13)

This evaluates SourceClass on the SAME descended global polynomial defect,
not merely on a terminal contact jet. The fixed-defect fibre is therefore
excluded by the source class at row five.

## Exact remaining obligation

The arbitrary-reference-pair ambiguity is removed: every complete defect has
a unique canonical source class. What remains is to prove that every defect
satisfying ALL original H6/translated-U1 polynomial-image and endpoint marks
either has nonzero SourceClass, fails the finite-support caps, or reconstructs
a pair violating one of those exact marks.

That all-marked nonvanishing/descent theorem is not proved here. Accordingly
this checkpoint is AUTHOR PROOF and does not claim UniversalCollapse or JC2.
