# Exact critical residual for the asymmetric q-cubed family

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Scope and reduction

Use the family and decoder in `chart-asymmetric/low-first-20260926/result.md`,
with `lambda*a*c != 0` and `u != v`. On `q != 0`, its critical points are
exactly the common zeros of

```text
A(q,w) = -2*lambda*w^3*(w-1) + q^3*(a*(w-u)^2+b)
         + 3*q^5*(c*(w-v)^2+d),
B(q,w) = lambda*w^2*(4*w-3) + 2*a*q^3*(w-u)
         + 2*c*q^5*(w-v).
```

The exact elimination residual is

```text
R(w) = Res_q(A,B) = w^6 * C(w),
deg_w(R)=25, deg_w(C)=19,
C(0) = -108*lambda^3*(a*u^2+b)^3
       *(a*c*u^2*v - 3*a*c*u*v^2 - 3*a*d*u + b*c*v)^2,
lc_w(R) = 2^20 * c^5 * lambda^5.
```

These identities were computed over `Q[lambda,a,b,c,d,u,v]` by the replay
script below. In particular the eliminant has degree 19 after removing the
known `w=0` component, uniformly on the admitted `lambda*c != 0` locus.
When `C(0) != 0`, it has a nonzero complex root. A root of `C` is only a
candidate: the resultant also counts common roots at `q=infinity` when
`L(w)=L'(w)=0` (possible at `d=0,w=v`), so a finite common `q` must be
checked by the specialized gcd/subresultants. The omitted `q=0` component is
confined to `w=0`: simultaneous `A(0,w)=B(0,w)=0` is equivalent to
`H(w)=H'(w)=0`, hence `w=0`; at `w=0`, `A=q^3(a*u^2+b)+3*q^5(c*v^2+d)` and
`B=-2*a*u*q^3-2*c*v*q^5`, so nonzero-q solutions there must be separately
retained rather than discarded as a resultant artifact.

## Admission/discriminant contract

For any fixed parameter tuple, exact critical-point admission is the
constructible system

```text
lambda*a*c*(u-v) != 0,
A(q,w)=B(q,w)=0,
q != 0.
```

Equivalently, stratify parameter space by the coefficients of `C`, then test
each root stratum using the principal subresultant coefficients of `A,B` in
`q`, with the additional open condition `q != 0`; this catches degree drops
and the `q=infinity` component. A no-critical-point stratum is the complement
of the projection of that saturated system. This is an exact finite
parameter-admission specification, but I did not compute a quantifier-free
description of that complement.

Thus the requested emptiness question remains unresolved: the resultant
calculation alone does not prove that every admitted parameter tuple has a
finite critical point, nor does it exhibit a critical-free tuple. No claim
about the whole-plane mate is made here. The prior asymmetric control is a
single excluded parameter point only.

## Replay and frozen inputs

`compute.py` recomputes the resultant invariants without expanding the full
25-degree polynomial. The four source hashes are recorded in `freeze.sha256`.
