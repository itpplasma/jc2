# R8 CI: the generic norm coefficient ideal equals the Fitting support

**Hypotheses and scope.** Characteristic zero. Let B be a polynomial ring
over a field K, let U be a finite free commutative B-algebra of rank D, and
let f_1,...,f_a in U. Put A=U/(f_1,...,f_a). Theorem 1 below is an abstract
commutative-algebra theorem. Corollary 2 applies it to every monic free cover
already proved on this R8 CI branch, hence in particular to the exact corrected
normalized GGV prefix system, BOTH leading-root factors and EVERY zero stratum.
All new statements are **AUTHOR PROOF**, unreviewed. They do NOT prove full
CI_d: the new terminal ideal still has to be shown supported only at the
origin.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Previous head: 5e9bd7455cf5df08e037fe9f77c47c4f46ffc249.
Checker: `check_r8_ci_norm_support.py`, 31 PASS in 0.012 s locally.

    TERMINAL CLAIM: for the actual prefix J_d, prove V(J_d)={0}, all d>=4.
    ESTABLISHED: the branch's monic free covers and exact multiplication
      matrices for every remaining prefix row; denominator-free perfect
      pairing; boundary polynomial certificates in all three congruence
      classes reached so far.
    FIRST GAP: prove that the coefficient ideal C_d below has radical equal
      to the low-coordinate homogeneous maximal ideal.
    FALSIFIER: a geometric low-base point where the remaining rows generate
      the unit ideal but every scalar linear combination is a nonunit, or a
      point where C_d and the Fitting support differ.
    FORBIDDEN INFERENCES: finite free over B => Artinian over K; generic
      determinant nonzero => every fiber nonzero; a modular coefficient
      rank => characteristic-zero radical equality.
    CHECK: exact finite products of nonreduced local algebras; no Groebner.

## 1. The generic scalar norm

Let M_i be the D by D multiplication matrix of f_i on U in any B-basis.
Introduce independent variables T_1,...,T_a and define

    N(T)=det(T_1 M_1+...+T_a M_a) in B[T_1,...,T_a].            (1)

Write

    N(T)=sum_alpha C_alpha T^alpha,
    C=(C_alpha) subset B.                                      (2)

The construction is basis-independent: (1) is the relative norm
N_(U/B)(sum T_i f_i), i.e. the determinant of multiplication by that
algebra element. This is the standard finite-locally-free norm
construction; compare Stacks Project, Lemma 31.18.6, tag 0BD2. No
literature theorem beyond the determinant definition is needed below.

**Theorem 1 (generic norm support theorem).** With the notation above,

    V(C)=Supp_B(A)                                                (3)

as subsets of Spec(B) after arbitrary extension to an algebraic closure.
Equivalently,

    sqrt(C)=sqrt(Fit_0(A)).                                      (4)

Formation of both sides commutes with coefficient-field extension. In
particular (4) holds over the original characteristic-zero field K.

Proof. Fix a geometric point x of Spec(B), with algebraically closed
residue field k, and put V=U tensor_B k. Then V is a finite-dimensional
commutative unital k-algebra. Let g_i be the images of f_i.

Assume first that A_x is nonzero. Then the ideal I=(g_1,...,g_a) is
proper, hence lies in a maximal ideal m of V. Every scalar combination

    g(t)=t_1 g_1+...+t_a g_a

also belongs to m and is therefore a nonunit. Multiplication by g(t) is
not invertible, so det(m_(g(t)))=0 for every t in k^a. Since k is
infinite, the polynomial N_x(T) is identically zero. Thus every C_alpha
vanishes at x.

Conversely assume A_x=0, i.e. I=V. The finite-dimensional k-algebra V is
Artinian and has finitely many maximal ideals m_1,...,m_s. For each m_j,
not all g_i lie in m_j; otherwise I would be contained in m_j. Therefore

    H_j={t in k^a : sum_i t_i g_i belongs to m_j}

is a proper k-linear hyperplane. A finite union of proper hyperplanes does
not cover k^a because k is infinite. Choose t outside their union. Then
g(t) belongs to no maximal ideal, hence is a unit in V. Its multiplication
matrix is invertible, so N_x(t)!=0. Therefore N_x(T) is not the zero
polynomial, and at least one coefficient C_alpha does not vanish at x.
This proves (3), including arbitrary nilpotents and nonreduced fibers.

