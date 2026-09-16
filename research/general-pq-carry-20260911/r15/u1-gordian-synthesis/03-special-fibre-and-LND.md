# Separate components, exact plinth, and the whole Hamiltonian pencil

Status: AUTHOR-PROOF applications; the precise external LND classification is QUOTED-CHECKED for applicability below. No claim that arbitrary Hamiltonians are locally nilpotent.

## 1. Keep both component equations

For F=A+wB and G=C+wE define, separately for e=0,1,

    f_e=A(0,r)+eB(0,r), g_e=C(0,r)+eE(0,r),
    u_e=A_q(0,r)+eB_q(0,r), v_e=C_q(0,r)+eE_q(0,r).

The exact restrictions of a bracket-one equation are

    (2e-1)(u_e g_e'-f_e' v_e)=1.                    (S1)

No trace or addition of the two equations is taken. These restrictions do not conflict: F=q allows g_0=-r and g_1=r. X1's explicit G_N solves the entire equation modulo q^(nN), including nilpotents, while no global polynomial solution exists for F=q. Consequently finite special-fibre jets alone are blacklisted as a universal exclusion mechanism.

The complete U1 mixed recurrence in note 02 contains (S1), but is not replaced by it. The new note 05 excludes every affine-r first coordinate without appealing to finite jets.

## 2. Exact literature theorem and applicability audit

Primary source: P.-M. Poloni, Classification(s) of Danielewski hypersurfaces, arXiv:0912.3241v1, Definition 2.2 and Theorems 3.1-3.2, pp. 2-4; https://arxiv.org/pdf/0912.3241 . The statement pages were also inspected as rendered PDF pages.

For C[x,y,z]/(x^n y-Q(x,z)), n>=2 and deg_z Q(0,z)>=2, those theorems give ML=C[x] and

    LND={h(x)(x^n partial_z+Q_z partial_y):h in C[x]}.

Every nonzero such derivation has kernel C[x] and second kernel C[x]z+C[x].

Here x=q, y=r, z=w, Q=w(w-1). Its degree is two, n>=2 is exactly the requested range, and the ring is the same literal hypersurface, not an isomorphic surface with an unspecified coordinate. Smoothness follows because the hypersurface partials cannot vanish simultaneously; it is also a domain. No properness or finiteness assumption enters the quoted theorem. No classification of etale maps is imported from this LND result.

Thus, writing

    delta_0=X_q=q^n partial_w+(2w-1)partial_r,

all locally nilpotent derivations on B_n are h(q)delta_0. This classification does not include every polynomial derivation or every Hamiltonian.

## 3. Compute the plinth, including its exact nonunit

For h nonzero, D=h(q)delta_0 has

    ker D=C[q],
    D(B_n) intersect ker D=h(q)q^n C[q].            (S2)

Indeed if D(G) is in ker D then D^2(G)=0, and the quoted second-kernel statement gives G=a(q)w+b(q). Hence D(G)=h(q)q^n a(q). Every such value is attained, proving both inclusions. In particular 1 is not in D(B_n). This is the exact plinth obstruction, not an appeal to the set-theoretic zeros of D.

For delta_0 the same calculation can be checked without the second-kernel theorem: after inverting q, delta_0=q^n partial_w and delta_0 G=c(q) implies G=c(q)w/q^n+b(q). Regularity on BOTH charts forces c/q^n in C[q] and then b in C[q]. One chart alone would miss this divisibility.

Notice that delta_0 is nevertheless nowhere zero. Its values on w,r generate the unit ideal since

    (2w-1)^2-4r q^n=1.

Therefore 'fixed-point-free locally nilpotent derivation has a global slice' is a false inference even on this smooth affine surface with constant units. The plinth and the zero locus of the vector field are different objects.

## 4. No nonzero locally nilpotent direction in a putative pair

Suppose {F,G}=1 and choose (a,b)!=(0,0). Pick c,d in C with ad-bc=1. Then H=aF+bG, K=cF+dG satisfy {H,K}=1. If X_H were locally nilpotent, (S2) would forbid its slice K. Contradiction.

Hence every nonzero member of the constant Hamiltonian pencil

    {aX_F+bX_G:(a,b) in C^2, (a,b)!=(0,0)}           (S3)

must be non-locally-nilpotent. In particular BOTH X_F and X_G are outside the LND class, as requested. A polynomial change of target coordinates preserves a bracket-one pair, so the same exclusion applies to every target-coordinate Hamiltonian, not merely the initially chosen two.

Equivalently, if X_F is a nonzero LND, F belongs to its kernel C[q] and X1's fixed-q polynomial corollary applies. The exact classification and kernels justify that argument; the Makar-Limanov invariant alone would not.

## 5. Why this is not yet a plane transfer

The distinguished obstruction here is the nonunit plinth q^n for the actual q-fibration and its negative Laurent transition. The polynomial plane has locally nilpotent derivations with unit plinth, for example partial_y with slice y. Its Keller derivations need not be LND by any result proved here. Therefore (S2) cannot be transported by replacing q with an arbitrary boundary equation or merely observing that both rings have symplectic forms.

The remaining candidate class is now simultaneously restricted by X1's two-sided weights, U1's regular extreme roots and chart degree >=3 in BOTH coordinates, and (S3). None of those necessary conditions is asserted sufficient for a pair or sufficient for a contradiction.
