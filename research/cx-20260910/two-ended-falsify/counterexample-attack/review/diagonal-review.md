# Independent audit: diagonal mates and the entire one-lower family

VERDICT: PASS for both the diagonal theorem and the exact synthesis below.

REVIEWED INPUT: `diagonal.md`, frozen SHA256
`5a5f76194984db56dca62ec16e4ba7a828f5eb1906e2e1147699019984788542`.
The synthesis was frozen in the controller's task message: A=32,B=40,
all lower exponents in the stated box except constant, x and top, and
every complex coefficient c. No fixed degree bound on a mate is imposed.

FIRST BAD BRIDGE: none.

## Diagonal proof reconstructed

For P=x+F(x^a*y^b), the character-one projection of a hypothetical mate
retains bracket c: differentiating Q(x,zeta*y) contributes the factor
zeta, and the projection weights cancel it. For b>=2, every surviving
y exponent is bj+1 with j>=0. Therefore Q1=y R(x,h), where
R belongs to C[x,x^-1,h]. The substitution h=x^a*y^b is injective on
this Laurent polynomial ring, so coefficient comparison in independent
x,h is valid. No extra solutions are introduced for a claimed mate.

Direct chain-rule expansion yields

    x[P,Q1]=xR+b*x*h*R_h-b*x*h*F'(h)*R_x+a*h*F'(h)*R.

For the minimum x exponent k<=0 of R, the coefficient at x^k is exactly
(a-bk)hF'R_k. It is nonzero in C[h] and cannot equal the zero coefficient
of c*x. Thus the minimum exponent is at least one. Evaluation at h=0
then gives the impossible identity R(x,0)=c for an element of x C[x,h].
This proves nonexistence of every polynomial mate at every degree.

The hypotheses are correctly scoped. For b=1, character-one does not
eliminate constant-y terms, so the polynomial-in-h conclusion fails.
For a=0 there is an actual mate y. Neither case is silently covered.
The observation about absence of critical points when a,b>=2 is also
correct and shows that the diagonal theorem adds a genuinely different
obstruction to the critical-point filter.

## Whole one-lower theorem reconstructed

Consider P=x+x^32*y^40+c*x^r*y^s with
0<=r<=32,0<=s<=40 and (r,s) different from (0,0),(1,0),(32,40).

If c=0, the diagonal theorem applies immediately. Suppose c is nonzero.
If s=0, the exclusions imply r>=2; the axis gradient certificate applies.
If s>0 and 40r-32s is nonzero, a torus gradient certificate exists
provided 31s-40(r-1) is nonzero. A zero of this latter integer expression
would give s=40t and r=1+31t, since gcd(31,40)=1. The allowed box permits
only t=0 or t=1, yielding exactly the two already excluded exponents.
Hence the torus critical point exists in every such case.

The only remaining case is 40r=32s. It gives r=4k,s=5k, with 1<=k<=7.
Putting h=x^4*y^5 writes P=x+F(h), F=h^8+c*h^k, nonconstant for all c.
The diagonal theorem applies. These cases exhaust the stated family.

Thus every polynomial in this whole one-lower family has no polynomial
Keller mate of any degree, for every complex c. The finite four-coefficient
search and its mate rectangle are not hypotheses of this conclusion.

## Relation to the earlier bounded search review

The earlier `target-search-review.md` correctly described what the search
certificates alone established: 5,372 gradient exclusions were all-degree,
while 29 linear exclusions used a Q rectangle. The new diagonal theorem
now eliminates the degree restriction for those 29 cases, and the exact
integer partition above eliminates the finite restriction on c throughout
the single-lower family. This upgrade comes from the new mathematical
proof, not from broadening the interpretation of numerical evidence.

REPLACEMENT ARGUMENT: none needed.

NON-CLAIMS: Additional independent lower monomials, other top exponents,
and general first components remain outside this theorem. It is a complete
negative answer for the stated sparse family, not a sector-wide or JC2
exclusion. The earlier two-lower search still has its stated finite
coefficient and mate-degree restrictions.

REOPENING CONDITION: A different sparse shape requires a new exhaustive
case partition or obstruction; no polynomial mate can be recovered by
raising its degree within the one-lower family already excluded here.

## Integration check of the written synthesis

The subsequently written `sparse/one-lower-theorem.md`, SHA256
`33896f7a9a9cec759628ddccc93144cba37a2029c80675b5cbe6b5c4647ef28c`,
was read independently after the message-level audit. VERDICT: PASS.
Its theorem, coefficient quantifier, complete case partition, torus lift,
diagonal application and explicit limitation to one additional monomial
faithfully compose the audited arguments. No degree bound or finite
coefficient alphabet is silently retained or needed in the written proof.
