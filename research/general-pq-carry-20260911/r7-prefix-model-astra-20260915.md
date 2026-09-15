# R7-1 continuation: prefix certificates and the uniform CI target

**AUTHOR PROOF**, unreviewed, of Propositions 1-5 below. The original
all-d>=3 origin-only claim is REFUTED by the preceding checkpoint.
The corrected all-d>=4 claim and uniform b-rigidity remain **OPEN**.

Branch: `worker/r7-finite-colength-astra-20260915`.
Preceding delivery: `09237c93b3962340842d653dc1d30e960ade3fe0`.
T9 input: main `bc99dc608707671148e51aa5d6648812dfd5574c`.
First continuation reconciled main `5d318ba7f4a2e9122596464bc1573449ae78a9a3`.
Final reconciliation: `3beeb81fe5a716c186877a84fd9625b3b006ac06`; changes
since the first reconciliation affect other lanes and their reviews.
Read the new T9 variable-powers note, including its section 7 and CI/MR
split; inspected the active R7 Hilbert/Betti and degeneration deliveries.
No new finite-colength DECISION is claimed at d<=7: T9 already reports
the prefix pattern modularly. This note gives a short, explicit d=5
characteristic-zero certificate and isolates what the uniform CI claim
would suffice to prove without a maximal-rank theorem for later rows.

    TERMINAL CLAIM: b belongs to radical(I_d), every d>=3 and both roots;
      stronger candidate: V(I_d)={0} for d>=4.
    ESTABLISHED: R5 descending presentation and unit eta_d; previous
      checkpoint d=3 classification and CI4; T9 variable-powers section 7.
    FIRST GAP: prove CI_d, or another tail-forcing statement, uniformly.
    FALSIFIER: a failed prescribed minor or an omitted coordinate stratum.
    FORBIDDEN INFERENCES: a construction pivot as a residual certificate;
      generic/finite Hilbert data as a universal proof; d=3 origin-only;
      requiring exact Froberg growth to prove merely finite colength.
    CHECK: check_r7_prefix_model_astra.py; original-square oracle d=4..6,
      both embeddings, exact modular minors, 58-second hard cap.

## 1. CI alone suffices; no later maximal-rank hypothesis is needed

Let R=K[q1,...,q_(d-2),c], weights (1,...,d-2,d), and

    J_d=(R_(2d),...,R_(3d-2)) subset I_d.

**Proposition 1 (all d>=4, conditional only on CI_d).** If these d-1
rows are a regular sequence, then V(I_d)={0}. In fact

    topweight(R/J_d)=S_d=2d^2-3d,
    b^(d-1) belongs to J_d,
    q_r^(floor(S_d/r)+1) belongs to J_d,
    c^(2d-2) belongs to J_d.                              (1)

Proof. A regular sequence of length dim R leaves dimension zero. Its
successive multiplication exact sequences give

    H_(R/J_d)(t)=prod_(e=2d)^(3d-2)(1-t^e)
                  / ((1-t^d) prod_(r=1)^(d-2)(1-t^r)).   (2)

The top degree is sum e - sum w = 2d^2-3d. Every homogeneous element
of higher weight belongs to J_d. The key equality is
(d-1)(2d-1)=S_d+1; wt(b)=2d-1. The other assertions follow by weights.
All variables are nilpotent modulo J_d, hence modulo I_d. QED.

This does not assert the MINIMAL exponents in I_d; T9's smaller
exponents remain unchanged. The growing exponent d-1 is not the
forbidden fixed-exponent extrapolation. CI_d + MR_d is relevant to the
exact Hilbert function, but MR_d is unnecessary for finite colength.

## 2. A d=5 characteristic-zero prefix certificate

**Proposition 2 (fixed d=5, both roots).** R10,R11,R12,R13 are a regular
sequence. The colength of R/J_5 is 572 and its top weight is 35.

