# Decoder-preserving critical test for the asymmetric sparse source

26 September 2026. Scoped narrowing; no new all-degree exclusion is proved.

## Exact candidate and decoder

The extant genuinely distinct source candidate is the asymmetric profile in
`research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md`:

```text
B2=C[q,w,r]/(q^2*r-T), T=w(w-1),
F=lambda*r*w^2 + q*K(w) + q^3*L(w),
K=a(w-u)^2+b, L=c(w-v)^2+d,
lambda*a*c!=0, u!=v.
```

It is natively polynomial since its Laurent bottom is
`q^-2 H`, `H=lambda*T*w^2`, and `H/T=lambda*w^2`. Under the fixed whole-plane
decoder `q=xD,w=D^2,r=2y+x^2*y^2,D=1+x^2*y`, the polynomial is

```text
P=(F o phi_2)/2
 = 1/2*[lambda*(2y+x^2*y^2)*D^4 + x*D*K(D^2) + x^3*D^3*L(D^2)].
```

The generator Jacobian identities in the reviewed decoder packet give
`J(q,w)=2q^2`. Thus a critical point of `F` with `q!=0,w!=0` lifts to a
critical point of `P`; the decoder introduces no denominator at those
points. It does not cover points with `w=0,q!=0`, since `w=D^2` and
`q=xD` imply `w=0 => q=0` in the decoder image. Conversely, if
`{F,G}=1` in `B2`, its decoded mate is polynomial and has Jacobian one with
`P` by the same chain-rule identity.

## Exact critical-point equations

In `q!=0`, write `H=lambda*T*w^2`. The two critical equations are equivalent
to the polynomial system

```text
A(q,w) = -2*H(w) + q^3*K(w) + 3*q^5*L(w) = 0,
B(q,w) = H'(w) + q^3*K'(w) + q^5*L'(w) = 0,
q != 0.
```

This follows by multiplying `F_q=0` by `q^3` and `F_w=0` by `q^2`;
therefore it preserves the exact source profile and can be tested by a
saturated resultant/ideal calculation without truncating mate degrees. In
particular, a resultant root supported only at `q=0` is not a certificate.
For the fixed decoder, any certified solution with `q!=0,w!=0` gives a
whole-plane polynomial critical point by choosing `delta^2=w`, `x=q/delta`,
and `y=(delta-1)*delta^2/q^2`. If a saturated resultant instead yields only
critical solutions with `w=0,q!=0`, those do not certify a critical point of
the decoded polynomial.

## First unresolved bridge and next test

This computation gives a finite, exact discriminator for the already named
asymmetric ansatz. It is not itself an invariant excluding all its parameter
values: two equations in `(q,w)` can have no common point with `q!=0`, and no
uniform common-root argument is established here. The exact missing input is
either (i) a proof that the saturated ideal `(A,B):q^infinity` is proper for
every allowed parameter tuple, or (ii) a parameter stratum with a certified
common root, followed by an all-degree obstruction for mates on the remaining
strata. The orbit separation `(u-v)^2` already recorded for this family is
not a bracket invariant and supplies neither implication.

Next distinct test: compute the saturated resultant and its exceptional
parameter locus, retaining `lambda*a*c!=0` and `u!=v`, then check any
candidate root against `q!=0` and decoder membership. If a stratum survives,
derive its full finite Laurent mate rows; do not infer nonexistence from a
critical-point search that did not certify a root.

Nonclaims: no arbitrary B2 bracket-one exclusion, no classification of
`Aut(B2)`, no claim about rational mates, and no unrestricted JC2 conclusion.
