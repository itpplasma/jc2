# R7 residual apolarity: quadratic transfer and exact inverse modules

**AUTHOR PROOF**, unreviewed: the all-d>=4 transfer theorem, both exact
d=3 inverse modules, and minimal inverse systems at d=4,5,6 below.
Uniform finite generation for d>=4 remains **OPEN**; no JC2 promotion.
Branch: `worker/r7-resj-apolarity-gpt-6-astra-pro-20260915`.
Base 6227898; reconciled main fffe81c in checkpoint 24d3f54.
Checker: `check_r7_resj_apolarity.py`; 290 PASS in 30.220 seconds.

    TERMINAL CLAIM: construct the complete Macaulay inverse module of
      I_d, both leading roots; determine minimal generators and their
      finiteness at precisely specified scopes.
    ESTABLISHED: R5 miner Sections 1-3,8; T9 residual-module note;
      R7 finite-colength worker 09237c9; R7 Hilbert worker (note blob
      42f9bd5); R6 origin-support note on main fffe81c.
    FIRST GAP: a uniform upper bound on nonzero seed weights in (2),
      equivalently finite inverse generation, for all d>=4.
    FALSIFIER: a residual fails to annihilate a displayed inverse;
      a missing weight component; a failed exact rank sandwich.
    FORBIDDEN INFERENCES: top Hilbert coefficient as total socle type;
      two Cauchy seeds as two module generators; modular rank deficiency
      as characteristic-zero rank deficiency; finite data as induction;
      finite inverse generation at the exceptional d=3 root.
    CHECK: original-square reconstruction; full residual contractions;
      Koszul rank witnesses; Cramer formulas; direct exact d=4 replay.

## 1. Coordination and predictions

Read AGENTS.md, PLAN H2 and T9, packets/preamble.md, target.md, the R5
presentation, T9 notes and active R7 finite-colength/Hilbert branches.
The Hilbert worker owns full resolutions and multiplication. This note
owns explicit inverse systems and quadratic dual transfer. Its d=4
socle agrees with that worker's independent exact result; its exact d=5
certificate lifts that worker's modular type-14 result. No novelty is
claimed for T9's lengths, top weights or R6's Hilbert fingerprint.
No dashboard, existing note, other worker file, main or max is edited.

Predictions frozen in 558e868: the two-seed recurrence in Theorem 1;
the d=3 negative-root monomial ideal after the shift (6); noncyclicity
at d=4,5. All hold. The explicit generator counts 4,14,60 were found in
separate probes, then certified by a rank-upper-bound oracle; they are
not represented as blind predictions of the certification run. No
polynomial or recurrence in d was fitted. The unrestricted JC2 target
is not altered by any theorem in this note.

## 2. All-degree exact quadratic transfer

Work over a characteristic-zero field K containing either leading root
lambda of (6-8d)lambda^2-3lambda+3/8=0, separately when it splits.
Put S=K[q1,...,q_(d-2)], R=S[c], with weights 1,...,d-2,d.
D_S,D_R are POLYNOMIAL divided-power modules with contraction:
q^a acts on X^[b] as X^[b-a] if b>=a coordinatewise, and zero otherwise.
These are graded direct sums, not completed power-series modules.

The miner's Sections 1-3 define q=y^d+sum q_i*y^(d-i)+c, A with leading
coefficient lambda, A(0)=-c^2/4, A'(0)=b, a=[y^2]A,
mu1=-ca/3, mu0=ba/3. Descend the high coefficients of the ORIGINAL square

    E=6(A-q^2/4+cq/4-by/6)^2-4yAA'-6(cq/4-by/6)^2
                              +byq^2-3mu1*y^2*q+6mu0*y^3.

Its complete remaining rows are R_e=[y^(4d-e)]E, e=2d,...,4d-4.
The miner's Section 8 proves, for every d>=4 at BOTH roots,

    R_(2d)=eta*phi,   phi=c^2+ell*c+h,   eta in K^*,
    R_e mod phi = sigma_e+rho_e*c,       2d<e<=4d-4.       (1)

Here ell,h have weights d,2d. All coefficients are POLYNOMIALS in S,
derived from the actual equation. The norm of eta is

    -(d-3)(27d^3-64d^2+48d-9)/(4(3d-4)^2(4d-3)).

No free parameter, discriminant or c is inverted.

