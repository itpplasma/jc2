# Delayed fresh-jet kernel survives source and marked Rees tests

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This is a sharper falsifier for the proposed shortcut

    marked Rees polynomiality + source covariance + all bracket rows
    => higher-band closure or plane descent.

It gives an exact all-order bracket kernel. It is an auxiliary square-lift
family, not a Keller map or a counterexample to JC2.

## 1. Exact family

Take

    delta=3, rho=2, gamma^3=36,
    H=w^3,
    V=gamma^2*w/6,
    S=w^3+c*x^3,

and define

    U=H*V,
    Q=H*V^2-x^2*S,
    R=H*S.                                             (1)

Then

    U^2=H*Q+x^2*R,                                     (2)

identically. At `c=0`, the leading saturated data are

    G=H=w^3,
    n=U=gamma^2*w^4/6,
    q=H*V^2=gamma^4*w^5/36,
    r=H*w^3=w^6,

and satisfy

    n^2=G*q,\qquad q^3=36*G*r^2.                       (3)

The `c*x^3` term is a delayed fresh jet in `S`; it does not alter the
leading data.

## 2. Source and marked Rees compatibility

Use the primitive source chart

    x=z^2,\qquad w=z*t,

with source action `(z,t)->(-z,-t)`. Both `x` and `w` are invariant, so every
displayed square-lift polynomial is source-invariant.

At the marked divisor use `w=x*y`. The scalar-order normalization is

    Rhat=x^(3*rho)*R=x^6*R,

and the marked comparison divides by `x^(4*delta)=x^12`. Exactly,

    x^(-12) Rhat(x,x*y)=y^6+c*y^3.                    (4)

There is no marked Rees pole, including for every value of `c`.

The leading opposite data `(G,n,q,r)` are pure monomials. Thus this control
retains the endpoint and marked features used by the proposed closure shortcut
at the level of the auxiliary square system.

## 3. Exact all-order kernel

For an arbitrary `S(x,w)` with the same `H,V`, direct reduction modulo
`gamma^3-36` gives

    B=(2/3)*w^3*(gamma^2*x^2+9*w^2)
       *(w*S_w+x*S_x-3*S).                             (5)

The transport invariant is therefore the ordinary total-degree Euler operator

    E=x*d/dx+w*d/dw.

Every homogeneous cubic `S` lies in the exact kernel `B=0`. In particular,

    S=w^3+c*x^3

has a free fresh coefficient at order `x^3`, and the full bracket vanishes for
all `x`-orders, not merely through a finite truncation. The kernel is therefore
not removable by imposing additional rows of this bracket.

## 4. Boundary and non-claims

The exact family is deliberately scoped. It does not satisfy the full four
polynomial inverse identities, does not identify `H,U,Q,R` with the actual
Keller approximate-root data, and does not provide original-plane descent for
an actual Keller branch. It refutes the logical extension that the displayed
source/Rees/bracket conditions alone force higher-band closure.

The first missing hypothesis is an independent relation that is transverse to
the Euler-kernel direction—such as a faithful approximate-root coefficient
equation, the opposite endpoint's nonhomogeneous data, or an original-plane
descent condition stronger than (4). Leading marked Rees polynomiality and
source covariance do not supply that transversality.

Replay:
`check_delayed_fresh_jet_rees_countercontrol.py`.
