# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract

Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

The primary R26 endpoint graph is `docs/proof-graph-r26-endpoint-cubic.yaml`; its parent and older graphs are provenance, not evidence promotion. The full R26 detail snapshot is in `docs/route-ledger.md`.

## Conditional degree reset

The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. Public 2026 certificate projects exclude both transcribed systems, but the degree conclusion remains conditional on GGHV exhaustiveness.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`; this remains only a fixed-degree route inside unrestricted JC2.

## Live F2 system

Use

```text
w=x y^5, t=y, x=w t^-5,
p=t^15 P, q=t^25 Q,
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36, E_36=-kappa.
```

The first edge is `R0=x r(w)`, `deg r=4`, `r(0)!=0`, with `p0=lambda_P (w r)^3` and `q0=lambda_Q (w r)^5`. The corrected K1–K7/K6 chain gives robust double roots, `P14=r^2 h`, `deg h<=3`, `P13=r s`, `deg s<=7`, and only root partitions `[2,2]` or `[2,1,1]`. At AUTHOR-PROOF scope, the Q17/Q16 packet gives `r|W`, `r|hU`, `r|U^2`.

## Zero rows and first nonzero row

All `deg a>0` classes are excluded by the Q15 U-simple pole; only `a=1` survives. The Q15/Q13/Q12 chain gives `U=r u`, `W=r v`, `r|E`, `sigma|F10`, and `sigma*b|F10` at non-contact double roots, with `F10=243 lambda_P^4 P10+w h z1` and `b=d/gcd(d,h)`. The Q13 non-contact residual is the exact cusp `Y^2+C^3=0`; Q12 is compatible. The common-power control `P=H^3,Q=H^5` has zero Jacobian, so blind zero-row descent is not a universal closer.

Key packets: `research/r26-degree125-frontier/12-f2-a1-q12-after-q13.md` and `14-f2-degapos-q15-pole.md`.

The live producer is `E_36=-kappa`. Note 15 rewrites the numerator through `L=log(q^3/p^5)` and confines a first zero-row ratio defect to depths `5,10,15,20,25,30,35`; the constant `E36(0)` is only the affine Jacobian, so the nonconstant endpoint is the target.

## Deflation and Q-side elimination

At every root of the squarefree double-root divisor `d`, `p_i=p_i'=0` for `0<=i<3` and `q_j=q_j'=0` for `0<=j<5`. For shifted tails `pbar=sum_a p_(a+3)t^a`, `qbar=sum_b q_(b+5)t^b`,

```text
E_(k+8) == Ebar_k (mod d),
Ebar_k == 0 (mod d), k!=28,
Ebar_28 == -kappa (mod d).
```

The deflated leading Hermite jet is again `(3,5)` common-power. At a non-contact double root `chi=w h/(3 lambda_P)` is a unit and `D28(ell)=4 chi ell'+28 chi' ell`; the homogeneous operator has no local non-contact pole obstruction. For `5<=j<=33`, the Q-jet entering `E36` is fixed by earlier Hermite coefficients; at the resonance `j=25` the free value cancels and the derivative is fixed. There is no late Q-side value/one-jet pivot. See packets 16–18 in `research/r26-degree125-frontier/`.

## Dependent normal form and passports

In `C(w)[[t]]`, let `h=(p/lambda_P)^(1/3)`, `h(0,w)=c=w r`, and absorb every zero row through depth 35 by

```text
q_dep=sum_(k=0)^7 beta_k t^(5k) h^(5-k),
q-q_dep=t^36 rho+O(t^37).
```

With `A=c^2 rho` and `K=kappa/(3 lambda_P)`, the first nonzero endpoint is

```text
5 c A'+c' A=K, K!=0.
```

The `[2,2]` passport has `r=gamma(w-a)^2(w-b)^2` and condition `a^2-3ab+b^2=0`; the `[2,1,1]` passport has `r=gamma(w-a)^2(w-b)(w-d)` and conditions `b+d=3a`, `bd=3a^2`. Both admit exact rational endpoint solutions, so they are finite reductions rather than contradictions. Details and checker: `research/r26-degree125-frontier/18-f2-endpoint-dependent-normal-form.md` and `check_f2_endpoint_dependent_normal_form.py`.

The Hermite endpoint writes `D36=[t^36]q_dep`, `q36=D36+A/c^2`, and requires

```text
Delta*c^2*D36+B in Delta*c^2*C[w].
```

The infinity-degree lemma gives `deg_inf D36<=19`; after finite-pole cancellation the complete depth-36 native band has `deg q36<=19`. See packets 20–21 and `check_f2_s211_cubic_hermite.py`.

## Exact next work

**S211 primary.** Scale the unique double root to `w=1`, set `s=w-1`, and use

```text
c=gamma*s^2*(1+s^3),
m211=s^5*(1+s^3)^2,
PP(D36)=K/(3 gamma^3)*(s^-5-2s^-2),
rem(m211*D36,m211)=K/(3 gamma^3).
```

The quotient preserves exponent classes modulo three. Construct `N211=m211*D36` from the literal `a=1` data, test denominator clearance, and split character 1/2 before reduction; either nonzero block excludes S211, while character 0 must reduce to the displayed constant.

**S22 secondary.** In the golden quotient `a^2-3ab+b^2=0`, construct `m22*D36` for `m22=w^2*(w-a)^5*(w-b)^5` and test the prescribed affine remainder

```text
rem(m22*D36,m22)=K*((a+b)w-3ab)/(3*gamma^3*a^2*b^2).
```

Use Q-jet elimination rather than late interpolation freedoms, preserve contact/non-contact separation, and reconstruct any exact match in literal native bands before a global consumer. Only after both passports are excluded may F2 be declared impossible; even then the result is conditional on the imported fixed-degree reduction and does not settle unrestricted JC2.

## Boundaries, branches, and fallback

Fresh September-2026 literature still leaves the plane Jacobian problem open; public `(75,125)` carrier calculations are consistency signals only. All R22 worker tips, the R16 checkpoint-21 referee, and the Astra split-monodromy provenance are now integrated into `main`; their refs are being removed after this gate. This is an integration record, not mathematical evidence.

If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`. Keep the common-power, Kummer, identity/shear, node, finite-flat, and abstract-monodromy controls alive. Reconstruct every exact survivor; row-system witnesses are not Keller counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
