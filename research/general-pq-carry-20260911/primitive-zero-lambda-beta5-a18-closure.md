# Closure of the beta5 a=18 narrow balance by the first non-scalar bracket row

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The beta5 `a=18,rho=6` balance is empty. The missing input in the preceding
scalar-Bezout note is exactly the first non-scalar bracket row: together with
only the first two square rows it forces the cubic-core factor `T` to divide
the nonzero affine scalar primitive, which is impossible because `deg T=6`.
No coprimality between `D` and `T` is used, and no post-scalar bracket row is
set to zero.

## 1. Leading saturated family

The saturated UFD parametrization gives, with `gamma^3=36`,

    G=D T^3,
    r=D,
    q=gamma D T,
    n=(gamma^2/6) D T^2,
    deg D=2, deg T=6.                                    (1)

Write

    Hhat=sum_(i>=0) x^i h_i,
    Nhat=x^6 sum_(i>=0) x^i n_i,
    Qhat=x^12 sum_(i>=0) x^i q_i,
    Rhat=x^18 sum_(i>=0) x^i r_i.                       (2)

The relative scalar bracket row is `k=2`; the relative `k=1` bracket row is
therefore a genuine zero row.

## 2. First square row

The relative square row `k=1` is

    2 n n1 = G q1 + h1 q.                               (3)

Using (1),

    **h1=(gamma/3) T n1-(1/gamma)T^2 q1.**              (4)

In particular, once `T|n1`, equation (4) gives `T^2|h1`.

## 3. The first non-scalar bracket forces T|n1

For beta5 use

    B_NQ(i,j;f,g)=(i-8)f g'+(12-j)f'g,
    B_HR(i,j;f,g)=(i-4)f g'+(16-j)f'g.                  (5)

The relative `k=1` row is

    B_NQ(6,13;n,q1)+B_NQ(7,12;n1,q)
      -2 B_HR(0,19;G,r1)-2 B_HR(1,18;h1,r)=0.           (6)

Substitute (1),(4) and use `gamma^3=36`. Up to the nonzero factor `-1/9`,
(6) is exactly

    4 gamma^2 D T^2 q1'
      +5 gamma^2 D T T' q1
      +3 gamma^2 D' T^2 q1
      -12 gamma D T n1'
      -3 gamma D T' n1
      -9 gamma D' T n1
      -72 D T^3 r1'
      -162 D T^2 T' r1
      -54 D' T^3 r1 = 0.                               (7)

Let `pi` be any irreducible factor of `T`, and put

    M=ord_pi T >0,
    C=ord_pi D >=0,
    S=ord_pi n1,
    V=ord_pi q1,
    W=ord_pi r1.                                         (8)

If `n1=0`, there is nothing to prove. Otherwise suppose `S<M`. The three
`n1` terms in (7) have common lowest order

    C+M+S-1,                                             (9)

and their leading coefficient is a nonzero unit times

    **-3 gamma (4S+M+3C).**                             (10)

The `q1` group has order at least

    C+2M+V-1 > C+M+S-1,                                 (11)

while the `r1` group has order at least

    C+3M+W-1 > C+M+S-1.                                 (12)

Thus (10) is the unique lowest coefficient of (7). It cannot vanish because
`M>0` and `C,S>=0`, a contradiction. Therefore `S>=M` at every factor `pi` of
`T`, including factors shared with `D`. Hence

    **T | n1.**                                         (13)

Equation (4) now gives

    **T^2 | h1.**                                       (14)

This is the exact information missing from the six-square-row countercontrol.

## 4. Second square row

The relative square row `k=2` is

    n1^2+2 n n2 = G q2+h1 q1+h2 q.                      (15)

By (1),(13),(14), every term in (15) except `h2 q` is divisible by `T^2`.
Since `q=gamma D T`,

    gamma D T h2 is divisible by T^2,

so

    **T | D h2.**                                       (16)

Notice that (16), rather than `T|h2`, is exactly what is needed; common roots
of `D` and `T` are retained.

## 5. Scalar affine contradiction

The scalar row from `primitive-zero-lambda-beta5-a18-scalar-bezout.md`
integrates to

    F=-2nq2-n1q1+8Gr2+6h1r1+4h2r=cw+c0,  c!=0.         (17)

Every summand on the left is divisible by `T`:

- `T^2|n`;
- `T|n1`;
- `T^3|G`;
- `T^2|h1`;
- `r=D` and (16) gives `T|h2r`.

Therefore

    **T | F.**                                           (18)

But `deg T=6` while `F` is affine with nonzero slope. This is impossible.
Consequently

    **the beta5 a=18,rho=6 balance is empty.**           (19)

The proof uses only the first two square rows, the first non-scalar bracket row,
and the scalar affine identity. It does not use any post-scalar zero row,
opposite-end assumption beyond the standing endpoint reduction, or a
coprimality hypothesis on `D,T`.
