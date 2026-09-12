# Countercontrol: pre-scalar tail rows do not force digit composition

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This exact model marks the boundary of any producer that uses only the
canonical pre-scalar tail and the nonzero scalar carrier. Those equations do
not, by themselves, force the approximate-root digit defects to vanish. The
actual source-root, endpoint and original-plane descent hypotheses are
essential inputs.

## 1. Formal block model

Take the admissible block indices

    p=2, q=3, beta=2,

and set

    D=t^2+d,       d in C*,
    C_0=c*t,       c in C*,
    A=D^2+C_0.

Retain the following normalized fractional powers:

    S=A^(3/2)+a_(-1) A^(-1/2)+a_(-2) A^(-1),

with

    a_(-1)=3*c^2*d/8.

The digit `C_0` is nonzero, so the p=2 square-composition defect is nonzero.

## 2. Exact first blocks

Expanding in powers of `D^(-1)` gives

    F_1 = 3*C_0^2/8 + a_(-1)
        = 3*c^2*D/8,

    F_2 = a_(-2),

    F_3 = -C_0^3/16 - a_(-1)*C_0/2
        = (-c^3*t/16)D - c^3*d*t/8.                    (1)

For `beta=2,q=3`, the full block degree bound is

    deg_t F_k <= floor((k+3)/2).

To affect canonical block `R_j` from a raw block `F_k` with `k>j`, one needs

    deg_t F_k >= 2(k-j).

Thus only `F_1,F_2` can reach `R_1`, and only `F_1,F_2,F_3` can reach `R_2`.
The quotient part of `F_1` is polynomial and is absorbed; the quotient of
`F_3` is `-c^3*t/16`. Hence the canonical coefficients are exactly

    **R_1=0,**

    **R_2=a_(-2)-c^3*t/16.**                             (2)

Choosing `a_(-2)` arbitrarily gives the required affine form

    R_2=sigma*t+rho,
    sigma=-c^3/16 !=0,
    rho=a_(-2) in C.

So the zero pre-scalar equation and a nonzero scalar carrier coexist with
`C_0!=0`.

## 3. Exact boundary of the countercontrol

The model is deliberately not a Keller counterexample. In particular, it
does not impose the signed-strip source-root action, both proper-power endpoint
specializations, or all four polynomial inverse identities. It therefore does
not weaken any genuine JC2 theorem that uses those hypotheses.

For the smallest signed-strip choice `beta=2, alpha=1`, the missing source
condition is already decisive. The actual scalar carrier has the exact source
monomial form

    sigma(z)=eta*z,
    eta in C*.

The constant-coefficient model above has constant `sigma`, hence zero scalar
derivative and no nonzero scalar Jacobian. A source-compatible coefficient-field
repair takes `C=c_0*z*t` and `D=t^2+d_0*z^(-2)`. In the invariant variables
`x=z^2, w=z*t` its hatted leading polynomial is

    (w^2+d_0)^2+c_0*x^2*w,

and the induced carrier has slope proportional to `z^3`, not `z`. Enforcing
the required `z` slope would require a coefficient with valuation `1/3` at
`z=0`, i.e. a `z^(1/3)` coefficient-field cover. That cover is neither the
source-root cover nor a Keller-sheet identification, and is forbidden as a
replacement for original-plane descent. The repaired outer polynomial is also
`w*(w^3+c_0*x^2)`, not a square, so it fails the opposite proper-power
endpoint.

It does establish the following negative control:

> `R_1=...=R_(p-1)=0` together with `R_p=sigma*t+rho`, `sigma!=0`, does not
> imply global digit-defect vanishing in the universal block algebra.

The first unsupported implication for an actual producer is consequently the
coupling of these tail equations to source characters, two-ended endpoint
compression and original-plane descent—not another raw-block identity.
