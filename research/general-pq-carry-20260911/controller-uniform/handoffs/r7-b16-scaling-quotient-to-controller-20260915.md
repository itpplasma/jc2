# Handoff: B16 nonzero-source sector is a one-invariant finite-algebra problem

Branch: `worker/r7-b16-ci-gpt-5-6-sol-20260915`.
Source note: `r7-b16-scaling-quotient-gpt-5-6-sol-20260915.md`.
Checker: `check_r7_b16_scaling_quotient.py`.
Status: **AUTHOR PROOF, unreviewed**. B16 itself is not promoted.

## New exact reduction

Write

- `m=q(0)=mu3`, weight `d`;
- `b=A'(0)=mu2`, weight `p=2d-1`;
- `eta=[y^2]A`, weight `h=2d-2`.

Minimal Route B already proves `mu0=b*eta/3`, so the exact B16 open is
`D(b*eta)`. R6 proves the complete residual algebra `B_d` is finite over
`K_d[b,m]`.

Localize only at `b` and take degree zero:

    D_d = B_d[b^-1],
    C_d = (D_d)_0,
    chi = m^(2d-1)/b^d.

Because `gcd(d,2d-1)=1` and `d^-1=2 mod (2d-1)`, every degree-zero
coefficient multiplying any homogeneous `K_d[b,m]`-module generator has a
unique residue representative modulo powers of `chi`. Therefore

    C_d is finite over K_d[chi].

The Route-B variable has the invariant

    psi = eta^(2d-1)/b^(2d-2) in C_d.

Then, with no genericity assumption and retaining `m=0`,

    NB_d  <=>  psi is nilpotent in C_d.

Equivalently the reduced finite `K_d[chi]`-algebra has `psi=0`.

A second invariant

    z = m^2*eta/b^2

satisfies

    z^(2d-1) = chi^2*psi.

Hence on `chi!=0` one may test `z`; on `chi=0` one MUST retain `psi`.
The special fiber `C_d/(chi)` is finite-dimensional over `K_d`, so the
entire geometric `m=0,b!=0` sector becomes a finite Artinian problem after
quotienting scaling.

## Geometric meaning of chi

Over an algebraic closure, any irreducible weighted-homogeneous polynomial
in `b,m` for coprime weights `(2d-1,d)` factors into coordinate factors and
binomials

    m^(2d-1) - kappa*b^d.

Indeed all exponent pairs in one weighted degree differ by integer
multiples of `(d,-(2d-1))`. Thus `chi` is the canonical coordinate on the
weighted orbit space. A positive-dimensional source component meeting
`b!=0` is either dominant over the `(b,m)` plane or lies over one fixed
`chi=kappa` curve. No choice of a `(2d-1)`-st root of `b` is required.

This interpretation is useful for proof search:

- generic nonzero-source components are detected over `K_d(chi)`;
- once `psi` is nilpotent generically, localization gives a nonzero
  `f_d(chi)` with `f_d(chi)*psi^N=0`, leaving only finitely many invariant
  fibers;
- `chi=0` is exactly the retained `m=0` source stratum.

## Exact next consumer

Let

    C_gen = C_d tensor_(K_d[chi]) K_d(chi).

It is finite-dimensional. Generic nilpotence of `psi` is equivalent, in
characteristic zero, to nilpotence of multiplication by `psi`, hence to
vanishing of the first `r=dim C_gen` power traces

    Tr(M_psi^k)=0,  k=1,...,r.

This is a trace on the FINITE MODULI ALGEBRA `C_gen`. It is **not** the same
trace as the inverse-root traces in the R8 many-point divisor notes. Those
existing identities constrain roots of `A/y` at one solution; they do not
by themselves compute `Tr(M_psi^k)`. Any continuation must either construct
`C_gen`/its multiplication matrices, or convert the divisor identities into
elimination of every geometric point. Do not identify the two trace notions.

## Relation to the support-gcd checkpoint

The preceding branch theorem says every point on `D(b*eta)` has either
active-drop gcd one, or gcd two with `m!=0`, odd `d`, and the listed
semigroup conditions. Scaling preserves active support. Therefore:

- the `chi=0` Artinian special fiber contains only the gcd-one Route-B
  sector;
- the gcd-two sector lies entirely on `chi!=0` and may use `z` instead of
  `psi`.

This is the smallest current exact B16 target on this branch. It does not
require the stronger uniform `b=0` theorem, full origin support, uniform CI,
or maximal rank.

## Integrity

The arithmetic checker verifies the coprimality, all invariant weights,
`z^(2d-1)=chi^2 psi`, and the unique `K[chi]` residue normal form for
`d=3..150`; local replay performed by the authoring model gave
**1,352,572 PASS, 0 FAIL**. The all-degree theorem is the written modular
arithmetic proof, not the finite scan.

No main/max ref is changed. No claim of final B16 closure is made: the first
remaining unsupported statement is nilpotence of `psi` in the finite
one-variable algebra above.
