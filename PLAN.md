# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Terminal and evidence contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, terminal success means either a polynomial inverse with all four identities or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate.

Keep evidence labels distinct: `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, `OPEN`. A fixed-degree exclusion is never unrestricted JC2.

Primary graph: `docs/proof-graph-r26.yaml`.

Current R26 notes:

```text
00-72-108-external-audit-and-reset.md
01-f2-toric-recurrence-crosswalk.md
02-f2-primary-attachment-k5-k7.md
03-f2-k6-deep-elimination-robust-normal-form.md
04-f2-second-q18-hermite.md
05-f2-contactfree-q17.md
06-f2-contactfree-q16-cusp.md
07-f2-contactfree-q16-hermite.md
```

all under `research/r26-degree125-frontier/`, with correspondingly named exact scoped checkers.

## Conditional global degree reset

The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two explicit Laurent/Newton systems. A 2026 exact-certificate artifact excludes both transcribed systems, with an independent public replay/adjudication.

Repository evidence state:

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

Therefore the primary fixed-degree frontier is conditionally `(75,125)` Family F2, not the older `g=36` `(2,3)` source-tree packets.

## Family F2 literal source system

For `(deg P,deg Q)=(75,125)`, reduced ratio `(3,5)`, use

```text
w=x y^5,
t=y,
x=w t^-5,
p=t^15 P,
q=t^25 Q.
```

The literal Keller recurrence is

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36,
E_36=-kappa.
```

The first-edge factor is

```text
R0=x r(w),
deg r=4,
r(0)!=0,
p0=lambda_P (w r)^3,
q0=lambda_Q (w r)^5.
```

GGHV Theorem 2.20 item (8), consumed as literature, gives for the F2 step `m_lambda=6,k0=3`; hence the selected nonzero root of the quartic `r` has multiplicity exactly two. Thus `r` has partition `[2,2]` or `[2,1,1]`.

## Established R26 source reductions

Exact literal rows K1--K7 plus corrected K6 give:

```text
- tuned double-root channel: impossible at Q18;
- deep double-root channel: impossible at Q19;
- every double root is robust;
- P14=r^2 h,  deg h<=3;
- P13=r s,    deg s<=7.
```

Define

```text
U=3 lambda_P s-h^2,
V=27 lambda_P^2 P12-h^3,
W=V-3hU,
sigma=rad(r).
```

The robust Q19/Q18 residues have the cusp normal form

```text
F6=W^2-3U^3,
F7=hF6+3U^2W,
```

so every survivor satisfies

```text
sigma|U,V,W.
```

Separate multiple and simple roots by

```text
d   = product of double roots,
tau = product of simple roots,
sigma=d tau,
r=d^2 tau.
```

The second Q18 layer gives, after `U=d tau u`, `W=d tau v`,

```text
d^2 | h(v^2-3d tau u^3)+3d tau u^2v
      -162 lambda_P^3 d P11 v.
```

Consequences:

```text
h(alpha)!=0 at a double root => u(alpha)=v(alpha)=0;
e=d/gcd(d,h) divides u and v.
```

At an `h`-contact double root either `v(alpha)=0` or the exact `P11` Hermite value is

```text
162 lambda_P^3 d'(alpha)P11(alpha)
 =h'(alpha)v(alpha)+3d'(alpha)tau(alpha)u(alpha)^2.
```

## Contact-free class through Q17 and Q16

For `gcd(d,h)=1`, the second-Q18 theorem upgrades the radical cusp congruence to

```text
r|U,V,W.
```

Write

```text
U=r u,
W=r v.
```

Then

```text
s=(h^2+r u)/(3 lambda_P),
P12=[h^3+r(v+3hu)]/(27 lambda_P^2).
```

The depth-five logarithmic resonance has the exact zero-row transport

```text
L=eta t^5/(w r Ahat^(1/3)),
```

hence through depth nine

