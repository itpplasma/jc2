# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary R26 endpoint graph: `docs/proof-graph-r26-endpoint-cubic.yaml`. Its parent `docs/proof-graph-r26-endpoint.yaml` and older graphs remain provenance, not evidence promotion.

## Conditional degree reset
The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. Public 2026 certificate projects exclude both transcribed systems, but the degree conclusion remains conditional on the correctness/exhaustiveness of the GGHV reduction.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. This remains only a fixed-degree route inside unrestricted JC2.

## Literal F2 system
Use

```text
w=x y^5, t=y, x=w t^-5,
p=t^15 P, q=t^25 Q,
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36, E_36=-kappa.
```

The first edge is

```text
R0=x r(w), deg r=4, r(0)!=0,
p0=lambda_P (w r)^3, q0=lambda_Q (w r)^5.
```

The corrected K1--K7/K6 chain gives

```text
every double root robust;
P14=r^2 h, deg h<=3;
P13=r s,   deg s<=7;
root partition only [2,2] or [2,1,1].
```

Write `r=d^2 tau`, `sigma=d tau`. The global Q17/Q16 packet gives, at AUTHOR-PROOF scope,

```text
r|W, r|hU, r|U^2.
```

## Zero-row classification is exhausted at current scope
All `deg a>0` classes are excluded by the Q15 U-simple pole. Only `a=1` survives. Its Q15/Q13/Q12 chain gives

```text
U=r u,
W=r v,
r|E,
sigma|F10,
sigma*b|F10 at non-contact double roots,
F10=243 lambda_P^4 P10+w h z1,
b=d/gcd(d,h).
```

The Q13 non-contact residual is the exact cusp `Y^2+C^3=0`. Q12 is compatible. An original-polynomial common-power control `P=H^3,Q=H^5` survives every zero row with Jacobian zero. Therefore no further blind zero-row descent is a valid universal closer.

Key packets:

```text
research/r26-degree125-frontier/12-f2-a1-q12-after-q13.md
research/r26-degree125-frontier/14-f2-degapos-q15-pole.md
```

## First nonzero Keller row
The live producer is `E_36=-kappa`. Note 15 rewrites the numerator through `L=log(q^3/p^5)` and proves that a first zero-row ratio defect occurs only at depths

```text
5,10,15,20,25,30,35.
```

The scalar `E36(0)=-kappa` is only the affine Jacobian at the origin; the useful information is the nonconstant endpoint.

## Double-root endpoint deflation and Q-side elimination
At every root of the squarefree double-root divisor `d`,

```text
p_i=p_i'=0, 0<=i<3;
q_j=q_j'=0, 0<=j<5.
```

For shifted tails

```text
pbar=sum_a p_(a+3)t^a,
qbar=sum_b q_(b+5)t^b,
```

one has

```text
E_(k+8) == Ebar_k (mod d),
Ebar_k == 0       (mod d), k!=28,
Ebar_28 == -kappa (mod d).
```

The deflated leading Hermite jet is again `(3,5)` common-power. At a non-contact double root `chi=w h/(3 lambda_P)` is a unit and

```text
D28(ell)=4 chi ell'+28 chi' ell.
```

Therefore the homogeneous operator alone has no local non-contact pole obstruction.

For every `5<=j<=33`, the value and derivative of `q_j` entering `E36` are fixed by the `s^5,s^6` Hermite coefficients of the earlier zero row `E_j`. At the only resonance `j=25` the value is free but cancels from `E36`, while its derivative is fixed. Hence **no late Q-side value/one-jet is a free endpoint pivot**.

Packets:

```text
research/r26-degree125-frontier/16-f2-endpoint-double-root-deflation.md
research/r26-degree125-frontier/17-f2-deflated-leading-jet.md
research/r26-degree125-frontier/18-f2-endpoint-qjet-elimination.md
```

## Global dependent normal form
In `C(w)[[t]]` let

```text
h=(p/lambda_P)^(1/3), h(0,w)=c=w r.
```

Every zero row through depth `35` is absorbed by

```text
q_dep=sum_(k=0)^7 beta_k t^(5k) h^(5-k),
q-q_dep=t^36 rho+O(t^37).
```

Each summand has identically zero toric Jacobian with `p`. Setting

```text
A=c^2 rho,
K=kappa/(3 lambda_P)
```

reduces the entire first nonzero endpoint to

```text
boxed: 5 c A'+c' A=K, K!=0.
```

Rational solvability classifies the only two root partitions.

### `[2,2]` golden passport
For

```text
r=gamma(w-a)^2(w-b)^2,
```

endpoint solvability is equivalent to

```text
boxed: a^2-3ab+b^2=0,
```

or `(a+b)^2=5ab`. Up to scaling `a/b=(3+-sqrt(5))/2`. An exact rational endpoint solution exists, so this is a finite reduction, not a contradiction.

### `[2,1,1]` passport
For

```text
r=gamma(w-a)^2(w-b)(w-d),
```

endpoint solvability is equivalent to

```text
boxed: b+d=3a,
boxed: bd=3a^2.
```

After scaling `a=1`, the simple roots satisfy `z^2-3z+3=0`. This passport also has an exact rational endpoint solution.

Packet/checker:

```text
research/r26-degree125-frontier/18-f2-endpoint-dependent-normal-form.md
research/r26-degree125-frontier/check_f2_endpoint_dependent_normal_form.py
```