**Theorem 1 (AUTHOR PROOF, all d>=4).** Define Psi_d as all pairs
(U,V) in D_S^2 satisfying, for every e in (1),

    sigma_e(D)U+rho_e(D)V=0,
    -h(D)rho_e(D)U+(sigma_e-ell*rho_e)(D)V=0.               (2)

For a pair set

    F0=U, F1=V,
    F_(k+2)=-ell(D)F_(k+1)-h(D)F_k,
    L(U,V)=sum_(k>=0) F_k*C^[k].                          (3)

Every lift is a POLYNOMIAL, and (3) is a bijection

    Psi_d -> I_d^perp,       Ann_R(L(Psi_d))=I_d.           (4)

This does not say Psi_d is finite-dimensional or has two generators.
The recurrence is in the c-index, NOT between successive values of d.

Proof. For homogeneous seed weights T,T-d, induction gives
wt(F_k)=T-kd, so F_k=0 for k>T/d. An arbitrary pair decomposes into
finitely many such weighted pairs. The coefficient of C^[k] in phi(D)L
is exactly the recurrence (3); conversely, it determines every dual
coefficient from the first two. For g_e=sigma_e+rho_e*c, put
G_k=sigma_e(D)F_k+rho_e(D)F_(k+1). Commutativity implies that G_k obeys
the same recurrence. It vanishes identically iff G_0=G_1=0, exactly (2).
Since R_e-g_e is a multiple of phi, this proves the bijection.
The pairing of each finite-dimensional R_T with (D_R)_T is perfect.
For f not in homogeneous I_d, a functional on one nonzero homogeneous
component of its class separates f from I_d; the corresponding inverse
polynomial has nonzero constant coefficient after contraction by f.
This proves the annihilator identity, including for nonhomogeneous f. QED.

**The actual perfect pairing is relative.** T=S[c]/phi is a symmetric
Frobenius S-algebra. The functional tau extracting the c coefficient has
Gram matrix, in the basis (1,c),

    [[0,1],[1,-ell]],              determinant=-1.         (5)

Thus T is self-dual over S, even at discriminant zero. Its quotient A_d
need not inherit this pairing. Equations (2) are the contragredient of
the miner's actual residual column module (13), not an assumed perfect
pairing on A_d. This distinction explains the non-Gorenstein examples.

Finite colength is equivalent to a bound on the weights of nonzero
pairs in Psi_d, by (4) and finite dimension of each component. It is
also equivalent to finite generation of I_d^perp under contraction:
finitely many POLYNOMIAL generators have finite derivative span, and a
finite-dimensional inverse module has a finite basis. Theorem 1 does
not supply that bound, so it does not by itself prove finite colength.

## 3. Exact exceptional d=3 root: finite plus infinite inverse pieces

Put u=q1. At lambda=-1/4 use the graded polynomial coordinate change

    z=c+(59/1375)u^3.                                    (6)

**Theorem 2.** In K[u,z] the COMPLETE residual ideal is

    I_-=(u^7,u^3*z,u^2*z^2).                              (7)

Its exact inverse module is the SUM (not direct sum)

    I_-^perp=R.U^[6]+R.(U^[2]Z)
                    +span_K{U^[a]Z^[b]: a<=1,b>=0}.       (8)

It is not finitely generated under contraction. The ring has dimension
one, depth zero, and socle spanned by u^6,u^2*z, of weights 6,5.

Proof of both ideal containments. The independent ORIGINAL-square
solver gives after (6)

    R6=-(33/125)u^3*z,
    R7-(62/55)u*R6=-(246/859375)u^7,
    R8=(9/50)u^2*z^2-(663/34375)u^5*z
                                  -(3228/47265625)u^8.   (9)

All triangular pivots are nonzero rationals. The last two terms of R8
are already in the first two generated ideals; hence (9) proves (7).
Standard monomials have b=0,a<=6; b=1,a<=2; or b>=2,a<=1. Their dual
monomials give precisely (8). No finite list can generate unbounded
Z-degree under contraction. Multiplication of the standard monomials
by u,z gives the socle. The known c-axis is not a new finding here;
the scheme structure (7) and complete inverse module are the result. QED.

## 4. Exact Artinian d=3 root: two nonlevel inverse generators

At lambda=1/12 set

    z=c+delta*u^3, delta=3206051/26097856,
    alpha=-3309635/13048928,
    beta=10277733430975/681098087796736,
    phi=z^2+alpha*u^3*z+beta*u^6.

