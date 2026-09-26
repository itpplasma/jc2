# Exact controls and finite scope for the asymmetric family

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Controls

A positive control for native membership and whole-plane decoding is the native
coordinate `f=q` in
`B2=C[q,w,r]/(q^2r-w(w-1))`. Under the specified decoder,
`q=x(1+x^2y)` is a polynomial on all of `A2`; the defining relation is
satisfied identically by the decoder. This validates only ring membership and
polynomial decoding. It is not a member of the proposed seven-parameter
asymmetric ansatz and gives no bracket-one or admission result.

For the asymmetric family, the exact nondegeneracy control
`lambda=a=c=1, b=d=0, u=0, v=1` satisfies `lambda*a*c != 0` and `u != v`.
Its native expression is
`F=r*w^2+q*w^2+q^3*(w-1)^2`; each term belongs to B2. Its decoded normalized
polynomial is
`(F o phi_2)/2 = ((2y+x^2*y^2)D^4+xD^5+x^3D^3(D^2-1)^2)/2`,
where `D=1+x^2*y`. Thus it passes the stated native-membership and decoder
checks exactly. This is a candidate-family control only; those checks do not
establish a mate.

## Independent critical-resultant replay: exact exclusion of that point

In the localization, direct differentiation gives the cleared critical
polynomials

```text
A=q^3 F_q=3*q^5*(w-1)^2+q^3*w^2-2*w^3*(w-1),
B=q^2 F_w=2*q^5*(w-1)+2*q^3*w+4*w^3-3*w^2.
```

I recomputed `Res_q(A,B)` symbolically over `Z[w]` (SymPy exact polynomial
resultant). It is exactly

```text
w^10*(w-1)^2*P(w),
P=1048576*w^13-11337728*w^12+56270848*w^11-169703936*w^10
 +346911312*w^9-507512105*w^8+546534280*w^7-438552300*w^6
 +262155400*w^5-115284978*w^4+36251064*w^3-7718652*w^2
 +997272*w-59049.
```

`P` is nonconstant, with `P(0)=-59049` and `P(1)=4`, so any complex root
`w*` is distinct from 0 and 1. At this root, the leading coefficients in
`q` of `A,B` are respectively `3(w*-1)^2` and `2(w*-1)`, both nonzero.
The vanishing resultant therefore gives a finite common root `q*`; moreover
`A(0,w*)=-2(w*)^3(w*-1) != 0`, so `q* != 0`. Setting
`r*=w*(w*-1)/(q*)^2` yields a point of B2 with `dF=0`. The decoder lifts it
to the plane with `J(q,w)=2(q*)^2 != 0`, so the decoded polynomial has a
critical point. This excludes a nonzero constant-Jacobian mate for this exact
parameter point.

## Scope

The exact exclusions here are: the specified asymmetric parameter point fails
the critical-point test; the positive control passes native membership and
polynomial decoding. No claim excludes the full asymmetric parameter family,
proves its admission, or rules out other parameter strata. The only search was
an exact resultant replay for the named point; it used no degree-bounded mate
search. The coefficient field is characteristic zero, and no coefficient
denominators or divisions occur in the resultant calculation.

## Frozen input hashes

```text
research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md
  d64513e2d1924ac4d82db9a113d723f48f37c43f656abc6b6485c2b77fb2ae7e
research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md
  7f013de1659f61a926e85f29a8a270c019c1305baa1cba5c2a2f01e0f7d81c21
research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/critical-control.md
  ea1e8e98693181686b39048c001dd53987c5ca9a05bc512d8af7e3e154462adf
 docs/queue/poisson.yaml
  8f8c4b519cb0b5351f691c7222a7a8fbddfdecaa24981083a7ec9872af543030
```