## Global Hermite-remainder endpoint
Put

```text
D36=[t^36]q_dep.
```

If `Delta` is the product of the distinct double-root factors and `A=B/Delta`, then polynomiality of

```text
q36=D36+A/c^2
```

is equivalent at finite points to

```text
boxed: Delta*c^2*D36+B in Delta*c^2*C[w].
```

The new infinity-degree lemma closes the remaining native-band caveat. Literal source support gives

```text
deg p_n<=floor((90-n)/6),
deg_inf h_n<=floor((30-n)/6),
deg_inf [t^N]h^m<=5m-ceil(N/6).
```

For the eight dependent modes contributing to `D36` the bounds are

```text
19,14,10,6,2,none,-6,-11,
```

so `deg_inf D36<=19`. The endpoint correction `rho=A/c^2` is proper. Therefore once the Hermite congruence cancels all finite poles, the resulting polynomial automatically satisfies the complete literal depth-36 band bound

```text
boxed: deg q36<=19.
```

Packet/checker:

```text
research/r26-degree125-frontier/20-f2-passport-hermite-congruence.md
research/r26-degree125-frontier/21-f2-s211-cubic-hermite-and-infinity-bound.md
research/r26-degree125-frontier/check_f2_s211_cubic_hermite.py
```

## S211 cubic-character compression — primary
Scale the unique double root to `w=1` and put `s=w-1`. Then

```text
q(w)=w^2-3w+3=1-s+s^2,
(1+s)(1-s+s^2)=1+s^3,
```

hence

```text
c=gamma*s^2*(1+s^3),
m211=w^2*(w-1)^5*q(w)^2
    =s^5*(1+s^3)^2
    =s^5+2s^8+s^11.
```

The exact endpoint correction is

```text
rho=-K/(3 gamma^3)*s^-5*(1+s^3)^-2,
```

so the required double-root principal part is

```text
boxed: PP(D36)=K/(3 gamma^3)*(s^-5-2s^-2).
```

All negative target exponents are `1 mod 3`; the old missing `-4,-3,-1` coefficients are the first cubic-character gaps.

The degree-11 quotient splits under `s->zeta*s`, `zeta^3=1`, as

```text
character 0: {1,s^3,s^6,s^9}       dim 4,
character 1: {s,s^4,s^7,s^10}      dim 4,
character 2: {s^2,s^5,s^8}         dim 3.
```

The endpoint condition becomes

```text
boxed:
rem(s^5*(1+s^3)^2*D36, s^5*(1+s^3)^2)
 = K/(3 gamma^3).
```

Reduction by `s^11=-2s^8-s^5` preserves exponent class modulo three. Therefore compute the three character blocks separately: character 1 and 2 must vanish; character 0 may contain only the fixed constant.

## S22 — secondary
For

```text
m22=w^2*(w-a)^5*(w-b)^5,
a^2-3ab+b^2=0,
```

the endpoint condition is

```text
boxed:
rem(m22*D36,m22)
 =K*((a+b)w-3ab)/(3*gamma^3*a^2*b^2)
```

in the golden quotient. The target remainder is affine; every coefficient of degree `>=2` must vanish.

## Exact next work
Do not expand full `E36` and do not resume zero rows.

1. **S211 primary:** work directly in `s=w-1`. Construct
   ```text
   N211=s^5*(1+s^3)^2*D36
   ```
   from the literal `a=1` source data. First test denominator clearance. If it clears, split by exponent mod three before reduction. Any nonzero character-1/2 block excludes S211; character 0 must reduce to exactly `K/(3 gamma^3)`.
2. **S22 secondary:** construct `m22*D36` in the quotient by `a^2-3ab+b^2`; test denominator clearance and the prescribed affine remainder with both double roots coupled.
3. Use the Q-jet elimination formulas rather than treating late `q_j` as interpolation freedoms.
4. Preserve contact/non-contact separation. Never divide by `h` or `chi` on contact cells.
5. A remainder mismatch excludes a passport. An exact match must be reconstructed in literal native bands before moving to a global support/degree consumer.
6. Only after both passports are excluded may Family F2 be declared impossible; even then the result remains conditional on the imported fixed-degree reduction and does not settle unrestricted JC2.

## Literature boundary
Fresh September-2026 searches still leave the plane Jacobian problem open. Public `(75,125)` work reports exact carrier/root-jet and terminal-residue structures but does not claim a degree-case exclusion. Public carrier calculations exhibit the same S211 cyclic-cubic and S22 golden root shapes; this is a consistency signal only and is not consumed as proof here.

## Branch / queue audit
Fresh branch comparison after the current endpoint commits finds the four R22 worker refs as strict ancestors with no ahead commits. The R16 controller still has one stale pre-R24 dashboard commit ahead of its old merge base and is now more than two hundred commits behind `main`; its mathematical evidence was already consumed. No merge is justified.

## Fallback and ranked tactics
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

1. **Primary:** S211 sparse cubic-character remainder.
2. **Secondary:** S22 golden-quotient remainder.
3. **Review:** hostile-review the global dependent-normal-form, Q15 U-simple pole, and global Q17/Q16/Q13 lifts before evidence promotion.
4. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
5. **Fallback:** use `g=42` only after a proved F2 structural dead end.
6. **Constructive symmetry:** reconstruct every exact survivor; row-system witnesses are not Keller counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
