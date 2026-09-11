# Universal block ladder operator

11 September 2026. AUTHOR PROOF; independent review pending. This strengthens
the p,q-independent block package. Original unrestricted JC2 remains OPEN.

## Theorem

Use the normalized block setup

    A=D^p+LD+E,
    S=sum_r a_r A^(r/p),
    G=sum_k F_k D^(-k),

with polynomial columns omitted from the negative-tail system as usual. Let
`a,b>=0`, put `m=a+b`, and let `k` be any integer for which the displayed
blocks are defined. Then

    p^m * partial_L^a partial_E^b
          F_(k+a(p-1)+bp)
      = (-1)^m prod_(h=0)^(m-1)
          (L partial_L + k + p h) F_k.                    (1)

The empty product for m=0 is one. Identity (1) holds over the universal
rational coefficient ring, requires no Magnus parameter to be nonzero, and
survives arbitrary base change to a Q-algebra.

## Termwise proof

A contribution of column r to F_k is

    c_(i,j,r) L^i E^j,
    c_(i,j,r)=a_r binom(r/p,i+j) binom(i+j,i),

with

    k=(p-1)i+p j-r.

Put n=i+j. Equivalently

    r/p-n=-(i+k)/p.                                      (2)

The term obtained by adding a copies of L and b copies of E belongs to block

    k+a(p-1)+bp.

Its coefficient, divided by c_(i,j,r), is

    [binom(r/p,n+m)/binom(r/p,n)]
    [binom(n+m,i+a)/binom(n,i)].

After applying partial_L^a partial_E^b, the factorial factors from the
second ratio cancel exactly. The remaining multiplier is

    prod_(h=0)^(m-1) (r/p-n-h)
      = (-1)^m p^(-m)
        prod_(h=0)^(m-1)(i+k+p h).                        (3)

On the original monomial, `L partial_L` acts by multiplication by i. Thus
(3) is exactly the right side of (1), term by term. Conversely, every term
surviving the displayed mixed derivative comes uniquely from removing a L's
and b E's, so there are no unmatched terms. This proves (1).

## First consequences

For m=1 one gets the two equal expressions

    p partial_L F_(k+p-1)
       = -(L partial_L+k)F_k,

    p partial_E F_(k+p)
       = -(L partial_L+k)F_k.                             (4)

Taking the same k in (4) gives

    partial_L F_(k+p-1)=partial_E F_(k+p),

which is the previously proved differential chain after reindexing. Thus the
differential chain is the first rung of a stronger shift identity.

For k=1, the first equation in (4) gives

    partial_L(p F_p+L F_1)=0.

At L=0 the effective part of F_p vanishes: an i=0 term in block p would have
r=p(j-1), hence belongs to a polynomial column. Therefore

    F_p=-(L/p)F_1,

recovering the universal boundary syzygy from the ladder theorem.

For m=2 the new relation is

    p^2 partial_L^2 F_(k+2p-2)
      =(L partial_L+k)(L partial_L+k+p)F_k,                (5)

and the same right side is obtained from `partial_L partial_E` of block
`k+2p-1` or `partial_E^2` of block `k+2p`. These identities connect blocks
that are separated by an entire quotient level rather than only consecutive
blocks.

## Relevance to the carry programme

The exact p=6 and p=8 carry systems are not copies of each other because the
fixed A^(q/p) monomials enter at different block indices. Equation (1) is
block-indexed and does not depend on those positions. It therefore supplies a
uniform compatibility relation to combine with

    G(z;L,E)=sum_r a_r (z^(-p)+L z^(-1)+E)^(r/p)

and the Euclidean quotient/Hankel chain against the actual monic D.

In particular, for p=6 the identities

    6 partial_L F_(k+5)=-(L partial_L+k)F_k

relate the later F7,F8,... blocks to the early F2,F3,... blocks that enter the
next polynomial-quotient boundary. For p=8 the identical statement with shift
7 performs the corresponding transport without hard-coding the 6,9 block
numbers.

This is structural input, not a scalar-tail exclusion. A universal JC2 route
still requires a theorem showing that the quotient/remainder equations plus
these block identities force extra Hankel degree drop, composition, or an
original-source descent obstruction.

## Scope

No finite-field observation is used in the proof. The massive order-data
campaign remains conjecture-mining evidence only. No auxiliary block series is
identified with the finite Keller normalization, and no historical novelty is
claimed.
