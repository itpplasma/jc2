# Next-jet exclusion of the beta5,s14 balance a=3

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

For beta5,s14, the balance `a=3,rho=1` belongs to the four low balances forced
by `primitive-zero-lambda-beta5-low-balance-saturation.md` onto

    n^2=Gq,
    q^3=36 G r^2,
    deg(r,q,n)=(2,8,14).

The divisor proof there gives, at every root, `3B=A+2C`, with all roots of `q`
lying in `G`. Since `A>0`, one has `3B>2C`; for `C=0,1,2` this implies
`B>=C`. Hence `A=3B-2C>=B`, so `q|G`. The square identity then gives
`ord(n)=(A+B)/2>=B` at every root of `q`, hence `q|n` as well.

Now retain the next hatted jets:

    Hhat=G+x h+O(x^2),
    Nhat=x n+x^2 m+O(x^3),
    Qhat=x^2 q+x^3 k+O(x^4),
    Rhat=x^3 r+O(x^4).

The coefficient of `x^2` in `Nhat^2=Hhat Qhat+Rhat` is `n^2=Gq`. The
coefficient of `x^3` is exactly

    **2 n m=G k+h q+r.**

Every term except `r` is divisible by `q`; therefore `q|r`. This is impossible
because `q,r` are nonzero and `deg q=8>2=deg r`.

Thus the beta5,s14 balance

    **a=3, rho=1 is empty.**

No coefficient was divided out, no zero stratum was saturated away, and no
post-scalar row was set to zero. The argument uses the first square-equation
jet beyond the saturated leading bracket; it does not close `a=6,9,12`, where
intermediate jets occur before the remainder enters.