```text
Bhat=Ahat^(5/3)-eta/(3wr)t^5 Ahat^(4/3)+O(t^10).
```

### Q17

The literal Q17 numerator is

```text
5 lambda_Q w (h v-81 lambda_P^3 P11)^2+r R17.
```

Thus, with

```text
E=h v-81 lambda_P^3 P11,
```

polynomiality forces

```text
sigma|E.
```

Write `E=d tau z`.

### Q16 first residue

After the Q17 quotient is inserted, Q16 has one remaining denominator `r=d^2 tau`. Put

```text
q=v-3hu.
```

At a double root the first residue is the new cusp

```text
q^3+9 h tau z^2=0.
```

At the simple-root divisor,

```text
tau|q.
```

The first Q16 residue therefore does **not** force `d|z`; that tempting multiplicity upgrade is false.

### Q16 derivative/Hermite layer

The coefficient linear in the double-root divisor is exactly

```text
[d^1]N16
=-90 tau z(-243 lambda_P^4 P10+q u w).
```

At a double root `alpha`, divisibility by `d^2` is equivalent to the cusp plus

```text
w C'
+18 d' tau z(243 lambda_P^4 P10-q u w)=0,
C=q^3+9h tau z^2.
```

Because `h tau` is nonzero on the contact-free double roots:

```text
z=0 <=> q=0.
```

Hence every double root has one of two exact Q16 types:

```text
V  : q=z=0; Q16 imposes no P10 value there.
NV : q,z !=0; Q16 determines P10 uniquely by
     243 lambda_P^4 P10
      =q u w-w C'/(18 d' tau z).
```

Therefore the contact-free branch has only five global Q16 patterns up to relabeling:

```text
S22 : VV, V-NV, NV-NV;
S211: Vss, NVss,
```

where `ss` also carries `tau|q` at the two simple roots.

## Primary open producer: Q15 with the new depth-ten resonance

Depth ten is special because `(25-10)/5=3` is integral: a new homogeneous resonance may appear. The exact depth-five transport must **not** be extrapolated past depth nine without adding this new mode.

Attack the five contact-free Q16 patterns separately:

1. introduce the genuine depth-ten resonance explicitly;
2. impose `tau|q`, every V condition `q=z=0`, and every NV `P10` Hermite value before expansion;
3. compute the first literal Q15 residue and its dependence on the new resonance;
4. determine whether one global resonance scalar can repair all required local conditions;
5. exclude a pattern by an exact compatibility/resultant certificate or reconstruct its exact source-band survivor.

Only after this contact-free system is consumed return to the remaining h-contact classes (`S22` contact degree 1 or 2; `S211` contact degree 1), where the second-Q18 `P11` Hermite value is already available.

## Fallback and branch audit

If the F2 route reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`; its narrow packet is `(u,v,e)=(10,32,53)`, `106<=mu<=116`, with the unique `mu=116` infinity packet `(116,1,117,118)`.

All four R22 worker refs remain strict ancestors of `main`. The R16 controller has only one stale pre-R24 bookkeeping commit and is over one hundred commits behind; its mathematical content was already consumed. No merge is justified.

## Stop list and ranked tactics

Do not repeat broad carrier sweeps, raw `St(75,125)` Groebner calculations, `g=36` decorated source trees, unsupported later-band endpoints, or the false normalization dropping the `w` factor. Keep all resonance modes unless an exact row removes them.

Ranked tactics:

1. **Primary:** derive Q15 on the five contact-free V/NV patterns with the depth-ten resonance included.
2. **Then:** close the remaining h-contact classes with their exact P11 Hermite jets.
3. **Review:** hostile-review notes 03--07 and replay their scoped exact checkers before promoting beyond `AUTHOR-PROOF`.
4. **External dependency:** audit the `(72,108)` certificate chain if internal promotion becomes strategically necessary.
5. **Fallback:** continue the `g=42` packet only after a proved F2 structural dead end.
6. **Constructive symmetry:** explicitly reconstruct every exact survivor.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
