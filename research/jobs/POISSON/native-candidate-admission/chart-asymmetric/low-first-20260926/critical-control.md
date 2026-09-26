# Exact critical-point control for one asymmetric parameter point

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
This tests, and excludes, one point of the chart-asymmetric family in
`result.md`; it does not exclude its whole parameter locus.

Take `lambda=a=c=1`, `b=d=0`, `u=0`, `v=1`, so `u!=v` and

```text
F = H/q^2 + q*w^2 + q^3*(w-1)^2,
H = w^3*(w-1),
```

in the localization of `B2`, with the literal native expression
`r*w^2 + q*w^2 + q^3*(w-1)^2`. Clearing denominators in its two critical
equations gives

```text
A = q^3 F_q
  = 3*q^5*(w-1)^2 + q^3*w^2 - 2*w^3*(w-1),
B = q^2 F_w
  = 2*q^5*(w-1) + 2*q^3*w + 4*w^3 - 3*w^2.
```

Exact elimination in `Z[w,q]` gives

```text
Res_q(A,B) = w^10*(w-1)^2*P(w),
P(w) = 1048576*w^13 - 11337728*w^12 + 56270848*w^11
 - 169703936*w^10 + 346911312*w^9 - 507512105*w^8
 + 546534280*w^7 - 438552300*w^6 + 262155400*w^5
 - 115284978*w^4 + 36251064*w^3 - 7718652*w^2
 + 997272*w - 59049.
```
`P` is nonconstant, with `P(0)=-59049` and `P(1)=4`; choose any complex
root `w*`. Then `w*` differs from 0 and 1. The leading coefficients of
`A,B` as polynomials in `q` are `3*(w*-1)^2` and `2*(w*-1)`, both nonzero,
so the vanishing resultant supplies a finite common root `q*`. Also
`A(0,w*)=-2*(w*)^3*(w*-1) != 0`, hence `q* != 0`. Put
`r*=w*(w*-1)/(q*)^2`. This is an actual `B2` point with `dF=0`.

For the recorded plane decoder `q=xD`, `w=D^2`, `r=2y+x^2y^2`, choose
`delta^2=w*` and set `x*=q*/delta`, `y*=(delta-1)*delta^2/(q*)^2`.
Then `D(x*,y*)=delta` and the decoder gives `(q*,w*,r*)`. Its Jacobian
`J(q,w)=2*q^2` is nonzero there, so the decoded polynomial has a critical
point. This parameter point therefore admits no polynomial constant-nonzero-
Jacobian mate.

This is a scoped falsifier only. The resultant supplies an exact algebraic
existence certificate, not a numerical approximation. No claim is made about
all parameter choices or all native automorphisms.