Build the rows from the original corrected square equation, with
lambda=-(3+2w)/68, w^2=15; use no free-variable localization.
For weight T take all monomials of weight T as matrix rows, sorted by
increasing exponent tuple; columns are all monomial multiples of
R10,R11,R12,R13, sorted first by generator weight and then by increasing
multiplier tuple. Retain all matrix rows and the following zero-based
INCLUSIVE column ranges:

| T | full matrix | selected columns | det at w=3131 | det at w=26940 |
|---:|:---|:---|---:|---:|
|36|395 x 596|0..280, 328..397, 469..512|11186|15311|
|37|424 x 658|0..306, 361..433, 517..560|7508|23039|
|38|455 x 724|0..333, 396..472, 568..611|805|6223|
|39|487 x 794|0..361, 433..513, 622..665|23699|682|
|40|521 x 869|0..392, 473..556, 680..723|15934|14600|

All residues are modulo 30071, a prime splitting w^2-15 at precisely
the displayed roots; every coefficient denominator is checked invertible.
A nonzero reduced determinant is a nonzero element of Q(sqrt(15)),
which stays nonzero under BOTH complex embeddings. Therefore the rows
span every homogeneous component of weights 36..40 in characteristic
zero. Monomial induction by variable weights <=5 gives all weights >35.
Thus J_5 has radical (q1,q2,q3,c), height four, and its four parameters
are regular in the Cohen-Macaulay polynomial ring, as in the preceding
checkpoint's localization argument. Formula (2) gives 572 and 35. QED.

Only T=36 is actually needed: it supplies q1^36,q2^18,q3^12 in J_5.
The monic relation c^2+ell*c+h in J_5, with ell,h of positive q-weight,
then makes c nilpotent as well. The other four minors provide redundant
checks against the predicted CI Hilbert cutoff.

## 3. An all-degree comparison CI, proved without any genericity claim

This section constructs a DIFFERENT ideal. It is not asserted to equal
J_d, and section 5 disproves an attempted graded identification already
to the d=4 prefix. Its use is to settle the formal-series question in
T9 section 7 and to provide a precisely testable model, not to replace
the actual residual rows by simpler ones.

For every d>=3, keep the same variables and marked monic polynomial q,
put Q(t)=t^d q(1/t), nu=(2d-1)/d, and define

    B_e=[t^e]Q(t)^nu,     L_d=(B_(2d),...,B_(3d-2)).        (3)

**Proposition 3 (all d>=3, characteristic zero).** L_d has radical
(q1,...,q_(d-2),c). Its displayed d-1 generators are a regular sequence.
Its Hilbert series is (2), its top weight is S_d=2d^2-3d, and its length is

    prod_(e=2d)^(3d-2) e / (d*(d-2)!).                    (4)

Proof. At any common zero of (3), expand q^nu at infinity, choosing its
monic expansion. Let G=[q^nu]_+ and T=q^nu-G. G is monic of degree
2d-1. The d-1 vanished tail coefficients are precisely those of
 y^(-1),...,y^(-(d-1)), so T=O(y^(-d)). The exact power identity gives

    qG'-nu*q'G = -qT'+nu*q'T = O(y^(-1)).                 (5)

The left side is polynomial, hence zero. For each root alpha of q,
let m and n be the multiplicities in q and G. Comparing residues of
G'/G=nu*q'/q gives d*n=(2d-1)*m. Since gcd(d,2d-1)=1, d divides m.
The degree of q is d, so q=(y-alpha)^d, and monicity gives
G=(y-alpha)^(2d-1). The MARK q'(0)=0 now forces alpha=0. Conversely
q=y^d makes every B_e with e>0 zero. This proves the entire zero locus;
no coefficient or coordinate stratum was inverted.

Nullstellensatz gives the stated radical over C. The d-1 homogeneous
parameters in a polynomial ring of dimension d-1 are a regular
sequence, with the localization argument of Proposition 2. Faithful
scalar extension gives the same statement over any characteristic-zero
coefficient field here. Multiplication exact sequences give (2), whose
highest degree and value at 1 give S_d and (4). QED.

