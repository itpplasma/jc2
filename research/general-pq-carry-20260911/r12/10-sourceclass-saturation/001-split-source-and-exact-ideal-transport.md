# Split source coordinates and literal ideal transport

Status: AUTHOR PROOF; independent review and repository gate pending.
Universal H9/H10 exclusion: OPEN. This note proves exact structural and certificate-transport theorems, not a saturated unit identity for every actual record.
Base: 4e547206fa4cb54efb3dbe521851959da1bd8575.

## 1. Literal setting

Let A be a commutative Q-algebra, including algebras with nilpotents. Fix the contact data of R10-01 notes 001 and 005:

    alpha=mD, beta=nD, S=(m+n)D, M=mnD>S,
    C=beta*h'*k-alpha*h*k' in A^*,
    B=k^m-Lambda*h^n, d=deg B>=2.

The leading coefficient of B is a unit. R10-01/005 constructs an explicit identity B'*I+B*J=1 in A[z], using only prescribed contact units. Its proof is polynomial and is an author-proof input here, not a claimed independent review or project promotion. The arguments below also apply to any B,S,M with these displayed algebraic properties. No fraction field is used.

For j>=1 set gamma_j=(S-j)/M<1 and

    L_j(W)=B*W'+(1-gamma_j)*B'*W,
    Q=A[z]_{<d-1}.

If W has degree ell, the coefficient of z^(ell+d-1) in L_j(W) is

    lc(B)*lc(W)*(ell+(1-gamma_j)*d).

The multiplier of lc(W) is a UNIT: its second factor is a strictly positive rational number. This statement also applies when lc(W) is a nonzero zero divisor. Leading cancellation gives a finite, unique decomposition

    A[z]=L_j(A[z]) direct-sum Q.                       (1)

Write pi_j for the remainder. This is an A-linear projection defined by divisions only by the displayed units. Fixed degree overestimates make it commute with every base change, including specialization to nilpotent rings.

## 2. A split exact row complex, including source resonance

Define

    Theta_j(U,V)=(U'+(S-j)*V, B'*U+M*B*V).             (2)

