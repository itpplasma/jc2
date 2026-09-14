# Two-ended nonprimitive lattice is equivariantly descent-saturated

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This sharpens the two-ended nonprimitive mode intersection. The actual
source-root action fixes the hatted coordinates, and every retained endpoint
mode exactly saturates the marked part of original-plane descent. An explicit
endpoint family realizes all of these local conditions simultaneously. Thus
source symmetry, endpoint polynomiality, and marked divisibility alone cannot
close the `c_*>1` branch.

## 1. Hypotheses

Take

    p=2d, q=3d,
    beta>alpha>=1,
    Delta=beta-alpha,
    gcd(alpha,beta)=1.

Assume the source-root action

    (z,t) -> (zeta*z,zeta^alpha*t),
    zeta^beta=1.

At the zero and infinity endpoint write maximal proper-power decompositions

    G_0=J_0^(e_0),
    G_inf=J_inf^(e_inf),

where each `J_epsilon` is not a proper power, and put

    c_*=gcd(d,e_0,e_inf)>1.

For a positive Magnus column `a_r A^(r/p)`, its hatted endpoint order is

    s_r=(q-r)*Delta.                                  (1)

## 2. Exact common lattice

At endpoint `epsilon`, the fixed endpoint symbol is

    a_r*x^(s_r)*G_epsilon^(r/d)
      =a_r*x^(s_r)*J_epsilon^(e_epsilon*r/d).

UFD polynomiality is equivalent to

    d/gcd(d,e_epsilon) divides r.                       (2)

The coefficient `a_r` is global, so it must pass both endpoint tests. Hence

    r in (d/c_*)*Z.                                     (3)

Below `q=3d`, the eligible indices are

    r=m*d/c_*,    1<=m<=3c_*-1,                         (4)

with the normalized `r=d` target-translation and `r=2d` A-shear slots
removed. At most `3c_*-3` genuine lower positive slots remain.

## 3. Source-root action adds no mode condition

Set

    x=z^beta,
    w=z^Delta*t.

Then

    x -> zeta^beta*x=x,
    w -> zeta^(Delta+alpha)*w=zeta^beta*w=w.             (5)

Therefore every hatted endpoint symbol in (3) is source invariant. The global
constant `a_r` has no further character to test. The source-character ladder
still restricts new post-scalar integration constants to

    T_(beta*p), T_(beta*p+beta), T_(beta*p+2beta), ...,

but it does not identify those constants with the fixed Magnus coefficients
`a_r`.

## 4. Marked descent is exactly saturated

Original-plane descent at order `s_r` requires

    ord_(w=kappa_epsilon)([x^(s_r)]Bhat)
      >=q*Delta-s_r=r*Delta.                            (6)

The endpoint symbol has order

    ord_(kappa_epsilon)(G_epsilon^(r/d))
      =(r/d)*ord_(kappa_epsilon)(G_epsilon).             (7)

When the marked endpoint order is the minimal allowed value

    ord_(kappa_epsilon)(G_epsilon)=d*Delta,

(7) equals `r*Delta`, exactly the lower bound in (6). Thus marked descent
does not force any retained `a_r` to vanish.

## 5. Sharp endpoint control

The local boundary is nonempty. For any `c>1` dividing `d`, choose at each
endpoint

    J_epsilon=(w-kappa_epsilon)^(d*Delta/c)
      *product_(j=1)^(alpha*d/c)(w-lambda_epsilon,j),

where the `lambda_epsilon,j` are distinct and avoid `kappa_epsilon`, and set

    G_epsilon=J_epsilon^c.                              (8)

The simple factors make `J_epsilon` primitive, while

    deg(G_epsilon)=beta*d,
    ord_(kappa_epsilon)(G_epsilon)=d*Delta,
    e_0=e_inf=c.

For every retained index `r=m*d/c`,

    G_epsilon^(r/d)=J_epsilon^m,
    ord_(kappa_epsilon)(J_epsilon^m)=r*Delta.            (9)

So arbitrary constants `a_r` give endpoint symbols that are simultaneously
polynomial, source invariant, and exactly descent-saturating at both ends.
This is endpoint data only: it is not a common global plane polynomial and not
a Keller counterexample.

## 5.1. Endpoint powers do not imply a global power

The missing global implication fails already for a two-boundary polynomial
family. Take `c=2`, `d=2`, `beta=2`, `Delta=1`, and define

    J_0=w*(w-1),
    J_inf=w*(w-2),
    G_0=J_0^2,
    G_inf=J_inf^2,

so both `J` polynomials are primitive, `deg G_epsilon=beta*d=4`, and the
marked order at `w=0` is `ord G_epsilon=2=d*Delta`. Set

    Ahat(x,w)=G_0^2+x+x^2*G_inf^2.                      (10)

The source-root action fixes `x=z^beta` and `w=z^Delta*t`, so (10) is source
invariant. Its `x=0` fiber and leading `x^2` fiber are both squares, with the
same exact marked order data as above.

Nevertheless `Ahat` is not a square in `C[x,w]`. If `Ahat=(xU+V)^2`, comparison
of the `x^2` and `x^0` coefficients gives `U=+/-G_inf` and `V=+/-G_0`, while the
`x^1` coefficient would require

    2*U*V=1,

which is impossible because `G_0*G_inf` is nonconstant. This is a purely
endpoint-data countercontrol: it is not asserted to satisfy the full Keller
equations, and it does not identify the two local root jets. It blocks only
the inference from endpoint common powers to a global power.

## 6. First unsupported implication

The remaining implication is genuinely global:

    G_0=K_0^c, G_inf=K_inf^c, and shared retained a_r
      => global c-power/composition or strict degree descent in C[x,y].

The local jets at zero and infinity are different objects. Source invariance
does not identify them, and the marked factor is saturated rather than
overdetermining. A proof must still control the delayed nonlinear/canonical
rows and then compare the two endpoint jets through an actual
`C[x,y]`-polynomial or finite-normalization relation. No coefficient-field
descent may be promoted to plane descent without that relation.
