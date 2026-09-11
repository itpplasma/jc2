# Nonprimitive endpoint mode lattice

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This reduces the nonprimitive proper-power endpoint branch. A nonprimitive common root does not permit arbitrary new positive Magnus columns: their indices lie on an explicit finite lattice determined by `gcd(d,e)`. In the coprime case `gcd(d,e)=1`, target normalization removes every lower positive column exactly as in the primitive lambda=0 branch.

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

## 3. Consequence for the endpoint Magnus recursion

The hatted positive column with index r begins at its own endpoint order. Before its first appearance, all earlier composition-tangent corrections have already been absorbed into the common-root jet. Thus a newly starting noncomposition column can survive only if its endpoint symbol (3) is polynomial.

Equation (5) therefore gives the complete eligible positive-mode lattice

    **r in d0*Z.**                                       (6)

For a primitive root e=1, one has c=1,d0=d, recovering the familiar primitive indices `r=d,2d,3d`.

For a nonprimitive root the spacing can be smaller, but it is still finite and arithmetic, not an arbitrary positive-column family.

## 4. Counting the genuinely lower slots

Below the top index `q=3d=3c*d0`, the positive eligible indices are

    d0,2d0,...,(3c-1)d0.                                (7)

There are `3c-1` of them.

The index

    r=2d=2c*d0

is the polynomial A target shear and is normalized away. The index `r=0` is the constant B shear, while `r=q` is the fixed top column.

The constant target translation from `primitive-lambda-target-translation.md` applies to the index

    r=d=c*d0,

because its coefficient transformation uses only the Magnus indices `d` and `3d`, not primitivity of G. Choosing `A'=A+2a_d/3` therefore removes this slot as well while retaining all lower columns.

Hence after the standard target normalization, the number of potentially genuine lower positive endpoint slots is at most

    **3c-3.**                                            (8)

Their indices are the multiples of d0 below 3d, excluding d and 2d.

## 5. Coprime nonprimitive powers reduce to the lambda=0 square core

If

    gcd(d,e)=1,

then c=1 and d0=d. The only eligible positive indices before the top are

    r=d, 2d.

The r=2d column is the A shear and r=d is removed by the target translation. Therefore no lower positive effective column remains.

Consequently the normalized positive part is exactly

    **B=(A^(3/2))_+**                                    (9)

also for a nonprimitive endpoint with `gcd(d,e)=1`.

Thus such a branch enters the same finite square-core equations

    A=H^2+N,
    N^2=HQ+R,
    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J,

although the endpoint root G is nonprimitive and any theorem which explicitly uses primitivity of G must still be re-audited before application.

This removes `gcd(d,e)=1` as a separate positive-Magnus branch.

## 6. Remaining nonprimitive complexity

Only

    **c=gcd(d,e)>1**                                     (10)

can leave extra positive endpoint modes after target normalization. Even then the branch has only the finite lattice of `3c-3` eligible slots from (8), and every slot has an explicit endpoint monomial `J^m`.

This suggests a finite filtration by c rather than a new unrestricted Magnus problem. For the recorded 2:3 tuples, c is a divisor of d once e is specified; the endpoint root degree additionally imposes `e | beta*d`.

## 7. Scope and next target

This theorem classifies which positive Magnus columns can survive the first endpoint-symbol polynomiality test. It does not prove that every eligible slot actually survives the full hatted recursion, and it does not by itself close the `c>1` branch.

The next universal target is to use the simultaneous opposite endpoint and canonical pre-scalar tail to show that the extra `3c-3` slots either vanish or force a further common power incompatible with maximality/minimality. Finite calculations should be used only to discriminate this c-filtration, not to enumerate arbitrary coefficients.
