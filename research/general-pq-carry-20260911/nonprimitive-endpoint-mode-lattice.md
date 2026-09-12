# Nonprimitive endpoint mode lattice — downstream inference retracted

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

The UFD criterion in Section 2 is retained. The downstream inference from
that criterion to a lattice of surviving polynomial target columns is
RETRACTED: a fractional endpoint power can have a nonzero polynomial part.
The exact hostile control is in
`nonprimitive-positive-part-countercontrol.md`.

## 1. Setup

Keep a 2:3 residual endpoint

    p=2d, q=3d,
    A_0=G^2,
    B_0=G^3.

Assume the endpoint common root is nonprimitive. Take its maximal proper-power decomposition

    **G=J^e,  e>=2,**                                    (1)

where J is monic and is not itself a proper power. Equivalently, the gcd of the multiplicities in the irreducible factorization of J is one.

Put

    c=gcd(d,e),
    d=c*d0,
    e=c*e0,
    gcd(d0,e0)=1.                                       (2)

The normalized Magnus expansion has positive columns `A^(r/p)`, `0<r<=q`.

## 2. Polynomial endpoint symbols

At the endpoint,

    A_0^(r/p)=G^(2r/(2d))=G^(r/d)=J^(e*r/d)
             =J^(e0*r/d0).                              (3)

Write the reduced denominator of `e0*r/d0` as

    m=d0/gcd(d0,r).                                      (4)

If the expression in (3) is a polynomial, every irreducible multiplicity of J must be divisible by m. Since J is not a proper power, the gcd of those multiplicities is one. Hence

    m=1.

Conversely, if `d0|r`, (3) is an integral power of J and is polynomial.

Therefore:

    **A_0^(r/p) is polynomial iff d0 divides r.**         (5)

This is an exact UFD criterion; no genericity is used.

## 3. RETRACTED consequence for the endpoint Magnus recursion

The old argument claimed that a newly starting noncomposition column could
survive only if its COMPLETE endpoint symbol (3) was polynomial. That is not
valid for a polynomial-part expansion: the actual target column is
`(A_0^(r/p))_+`, and a fractional Laurent series may have a nonzero
polynomial part.

Equation (5) therefore does NOT give an eligible positive-mode lattice

    **r in d0*Z.**                                       (6, RETRACTED)

The exact control in `nonprimitive-positive-part-countercontrol.md` shows
that this promotion from complete powers to polynomial target columns is not
valid. The primitive endpoint arguments are separate and are not altered by
this retraction.

No finite nonprimitive positive-column spacing follows from (5) alone.

## 4. RETRACTED count of the genuinely lower slots

The following count depended on the retracted support implication. Below the
top index `q=3d=3c*d0`, the formerly advertised positive eligible indices were

    d0,2d0,...,(3c-1)d0.                                (7)

There are `3c-1` of them, but this is not a proved count of surviving target
columns.

The index

    r=2d=2c*d0

is the polynomial A target shear and is normalized away. The index `r=0` is the constant B shear, while `r=q` is the fixed top column.

The constant target translation from `primitive-lambda-target-translation.md` applies to the index

    r=d=c*d0,

because its coefficient transformation uses only the Magnus indices `d` and `3d`, not primitivity of G. Choosing `A'=A+2a_d/3` therefore removes this slot as well while retaining all lower columns.

Hence the formerly advertised bound on the number of potentially genuine
lower positive endpoint slots is not established:

    **3c-3.**                                            (8, NOT ESTABLISHED)

Their indices were claimed to be the multiples of d0 below 3d, excluding d
and 2d; that claim is suspended.

## 5. RETRACTED coprime reduction

The claim that if

    gcd(d,e)=1,

then c=1 and d0=d, with only the following formerly eligible indices before
the top,

    r=d, 2d.

The old argument then removed the r=2d and r=d columns. It does not exclude
an ineligible fractional power whose polynomial part is nonzero.

Consequently the former conclusion that the normalized positive part is exactly

    **B=(A^(3/2))_+**                                    (9)

also for a nonprimitive endpoint with `gcd(d,e)=1`.

The square-core entry and the claim that this removes `gcd(d,e)=1` as a
separate branch are NOT established by this note. The displayed equations
remain valid only when their square-core hypothesis is supplied independently.

The conditional square-core equations are

    A=H^2+N,
    N^2=HQ+R,
    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J,

although the endpoint root G is nonprimitive and any theorem which explicitly uses primitivity of G must still be re-audited before application.

## 6. Remaining nonprimitive complexity — open without the retracted step

The old statement that only

    **c=gcd(d,e)>1**                                     (10)

can leave extra positive endpoint modes after target normalization is not
currently proved. The `3c-3` count and its endpoint monomial description are
therefore not promoted.

The exact arithmetic `e | beta*d` remains, but it does not by itself give a
finite filtration of surviving polynomial columns.

## 7. Scope and next target

Only the complete-power polynomiality criterion in Section 2 survives. It does
not classify which polynomial Magnus columns can survive the hatted recursion,
and it does not close any `c>1` or `c=1` nonprimitive branch.

The next universal target is a full-element Kummer-character argument: prove
that the complete retained `B+S_-` belongs to the original fraction field, or
annihilate its nontrivial characters using both endpoints, source action and
the canonical tail. Finite calculations should discriminate this route, not
be promoted to an endpoint-support theorem.