**Theorem 3.** The complete ideal and a MINIMAL inverse system are

    I_+=(phi,u^4*z,u^8),
    I_+^perp=R.(U^[7]-beta*U*Z^[2])
                          +R.(U^[3]*Z-alpha*Z^[2]).       (10)

The quotient has length 12, and socle weights 6,7, one each.

Proof. Original-square reconstruction gives

    R6=(16/25)phi,
    R7-(33/17)u*R6=(13446/2923235)u^4*z,
    R8-(211368/354025)u^2*phi
      =(2013741/397559960)u^5*z
         -(2297793412143/58102590489696256)*u^8.            (11)

The nonzero triangular pivots prove the ideal equality. Reduction of
z^2 by phi and of u^4*z,u^8 gives a spanning set of twelve monomials:
1,u,...,u^7,z,u*z,u^2*z,u^3*z. Direct contraction annihilates both
polynomials in (10), and their derivative span has dimension 12.
The dimension bound proves equality of the whole inverse module.
The weight-6 generator is not the u-derivative of the weight-7 one:
that derivative is U^[6]-beta*Z^[2], with no U^[3]*Z term. No other
variable takes weight 7 to 6. The pair is minimal. QED.

Equations (8),(10) are in the specified coordinates (u,z). Pull back
FUNCTIONALS along the coordinate isomorphism to recover original
(u,c) duals: a nonlinear primal change is not the same substitution in
the dual variables. Both root schemes and all zero strata are retained.

## 5. Exact finite inverse systems at d=4,5,6

**Theorem 4 (AUTHOR PROOF, characteristic zero, BOTH roots).** There
are explicit minimal divided-power inverse systems Phi_d with
I_d=Ann_R(Phi_d), specified by (12) and the deterministic checker:

| d | length | minimal inverse weights (multiplicity) | type |
|---|---:|---|---:|
| 4 | 66 | 12 (1), 13 (1), 14 (2) | 4 |
| 5 | 338 | 20 (8), 21 (6) | 14 |
| 6 | 1709 | 28 (31), 29 (28), 30 (1) | 60 |

These are exact inverse POLYNOMIALS in the original variables, not just
finite-field duals. The d=4 coefficients are also expanded and directly
checked in K. At d=5,6 the coefficients are exact ratios of specified
minors, avoiding an unnecessary enormous rational expansion.

Here is the full specification. At weight t, order all monomials x^a
lexicographically by exponent tuple. M_t has these as columns and all
monomial multiples x^b R_e, ordered by e then b, as rows. Reduce modulo
p=30071 using w^2=3d, lambda=(3+2w)/(12-16d), and respectively
w=14122,3131,715 for d=4,5,6. Use first-nonzero-pivot RREF in increasing
column order. Let E_t be its selected ORIGINAL equation rows, P_t its
pivot monomial columns, J_t the remaining columns, and B_t=M_t[E_t,P_t].
For every j in J_t define over K, not over the residue field,

    F_(t,j)=X^[a_j]-sum_(k in P_t)
                  (B_t^(-1)*M_t[E_t,j])_k X^[a_k].        (12)

The inverse is literally adj(B_t)/det(B_t). Empty matrices at low
weights give the monomial basis. To select Phi_d, list contractions by
each variable of every F_(t+w_i,j), followed by the F_(t,j) in order;
select independent columns after transposing this list, by the same
modular first-pivot rule. Keep the selected F_(t,j) after the derivative
block. These choices are completely deterministic; the checker emits
every row, pivot, free column and selected generator index in JSON.
Only the weights in the table retain generators.

**Proof that the specification is exact.** Set s=14,21,30 respectively.
For each 0<=t<=s, consider ALL Koszul relations

    x^a(R_f e_e-R_e e_f),       e<f, wt(a)=t-e-f.           (13)

They are characteristic-zero relations among the original equation
rows by commutativity. The checker proves their independence modulo p,
so over K too. If C_t is the number of equation rows and k_t the number
in (13), this gives rank_K(M_t)<=C_t-k_t. At EVERY such weight the
modular rank equals C_t-k_t, proving equality over K. The chosen B_t
therefore has nonzero determinant, and its rows span ALL equations.
Thus (12) is the entire exact kernel, with no modular deficiency lifted
without an upper bound. In weights s+1,...,s+d, M_t has full column rank
modulo p, hence over K. Every larger monomial has a variable factor of
weight <=d leaving smaller weight >s, so induction proves no later dual
components exist. This is the required stopping proof, not truncation.

