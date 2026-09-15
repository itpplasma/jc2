# R8-2: the complete d=4 maximal-rank certificate

**Hypotheses and status.** Characteristic zero, d=4, the ACTUAL corrected
GGV residuals R_8,...,R_12 constructed from the original polynomial E and
all initial conditions of the reviewed R5 presentation. Both leading
roots, unrestricted q_1,q_2,c, and both mu_3 strata are retained. This is
AUTHOR PROOF of MR_4, not a statement for arbitrary d and not an
independent review of the R7 notes. No rational Groebner basis is used.

Use Theorem 1 and Lemma 2 of
`r8-maximal-rank-gpt-6-astra-pro-20260916.md` for complete-intersection
duality. The initial CI_4 is inherited from the controller's T9
calibration; the checker also independently certifies it by four full
row-span tests. The R7 Hilbert-Betti/apolarity notes already give the
final length 66; the new assertion here is a short certificate for
EACH of the two actual multiplication maps, without inferring those
maps merely from the final length.

## 1. Exactly specified matrices

Let w=(1,2,4), and let M_t be all exponent triples a with w.a=t,
ordered lexicographically increasingly. For a row set D define the
matrix B(D,t) with columns M_t and rows (e,a), ordered first by e and
then by a in M_(t-e). Its entry is the coefficient of the column
monomial in q^a R_e. Thus these are ordinary coefficient matrices
of the ACTUAL polynomials, not sampled free-coordinate values.

Let K=Q(sqrt(12)) and lambda=(3+2sqrt(12))/(12-64). Every coefficient
is first constructed exactly in K from the original E. Reduce at
p=30071, sqrt(12)=14122. All denominators are checked invertible.
The two characteristic-zero roots are conjugate over Q, so a nonzero
minor in this residue field proves that its exact K element is
nonzero at BOTH characteristic-zero embeddings. No modular rank
DEFICIENCY is promoted to characteristic zero.

The independent checker uses lex-first Gaussian pivot columns and
first available nonzero pivot rows, retaining ORIGINAL row indices.
With that convention its two load-bearing certificates are:

* B({8,9,10,11},15): shape 20 by 20, columns 0,...,19,
  original row order
  (0,1,6,7,2,3,8,9,4,10,12,11,5,13,14,15,16,17,18,19),
  determinant 25687 modulo 30071.
* B({8,9,10,11,12},14): shape 18 by 20, columns 0,...,17,
  original row order
  (0,1,10,11,6,7,2,3,8,4,12,5,9,13,14,15,16,17),
  square-minor determinant 28394 modulo 30071.

These lists specify exact characteristic-zero minors by their original
rows and columns. Their nonzero residues are certificates, not decimal
approximations to the minors.

## 2. MR for R_11 in every weight

Put A=K[q_1,q_2,c]/(R_8,R_9,R_10). CI_4 gives socle weight 20,
length 90, and Hilbert function in weights 0,...,20

    1,1,2,2,4,4,6,6,8,7,8,7,8,6,6,4,4,2,2,1,1.          (1)

The first displayed determinant says that (A/(R_11))_15=0. Since
A_4 and A_15 both have dimension 4, multiplication R_11:A_4->A_15
is an isomorphism. There are no relations of weights below 8, so
q_1^(4-i):A_i->A_4 is injective for 0<=i<=4. Lemma 2 therefore
proves injectivity of R_11 in all those weights. The dimension
comparisons needed there follow directly from (1).

The perfect CI pairing identifies the map in source weight i with
the transpose of the map in source weight 9-i. Thus all remaining
nontrivial maps are surjective. Source weights above 9 have zero
target and are automatically surjective. This proves MR for R_11
in EVERY weight, not only at weight 15.

Its image has total dimension 20. The successive quotient A_1 has
Hilbert function in weights 0,...,14

    1,1,2,2,4,4,6,6,8,7,8,6,7,4,4,                     (2)

and is zero above 14. In particular length(A_1)=70.

## 3. MR for R_12 in every weight

At weight 14, (2) gives dimension(A_1)_14=4, while
(A_1)_2 has dimension 2. The second displayed minor gives rank 18
for B({8,9,10,11,12},14). Since there are 20 column monomials and
the preceding ideal has rank 16 by (2), the multiplication map
R_12:(A_1)_2 -> (A_1)_14 has rank 2 and is injective.

If an element in source weight 0 or 1 were killed, multiply it by
the appropriate power of q_1 to obtain a nonzero element of
(A_1)_2 killed by R_12. This is impossible, since there are no
relations at these weights. For every source weight >=3 the target
has weight >=15 and is zero by (2). All such maps are surjective.
This proves MR for R_12 in EVERY weight.

Its image has total dimension 1+1+2=4. Hence

    length(R/I_4) = 90 - 20 - 4 = 90 - 24 = 66.          (3)

The full Hilbert function is

    1,1,2,2,4,4,6,6,8,7,8,6,6,3,2,                     (4)

and zero above weight 14. Direct series arithmetic identifies (4)
with the positive truncation requested in R8-2. This last comparison
is made AFTER both actual multiplication ranks have been proved.

## 4. Independent CI_4 calibration and completeness of the oracle

The checker also finds full column rank in B({8,9,10},t) at
 t=21,22,23,24, with respective shapes
 (44,36), (52,42), (56,42), (65,49)
and lex-first original-minor residues 18675,15995,4570,15252.
This proves that these four graded components of A vanish in
characteristic zero. Every monomial of any weight >=25 has a
variable factor of weight at most 4 whose complementary monomial
still has weight >=21; induction proves vanishing in all weights
above 20. Thus the ideal of the three initial rows is a system of
parameters in the three-variable polynomial ring and is a regular
sequence. This reproduces, rather than replaces, the inherited CI_4
calibration and justifies its use even without a cluster transcript.

The residual constructor evaluates the original expression

 E = 6(A-q^2/4+cq/4-by/6)^2 - 4yAA'
     - 6(cq/4-by/6)^2 + byq^2 - 3mu_1 y^2 q + 6mu_0 y^3,

with q=y^4+q_1 y^3+q_2 y^2+c, A(0)=-c^2/4,
mu_1=-c[y^2]A/3, mu_0=b[y^2]A/3. It determines the high
coefficients by evaluating the effect of adding one coefficient,
NOT by importing the recurrence pivot formula. It checks every
high and every origin coefficient, not only the residual rows.
The free q_1,q_2,c are never specialized or inverted.

FIRST GAP for the uniform R8 task: no proof that the analogous
residual minors are nonzero for every d. The two fixed determinants
above do not imply such a proof.
