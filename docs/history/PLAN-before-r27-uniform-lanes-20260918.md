# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract

Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

The primary R26 endpoint graph is `docs/history/proof-graph-r26-endpoint-cubic.yaml`; its parent and older graphs are provenance, not evidence promotion. The full R26 detail snapshot is in `docs/route-ledger.md`.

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

## S211 symmetry split

Scale the unique double root to `w=1`, put `s=w-1`, `z=s^3`, and set `C=1+z`. Then

```text
q2=w^2-3w+3,
w*q2=1+s^3=C,
c=gamma*s^2*C,
m211=s^5*C^2.
```

The cubic action `(s,t)->(zeta*s,zeta*t)`, `zeta^3=1`, is compatible with the literal source geometry. On its invariant source locus, formal-root uniqueness gives `h(zeta*s,zeta*t)=zeta^2 h(s,t)`, hence `D36(zeta*s)=zeta D36(s)` and `N211=m211*D36` is character zero. Therefore `N211=Ntilde(z)` after denominator clearance and the full S211 Hermite condition reduces exactly to

```text
Ntilde(z) == C0  (mod z^2*(1+z)^2),
C0=K/(3*gamma^3).
```

The known double-root principal part

```text
PP(D36)=C0*(s^-5-2*s^-2)
```

already supplies `Ntilde(0)=C0` and `Ntilde'(0)=0`. The symmetry-preserving endpoint is thus only the simple-orbit pair

```text
Ntilde(-1)=C0,
Ntilde'(-1)=0.
```

The orbit `z=-1` is `w=0` together with the two simple roots of `q2`. Moreover the exact rational endpoint correction is `-rho=C0/m211`, so the inhomogeneous Keller row itself preserves the cubic character. Finally the literal control

```text
H=x*r(w)+delta*x*y*(w-1)*q2(w),
P=H^3, Q=H^5
```

has degrees `(75,125)`, lies on the cubic-symmetric source locus and has `J=0`. Hence nontrivial cubic characters are useful off symmetry but cannot be a universal S211 closer. See packet 22 and `check_f2_s211_cubic_symmetry_core.py`.

## Reusable common-prefix endpoint theorem

For a general toric common-prefix chart `w=x*t^d`, normalized leading powers `p0=lambda*c^r`, `q0=mu*c^s`, and the same single-formal-root zero-row absorption, the first nonzero Keller row is always

```text
d*c*A'+c'*A=K, K!=0,
N=1+d*(r+s-1).
```

At a root of multiplicity `e`, the leading multiplier is `d-(d-1)e`. The only integral resonance with `d,e>=2` is `(d,e)=(2,2)`. There, writing `c=u^2*v(u)^2` gives

```text
(u*v*A)'=K/(2*u*v),
```

whose right side has a nonzero Laurent residue, impossible for a Laurent derivative. Thus a genuine common-prefix `d=2` double-root cell is excluded. This is AUTHOR-PROOF and reusable, but is **not** attached to the RNS fallback until its literal chart is proved to satisfy the hypotheses. See packet 23 and `check_universal_endpoint_ode_d2.py`.

## Exact next work

**S211 primary now bifurcates.**

1. **Off the cubic-symmetric locus:** construct `N211=m211*D36` from the literal `a=1` source data, test denominator clearance, and project to exponent classes modulo three. Any nonzero character-1 or character-2 remainder excludes that cell.
2. **On the cubic-symmetric core:** do not recompute the full degree-11 quotient. Compute the two remaining simple-orbit scalars `Ntilde(-1)-C0` and `Ntilde'(-1)` from the literal source equations. Start at the `w=0` axis band, which represents the entire `C=0` orbit under symmetry. If the two scalars are forced and mismatch, S211 is excluded. If surviving approximate-root defects interpolate both, construct an exact native control and retire the endpoint-Hermite mechanism for S211 rather than descending blindly.
3. Preserve the already-proved Q-side one-jet elimination. An exact endpoint match is only a row-system survivor, not a Keller pair.

**S22 secondary.** In the golden quotient `a^2-3ab+b^2=0`, construct `m22*D36` for `m22=w^2*(w-a)^5*(w-b)^5` and test the prescribed affine remainder

```text
rem(m22*D36,m22)=K*((a+b)w-3ab)/(3*gamma^3*a^2*b^2).
```

Only after both passports are excluded may F2 be declared impossible; even then the result is conditional on the imported fixed-degree reduction and does not settle unrestricted JC2.

## Boundaries, branches, and fallback

Fresh September-2026 literature still leaves the plane Jacobian problem open; public `(75,125)` carrier calculations are consistency signals only. The remaining R22 worker tips and R16 referee branch are provenance ancestors behind `main`; no merge is justified. There are no current open issues or pull requests. This is an integration record, not mathematical evidence.

If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`. Before resuming broad fallback search, explicitly test whether any literal surviving RNS chart satisfies the packet-23 `d=2` common-prefix double-root hypotheses; only an exact crosswalk may consume that theorem. Keep the common-power, Kummer, identity/shear, node, finite-flat, and abstract-monodromy controls alive. Reconstruct every exact survivor; row-system witnesses are not Keller counterexamples.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
