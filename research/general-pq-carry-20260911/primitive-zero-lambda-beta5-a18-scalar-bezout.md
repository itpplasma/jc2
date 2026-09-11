# The beta5 a=18 resonance has an affine scalar-jet identity

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This identifies the genuinely exceptional feature of the last beta5 balance.
It is not a different leading factor family.  Instead, the scalar Jacobian
arrives at relative jet two and that row becomes an exact derivative with one
missing convolution term.

## 1. Leading family and jet timing

For `delta=4` and `rho=6`, the first-integral exponent is

    mu=5-3*rho/delta=1/2.

Primitivity therefore kills the integration constant in the balanced leading
first integral.  The factor-degree lattice gives

    G=D T^3,       r=D,
    q=gamma D T,  n=(gamma^2/6)D T^2,
    deg D=2,       deg T=6.                              (1)

Write

    Hhat=sum_(i>=0) x^i h_i,
    Nhat=x^6 sum_(i>=0) x^i n_i,
    Qhat=x^12 sum_(i>=0) x^i q_i,
    Rhat=x^18 sum_(i>=0) x^i r_i,                       (2)

where `(h_0,n_0,q_0,r_0)=(G,n,q,r)`.  The square rows are

    sum_(i+j=k)n_i n_j=sum_(i+j=k)h_i q_j,  0<=k<6,    (3)

and the leading remainder `r` first occurs on the right when `k=6`.
The bracket begins at order 18, its `k=0,1` rows vanish, and its `k=2`
row is the nonzero scalar order 20.  Thus the remainder-bearing square row
comes four jets after the scalar carrier; the beta5 `a=6` two-jet argument
cannot simply be repeated.

## 2. Exact scalar row

For beta5 use

    B_NQ(i,j;f,g)=(i-8)f g'+(12-j)f'g,
    B_HR(i,j;f,g)=(i-4)f g'+(16-j)f'g.                  (4)

At total order 20 the three `N,Q` pairs have actual x-orders
`(6,14),(7,13),(8,12)`.  Their sum is

    -2n q_2'-2n' q_2-n_1 q_1'-n_1' q_1,                (5)

because the coefficient of the `(n_2,q)` pair is zero.  The three `H,R`
pairs similarly give, after the factor `-2`,

    8G r_2'+8G'r_2
      +6h_1r_1'+6h_1'r_1+4h_2r'+4h_2'r.                (6)

Consequently the entire scalar row is

    **d/dw(-2nq_2-n_1q_1+8Gr_2+6h_1r_1+4h_2r)
      =(8/3)J.**                                        (7)

Up to the fixed nonzero hatted normalization, integration gives

    **-2nq_2-n_1q_1+8Gr_2+6h_1r_1+4h_2r=cw+c_0,
      c!=0.**                                           (8)

The disappearance of `n_2 q` is exactly the narrow resonance
`rho=3delta/2`; it is not a leading-factor exception.

## 3. A local divisibility shortcut is false

One might try to combine the first two square rows with (8) and claim that
its left side vanishes at every root of `D`.  That implication is not valid.
At a simple root of `D` disjoint from `T`, reduce the first bracket row and
the second square row modulo `D`, then scale `T=gamma=1`.  They read

    -q_1/6-n_1+6r_1+6h_1=0,
    n_1^2=h_1q_1.                                      (9)

The exact values

    q_1=n_1=0,  r_1=1,  h_1=-1                         (10)

satisfy both equations, while the non-leading part of (8) has value

    -n_1q_1+6h_1r_1=-6.                                (11)

Thus the first two square rows do not force even simple `D`-divisibility of
the affine scalar expression.  Any closure must use the coupled square jets
through `k=6`, an opposite-end condition, or another genuinely global input.

The complete six square rows still do not force `T`-divisibility. At a simple
root `pi|T`, `pi` not dividing `D`, reduce modulo `pi` and scale `r=D=1`.
Then `G=n=q=0`. The assignments

    n1=h1=q1=1, n3=1, h3=0, q3=2,                     (12)

with all other jets through order five zero, satisfy every square row through
`k=6`: the nonzero rows are `1=1`, `2=2`, and `1=r`. Taking `r1=0`, the affine
primitive is nevertheless `F=-n1q1=-1`. Hence square rows plus (8) do not imply
`T|F`; the non-scalar bracket rows or opposite endpoint are indispensable.

## 4. Exact remaining blocker

The resonance is now reduced to a concrete affine Bezout identity (8), the six
finite square rows, and the remaining non-scalar bracket rows. The exact
countercontrol above refutes closure from the square rows alone. No post-scalar
row has been set to zero.
