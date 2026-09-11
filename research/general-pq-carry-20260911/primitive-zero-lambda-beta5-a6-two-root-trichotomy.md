# Two-root trichotomy for the beta5,s14 balance a=6

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

Continue the `a=6,rho=2` root-support theorem. We have

    G=T^3D, deg T=6, deg D=2, D|r^2, rad(T)|r,
    q^3=36Gr^2,

with `deg r=2`, G monic, depressed and primitive, and
`(w-kappa)^4|G`.

If r has only one root, then `D|r^2` and `rad(T)|r` make G supported at that
single root, hence a proper power. Thus r has two distinct roots. The polynomial
T may use both, or only the marked one; the latter possibility produces the
`(19,1)` case below through the second squarefree factor of D.

At a root of T put `M=ord(T)`, `e=ord(D)` and `C=ord(r)=1`. Taking divisors in
`q^3=36Gr^2` gives

    3B=3M+e+2.

Since `e` is 0,1 or 2, integrality forces `e=1`. Hence D is the squarefree
product of the two roots. Write their G-multiplicities as `A,20-A`, with the
marked root kappa assigned multiplicity A. Primitivity gives `gcd(A,20)=1`;
the marked factor gives `A>=4`; and `A=3M+1`, with `0<=M<=6`. The only
possibilities are

    **(A,20-A)=(7,13),(13,7),(19,1).**

Depressedness says the multiplicity-weighted root sum is zero. If the second
root is lambda, then

    A*kappa+(20-A)*lambda=0.

Thus the three cases are exactly

    lambda=-7*kappa/13,
    lambda=-13*kappa/7,
    lambda=-19*kappa.

In particular `kappa!=0`; otherwise the two roots coincide and G is a proper
power. This trichotomy retains all three cases. Their next square/bracket jets
or the opposite endpoint are still required for closure.
