# R7-1 continuation: prefix certificates and the uniform CI target

**AUTHOR PROOF**, unreviewed, of Propositions 1-2 below. The original
all-d>=3 origin-only claim is REFUTED by the preceding checkpoint.
The corrected all-d>=4 claim and uniform b-rigidity remain **OPEN**.

Branch: `worker/r7-finite-colength-astra-20260915`.
Preceding delivery: `09237c93b3962340842d653dc1d30e960ade3fe0`.
T9 input: main `bc99dc608707671148e51aa5d6648812dfd5574c`.
Reconciled main: `5d318ba7f4a2e9122596464bc1573449ae78a9a3` (prior
worker checkpoints are now ancestors of main; branch fast-forwarded).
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

## 3. Checks, controls, and first gap

`python3 check_r7_prefix_model_astra.py`: 29 PASS, 0 FAIL, 6.207 seconds.
The original-square constructor is the prior branch checker; the separate
Poly-in-y oracle is rerun at d=4..6, on four exact strata each. The modular
determinant code has independent small exact SymPy determinant controls.
There is no floating-point linear algebra. Both roots and both mu3 strata
are retained. The unsaturated ring, not its fraction field, is used.

The initial d=5 finite-field Groebner probe hit its bounded wall-clock cap
without a result and was abandoned; it supplies no evidence. The explicit
Macaulay minor calculation replaces it and matched its prediction. No
characteristic-zero Groebner basis was computed. All upstream JC2 hostile
controls retain their previous scope; no new descent/coverage map is used.
No repository-wide gate or independent reviewer was run.

First gap: CI_d for general d is not proved here. In particular the
single d=5 certificate and the conditional bound (1) are not an induction.
The false d=3 origin-only statement is not reintroduced.
