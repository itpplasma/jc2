# R8-2: a weighted first-defect theorem

**Hypotheses and status.** Let S be a polynomial ring over a field, with
strictly positive integer variable weights, and let f_1,...,f_m be
homogeneous elements of strictly positive weights e_1,...,e_m. Every
weight space is finite-dimensional. The theorem is AUTHOR PROOF and
requires neither CI nor generic coefficients. For the GGV application,
use the exact corrected residual rows, d>=4, both leading roots,
and all free-coordinate zero strata. Statements over a split leading
algebra are interpreted separately on both factors.

This note strengthens the INTERPRETATION of a known Hilbert match; it
does not prove a previously unknown match. In particular it does not
claim the all-d MR theorem.

## 1. Exact defect identity

Put A_0=S, A_i=S/(f_1,...,f_i), and

    Z_i = (0:_(A_(i-1)) f_i)(-e_i).

Thus (Z_i)_t is the kernel of multiplication
(A_(i-1))_(t-e_i) -> (A_(i-1))_t. All its Hilbert coefficients are
nonnegative. The multiplication exact sequence gives

    H_(A_i)(z) = (1-z^e_i) H_(A_(i-1))(z) + H_(Z_i)(z).

Iterating this IDENTITY, without discarding any kernel, gives

    H_(A_m)(z) - H_S(z) product_(i=1)^m(1-z^e_i)
      = sum_(i=1)^m H_(Z_i)(z) product_(j=i+1)^m(1-z^e_j).    (1)

**Theorem 1 (AUTHOR PROOF).** For any integer D, the following are
equivalent:

(a) H_(A_m)(t) equals the coefficient of
    F(z)=H_S(z) product_i(1-z^e_i) in every weight t<=D.
(b) (Z_i)_t=0 for every i and every t<=D: every prefix
    multiplication is injective whenever its TARGET weight is <=D.
(c) Every positive Koszul homology module of (f_1,...,f_m) vanishes
    in every weight <=D.

Proof of (a) <=> (b). One direction follows immediately from (1).
For the other, suppose a kernel occurs by weight D, and let delta be
the least weight occurring in ANY Z_i. Each product on the right of
(1) has constant term 1 and all other monomials of strictly positive
weight. Therefore the coefficient of z^delta in that right side is

    sum_i dim (Z_i)_delta > 0.                              (2)

There is no negative contribution: any such contribution would
require a kernel in a smaller weight, contradicting the definition
of delta. This contradicts (a). This is a first-defect argument,
not a coefficientwise positivity claim about the entire right side.

Proof of (b) => (c). Induct on the prefix length. The Koszul complex
for the i-th prefix is the mapping cone of multiplication by f_i on
the previous Koszul complex. In a fixed target weight <=D, all positive
homologies of the previous complex and their degree-e_i shifts vanish
by induction. The possible new first homology is precisely (Z_i)_t,
which vanishes by (b). All higher ones also vanish. The base prefix
has no positive homology. This proves the assertion in every weight
<=D, including gaps caused by the weights.

Finally (c) => (a) is the degreewise Euler characteristic of the full
Koszul complex. No use is made of a positive-truncation heuristic.

**Corollary 2 (AUTHOR PROOF).** Either H_(A_m)=F identically, or the
FIRST nonzero coefficient of H_(A_m)-F is positive. Thus the weighted
Froberg expression is always a lower bound in lexicographic order.
The same lexicographic lower bound holds after truncating F at its
first nonpositive coefficient. This argument does NOT establish a
coefficientwise lower bound for arbitrary later weights.

## 2. What this gives the actual residual ideal

Take f_i to be all residual rows in increasing weight order. If the
actual Hilbert function matches the untruncated F_d through weight s,
Theorem 1 proves, in that SAME coefficient field:

* H_p(Koszul(R_(2d),...,R_(4d-4)))_t=0 for every p>0 and t<=s;
* every intermediate multiplication is injective in every target
  weight <=s, even if that intermediate quotient is not the final one.

This applies uniformly as an IMPLICATION, at both roots and without
CI. A modular Hilbert match gives modular vanishing; a characteristic-
zero Hilbert match gives characteristic-zero vanishing. It does not
upgrade a modular Hilbert function to characteristic zero.

In particular, the exact d4, d5, d6 Hilbert functions of the R7
apolarity note (AUTHOR PROOF there) imply exact positive-Koszul-
homology vanishing through weights 14, 21, 30, respectively. The
same statement applies to d7 and beyond only in the fields and
weights where the Hilbert equality is actually established.

The R6 origin-support review, item 9, correctly warns that the Euler
identity alone leaves an alternating correction. However, equality
of EVERY coefficient through a weight D permits the extra first-
defect argument (2). It is therefore stronger than just one isolated
alternating-sum equality. Once a full initial Hilbert match is given,
there is no additional independent H_1-vanishing gap in that window,
also when d>=6 and Koszul relations themselves have already appeared.

## 3. Why this still does not prove all-weight MR

A prefix can first fail injectivity ABOVE the final truncation weight
and a later row can remove the extra component. The final Hilbert
series then cannot see that earlier failure. Consequently:

    final Hilbert equality through s => all prefix injections
    with TARGET weight <=s,

but not, without a further argument,

    final truncated Hilbert equality => each prefix map has
    maximal rank in EVERY weight.

The companion note `r8-froberg-does-not-imply-stepwise-mr-20260916.md`
gives an exact counterexample in the SAME weight/degree format as d4,
with an initial complete intersection. It is a hostile algebraic
control, not a solution or counterexample to the actual GGV equations.

FIRST GAP: establishing the actual all-d Hilbert equality, or the
remaining above-final-cutoff maximal-rank maps. Theorem 1 transfers
such information but does not produce it.
