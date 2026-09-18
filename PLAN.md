# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary R26 endpoint graph: `docs/proof-graph-r26-endpoint.yaml`. The older R26 and historical graphs remain provenance, not evidence promotion.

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
The complete surviving split has now been consumed:

```text
deg a>0  -> impossible at Q15;
a=1      -> only surviving F2 class.
```

For `a=1`, the Q15/Q13/Q12 chain gives the strongest global lifts

```text
U=r u,
W=r v,
r|E,
sigma|F10,
sigma*b|F10 at non-contact double roots,
F10=243 lambda_P^4 P10+w h z1,
b=d/gcd(d,h).
```

The Q13 non-contact residual is the exact cusp `Y^2+C^3=0`. Q12 is compatible: nonsingular cells have a `P8` Hermite pivot, singular cells acquire `C'=Y'=0`, and contact zero-`z` cells have exact controls. An original-polynomial common-power pair `P=H^3,Q=H^5` survives every zero row with Jacobian zero. Therefore another blind zero-row descent is not a valid universal closer.

Key packets:

```text
research/r26-degree125-frontier/12-f2-a1-q12-after-q13.md
research/r26-degree125-frontier/14-f2-degapos-q15-pole.md
```

## First nonzero Keller row: endpoint compression
The live producer is `E_36=-kappa`. Note 15 rewrites the entire numerator through

```text
L=log(q^3/p^5)
```

and proves that a first zero-row ratio defect can occur only at depths

```text
5,10,15,20,25,30,35.
```

The endpoint value at `w=0` is only the affine determinant:

```text
E_36(0)=-J(P,Q)(0,0)=-kappa.
```

So the useful information is the nonconstant endpoint, not its affine constant.

## Double-root endpoint deflation
At every root of the squarefree double-root divisor `d`, the early raw bands satisfy

```text
p_i=p_i'=0, 0<=i<3;
q_j=q_j'=0, 0<=j<5.
```

Defining shifted tails

```text
pbar=sum_a p_(a+3)t^a,
qbar=sum_b q_(b+5)t^b,
```

gives exactly

```text
E_(k+8) == Ebar_k (mod d),
Ebar_k == 0       (mod d), k!=28,
Ebar_28 == -kappa (mod d).
```

Thus the nonzero endpoint drops from depth `36` to depth `28` at every double root. The deflated leading first-Hermite jet is again a `(3,5)` common-power pair. At a non-contact double root

```text
chi=w h/(3 lambda_P)
```

is a unit and the principal endpoint operator is

```text
D28(ell)=4 chi ell'+28 chi' ell.
```

Therefore the homogeneous endpoint operator alone has no local non-contact pole obstruction. The divided lower rows `E33,E34,E35` must be kept.

Packets:

```text
research/r26-degree125-frontier/16-f2-endpoint-double-root-deflation.md
research/r26-degree125-frontier/17-f2-deflated-leading-jet.md
```

## New global endpoint normal form and exact root passports
The complete zero-row resonance ladder can be absorbed before the endpoint. In `C(w)[[t]]` let

```text
h=(p/lambda_P)^(1/3), h(0,w)=c=w r.
```

Every zero row through depth `35` is represented by one dependent Laurent polynomial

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

Rational solvability now classifies the only two surviving quartic root partitions.

### `[2,2]`
If

```text
r=gamma(w-a)^2(w-b)^2,
```

then endpoint solvability is equivalent to

```text
boxed: a^2-3ab+b^2=0,
```

or `(a+b)^2=5ab`. Up to scaling,

```text
a/b=(3+sqrt(5))/2 or (3-sqrt(5))/2.
```

An exact rational endpoint solution exists on this locus, so this is a reduction, not a contradiction.

### `[2,1,1]`
If

```text
r=gamma(w-a)^2(w-b)(w-d),
```

then endpoint solvability is equivalent to

```text
boxed: b+d=3a,
boxed: bd=3a^2.
```

After scaling `a=1`, the simple roots are `(3+-i sqrt(3))/2`. This passport also has an exact rational endpoint solution.

Packet and checker:

```text
research/r26-degree125-frontier/18-f2-endpoint-dependent-normal-form.md
research/r26-degree125-frontier/check_f2_endpoint_dependent_normal_form.py
```

## Exact next work
The endpoint is no longer an unrestricted quartic calculation. Work only on the two explicit passports.

1. **S22 golden passport:** impose `a^2-3ab+b^2=0` before reducing the divided forms of `E33,E34,E35`. Use both double-root Hermite cells simultaneously. Insert the forced one-jets into `Ebar_28=-kappa` and compare with the unique rational endpoint solution.
2. **S211 passport:** scale the double root to `a=1`, fix the simple roots by `z^2-3z+3`, and combine the one double-root endpoint cell with the two fixed simple-root constraints.
3. **Contact cells:** do not divide by `h` or `chi`. Carry raw `pbar,qbar` Hermite jets directly into the deflated endpoint.
4. If a late native band supplies a genuinely free compatible one-jet, reconstruct the exact endpoint-compatible row-system control and close that local mechanism as interpolation-compatible.
5. If the divided rows force a mismatch with the unique rational endpoint solution, exclude that passport in the literal original-polynomial system.
6. Only after both passports are excluded may Family F2 be declared impossible; even then the result remains conditional on the imported fixed-degree reduction and does not settle unrestricted JC2.

Do not resume the Q11/Q10 zero-row staircase and do not replace the finite passport problem by a raw full `St(75,125)` Groebner computation.

## Literature boundary
Fresh September-2026 search still finds the plane problem open. Public `(75,125)` work reports exact carrier/root-jet and terminal-residue structures but does not claim a degree-case exclusion. A public terminal-residue computation contains a quadratic whose root sum/product satisfy the same symmetric S22 relation `S^2=5P`; this is a consistency signal only and is not used as proof here.

## Branch / queue audit
The four R22 worker refs are strict ancestors of current `main` with `ahead_by=0`. The R16 controller has one stale pre-R24 dashboard commit ahead of its old base and is roughly two hundred commits behind the current frontier; its mathematical evidence was already consumed. No merge is justified.

## Fallback and ranked tactics
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

1. **Primary:** divided-Hermite compatibility on the S22 golden endpoint passport.
2. **Secondary:** the fixed S211 endpoint passport and contact-cell raw endpoint.
3. **Review:** hostile-review the Q15 U-simple pole and global Q17/Q16/Q13 lifts before evidence promotion.
4. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
5. **Fallback:** use `g=42` only after a proved F2 structural dead end.
6. **Constructive symmetry:** reconstruct every exact survivor; row-system witnesses are not Keller counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
