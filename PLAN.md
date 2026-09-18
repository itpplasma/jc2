# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary R26 endpoint graph: `docs/proof-graph-r26-endpoint.yaml`. Older R26 and historical graphs remain provenance, not evidence promotion.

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

## Double-root endpoint deflation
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

Moreover the local endpoint Q-jet packet proves that for every `5<=j<=33`, the value and derivative of `q_j` entering `E36` are fixed by the `s^5,s^6` Hermite coefficients of the earlier zero row `E_j`. At the only resonance `j=25` the value is free but cancels from `E36`, while its derivative is fixed. Hence **no late Q-side value/one-jet is a free endpoint pivot**.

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

## New endpoint pole-matching theorem
Put

```text
D36=[t^36]q_dep.
```

Because the actual `q36` is polynomial and `rho=A/c^2`,

```text
boxed: PP_alpha(D36)=-PP_alpha(A/c^2)
```

at every finite root of `c`.

If `c=c1 s+c2 s^2+...` has a simple root, then

```text
D36=-K/c1^3*s^-2+7Kc2/(3c1^4)*s^-1+O(1).
```

If `c=C2 s^2+C3 s^3+...` has a double root, then

```text
D36=K/(3C2^3)*s^-5-KC3/(3C2^4)*s^-4+O(s^-3).
```

This is genuine nonzero-Keller information: the fifth-order pole cannot occur in the zero-Jacobian common-power control.

On S22, the two double roots must simultaneously realize these fifth/fourth-order principal parts under the golden relation. On S211 the unique double root satisfies the additional exact cancellation

```text
C2=gamma*a^3,
C3=0,
```

so the `(w-a)^-4` coefficient of `D36` must vanish. The two fixed simple roots must simultaneously realize the prescribed double poles.

Packet/checker:

```text
research/r26-degree125-frontier/19-f2-endpoint-pole-matching.md
research/r26-degree125-frontier/check_f2_endpoint_pole_matching.py
```

## Exact next work
Do not expand full `E36` and do not resume zero rows. Work only on the two endpoint passports.

1. **S211 first:** scale `a=1`. Compute the `(w-a)^-5` and `(w-a)^-4` coefficients of `[t^36]q_dep`; test the forced zero fourth-order coefficient. Then test the prescribed double poles at the two roots of `w^2-3w+3`.
2. **S22:** impose `a^2-3ab+b^2=0` before coefficient extraction and match the fifth/fourth-order principal parts simultaneously at both double roots.
3. Use the Q-jet elimination formulas rather than treating late `q_j` as interpolation freedoms.
4. Preserve contact/non-contact separation. Never divide by `h` or `chi` on contact cells.
5. A principal-part mismatch excludes the passport. If all principal parts match, reconstruct a literal native endpoint-compatible row-system survivor before moving to a global support/degree consumer.
6. Only after both passports are excluded may Family F2 be declared impossible; even then the result remains conditional on the imported fixed-degree reduction and does not settle unrestricted JC2.

## Literature boundary
Fresh September-2026 search still finds the plane problem open. Public `(75,125)` work reports exact carrier/root-jet and terminal-residue structures but does not claim a degree-case exclusion. A public terminal-residue computation contains a quadratic whose root sum/product satisfy the same symmetric S22 relation `S^2=5P`; this is a consistency signal only and is not used as proof here.

## Branch / queue audit
The four R22 worker refs are strict ancestors of current `main` with `ahead_by=0`. The R16 controller has one stale pre-R24 dashboard commit ahead of its old base and is roughly two hundred commits behind the current frontier; its mathematical evidence was already consumed. No merge is justified.

## Fallback and ranked tactics
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

1. **Primary:** S211 endpoint principal-part matching, starting with the forced missing fourth-order pole.
2. **Secondary:** simultaneous S22 golden-passport pole matching.
3. **Review:** hostile-review the Q15 U-simple pole and global Q17/Q16/Q13 lifts before evidence promotion.
4. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
5. **Fallback:** use `g=42` only after a proved F2 structural dead end.
6. **Constructive symmetry:** reconstruct every exact survivor; row-system witnesses are not Keller counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
