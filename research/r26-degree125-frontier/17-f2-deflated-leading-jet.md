# R26 — the deflated depth-28 system keeps a common-power leading jet

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

Note 16 showed that at every double root of `r` the first nonzero Keller row deflates exactly from depth 36 to depth 28. This note identifies the leading first-Hermite jet of that deflated system. It is again a `(3,5)` common-power pair. The consequence is strategic but sharp: at a **non-contact** double root the new leading common factor is a unit, so the principal depth-28 transport operator has no local pole/residue obstruction there. Any non-contact endpoint contradiction must therefore use the already-coupled lower Hermite forcing, not merely the homogeneous endpoint operator. Contact roots remain a separate singular endpoint cell.

## 1. Leading `p` tail modulo `r`

In the surviving `a=1` class,

```text
U=3 lambda_P s-h^2=r u,
W=V-3hU=r v,
V=27 lambda_P^2 P12-h^3.
```

Therefore

```text
s=(h^2+r u)/(3 lambda_P),
P12=(h^3+r(v+3hu))/(27 lambda_P^2).
```

The depth-three raw coefficient is

```text
p3=w^3 P12.
```

Define

```text
chi = w h/(3 lambda_P).
```

Then exactly

```text
boxed:
p3 = lambda_P chi^3 + r * Ap
```

for a polynomial `Ap`.

## 2. Leading `q` tail modulo `r`

Through depth five the transported normalized series is

```text
B=A^(5/3)-eta/(3 w r) T^5 A^(4/3)+O(T^6).
```

The normalized first coefficients in `a=1` are

```text
a1=h/(lambda_P r),
a2=(h^2+r u)/(3 lambda_P^2 r^2),
a3=(h^3+r T3)/(27 lambda_P^3 r^3),
```

where `T3` is regular; `a4,a5` have at worst `r^-3` poles. Exact coefficient extraction gives

```text
r^5 [T^5] A^(5/3)
 = h^5/(3^5 lambda_P^5) + r * Aq,
```

with `Aq` regular after multiplication by the literal `w^5` factor. The depth-five resonance contributes

```text
-eta lambda_Q w^4 r^4/3,
```

which is also divisible by `r`. Consequently the raw depth-five coefficient satisfies

```text
boxed:
q5 = lambda_Q chi^5 + r * Bq
```

for a polynomial `Bq`.

Because every root of `d` is a double root of `r=d^2 tau`, both `r` and `r'` vanish there. Thus for every root `alpha` of `d`, the value **and first derivative** of the deflated leading pair agree with the common-power jet:

```text
p3(alpha)  =(lambda_P chi^3)(alpha),
p3'(alpha) =(lambda_P chi^3)'(alpha),
q5(alpha)  =(lambda_Q chi^5)(alpha),
q5'(alpha) =(lambda_Q chi^5)'(alpha).
```

## 3. Exact ratio identity for the shifted `(12,20)` operator

For the tails of note 16,

```text
pbar=sum_a p_(a+3)t^a,
qbar=sum_b q_(b+5)t^b,
```

put

```text
Lbar=log(qbar^3/pbar^5).
```

The shifted numerator

```text
Fbar
 =-12 pbar qbar_w+20 pbar_w qbar
  +t(pbar_t qbar_w-pbar_w qbar_t)
```

has the exact scalar form

```text
boxed:
Fbar
 =pbar qbar [
    -4 Lbar_w
    +(t/3)((log pbar)_t Lbar_w-(log pbar)_w Lbar_t)
  ].
```

Thus the deflation changes the zero-order coefficient in the ratio transport from `5` to `4` while preserving the same `(3,5)` target/source ratio.

At a non-contact double root `alpha`, one has `h(alpha)!=0`, hence

```text
chi(alpha)!=0
```

because `alpha!=0`. After lower shifted ratio-defect contributions are moved to the known side, the new depth-`m` coefficient enters through the principal operator

```text
Dm(ell)=4 chi ell' + m chi' ell.
```

At the nonzero endpoint `m=28`,

```text
boxed:
D28(ell)
 =4 chi ell'+28 chi' ell
 =4 chi^(-6) (chi^7 ell)'.
```

The homogeneous kernel is `ell=constant*chi^-7`.

## 4. What this rules out

At a non-contact double root, `chi` is a unit. Therefore neither `chi^-7` nor the divergence form above has a local pole there. A proposed contradiction of the form

```text
"the depth-28 endpoint is resonant, therefore a logarithm/pole is forced"
```

is invalid on the non-contact cell unless it also proves that the **full lower-defect forcing** has a nonzero local residue which cannot be cancelled by the divided Hermite constraints from rows `E33,E34,E35`.

This is a useful negative result: the principal endpoint operator alone cannot close the non-contact double roots.

The contact cell `h(alpha)=0` is different. There `chi(alpha)=0`, the logarithmic ratio chart degenerates, and the endpoint must be handled in raw Hermite coordinates rather than by division through `chi`.

## 5. Updated sharp blocker

The first genuinely discriminating endpoint calculation is now finite and local:

```text
non-contact root:
    quotient rows E33,E34,E35 by their exact double-root orders,
    insert those forced one-jets into Ebar28(alpha)=-kappa,
    test whether the remaining native late-band one-jet is free;

contact root:
    keep raw pbar,qbar Hermite jets without dividing by h or chi,
    and perform the same endpoint test directly.
```

A surviving free one-jet gives an exact endpoint-compatible control and kills this local mechanism. A forced value inconsistent with `-kappa` is the first genuine nonzero Keller obstruction in the R26 route.

The adjacent checker verifies the two common-power congruences, the shifted logarithmic identity, and the divergence form of `D28`.

JC2 remains **OPEN**.
