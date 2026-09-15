# R9-03 lemma: every actual H6 pair has a nonzero positive-defect root

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

## Statement

Let an actual complete H6/U1 marked pair be in the spectral chart

```
F=M(u)^m t^(mW)+lower,
G=M(u)^n t^(nW)+lower,
J_(u,t)(F,G)=-h*kappa t^p,
kappa!=0,
```

with

```
M(u)=u^r0 product_i (u^h-lambda_i)^e_i,
W=rho*r0-h*s0>0,
p=rho-h-1,
r0>s0>=0,
```

and at least one nonzero face root `lambda_i`, as in the actual H6 corner data. For a root `alpha` of `M` put

```
E_alpha=ord_alpha M,
Z_alpha=(p+1)E_alpha-W.
```

Then some **nonzero** root `alpha` satisfies `Z_alpha>0`.

Consequently every root-marked state with `Z<=0`, including `Z=0`, has a one-step exact transition to a positive-defect state of the SAME complete marked pair. No division by `Z`, endpoint reversal, deck quotient, or change of the original polynomial image is used.

## Proof

Apply the complete source extraction of R3-H9 Theorem 1 directly to the top row `A=M^m`, with spectral degree `s=mW` and source parameter `T=p+1`. If `Z_M=rad(M)`, the theorem gives a polynomial `R` such that, after dividing its equation by `m`,

```
W Z_M R' + (W Z_M'-(p+1) Z_M M'/M)R = C0,
C0!=0.
```

Set

```
V=Z_M R.
```

Then `V` is polynomial, is divisible by `rad(M)`, and satisfies the undivided equation

```
W V'-(p+1)(M'/M)V=C0.                         (1)
```

Assume for contradiction that `Z_alpha<=0` at every root `alpha` of `M`, i.e.

```
(p+1)E_alpha <= W.                            (2)
```

Define the rational function

```
Psi = V^W / M^(p+1).                           (3)
```

At a root `alpha` of multiplicity `E_alpha`, divisibility by `rad(M)` gives `ord_alpha(V)>=1`; hence

```
ord_alpha(Psi)
  = W ord_alpha(V)-(p+1)E_alpha
 >= W-(p+1)E_alpha
 >= 0.                                         (4)
```

Thus `Psi` has no finite pole.

The actual H6 face contains the toric root `u=0` and at least one nonzero root, so `deg rad(M)>=2`. Since `V` is divisible by `rad(M)`, `N=deg V>=2`. Write `d=deg M`. The coefficient of `u^(N-1)` on the left of (1) is

```
(W N-(p+1)d) lc(V).
```

The right side of (1) is a nonzero constant. Because `N-1>=1`, this leading coefficient must vanish:

```
W N=(p+1)d.                                    (5)
```

Therefore `Psi` also has order zero at infinity. It is regular on `P^1`, hence constant. But division of (1) by `V` gives

```
Psi'/Psi
 = W V'/V-(p+1)M'/M
 = C0/V != 0,                                  (6)
```

contradicting constancy. Hence at least one root has `Z_alpha>0`.

At the toric root `alpha=0`, `E_0=r0` and

```
Z_0=(rho-h)r0-(rho*r0-h*s0)=h(s0-r0)<0.        (7)
```

So every positive-defect root furnished above is nonzero. QED.

## Exact transition and marks

Starting from any selected root with `Z<=0`, choose one positive root `alpha_+` supplied by the lemma and set `delta=u-alpha_+` only for the subsequent local analysis. This is an invertible translation of the coefficient coordinate. Each original marked monomial `u^i t^j` becomes the finite exact expansion `(alpha_++delta)^i t^j`; the original exponent/image inequalities remain attached to the preimage monomial and are therefore neither weakened nor replaced by local regularity.

The source remains exactly `-h*kappa t^p`; `t` is unchanged. U1's opposite-end record `E_-` is the original record and is unchanged. The deck action is not quotiented. No source character is lost.

To include this step in a well-founded global complexity, prepend the binary flag

```
b = 1  for a selected root with Z<=0,
b = 0  after selecting a positive-defect root.
```

The root-switch strictly decreases `b` and is never repeated. Subsequent positive-defect continuation uses its own integer ranking.

## Falsifier

A counterexample to this lemma would have to be an actual H6 complete pair for which every root of `M` satisfies `(p+1)ord(M)<=W`. Equations (1)--(6) show that such a pair would force a nonconstant rational function on `P^1` to be both regular everywhere and have nonzero logarithmic derivative.

## Persistence decision

**FOLLOW THROUGH.** `Z<0` and `Z=0` are now routed without a local-pole argument. Next prove that at the selected `Z>0` root every positive-face edge automatically has `T>0`, including `theta<1` and `theta=1`, so the all-normal source continuation can be reconstructed without the old `b>a` restriction.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
