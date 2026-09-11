# Exact lower bound for actual first Laurent-tail orders

11 September 2026. AUTHOR PROOF; independent review pending. This converts the
modal order pattern from the modular campaign into a characteristic-zero lower
bound without repeating the refuted leading-degree proxy. Original unrestricted
JC2 remains OPEN.

## Setup

Let

    A=D^p+LD+E,

where D is monic of degree beta, deg L=s<beta, and deg E<beta. Let q satisfy

    p<q<2p,

and consider an effective normalized Magnus column A^(r/p), with multiples of
p omitted. Write nu_r for its first nonzero negative t-order, if such a term
occurs. Then every monomial in the D-block expansion has the form

    c L^i E^j / D^k,
    k=(p-1)i+p j-r > 0.                                  (1)

For a polynomial numerator N of degree d and monic denominator D^k,

    N/D^k

has no negative Laurent term before order

    max(1,k beta-d).                                     (2)

If d<k beta, its leading Laurent term occurs exactly at order k beta-d.
Statement (2), unlike the retired leading-degree proxy, remains valid when
N/D^k has a polynomial part: in that case it only asserts the safe lower
bound one.

## Theorem

For every coefficient specialization over a characteristic-zero field,

    nu_r >=
      (-r) beta,                              r<0,
      max(1,(p-1-r) beta-s),                  1<=r<=p-2,
      1,                                      r=p-1,
      max(1,(2p-2-r) beta-2s),                p+1<=r<=q.  (3)

Whenever the right side of (3) is greater than one, equality holds: the
corresponding first term is unique and has nonzero coefficient. Thus only the
order-one clipped strata can move to later rows through inner-coefficient
cancellation.

This is exactly the formula conjectured from the dense modular campaign, now
with its correct theorem status: universal lower bound plus exactness off the
clipped strata. It is not a full-rank or scalar-tail exclusion theorem.

## Proof

For a block monomial L^i E^j/D^k, (1) and

    deg(L^i E^j) <= i s+j(beta-1)

give from (2) the lower bound

    max(1,
      i((p-1)beta-s)+j((p-1)beta+1)-r beta).              (4)

Both coefficients multiplying i and j in (4) are positive.

### Negative columns

If r<0, i=j=0 is already a negative block with k=-r. It gives D^r and first
order exactly (-r)beta. Every i+j>0 strictly increases the quantity in (4).

### Columns 1 <= r <= p-2

The smallest admissible pair is (i,j)=(1,0), giving

    k=p-1-r,
    order bound=(p-1-r)beta-s.                            (5)

Every other admissible pair increases (4), so after clipping at one this is
(3). If (5)>1, the unique first term is

    (r/p) L / D^(p-1-r),

whose leading coefficient is (r/p)lc(L) !=0. Hence equality holds.

### The column r=p-1

The pair (1,0) has k=0 and is polynomial. The pair (0,1) has k=1 and gives

    ((p-1)/p) E/D.

Its actual first order depends on the top nonzero coefficient of E and may be
larger than one, but no universal bound larger than one is available. This is
precisely the clipped row in (3).

### Columns p+1 <= r < 2p

For r<=2p-3, the smallest admissible pair is (2,0), giving

    k=2p-2-r,
    order bound=(2p-2-r)beta-2s.                          (6)

Every other admissible pair has strictly larger value in (4). When (6)>1,
the unique first term is

    binom(r/p,2) L^2 / D^(2p-2-r),

and its coefficient is nonzero because 1<r/p<2. Hence equality holds.

For r=2p-2 or 2p-1, the pair (2,0) is polynomial or nonnegative-D and the
next admissible mixed/E terms can have a polynomial part; (2) therefore gives
only the universal lower bound one. This agrees with the clipped form of (3).
Since q<2p, these cases exhaust the positive columns.

## Relation to the refuted proxy

The retired argument tried to infer the first Laurent-tail order from the
leading degree of an individual negative D-power even when that rational term
still had a polynomial part. Here that step is never made. Equation (2)
explicitly clips such cases to one, and exactness is claimed only when the
numerator degree is already strictly below the denominator degree.

For the stored countercontrol p=6,beta=9,D=t^9+1,R=t^16,r=5, formula (3)
returns only the safe bound one. The actual first order two therefore violates
no statement here.

## Consequence for proof mining

Outside the clipped strata, the leading rows and leading coefficients are
known exactly and are pairwise controlled by the block arithmetic. A future
block-triangular determinant proof may therefore restrict its genuinely hard
part to the order-one columns and their algebraic cancellation strata. The
massive finite-field campaign is useful for locating those strata, but is not
needed for theorem (3).

The result applies to p=6,q=9, p=8,q=12, and every p<q<2p normalized sector.
It does not by itself imply full column rank, scalar inconsistency, source
descent, or original-plane JC2.