For minimality, the derivative map into the weight-t kernel has rank
at most min(H_t,sum_i H_(t+w_i)), in characteristic zero. At EVERY t the
modular derivative matrix attains this bound; hence its exact rank is
the same. Its complement chosen above is independent over K by the
same nonzero-minor principle. Descending induction now proves that the
selected polynomials generate the whole inverse module and are minimal.
The perfect pairings identify these multiplicities with the full socle.
All quadratic fields here are irreducible over Q, so the proved nonzero
field elements stay nonzero at both complex embeddings. QED.

For replay, the decisive nonzero-generator components are:

| d,t | monomials | equation rows | k_t | exact rank | derivative rank |
|---|---:|---:|---:|---:|---:|
| 4,12 | 16 | 10 | 0 | 10 | 5 |
| 4,13 | 16 | 13 | 0 | 13 | 2 |
| 4,14 | 20 | 18 | 0 | 18 | 0 |
| 5,20 | 91 | 77 | 0 | 77 | 6 |
| 5,21 | 102 | 97 | 1 | 96 | 0 |
| 6,28 | 477 | 425 | 9 | 416 | 30 |
| 6,29 | 525 | 513 | 17 | 496 | 1 |
| 6,30 | 594 | 620 | 27 | 593 | 0 |

In particular d=6 has one top inverse vector but SIXTY minimal ones.
A one-dimensional final Hilbert coefficient is emphatically not type one.
The construction supplies finite dual modules, not a new all-d bound.

## 6. Classification, checks and failed approaches

The Artinian d=3 positive-root algebra and A_4,A_5,A_6 are NOT Gorenstein
and NOT weighted level, by their displayed minimal inverse weights.
Thus the proposed all-d cyclic or level mechanism is refuted, not merely
unsupported. The all-d replacement proved here is the relative
Frobenius/contragredient recurrence, not Artinian self-duality of A_d.

For precision, "almost Gorenstein" in Goto--Takahashi--Taniguchi's
canonical-module-embedding sense (arXiv:1403.3599v2, Definition 1.1 and
the following paragraph) coincides with Gorenstein in dimension zero:
an injection A -> omega_A has equal finite lengths and is an isomorphism.
The four Artinian examples are not almost Gorenstein in THIS sense.
Huneke--Vraciu's trace/Teter notions (Pacific J. Math. 225 (2006), 85-102)
are different and are not decided here. Divided-power conventions agree
with the primary Macaulay2 InverseSystems documentation.

Command (self-contained; SymPy and NumPy; no repository imports):

    python3 check_r7_resj_apolarity.py --emit /tmp/resj-apolarity

Result: **290 PASS, 0 FAIL, 30.220 s**, 58-second hard cap. It emits the
three exact determinant specifications and all four expanded d=4 duals.
SHA256 of the checker:
`c7b1dd36c5c7e09e7f0570a7d50381ccf7e6ed1cc4aa656d5a1f06cca864901f`.
The original-square d=3 oracle is separate from the convolution builder.
Full exact contractions at d=4 also check every recurrence (3) and both
seed equations (2), using actual residual remainders, not a toy model.

Failures are retained: naive full rational nullspace expansion at d=5
hit the 55-second cap, so no conclusion was drawn from that run. It was
replaced by the exact Cramer/rank-sandwich method, not a modular guess.
An ANP-zero comparison caused a spurious contraction failure in an early
local probe; domain-correct zero testing fixed it, without changing any
polynomial. Pickling SymPy rings failed; deterministic JSON replaced it.
The cyclic/level hypothesis fails; all final displayed checks matched.
No full repository gate or independent referee review was run.

## First gap

Theorem 1 gives the exact inverse module for every d>=4, but does not
bound seed weights in (2). Theorem 4 closes the finite inverse problem
only at d=4,5,6. A finite generator family with an all-d stopping proof,
a recurrence across d, and conceptual uniform finite colength remain
OPEN. No statement at d>=7 is extrapolated. The exceptional d=3 root
cannot admit any finite polynomial inverse family. No claim of full
JC2 closure or independent publishability is made.

## Controls

Both leading roots, c=0, coordinate-zero and discriminant-zero strata
survive. No free coefficient is inverted; no saturation, perfect-power
or new descent inference is made; every residual row is retained.
The exceptional cubic family is reproduced rather than excluded.
Completion, finite-row, (32,48), extreme-row, Abhyankar, composition and
triangular JC2 controls retain their upstream scope: they are not newly
mapped into this pencil or claimed as rerun. No chart coverage is changed.
