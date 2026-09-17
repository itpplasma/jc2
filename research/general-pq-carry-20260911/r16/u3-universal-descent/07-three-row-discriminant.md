# Exact classification of the first three-row repeated face

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. Terminal verdict: OPEN.

This continuation began from U3 613c8e56141456daed28cbf950e928ff42669eb9. During reading, another return advanced the same branch to 37655a543d261b321dd391a0781c17f41e774f79. The attempted creation of 01-two-ended-divisibility.md was rejected because that file now exists. No file was overwritten. This additive note preserves the returned packet and does not repeat its two-ended/first-cross-row theorems.

## 1. Three-term classification, with no degree bound

**Theorem TR.** Let A,B,C be nonzero complex numbers and 0<E<D integers. The polynomial

    f(Z)=A Z^D+B Z^E+C

has no simple complex root if and only if

    D=2E and B^2=4AC.

In that exceptional case

    f(Z)=A (Z^E+B/(2A))^2.

Every root is nonzero because C!=0.

**Proof.** A repeated root z satisfies

    AD z^(D-E)=-BE,
    B(D-E) z^E=-CD.

There are at most g=gcd(D,E) such roots: the quotient of any two has both its E-th and (D-E)-th powers equal to 1. Also

    f''(z)=AD(D-E)z^(D-2)!=0.

Thus every repeated root has multiplicity exactly two. If every root is repeated, D/2<=g. But D/g>=2, so D=2g and E=g. The resulting quadratic in Z^E has only repeated roots exactly when B^2=4AC. Conversely the displayed square has only double roots. QED.

For Z^h f(Z), h>=0, the same statement classifies absence of a simple NONZERO root. The zero root is retained and may have higher multiplicity.

## 2. Several unsaturated rows: precise consequence

Suppose a literal pre-parameter Newton substitution in an actual source chart produces

    Phi(Z)=Z^h(A Z^D+B Z^E+C), ABC!=0,

and all other rows, including the fibre parameter, have strictly greater order. If the remaining hypotheses of the actual-source graph obstruction hold, a hypothetical Keller pair must have

    D=2E, B^2=4AC.

Otherwise Theorem TR supplies the simple nonzero root required by that obstruction. The applicable graph theorem is U2 continuation note 05 for its native chart, or the pinned Pluecker/Newton note 02 for its B_n chart. No arbitrary-source coverage is inferred from either theorem.

This permits genuinely interacting unsaturated rows: the initial polynomial need not be binomial. It identifies the exact minimal three-term exception, a binomial square. It does NOT say that a face with four or more terms is a square, that a repeated root can be discarded, or that arbitrary weights reduce to (1,-1).

At the exception, one must continue the literal equation after translating to each repeated root. Taking a formal square root of the leading face is not a legal polynomial coordinate change.

## 3. Prediction and exact experiment E1

Before execution, the prediction was recorded locally in predictions.md: for 0<E<D and ABC!=0, absence of simple roots should be equivalent to D=2E and B^2=4AC. A counterexample would refute TR, not produce a Keller pair.

Equations: f=A Z^D+B Z^E+C. Exact square-free factorization over Q records all factor multiplicities. Test D=2,...,12, E=1,...,D-1 and (A,B,C) in

    (1,2,1), (1,-2,1), (1,1,1), (1,3,2), (2,4,2), (1,2,-1).

Result: all 396 exact comparisons passed. Exactly 18 cases had only repeated roots, all predicted binomial squares. No floating-point roots or tolerance were used.

Classification: REGRESSION EVIDENCE. The all-exponent proof is section 1, not an extrapolation from the count. A persistent checker and machine-readable output follow in the evidence checkpoint.

## 4. What remains after this test

TR does not prove the universal top-exponent divisibility assertion. It removes nonsquare three-term pre-parameter faces from the unresolved several-row case, when their actual-chart hypotheses have been proved. Perfect-square clusters whose first splitting involves the fibre parameter remain; arbitrary source coverage remains a separate obligation. No polynomial Keller counterexample has been constructed.

## Pinned sources

- U2: 041f533d5d13027f2395a35e04ce250125de9e8d, research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/continuation/05-all-power-one-unsaturated-row.md.
- Pluecker/Newton: 7574fda5ad0636b89e988bd2ee53bc2959aa42d2, research/oneshot-plucker-newton-20260916/02-preparameter-newton-obstruction.md.
- Existing U3 packet: 37655a543d261b321dd391a0781c17f41e774f79; all original claims retain their recorded author/review scope.