The translated powers (y-alpha)^d are a hostile control: without the
mark they DO solve every tail equation. Setting the coefficient of
 y^(d-1) to zero instead would prove a different normalization theorem;
we use the actual q'(0)=0, not an untracked y-translation.

## 4. Uniform finiteness of the formal Froberg truncation

**Proposition 4 (all d>=3, unconditional arithmetic statement).** Let

    H_d(t)=prod_(e=2d)^(3d-2)(1-t^e)
              / ((1-t^d) prod_(r=1)^(d-2)(1-t^r)),
    F_d(t)=prod_(e=2d)^(4d-4)(1-t^e)
              / ((1-t^d) prod_(r=1)^(d-2)(1-t^r)).         (6)

H_d is a polynomial with nonnegative integer coefficients and degree
S_d. F_d is a polynomial. If |F_d| denotes truncation just before the
FIRST coefficient <=0, then that first index is at most S_d+1, and

    0 <= |F_d| <= H_d coefficientwise,
    |F_d|(1) <= prod_(e=2d)^(3d-2) e / (d*(d-2)!).        (7)

Proof. Proposition 3 realizes H_d as an actual finite Hilbert series,
so its polynomiality, nonnegativity and integrality are proved for
EVERY d, not inferred from cancellation observed at finite d. Also
F_d=H_d prod_(e=3d-1)^(4d-4)(1-t^e), hence is polynomial.
Put P_d=prod_(e=3d-1)^(4d-4)(1-t^e)^(-1), whose coefficients are
nonnegative, with constant coefficient 1. We have H_d=F_d*P_d as
formal series. If every coefficient of F_d through S_d is positive,
then at S_d+1 the identity gives

    0=[t^(S_d+1)]H_d=[t^(S_d+1)]F_d + nonnegative terms.

Thus the first nonpositive coefficient occurs by S_d+1; if one occurred
earlier there is nothing to prove. Before the first such coefficient,
all coefficients used in H_d=F_d*P_d are positive or zero, so each
F_d coefficient is at most the corresponding H_d coefficient. After
truncation |F_d|=0, while H_d remains nonnegative. Summing gives (7). QED.

This closes T9 section 7's explicitly named arithmetic gap about
finiteness of the truncated expression for general d. It does NOT
prove HF(R/I_d)=|F_d| or HF(R/J_d)=H_d. Those are assertions about the
ACTUAL rows; a formal series, even realized by another ideal, supplies
no such identification. In particular d=3 has H_3 of length 14/top9
and |F_3| of length12/top7, although the ACTUAL first-root I_3 has
infinite colength. The exceptional control remains decisive.

## 5. A failed uniform shortcut: the power model is not a graded copy

**Proposition 5 (d=4, both roots).** No graded polynomial automorphism
of K[q1,q2,c], weights (1,2,4), sends J_4 onto L_4. In particular a
uniform proof by merely reparametrizing the model (3) is refuted.

Every graded automorphism preserves (q1). Modulo (q1), it sends
q2 to a*q2 and c to u*c+v*q2^2, with a*u!=0. Localizing this NECESSARY
comparison at q2 and dividing by the relevant power of q2, then taking
q2=1, induces an affine change in c. This localization is only a
falsifier of a proposed global isomorphism, not a way to discard zero
strata from a positive theorem. The odd weight-9 row vanishes on this
slice for both ideals. At weights 8 and 10, an identification may only
rescale the first row and replace the second by a nonzero multiple
plus a scalar multiple of the first, after the slice.

For the resulting quadratic pair f(c),g(c), let z0 be the root of the
nonconstant linear remainder of g modulo f. When f(z0)!=0, the quantity

    Inv(f,g)=disc(f)/(lc(f)*f(z0))                         (8)

is invariant under these operations. Indeed replacing g by a*g+b*f
preserves z0; scaling f cancels in (8); replacing c by a*c+b multiplies
disc(f) by a^2 and lc(f) by a^2 while transporting z0. These account
for every operation forced by a hypothetical graded automorphism.

