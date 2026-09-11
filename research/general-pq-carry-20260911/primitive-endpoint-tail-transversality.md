# CORRECTION: delayed normal tail at a primitive 2:3 endpoint

11 September 2026. This file corrects the first version committed at `7ceb18f95b0905a28a3f4b85959bd9cb0c8f1777`. The old claim that the ACTUAL x=0 endpoint digit-tail Jacobian has rank `beta*d` is RETRACTED. The error was mixing the unscaled normalized Laurent variation with the hatted endpoint filtration.

Original unrestricted JC2 remains OPEN. The corrected nonlinear statement below is an AUTHOR PROOF; independent review pending.

## 1. First failed inference

Let

    p=2d, q=3d,

and suppose the actual proper-power endpoint is

    Ahat(0,w)=G(w)^2,
    Bhat(0,w)=G(w)^3,

with G primitive and monic of degree g=beta*d.

After target shears the first genuine lower positive Magnus coefficient is

    lambda=a_d.

The unscaled formal identity

    delta(lambda A^(1/2))=(lambda/2) delta A/G

is algebraically correct at A=G^2. However the ACTUAL hatted Magnus expansion contains the factor

    lambda x^((q-d)Delta)=lambda x^(2d Delta).

Therefore the linear normal contribution of the A^(1/2) column is DELAYED by `2d Delta` powers of x. It is zero in the literal x=0 fiber. The previous file invoked the higher-x disappearance of columns below A^(1/2) but omitted this same scaling factor on A^(1/2). That was the first unsupported inference.

Consequently the statements

    ker(endpoint digit-tail Jacobian)=square-locus tangent,
    rank=beta*d

are not established for the actual hatted endpoint and must not be used.

## 2. Exact square-root normal form

There is nevertheless a useful corrected endpoint coordinate system. Let

    Ahat=H(x,w)^2+N(x,w),

where H is the unique monic approximate square root of Ahat of w-degree g and

    deg_w N < g.

At x=0,

    H(0,w)=G(w),
    N(0,w)=0.

This decomposition absorbs every tangent deformation of the square locus into H. Thus N is the exact normal defect.

Assume

    ord_x N=r>=1,
    N=x^r N_r(w)+O(x^(r+1)),
    N_r!=0.

## 3. The top A^(3/2) column is quadratic in the normal defect

In the formal Laurent field at w=infinity,

    Ahat^(3/2)
      =H^3 +(3/2)H N +(3/8)N^2/H
        -(1/16)N^3/H^3+... .

The first two displayed terms are polynomials in w. Hence the FIRST possible negative-tail contribution of the top Magnus column is quadratic in N:

    [x^(2r)] (Ahat^(3/2))_-
       =(3/8)(N_r^2/G)_- .

This is the actual endpoint normal behavior which the first version missed.

## 4. The A^(1/2) normal detector is delayed

Similarly

    Ahat^(1/2)
      =H +(1/2)N/H -(1/8)N^2/H^3+... .

Since the hatted A^(1/2) Magnus column carries the prefactor x^(2d Delta), its first normal-tail contribution is

    [x^(2d Delta+r)]
      lambda x^(2d Delta)(Ahat^(1/2))_-
       =(lambda/2)(N_r/G)_- .

Thus `lambda!=0` DOES give a linear normal detector, but only at the delayed x-order

    2d Delta+r,

not in the x=0 tangent map.

Positive columns with r_index<d begin still later, at x-order at least

    (2d+1)Delta,

before their dependence on N is counted. Negative Magnus columns begin later again in the same hatted filtration.

## 5. A valid early-normal obstruction

Suppose

    r <= d Delta.

Then

    2r < 2d Delta+r

and

    2r < (2d+1)Delta.

Therefore at x-order 2r the ONLY possible normal negative-tail contribution is the quadratic top-column term

    (3/8)(N_r^2/G)_-.

The actual high-tail equations vanish through order n-2=2g-2 in t. If G does not divide N_r^2, divide

    N_r^2=GQ+R,
    0<deg R<g.

Then the proper rational function R/G has a nonzero coefficient among its first g negative Laurent powers. Since

    g <= 2g-2

for g>=2, that coefficient lies inside the zero high-tail window. Hence it cannot occur.

Therefore

    **G divides N_r^2**

for every first normal defect with r<=d Delta.

Equivalently, if

    G=prod_i f_i^(m_i)

is the irreducible factorization, then

    ord_(f_i)(N_r) >= ceil(m_i/2)

for every i.

This is a genuine nonlinear restriction on the first normal endpoint slice.

## 6. Consequences and controls

If G is squarefree, `G|N_r^2` implies `G|N_r`. But deg N_r<deg G, so N_r=0, contradicting its definition. Thus a squarefree primitive endpoint cannot leave the square locus at x-order r<=dDelta.

In the residual signed-strip problem G is generally NOT squarefree because original descent supplies the marked factor

    (w-kappa)^(Delta*d) | G.

The theorem then forces at least

    (w-kappa)^ceil(Delta*d/2) | N_r,

plus the corresponding half-multiplicity conditions at every other repeated factor of G.

This does not yet force N_r=0 in the marked repeated-root case.

## 7. What remains open

At later x-orders, quadratic contributions involving higher N-slices and fixed lower Magnus columns can interact. In particular the delayed linear lambda term cannot simply be isolated without accounting for the already determined nonlinear top-column forcing.

The next valid producer is therefore a Hensel-type recursion for the normal defect N using:

1. the early condition G|N_r^2;
2. the delayed linear detector `(lambda/2)(N/G)_-` at order 2dDelta+r;
3. the fixed-Magnus endpoint jet recursion;
4. original marked descent and the opposite endpoint.

No rank-beta*d endpoint transversality or nonlinear termination theorem is claimed here.