For a finite B-module, the vanishing set of Fit_0 is exactly its support:
Stacks Project Lemma 15.8.7, tag 07ZC (the k=0 case). Hence C and Fit_0(A)
have the same geometric zero set. Hilbert's Nullstellensatz gives equality
of their radicals after algebraic closure. Fitting ideals commute with base
change (Stacks Lemma 15.8.4(3), tag 07ZA), and faithful scalar extension
reflects nilpotence/radicals, giving (4) over K. QED

A useful strengthening is visible directly from the determinant. Expand
(1) multilinearly in its D columns. Every coefficient C_alpha is a sum of
D by D minors of the concatenated matrix

    M=[M_1 | ... | M_a].                                      (5)

Therefore

    C subset Fit_0(A),                                        (6)

while Theorem 1 says this generally much smaller ideal has the SAME
radical as the full maximal-minor ideal. Thus all support information is
compressed into one determinant polynomial in the auxiliary T variables.

## 2. Exact application to the R8 CI free covers

Use any proved actual-row monic sub-CI P_d on this branch and write

    U_d=R_d/P_d,
    B_d=K_d[q_1,...,q_a],
    J_d/P_d=(f_1,...,f_a) subset U_d.                          (7)

The high-band free cover, the refined d=3h and d=3h+2 boundary covers,
and the even central covers all satisfy the hypotheses: U_d is explicitly
finite FREE over B_d, not just generically finite, and every remaining
prefix row has an exact polynomial multiplication matrix. No localization
at a free coordinate is used.

Define

    N_d(T;q)=det(sum_i T_i M_(d,i)(q)),
    C_d=(coeff_T N_d) subset B_d.                              (8)

**Corollary 2.** For every such cover,

    sqrt(C_d)=sqrt(Fit_0(R_d/J_d))                             (9)

inside B_d. Therefore

    CI_d follows if sqrt(C_d)=(q_1,...,q_a).                   (10)

Proof. Theorem 1 gives (9). If (10) holds, R_d/J_d has support only over
the origin of Spec(B_d), and it is finite over B_d because it is a
quotient of the finite free algebra U_d. Hence R_d/J_d is finite-dimensional
over K_d, so J_d has height d-1. It has exactly d-1 homogeneous generators
in the Cohen-Macaulay polynomial ring R_d of dimension d-1. They are a
system of parameters and therefore a regular sequence (Stacks, Section
10.104 / tag 00N7). QED

This target is strictly smaller than maximal-rank/Froberg. No statement
about the later residual rows R_(3d-1),...,R_(4d-4) is needed.

## 3. A concrete triangular target

The next theorem should not attempt to compute every coefficient of (8).
It suffices to find a coefficients

    Delta_(d,r)=u_(d,r) q_r^N_(d,r)+F_(d,r)(q_1,...,q_(r-1)),
    u_(d,r) in K_d^*,                                         (11)

among the coefficients of N_d, one for each low variable. Then (11)
forces the zero locus of C_d to be the origin by descending triangularity.
The existing cubic and marked-boundary certificates are evidence for the
shape of (11), but are not silently identified with norm coefficients.

An equivalent projective formulation is: for each i prove the exact
system

    q_i=1,  C_alpha(q)=0 for every alpha                          (12)

has no geometric solution. Unlike the earlier normalized dual system,
(12) contains no auxiliary dual-vector variables.

## 4. Provenance and controls

Provenance used here:

- finite locally free norm as determinant of multiplication: Stacks
  Project Lemma 31.18.6 (0BD2);
- Fitting ideals commute with base change: Lemma 15.8.4 (07ZA);
- Fit_0 detects support: Lemma 15.8.7 (07ZC);
- a full homogeneous parameter ideal in a Cohen-Macaulay polynomial ring
  is a regular sequence: Section 10.104 / tag 00N7.

The proof of Theorem 1 itself includes the load-bearing fiber argument,
so a literature mismatch in the norm terminology cannot create a hidden
step.

Controls. Nilpotent fibers are explicitly allowed; the checker includes
Q[x]/(x^3) with a proper nilpotent ideal and products of truncated local
algebras. Finite freeness alone is never used as origin support. Both root
factors, c=0, discriminant-zero fibers and all low-coordinate zero strata
survive because the theorem is base-change compatible. No leading-perfect-
power, descent or coverage step is introduced, so the completion,
finite-row, (32,48), extreme-row, Abhyankar, automorphism and composition
controls keep exactly their upstream scope.

## First gap

The norm-support compression is complete, but no all-d proof of (10) has
been supplied here. The first unsupported implication is exactly the
existence of enough triangular coefficients (11), or any other proof that
C_d has origin-only support. Full CI_d, (Res_j), B16 and JC2 therefore
remain OPEN at this checkpoint. Independent review and repository-wide
gates remain with the controller.
