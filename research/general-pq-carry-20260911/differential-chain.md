# Universal differential chain for normalized tail blocks

11 September 2026. AUTHOR PROOF; independent review pending. This continues
`proof.md` and is valid for arbitrary p,q in the same normalized block setup.

## Theorem

With

    A=D^p+LD+E,
    S=sum_r a_r A^(r/p),

and F_k the coefficient numerator of D^(-k), one has for every k>=1

    dF_k/dL = dF_(k+1)/dE.                                (1)

This is an identity over the universal rational coefficient ring. It does not
require any Magnus parameter to be nonzero and survives arbitrary base change
to a Q-algebra.

## Proof

A contribution from column r to F_k is

    c_(i,j,r) L^i E^j,
    c_(i,j,r)=a_r binom(r/p,i+j) binom(i+j,i),

with

    k=(p-1)i+p j-r.                                       (2)

If i>=1, replacing one L by E sends (i,j) to (i-1,j+1) and raises the block
number by exactly one:

    (p-1)(i-1)+p(j+1)-r=k+1.                             (3)

Let n=i+j. The coefficient of L^(i-1)E^j in dF_k/dL is

    i binom(n,i) binom(r/p,n) a_r.

The matching coefficient in dF_(k+1)/dE is

    (j+1) binom(n,i-1) binom(r/p,n) a_r.

Since n=i+j,

    i binom(n,i)=(j+1)binom(n,i-1),                       (4)

so the coefficients agree term by term. Terms with i=0 disappear from the
L derivative, while every term contributing to the E derivative has j+1>0
and is obtained uniquely from (3). This proves (1).

## Consequences

The p=6 cross-block chain

    d_L F1=d_E F2,
    d_L F2=d_E F3,
    ...

and the corresponding p=8,q=12 chain are instances of one identity. The
quadratic elimination identities used in the 6,9 packet are therefore not
isolated coefficient coincidences: consecutive blocks are integrability
slices of one universal two-variable binomial expansion.

Together with

    F_p=-(L/p)F_1,

this gives two p,q-independent structural relations. They do NOT yet imply
that the full p=6 carry theorem transports unchanged to p=8: the fixed
A^(q/p) monomials enter different block indices, as recorded in `proof.md`.
Any general carry recursion should use the block index k and the crossing
pattern, with (1) as its compatibility relation.

## Evidence boundary

The checker update verifies (1) for all consecutive compiled blocks in a
bounded grid of p,q sectors, including 6,9 and 8,12. These checks support but
do not replace the all-degree termwise proof above. No original-plane Keller
conclusion or historical novelty claim is made.
