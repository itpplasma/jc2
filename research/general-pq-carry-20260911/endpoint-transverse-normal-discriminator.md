# Endpoint transverse normal discriminator

12 September 2026. PROVED-HERE scoped exact obstruction. Original unrestricted
JC2 remains OPEN.

Fix a monic `H` of degree `beta`, write

    G=H^d+sum_(j=0)^(d-2) g_j H^j,
    p=d*a,       q=d*b,       b>a,

with every `g_j` of degree `<beta`. The endpoint map

    G -> (G^a,G^b)

has differential

    J -> (a G^(a-1)J, b G^(b-1)J),

and canonical `H`-digitization is a coefficient isomorphism. Hence the
differential is injective on the lower-root digit directions. For a tail pair
`(U,V)`, divide uniquely

    U=aG^(a-1)J+R,
    deg R < beta*d*(a-1).                              (1)

The exact normal coordinates are

    (R, V-bG^(b-1)J).                                  (2)

The first hatted bracket equation only sees

    Phi=aV-bG^(b-a)U.                                  (3)

Its kernel is larger than the tangent image in (1)-(2); equation (3) does not
force `R=0`.

## Carry-active exact control

Take

    H=w^2,       g=-4w+3,
    G=H^2+g=(w-1)^2(w^2+2w+3),
    U=(w-1)^3,
    V=(3/2)G U.                                        (4)

Here `beta=2,d=2,a=2,b=3`. Since `deg U=3<4`, (1) has `J=0` and `R=U`.
The first bracket defect nevertheless vanishes:

    2V-3G U=0.                                        (5)

In canonical `H`-digits,

    U=H(w-3)+(3w-1),

so its two nonzero normal digit defects are exactly

    (w-3, 3w-1).                                      (6)

The same control is invisible to the fractional top-column derivative:

    delta(A^(3/2))=(3/2)G U=V,

which is polynomial. It also retains the marked factors
`(w-1)^3|U` and `(w-1)^5|V`; the source substitution `x=z^2,w=zt` preserves
the corresponding polynomial Laurent rows. Thus first-tail vanishing,
source action, marked descent, and top-column polynomiality do not imply
endpoint-image tangency or degree loss. The opposite endpoint is not imposed in
this control, so it is not a Keller counterexample.

The same data admit a two-end nonmonomial extension. Set

    K=G+x^2,
    A=K^2+xU,       B=K^3+xV.                         (7)

Under `x=z^2,w=zt`, the leading weighted terms are

    z^(-8) A -> (t^4+1)^2,
    z^(-12)B -> (t^4+1)^3,

while the first tail terms have lower weights `5` and `9`. Thus both endpoint
symbols are nonconstant proper powers and the source substitution remains
polynomial. The first-tail normal defect survives a nonmonomial opposite
endpoint; the missing producer must use information beyond these associated
graded endpoint symbols.

Replay: `check_endpoint_transverse_normal_discriminator.py`.