For the model, direct binomial extraction from (1+q1*t+q2*t^2+c*t^4)^(7/4)
gives on q1=0,q2=1

    f0=7*(192c^2-48c+5)/2048,
    g0=-7*(192c^2-80c+9)/8192,       Inv(f0,g0)=-4.         (9)

For the actual root lambda=-(3+4sqrt(3))/52, the original-square solve
gives, up to nonzero scalar multiples that do not affect (8),

    f=(-329852336+502275148sqrt(3))*c^2
       +(-508775160-277901524sqrt(3))*c
       +(41580798+20715939sqrt(3)),
    g=(-13838804824+15105737660sqrt(3))*c^2
       +(-10995046836-6036709544sqrt(3))*c
       +(919836630+466281537sqrt(3)).                     (10)

Polynomial division and (8) give exactly

    Inv(f,g)=(166604268334943113639200
       +93702781968805352332125sqrt(3))/9466868983723873695506.

Its nonzero irrational part shows it is not -4, nor is its conjugate
at the other root. All denominators and f(z0) are nonzero; the checker
reconstructs (10) from the original equation and checks an independent
affine/scalar/row-addition example. Thus the necessary invariant fails
at BOTH roots. QED.

This rules out this whole class of graded coordinate identifications,
not only one guessed substitution. It does not rule out a flat
family with distinct fibers, a different comparison ideal, or a direct
height proof for J_d. None of those missing steps is supplied here.

## 6. Checks, prediction accounting, and controls

`python3 check_r7_prefix_model_astra.py`: **64 PASS, 0 FAIL**, 6.895 seconds
in the first final run; the checker enforces a 58-second cap.
The original-square constructor is the prior branch checker; the separate
Poly-in-y oracle is rerun at d=4..6, on four exact strata each. The modular
determinant code has independent small exact SymPy determinant controls.
There is no floating-point linear algebra. Both roots and both mu3 strata
are retained. The unsaturated ring, not its fraction field, is used.

At d=3..6 the comparison-model checker derives coefficients from the
power differential recurrence and independently compares binomial
multiplication at dense exact points. With ALL free variables it verifies
(5), expressing its complete polynomial part through precisely the d-1
retained tails; translated-power controls check that the marking matters.
The finite series tests reproduce T9 at d=4..6 and the separate d=3
formal series. These are regressions for the all-d paper proofs, not
their justification.

The initial d=5 finite-field Groebner probe hit its bounded wall-clock cap
without a result and was abandoned; it supplies no evidence. The explicit
Macaulay calculation replaced it and matched its prediction. A separate
d=12 cyclic-slice probe found exact univariate gcd 1 for support step6
at both roots, and modular unit ideals for steps3,4; these are unpromoted
negative controls, not a new degree decision. No characteristic-zero
Groebner basis was computed. The proposed graded identification in
section 5 was a genuine failed prediction; the computed invariant, not
a missing proof, refutes it. All identity and fixed-minor predictions
matched. An unused draft d=3 series entry was removed before release;
the independently computed formal cutoff is 8 and its length is 12.

All upstream JC2 hostile controls retain their prior scope; no new
coverage, descent, perfect-power or source-equality implication is used
for the actual GGV system. The only new perfect-power conclusion is
for the model, where it follows from the explicitly proved zero
Wronskian and the coprime integers d,2d-1. Neither that equation nor its
coprimality is claimed for the actual residual rows.
No repository-wide gate or independent reviewer was run.

## First gap

CI_d for the ACTUAL prefix at arbitrary d remains unproved. The model
proves the arithmetic finiteness statement and a genuine all-d CI of
the same weights; Proposition 5 prevents replacing the missing bridge
by a graded reparametrization. No all-d height argument or controlled
flat specialization from the model to J_d is supplied. Accordingly
uniform b-rigidity, the corrected origin-only target and B16 are OPEN
at this checkpoint. The original all-d>=3 origin-only target is still
REFUTED, with its full d=3 locus recorded in the preceding note.
