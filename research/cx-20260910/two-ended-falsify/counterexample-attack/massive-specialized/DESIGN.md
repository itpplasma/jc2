# Exact tail-minor campaign

This is a finite integer-family search, not exhaustive search over complex
polynomials or a JC2 proof. The implementation was independently written;
no external code or proof prose was imported. The mathematical input is the
repository's scalar-tail theorem Sections 1–4 and 7, including its recorded
hypotheses and review boundary.

## Immutable domain v1

Take `(alpha,beta)` in `(5,9),(5,11),(7,9),(7,11)`, `p=6,q=9`,
`L=beta-alpha`, `A=6alpha`, `B=6beta`, and `a,b` independently in `{-1,1}`.
For twelve independent integers `c[0],...,c[11]` in `{-4,...,4}`, set

    D=x^alpha y^beta + a x^alpha + b y^L,
    P=D^6 + sum(r=0..5)c[r] x^(A-r-1)y^(B-r-2)
          + c[6]x+c[7]x^2+c[8]x^3+c[9]x^4+c[10]y+c[11]xy.

The 16 sector/sign choices and `9^12` coefficient choices give exactly
4,518,872,583,696 distinct P polynomials. Distinctness follows from the exposed
endpoint coefficients `6a,6b` and the twelve distinct interior monomials.
The corresponding (P,Q) total degrees are `(84,126),(96,144),(96,144),(108,162)`.
The two degree-144 sectors are different primitive exponent directions.
All have gcd(p,q)=3 and p,q neither prime nor four; no `(72,108)` configuration
is retried. No assertion is made that these sparse families cover all residual
configurations of their degree pairs.

Canonical tuple ID: sector index in the displayed order, then sign index
`2*(a==1)+(b==1)`, then base-nine integer with digits `c[r]+4` and c[0]
least significant. Sector/sign and tuple ID must always be recorded together.

## Why the endpoints and P descent hold

Use `x=z^beta`, `y=z^-alpha t`, so the leading term of the normalized A is
`t^(6beta)` and its `t^(6beta-1)` coefficient is zero. Thus k=0. Every
coefficient has the required source-root character and original P descent is
an identity, not a filter guessed from congruences.

At infinity scale `t=z^alpha T`. The leading symbol is
`(T^beta+a)^6`. At zero scale `t=z^-L T`; it is
`(T^beta+bT^L)^6`. Each perturbation is strictly below the infinity edge
because its x exponent is less than A, and strictly above the zero edge
because `j-i<6L`. Consequently both A symbols are proper powers, unchanged
by every coefficient choice, including zero. The endpoint slopes are
`delta=alpha`, `epsilon=-L`. If B is reconstructed from the Magnus expression,
its endpoint symbols are the ninth powers of the same polynomials: all lower
Magnus terms have smaller endpoint weight. This verifies these two necessary
conditions throughout this declared family, not the full tail equations.

## All Magnus constants remain symbolic

For `n=6beta,m=9beta`, write

    S=sum(h=0..14) nu_(beta*h) A^((9-h)/6), nu_0=1.

The terms h=3 and h=9 are respectively a polynomial multiple of A and a
constant. They contribute no negative tail and may be omitted from the tail
matrix without fixing any potentially relevant constant. Every other h is
retained symbolically. All early rows `T_l=0`, `1<=l<beta`, involve only
h=1,2,4,5,6,7,8. Terms h>=10 first appear at l>=beta. The scalar eta appears
only in row n-1. These facts give a seven-unknown affine linear subsystem.

Specialize z=1. Its augmented matrix has eight columns: the seven constants
and the fixed h=0 term. If an 8-by-8 minor is nonzero modulo 65521, it is a
nonzero rational minor. The coefficient matrix has only seven columns, so
the subsystem is inconsistent OVER C, for all Magnus constants. This is not
the invalid inference that arbitrary modular inconsistency implies rational
inconsistency. The strict maximal-column-rank certificate is essential.
Denominators are products of 6 and integers below 165; hence the selected
prime is good for every coefficient in this finite domain. Rank-deficient
reductions remain unresolved until another exact test decides them.

## Exact aggregation; no fabricated enumeration count

At z=1 the four pure-x coefficients enter A only through
`sx=c[6]+c[7]+c[8]+c[9]` and the y/xy coefficients only through
`sy=c[10]+c[11]`. Thus one tail matrix covers an entire exact cell.
A cell ID has c[0]..c[5] as its six least-significant base-nine digits,
then `sx+16` in radix 33, then `sy+8` in radix 17. There are
`9^6*33*17=298,138,401` cells per sector/sign, 4,770,214,416 total.
Its tuple weight is the coefficient of t^(sx+16) in `(1+...+t^8)^4`
times the coefficient of t^(sy+8) in `(1+...+t^8)^2`.
The sum of these weights is exactly 9^12 per sector/sign.

A rank exclusion covers every integer tuple in the cell and every complex
Magnus constant. The ledger must distinguish actual cell evaluations,
weighted tuples excluded, modular survivor cells, exact rational survivors,
and candidate plane maps. Untested intervals are never counted covered.

## Remaining gates and evidence boundaries

A surviving early cell must receive the full n-1 scalar-tail rows, original
Q descent, and constant nonzero original Jacobian verification. The finite
order identity `N=L-1+2d+e` only applies after a full exact branch and its
hypotheses are established. Computing an order defect for a random early
failure would have no mathematical meaning. It is a survivor diagnostic,
not a fabricated cheap gate. Similarly, coefficient field/ring exactness
cannot be assumed before full equations and descent are verified.

The external no-retry ledger remains authoritative at its recorded trust
levels. This campaign avoids its excluded low-degree sectors by construction;
it does not upgrade concurrent exclusions to local proofs. Any full-tail
candidate must be checked in the original plane. Nonzero constant Jacobian
alone is not a counterexample: an exact noninvertibility certificate is still
required by docs/target.md. Four inverse identities verify an automorphism.
