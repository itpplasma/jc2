# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract

Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

The live graph is `docs/proof-graph-r26-endpoint-cubic.yaml`. Older graphs and `docs/route-ledger.md` preserve provenance and falsifiers.

## Literature / degree boundary

The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`, and Proposition 4.3 reduces that row to two Laurent/Newton systems. Public 2026 exact-certificate work excludes those two transcribed systems, with independent replay/adjudication in a second project. When this repository uses that result to move the degree boundary, the conclusion remains conditional on the correctness/exhaustiveness of the imported GGHV reduction.

```text
GGHV reduction / Proposition 4.3          QUOTED-CHECKED external input
transcribed (72,108) systems impossible   EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) degree pair impossible           CONDITIONAL on GGHV exhaustiveness
```

Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. Public `(75,125)` carrier work reports exact root-jet obstructions but surviving positive-dimensional deeper-contact strata; it is a consistency/cross-check source, not a proof consumed here.

## Live F2 system

Use

```text
w=x y^5, t=y, x=w t^-5,
p=t^15 P, q=t^25 Q,
E_k=sum_(i+j=k)[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36, E_36=-kappa.
```

The first edge is `R0=x r(w)`, `deg r=4`, `r(0)!=0`, with

```text
p0=lambda_P (w r)^3,
q0=lambda_Q (w r)^5.
```

The corrected K1–K7/K6 chain gives robust double roots, `P14=r^2 h`, `deg h<=3`, `P13=r s`, `deg s<=7`, and only root partitions `[2,2]` or `[2,1,1]`. The Q17/Q16 packet gives `r|W`, `r|hU`, `r|U^2` at AUTHOR-PROOF scope. The Q15/Q13/Q12 chain removes all `deg a>0` classes; only `a=1` survives. Its non-contact Q13 residual is the exact cusp `Y^2+C^3=0`, while Q12 is compatible. Blind zero-row descent is therefore retired as a universal closer.

## Dependent normal form and first nonzero endpoint

In `C(w)[[t]]`, let

```text
h=(p/lambda_P)^(1/3),
h(0,w)=c=w r.
```

All zero rows through depth 35 are absorbed by

```text
q_dep=sum_(k=0)^7 beta_k t^(5k) h^(5-k),
q-q_dep=t^36 rho+O(t^37).
```

With `A=c^2 rho` and `K=kappa/(3 lambda_P)`, the first nonzero row is exactly

```text
5 c A'+c'A=K, K!=0.
```

Rational solvability leaves only two quartic passports:

```text
S22:  r=gamma(w-a)^2(w-b)^2,
      a^2-3ab+b^2=0;

S211: r=gamma(w-a)^2(w-b)(w-d),
      b+d=3a, bd=3a^2.
```

Both admit rational endpoint solutions, so this is a finite reduction, not a contradiction. Packet 18 and its checker are the source.

Literal endpoint polynomiality is the Hermite problem for

```text
D36=[t^36]q_dep,
q36=D36+rho.
```

The infinity-degree theorem gives `deg_inf D36<=19`; after all finite poles cancel, the complete literal depth-36 Q-band bound is automatic.

## S211 cubic split

Scale the unique double root to `w=1`, put

```text
s=w-1,
z=s^3,
C=1+z,
q2=w^2-3w+3,
c=gamma s^2 C,
m211=s^5 C^2.
```

On the cubic-symmetric source locus `(s,t)->(zeta s,zeta t)`, formal-root uniqueness gives `h(zeta s,zeta t)=zeta^2 h(s,t)`, hence `D36(zeta s)=zeta D36(s)` and `N211=m211 D36` is invariant. Writing `N211=Ntilde(z)` and

```text
C0=K/(3 gamma^3),
```

the complete S211 Hermite condition is

```text
Ntilde(z)=C0 mod z^2(1+z)^2.
```

The known double-root principal part already gives the `z=0` value/derivative. Therefore the symmetry-preserving core has only two remaining conditions:

```text
Ntilde(-1)=C0,
Ntilde'(-1)=0.
```

The orbit `z=-1` consists of `w=0` and the two simple roots of `q2`. Off the cubic-symmetric locus the two nontrivial exponent classes modulo three remain legitimate obstruction channels. Packet 22 is the source.

## New simple-root dependency reduction

At the native representative `w=0`, literal P-support gives

```text
ord_0 p_n >= max(0,3-floor(n/5)).
```

The formal cube root satisfies

```text
ord_0 h_n >= 1-floor(n/5),
ord_0 [t^N]h^m >= m-floor(N/5)
```

for every integer `m`, including the negative powers in `q_dep`. Consequently

```text
ord_0 D36 >= -2,
```

exactly matching the endpoint double pole.

More importantly, at fixed resonance constants `beta_k`, direct variation of any P-band `p_n` with `22<=n<=36` changes `D36` only by a regular germ at `w=0`. Thus those fifteen late P-bands cannot directly tune either simple-orbit endpoint scalar. Their only possible indirect influence is through the two high resonance constants

```text
beta_6  (depth 30),
beta_7  (depth 35).
```

`beta_5 t^25 h^0` contributes nothing to `D36`. The two surviving high channels are explicitly

```text
beta_6 [t^6]h^-1,
beta_7 [t^1]h^-2,
[t^1]h^-2=-2h_1/c^3,
PP([t^6]h^-1)=PP(-h_6/c^2+2h_1h_5/c^3).
```

This is packet 25. It is a dependency theorem, not an S211 exclusion.

## Primary next calculation

**S211 symmetry-preserving core:** eliminate the two high resonance constants before doing any larger endpoint expansion.

1. Work at `w=0`, which represents the full simple-root orbit under cubic symmetry.
2. Use the depth-30 polynomiality equation to eliminate `beta_6`.
3. Use the depth-35 polynomiality equation to eliminate `beta_7`.
4. Form only the `w^-2,w^-1` principal part of `D36`; direct `p_22,...,p_36` dependence is already known to be regular at fixed `beta`.
5. Compare the resulting two exact scalars with `Ntilde(-1)=C0`, `Ntilde'(-1)=0`.
6. A mismatch excludes the cubic-symmetric S211 core. An identity proves this endpoint-Hermite producer compatible on the core and forces a pivot rather than another blind descent.

**S211 symmetry-breaking cells:** construct `N211=m211 D36`, clear denominators, and project to the two nontrivial cubic characters. Any nonzero character remainder excludes that cell.

**S22 secondary:** in the golden quotient `a^2-3ab+b^2=0`, construct `m22 D36` and compare the prescribed affine remainder at both double roots simultaneously.

Only after both passports are excluded may Family F2 be declared impossible, and even then the result is only a fixed-degree exclusion conditional on imported degree-reduction interfaces.

## Common-prefix endpoint theorem and RNS audit

Packet 23 proves that a standard common-prefix chart `w=x t^d`, with normalized leading powers `c^r,c^s` and one-formal-root zero-row absorption, has endpoint

```text
d c A'+c'A=K.
```

The only integral repeated-root resonance is `(d,e)=(2,2)`, where a nonzero Laurent residue makes the cell impossible.

A fresh literal crosswalk shows that this **cannot** be imported into the standing primitive `(1,2)` RNS fallback merely because its monomial invariant contains a square. In the RNS chart

```text
x=t z,
y=t^-2 z^-1,
delta=2v-u,
```

the monomial coordinates `tau=x,w=x^2y=z` give leading common root `c=w^delta C(w)` and endpoint

```text
delta c A'+(delta-1)c'A=-K.
```

The genuine RNS resonance is `e=delta`. On the maximal R23 face every nonzero root satisfies

```text
e<=floor(u/2)<delta,
```

so the packet-23 `d=2` shortcut is **closed-inapplicable** for the standing RNS normalization. Packet 24 and its exact checker record the crosswalk. Do not spend fallback effort on that false identification.

## Branch / integration state

All former R22 worker refs and the old R16 referee checkpoint have been integrated or removed. A fresh branch listing shows only `main`; there is no active mathematical branch delta to merge. Recent work therefore remains direct-main by design.

## Fallback

If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is the `g=42` packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`, with the `mu=116` infinity packet `(116,1,117,118)`. Re-enter it only through a literal same-map producer; target-only geometry, abstract monodromy, local finite-flat counting, first conductor scalars, and the packet-23 `d=2` shortcut are already closed or shown insufficient.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
