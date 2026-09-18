# JC2 — R26 audited degree-125 frontier
18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract
Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary graph: `docs/proof-graph-r26.yaml`.

## Conditional degree reset
The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. Public 2026 certificate projects exclude both transcribed systems, but the degree conclusion remains conditional on the correctness/exhaustiveness of the GGHV reduction.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

A fresh literature check on 18 September 2026 found no published unconditional JC2 closure beyond this interface. Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. GGHV Theorem 2.20 item (8) gives `m_lambda=6,k0=3`; the selected nonzero root of the quartic `r` has multiplicity exactly two.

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
tuned double-root channel impossible at Q18;
deep double-root channel impossible at Q19;
every double root robust;
P14=r^2 h, deg h<=3;
P13=r s,   deg s<=7;
root partition only [2,2] or [2,1,1].
```

Define

```text
U=3 lambda_P s-h^2,
V=27 lambda_P^2 P12-h^3,
W=V-3hU,
sigma=rad(r).
```

The robust residues force `sigma|U,W`.

## Global Q17/Q16 collapse
Write `r=d^2 tau`, `sigma=d tau`, with `d` the squarefree double-root divisor and `tau` the simple-root divisor. The global packet proves at AUTHOR-PROOF scope

```text
r|W, r|hU, r|U^2.
```

With

```text
A=U^2/r, Y=hU/r, Z=W/r, hA=UY,
X=81 lambda_P^3 P11,
```

Q17 is a quadratic modulo `r`. At a double root with `ord U=1`, Q16 forces `3Y=2Z`. With `a=d/gcd(d,u)` in the preceding normalization, `a|h` and `a|(3Y-2Z)`. The finite classes are `S22: deg a=0,1,2` and `S211: deg a=0,1`.

## `a=1` through Q15
In `a=1`,

```text
U=r u, W=r v,
E=h v-81 lambda_P^3 P11,
R=3 h u-v.
```

Q17 gives `sigma|E`; write `E=d tau z`. The complete Q16 condition is

```text
d^2 tau | Phi,
Phi=9h tau z^2-R^3+d tau z(
      4374 lambda_P^4 P10/w+18uR).
```

Q16 gives `tau|R`. Q15 then forces

```text
sigma | R;
R=d tau rho.
```

The corrected second Q15 Hermite layer gives:

```text
non-contact double root:
    z(alpha)=0, rho(alpha)=0;

h-contact, z(alpha)=0:
    P10(alpha)=0, no second-order obstruction;

h-contact, z(alpha)!=0:
    h'(alpha)^2=4 d'(alpha)^2 tau(alpha)u(alpha),
    P10(alpha) fixed by Q16,
    P9(alpha) fixed by Q15.
```

If `b=d/gcd(d,h)`, then

```text
b|rho,
d b tau | R.
```

## New: Q13 eliminates every contact/nonzero-`z` cell
Exact packet:

```text
research/r26-degree125-frontier/10-f2-a1-q13-contact-nonzero.md
research/r26-degree125-frontier/check_f2_a1_q13_contact_nonzero.py
```

The transported zero-row solution through depth twelve is

```text
B=A^(5/3)
 -eta/(3wr) T^5 A^(4/3)
 +xi/(w^2 r^2) T^10 A.
```

At a contact double root with `z(alpha)=z0!=0`, the established normal form gives the local pole bounds

```text
ord a1>=-1, ord a2>=-2, ord a3>=-3,
ord a4=-5,
ord ai>=-6 for 5<=i<=12.
```

Among all monomials of `[T^12]A^(5/3)`, the unique pole-weight `15` term is `a4^3`, with coefficient `-5/81`; all others have pole weight at most `14`. The eta/xi transport terms are still less singular. Since

```text
Q13=lambda_Q w^2 r^5 [T^12]B,
```

the unique leading Laurent coefficient is

```text
[ q^-5 ] Q13
 =
5 lambda_Q alpha^2 z0^3
/(81^4 lambda_P^12 d'(alpha)^5 tau(alpha)),
```

which is nonzero. Therefore

```text
boxed: z(alpha)!=0 at an h-contact double root is impossible.
```

The Q15 packet already forced `z=0` at every non-contact double root. Hence globally

```text
boxed: d|z,
boxed: r|E.
```

Write `z=d z1`, `E=r z1`. The Q15 `P10` values at both double and simple roots now unify to

```text
boxed:
sigma | (243 lambda_P^4 P10+w h z1).
```

This is the strongest new global lift. It is not yet a contradiction.

## Primary open producer
The live producer is now the **Q13 zero-`z` residual after the full lift `r|E`**.

Exact next action:

1. Substitute `z=d z1`, `E=r z1`, `rho=b rho1` into the complete Q13 numerator.
2. Eliminate `P10` modulo `sigma` with `sigma|(243 lambda_P^4 P10+w h z1)`.
3. Assemble contact and non-contact zero-`z` double roots simultaneously; the contact/nonzero-`z` discriminant branch is dead and must not be carried further.
4. Determine whether `P9` and later literal source bands give a genuine global Artin interpolation or whether Q13 forces a new divisor.
5. Reconstruct any exact survivor. A row-system witness is not a Keller map.
6. Descend to Q12/Q11 only if the Q13 zero-`z` packet is closure-compatible.
7. Then return to `deg a>0` Q16 cells.

Do not replace this by a raw full `St(75,125)` Groebner computation.

## Fallback and branch audit
If F2 reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with narrow packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

Current remote branches are `main`, four stale R22 worker branches, and `worker/r16-c0-terminal-referee-20260916`. The R22 branches are already consumed and far behind `main`; the R16 ahead commit is the stale pre-R24 controller checkpoint. No merge is justified.

## Ranked tactics
1. **Primary:** consume the Q13 zero-`z` residual after `d|z` and `r|E`.
2. **Then:** close `deg a>0` Q16 cells and global native interpolation.
3. **Only then:** continue to deeper F2 rows, identifying and quotienting every legal target/source gauge.
4. **Review:** hostile-review the global Q17/Q16 collapse, Q15 second-Hermite argument, and Q13 pole argument before promotion beyond `AUTHOR-PROOF`.
5. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
6. **Fallback:** use `g=42` only after a proved F2 structural dead end.
7. **Constructive symmetry:** reconstruct every exact survivor; row-system witnesses are not Keller maps.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
