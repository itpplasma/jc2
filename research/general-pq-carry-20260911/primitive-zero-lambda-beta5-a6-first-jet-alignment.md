# First-jet alignment at the beta5,s14 balance a=6

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This isolates the exact residual in the `a=6,rho=2` branch after
`primitive-zero-lambda-beta5-a6-root-support.md` and its two-root trichotomy.
It is a valuation theorem for the first nontrivial hatted jet, not a claim
that the remaining two-root configurations are empty.

## 1. Local data

At either root `pi` of the quadratic defect `r=D`, put `M=ord_pi(T)`. The
trichotomy gives `M=2,4` at the two roots in the `(7,13)` and `(13,7)` cases,
and `M=6` at the marked root in the `(19,1)` case. Since `D` is squarefree,
the saturated leading orders are

    ord(G,n,q,r)=(3M+1,2M+1,M+1,1).                     (1)

Write the first relative coefficients as

    Hhat=G+x h+...,
    Nhat=x^2(n+x s+...),
    Qhat=x^4(q+x v+...),
    Rhat=x^6(r+x r1+...).                               (2)

The square equation at relative order one and the weighted bracket at total
order seven are respectively

    2ns=Gv+hq,                                           (3)

    B_NQ(2,5;n,v)+B_NQ(3,4;s,q)
      -2 B_HR(0,7;G,r1)-2 B_HR(1,6;h,r)=0,              (4)

where, for beta5, delta=4,

    B_NQ(i,j;f,g)=(i-8)fg'+(12-j)f'g,
    B_HR(i,j;f,g)=(i-4)fg'+(16-j)f'g.                  (5)

Put

    H=ord_pi(h), S=ord_pi(s), V=ord_pi(v), W=ord_pi(r1).

The statement below concerns a nonzero first jet; if all four coefficients in
(2) vanish, the first nonzero later jet is a separate unresolved case.

## 2. Square-equation valuation alternatives

Comparing the three terms in (3), with the orders from (1), leaves only:

* **I:** `H=M+S` and `V>=S`;
* **II:** `V=S-M` (so `S>=M`) and `H>=M+S`;
* **III:** `H=2M+V` and `S>M+V`.

These are just the possible ties of the lowest order in (3); no coefficient
was divided out. The corresponding leading-coefficient relations are,
respectively,

    h0 q0=2 n0 s0       (I),
    2 n0 s0=g0 v0       (II),
    g0 v0+h0 q0=0       (III).                           (6)

## 3. The first-bracket coefficients

The four summands in (4) have pi-orders

    2M+V,   M+S,   3M+W,   H,                            (7)

and nonzero individual leading multipliers for integral orders when
`M=2,4,6`:

    14M+7-6V,
    8S-5M-5,
    27M+9-4W,
    6-20H.                                               (8)

Indeed none of the four possible zero equations in (8) has an integral
solution for these even values of `M`.

In cases I and II, if `3M+W` is strictly larger than the common minimum in
(7), the two lowest terms combine using (6). Their total coefficient is,
up to a nonzero unit,

    (4S-35M-9)/3        (I),
    35M-4S+9            (II).                            (9)

Both can vanish only if `4S=35M+9`, impossible because the right side is odd.
If `3M+W` is strictly smaller, the third term is uniquely lowest and (8)
rules it out. Therefore cases I and II require the exact **r1 alignment**

    S=2M+W.                                              (10)

In case III, if `3M+W` is strictly larger than `2M+V`, the first and fourth
terms combine using (6). Their total coefficient is, up to a nonzero unit,

    4V-31M-9.                                            (11)

Again this cannot vanish for integral `V` because `31M+9` is odd. If the
third term is strictly smaller, (8) rules it out. Hence case III requires the
alternative **r1 alignment**

    V=M+W.                                               (12)

Consequently, at every marked root in the `a=6` trichotomy, a nonzero first
jet must satisfy one of the two exact alignments (10) or (12). All
non-aligned valuation patterns are excluded by the order-seven bracket.

## 4. Degree-sharp marked-root consequence

The beta5 variable-tail bounds give `deg(r1)<=2` at this order and the fixed
leading quotient bound gives `deg(v)<=8`. At the marked root of the `(19,1)`
case, `M=6`. Alignment (10) in case I would force

    V>=S>=12+W>8,

contradicting `deg(v)<=8`. Thus the marked `M=6` jet, if nonzero, is confined
to cases II or III with

    V=6+W,    W<=2,    S>=12+W.                          (13)

For `M=4`, case I similarly forces `W=0,V=8`; the other cases have
`V=4+W`. This is a finite alignment list for the two-root configurations,
not an unproved vanishing assertion.

## 5. Exact remaining blocker

The theorem removes every generic first-jet valuation and leaves only:

1. the aligned cases (10) and (12), whose leading coefficients can cancel
   against the `r1` term; or
2. a branch in which all first relative jets vanish and a later jet starts.

Closing either requires a genuinely second-jet identity or a two-ended
transport statement. Continuing the order-by-order coefficient recursion
without one of those mechanisms would repeat the repository's permanent
negative control.

