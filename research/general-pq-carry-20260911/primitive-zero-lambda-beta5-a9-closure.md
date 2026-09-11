# Closure of the beta5 a=9 odd balance

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This completes the `a=9,rho=3` branch. The exterior-root theorem gives
`rad(U)|D`; the shared-root jets below force every multiplicity in `U` to be
one, which is impossible for a cubic supported on a squarefree quadratic.

## 1. Exact first two square jets

Put `c=gamma`, `c^3=36`, and

    G=DU^6, r=D, q=cDU^2, n=(c^2/6)DU^4.               (1)

The first two relative square rows give, for polynomials `q1,l`,

    s1=(6/c^2)U^2q1+DUl,
    h1=(1/c)U^4q1+(c/3)DU^3l,                           (2)

and the exact second correction

    h2=(1/c)Dl^2+(c/3)U^2s2-(1/c)U^4q2.                (3)

Indeed the first row gives `h1=(c/3)U^2s1-U^4q1/c`.
The second row modulo `U^2` forces `U|s1`; writing `s1=Ut`, its reduction
modulo squarefree `D` is `(Uq1-c^2t/6)^2=0`. This gives (2), and full
substitution, using `c^3=36`, gives (3).

## 2. The remainder-bearing third square row

Fix a common root `pi|D,U`; put `M=ord_pi(U)>=1`,
`V=ord_pi(q1)` and `L=ord_pi(l)`, allowing infinite order for zero
polynomials. The relative third row is

    2ns3+2s1s2=Gq3+h1q2+h2q1+h3q+D.                   (4)

Every term except `D` has pi-order greater than one, except the
`Dl^2q1/c` part of `h2q1`, whose order is `1+2L+V`. Hence survival forces

    **L=V=0.**                                          (5)

If either `l` or `q1` vanishes, `D` is uniquely order one and (4) is already
impossible.

## 3. The first bracket excludes multiplicity at least two

Under (5), the `q1` pieces of the first bracket have order `4M`, with
normalized coefficient

    (44M+6)/3.                                          (6)

The `l` pieces have order `3M+1`. The contribution from
`B_NQ(4,6;s1,q)` has multiplier `-2M+2`, and that from
`-2B_HR(1,9;h1,D)` has multiplier `-(2/3)(21M+4)`. Their sum is

    **(-48M-2)/3,**                                     (7)

which never vanishes. The `G,r1` contribution has order at least `6M`.
For `M>=2`, therefore,

    3M+1 < 4M, 6M,                                     (8)

so the nonzero `l` contribution is uniquely lowest. This contradicts the
vanishing bracket row. Every shared root must consequently have `M=1`.

## 4. Conclusion

The exterior-root theorem gives `rad(U)|D`. But `deg U=3` and squarefree
`D` has only two roots, so at least one support root of `U` has multiplicity
`M>=2`, contradicting Section 3. Therefore

    **the primitive beta5,s14 balance a=9,rho=3 is empty.**

The argument uses three square jets and one bracket row. It does not set any
later coefficient to zero and does not close `rho=5`, where the remainder
arrives two jets later.