For e in A[z], construct

    U0=rem_B(e*I),
    V0=(e-B'*U0)/(M*B),
    D_j(e)=pi_j(U0'+(S-j)*V0).                        (3)

The division in V0 is exact. Different polynomial defect lifts differ by
(BW,-B'W/M), so their normalized sources differ by L_j(W). Consequently D_j is independent of the chosen defect lift or Bezout inverse.

**Theorem 1 (split source/defect cokernel).** The sequence

    0 -> A[z]^2 --Theta_j--> A[z]^2 --omega_j--> Q -> 0,
    omega_j(q,e)=pi_j(q)-D_j(e),                      (4)

is split exact for every j>=1. Its specified right splitting is r |-> (r,0). Moreover

    sigma(r)=B'*integral_0^z r,
    D_j(sigma(r))=r,                                 (5)

so D_j is itself split surjective and

    A[z]=ker(D_j) direct-sum sigma(Q).                 (6)

Every map and every splitting commutes with arbitrary base change. In particular j=S is included; there is no division by S-j.

Proof. If B'U+MBV=0, reduce modulo B. Since B' is invertible there, U=BW. Multiplication by B is injective because its leading coefficient is a unit; hence V=-B'W/M. Its source is L_j(W). Formula (1) shows that a zero source forces W=0, proving injectivity in (4).

Given (q,e), take (U0,V0) from (3), and divide

    q-U0'-(S-j)V0=L_j(W)+r, r in Q.

Then r=omega_j(q,e). If r=0, the pair (U0+BW,V0-B'W/M) maps to (q,e). This proves exactness, with an explicit inverse on the kernel. Since pi_j restricts to the identity on Q, r |-> (r,0) splits the last map.

For (5), put U=integral_0^z r and V=0. Its defect is sigma(r) and its source is r, already in Q, so (4) gives D_j(sigma(r))=r. This also proves (6). The constructions are linear polynomial operations and unit-leading-term divisions; all kernel assertions follow from specified splittings, not from a flatness assumption on the base change. QED.

**Consequence.** The unrestricted row cokernel is free of rank d-1, has zero annihilator, has Fitt_i=0 for i<d-1 and Fitt_i=A for i>=d-1, and has no positive Tor against any A-module. These properties belong to the MODULE, not to a marked source section of it. They do not distinguish an actual forbidden source from zero. A coefficient-dependent torsion obstruction cannot come from this unrestricted row cokernel alone.

The elementary Fitting facts can also be found in the Stacks Project, tags 07Z6/07ZA; here they follow directly from the displayed finite free cokernel. This does not identify the complete H10 marked cokernel with Q.

## 3. Nonlinear canonical source coordinates are triangularly split

Let a finite radial jet d_1,...,d_N have arbitrary polynomial angular coefficients. The complete lower nonlinear contributions R_j,T_j are those of R10-01/001, evaluated on the canonical earlier pair rows; neither is truncated within a row. The normalized canonical source is

    r_j=rho_j/C
       =D_j(d_j)+psi_j(d_1,...,d_(j-1)),
    psi_j=pi_j(R_j/C)-D_j(T_j).                       (7)

This follows by applying pi_j to the source of a defect lift of d_j-T_j. Only earlier rows occur in psi_j.

**Theorem 2 (nonlinear split-coordinate theorem).** For every N, over every A-algebra, the natural map

    (d_1,...,d_N) |-> ((k_1,r_1),...,(k_N,r_N)),
    k_j=(1-sigma*D_j)d_j in ker(D_j),                 (8)

is a bijection on polynomial-row jets. Its inverse is the explicit triangular recursion

    d_j=k_j+sigma(r_j-psi_j).                         (9)

The maps are polynomial on each finite coefficient calculation and commute with arbitrary base change. The zero-source jets are therefore exactly the product of the kernel parameters k_j, with r_j=0.

Proof. Equation (6) decomposes d_j uniquely. Equation (7) shifts its Q-coordinate by a polynomial in the preceding rows. Solving successively gives (9), and (5) checks both inverse compositions. The all-ring canonical reconstruction makes every psi_j polynomial using only the prescribed units. QED.

Scope: the angular rows here are unrestricted polynomials. Arbitrary source degree caps or source-image equations need not be stable under (9). No assertion of smoothness of a wrongly truncated coefficient scheme, or of polynomial descent, is made. In particular the source-free unrestricted system is nonempty on every contact base: take all d_j=0. This is why the next intersection, not a torsion invariant of (4), is load-bearing.

## 4. Equality of the full coefficient IDEALS, not of point sets

Fix a finite radial cutoff N, all angular degree overestimates needed for the finite canonical calculation, and a coefficient algebra containing the actual contact, defect and source parameters. Let P be the resulting literal polynomial coefficient ring with the prescribed units inverted. Variables omitted by a recorded support bound are identically zero; a canonical coefficient outside that bound remains an equation, not an omitted row.

Let F,G have the fixed contact and variable lower rows f_j,g_j. Let d_j be the prescribed defect rows. They may already be polynomials in ORIGINAL defect variables via the complete source pullback. Let I_dir be the ideal generated by every angular coefficient through j=N of

    sigma_j=0,
    [G^m-Lambda*F^n]_j=d_j,                          (10)

where all products contributing to those rows are retained. Let fcan_j,gcan_j,rho_j be the canonical recursion on the same d_j, and put

    I_can=( coeff(f_j-fcan_j), coeff(g_j-gcan_j),
            coeff(rho_j) : 1<=j<=N ).                (11)

**Theorem 3 (literal row-ideal equality).** Exactly in P,

    I_dir=I_can.                                     (12)

This remains true after adjoining ANY complete original support, endpoint, inverse-image, deck, normalization and coefficient-zero mark ideal H:

    I_dir+H=I_can+H.                                 (13)

In particular arbitrary nonreduced base change preserves (12)-(13).

Proof. Work first in the UNIVERSAL quotient ring P/I_dir. This is not passage to geometric points. Suppose by induction that all actual and canonical rows below j agree and their canonical sources vanish. Their nonlinear R_j,T_j are then equal. The defect equation implies that their new-row U,V difference is (BW,-B'W/M), by the same Bezout argument as Theorem 1. Their actual source is zero, whereas the canonical source is rho_j. Therefore

    L_j(W)=-rho_j/C.

The right side has angular degree <d-1, so the split sum (1), still valid over P/I_dir, forces W=0 and rho_j=0. Hence the two new pair rows agree. Starting at j=1 proves that every generator of I_can vanishes in P/I_dir, that is I_can subset I_dir.

Conversely in P/I_can the actual pair equals its canonical pair through every recorded row and all rho_j vanish. The defining coefficient identities of canonical reconstruction imply (10). Thus I_dir subset I_can. Both statements are ideal membership, including nilpotents, not equality of radicals. Adding H gives (13). QED.

There is also an effective certificate interpretation. Every step used in the induction is finite coefficient arithmetic, the fixed Bezout identity, unit-leading-term division, or subtraction of a polynomial after a substitution. For the latter use the polynomial telescoping identity p(X)-p(Y) in (X_i-Y_i). Recording those operations expresses each generator of (11) as a polynomial combination of (10), and conversely. This is not a generic-minor elimination.

## 5. Exact map to the H9 consumer

Use N=N_delta from R10-01/004, with its PROVED support-based stopping bound, and retain every coefficient required by that bound. Let H be the complete actual source record, not just its rectangles. Eliminating the pair variables by (11) gives the literal marked defect algebra with generators:

    all canonical rho_j;
    all canonical coefficients beyond N_F,N_G;
    all coefficients of the exact original inverse-image residual;
    every original endpoint, face, deck, normalization and zero mark.

Equations (12)-(13) identify its quotient with the complete direct source/defect incidence quotient. There is no reduced replacement. If variables expressing an original source coefficient are needed for a mark, retain them until its exact graph substitution has been made.

Consequently a unit certificate after inverting kappa in this COMPLETE marked algebra transports to the original H9 incidence ideal, and conversely. Before localization the corresponding statement is (I:kappa^infinity)=(1), or equivalently kappa^a in I for some a. Extra contact units are only the ones already prescribed by the actual stratum. Clearing their recorded denominators is not a new generic restriction.

Together with interface-compatible radial boundary coverage, such a certificate on every actual contact record would supply H9_FULL_SOURCE. This note does NOT construct those certificates. It also does not claim H10_ALL_STRATA follows merely by identifying its raw marked map with the unrestricted row map (2): its full coefficient marks would first have to be transported exactly.

## First unresolved step

Theorem 2 explains why the unmarked source equations alone are not an exclusion. Theorem 3 removes a scheme-theoretic ambiguity in transporting a genuine exclusion, but cannot create one. The remaining mathematical problem is to prove that the complete global source marks intersect the zero-source graph (9) trivially after kappa-localization, uniformly over actual records. That assertion has not been proved here.
