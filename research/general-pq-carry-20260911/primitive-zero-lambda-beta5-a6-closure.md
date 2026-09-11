# Closure of the beta5,s14 balance a=6

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This closes the entire `a=6,rho=2` saturated branch by combining the
two-root trichotomy, the first-jet alignment lemma, and one exact square jet.
No coefficient row after the scalar order is set to zero.

## 1. The marked root

The root-support and two-root theorems give

    G=D T^3,   r=D,   deg D=2,   deg T=6,

with `D` squarefree and a marked root `pi` of `D` at which

    M=ord_pi(T) is one of 2,4,6.                         (1)

Thus the saturated leading orders at `pi` are

    ord_pi(G,n,q,r)=(3M+1,2M+1,M+1,1).                  (2)

Write the first two relative jets of the hatted data as

    Hhat=G+x h+x^2 h2+...,
    Nhat=x^2(n+x s+x^2 s2+...),
    Qhat=x^4(q+x v+x^2 v2+...),
    Rhat=x^6(r+x r1+...).                               (3)

## 2. First-jet alternatives

The relative `x`-order-one square equation is `2ns=Gv+hq`, and the
order-seven bracket is the equation in
`primitive-zero-lambda-beta5-a6-first-jet-alignment.md`. If the first relative
jet is nonzero, that lemma shows that every possible valuation pattern at a
root with even `M` satisfies one of:

    I: H=M+S, V>=S, and S=2M+W;
    II: V=S-M, H>=M+S, and S=2M+W;
    III: H=2M+V, S>M+V, and V=M+W,                    (4)

where `H=ord_pi(h)`, `S=ord_pi(s)`, `V=ord_pi(v)`, and
`W=ord_pi(r1)`. Non-aligned patterns have a nonzero unique or two-term
order-seven coefficient and are impossible. A vanishing one of the displayed
jets is interpreted by order infinity; the only case not covered by (4) is
when all four first jets vanish.

## 3. The order-six square jet is impossible

At relative order two the exact square equation is

    **s^2+2 n s2 = G v2+h v+h2 q+r.**                   (5)

Assume first that the first jet is nonzero. In cases I and II, (4) gives
`S>=2M`, `H>=3M`, and `V>=M`; in case III it gives
`S>2M`, `H>=3M`, and `V>=M`. Using (2), every term in (5) other than `r`
therefore has pi-order at least two:

    ord(s^2)>=2,
    ord(2ns2)>=2M+1>=3,
    ord(Gv2)>=3M+1>=4,
    ord(hv)>=2,
    ord(h2q)>=M+1>=2.                                  (6)

But `ord_pi(r)=1`, so the right side of (5) has a unique order-one term.
This contradicts (5).

If all first relative jets `h,s,v,r1` vanish, (5) still has

    ord(2ns2)>=2M+1,  ord(Gv2)>=3M+1,
    ord(h2q)>=M+1,

while `r` has order one, giving the same contradiction. Hence no first-jet
stratum survives.

## 4. Conclusion

The marked root exists in each of the three multiplicity configurations

    (ord_kappa G,ord_lambda G)=(7,13),(13,7),(19,1),

so the contradiction at that root closes all of them. Therefore

    **the primitive beta5,s14 balance `a=6,rho=2` is empty.**

The argument is a finite two-jet identity at the marked defect root, not an
unbounded higher-row recursion. The remaining beta5 balances are `a=9,12,15,18`;
the odd pair `a=9,15` has the separate quadratic-times-sixth-power reduction.

