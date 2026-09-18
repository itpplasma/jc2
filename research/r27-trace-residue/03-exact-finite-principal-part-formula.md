# R27-A — exact finite principal-part coefficients on an RNS branch

18 September 2026. **OPEN — controller derivation awaiting independent review.** Terminal verdict: **JC2 OPEN**.

Packet 02 bounded the finite-target pole order of `Tr(y^k)`. This packet removes the remaining local black box: every principal-part coefficient is an explicit coefficient of the branch expansion of `Q-b`, and the simple-pole coefficient is an explicit `p`-derivative of one coefficient of the Puiseux branch `X`.

This is the correct object to orbit-sum. It also shows exactly where the R17 residue mechanism reappears and where genuinely new post-face information can enter.

## 1. Exact principal-part formula

Fix one normalized finite-target puncture from R22. Write

```text
tau=sigma^e,
y=sigma^(-eB),
Q=b(p)+u(sigma,p),
ord_sigma u = E>=1.
```

For `k>=1`, the finite-puncture term in the trace bridge is

```text
-T_res(gamma)
 := -Res_gamma( y^k dQ/(Q-d) ).
```

Since

```text
1/(Q-d)
 = -sum_(h>=1) u^(h-1)/(d-b)^h,
```

we have

```text
-Res_gamma(y^k dQ/(Q-d))
 = sum_(h>=1) A_(k,h)/(d-b)^h,                (1)
```

where

```text
A_(k,h)=Res_gamma(y^k u^(h-1) dQ).            (2)
```

Now use exactness of

```text
d(y^k u^h)
 = u^h d(y^k) + h y^k u^(h-1) dQ.
```

The residue of an exact differential vanishes. Since

```text
d(y^k)=-k e B sigma^(-k e B-1) d sigma,
```

we obtain

```text
boxed:
A_(k,h)
 = (k e B/h) [sigma^(k e B)] u(sigma,p)^h.    (3)
```

Because `ord u=E`, formula `(3)` vanishes identically for `hE>k eB`. Thus `(1)` is a finite sum with

```text
1 <= h <= floor(k eB/E),                      (4)
```

recovering packet 02's pole bound, now coefficient by coefficient.

No genericity beyond the normalized finite-target branch is used in `(3)`.

## 2. When the pole-order bound is automatically sharp

If

```text
hE=k eB                                      (5)
```

for an integer `h>=1`, write

```text
u=q_E sigma^E + higher,  q_E!=0.
```

Then the top coefficient in `(3)` has only one contribution:

```text
A_(k,h)
 = (k eB/h) q_E^h
 = E q_E^h != 0.                              (6)
```

Hence whenever `E | k eB`, the local pole order is **exactly**

```text
k eB/E.                                      (7)
```

For one branch, the least power for which this divisibility forces a nonzero top pole is

```text
k_gamma = E/gcd(E,eB).                        (8)
```

This is a local detection statement only. Different source punctures mapping to the same target value may still cancel after their principal parts are added, so `(8)` is not promoted to a global trace detector.

## 3. Keller/R22 identity converts `Q` coefficients to branch derivatives

R22 gives the exact chart formula

```text
dQ/dsigma
 = -kappa e B sigma^[eA-1-e(n-B(d-1))]/Phi_X.
```

The literal parameter term in the branch equation gives

```text
Phi_X partial_p X = tau^delta=sigma^(e delta),
delta=Bd-n.
```

Substituting and cancelling `delta` yields the simpler exact identity

```text
boxed:
partial_sigma Q
 = -kappa e B sigma^[e(A-B)-1] partial_p X.   (9)
```

Write

```text
X(sigma,p)=sum_(m>=0) X_m(p) sigma^m,
u(sigma,p)=sum_(n>=E) q_n(p) sigma^n.
```

Comparing coefficients in `(9)` gives, for every `n>=1`,

```text
boxed:
q_n(p)
 = -(kappa e B/n)
   partial_p X_(n-e(A-B))(p),                 (10)
```

with the convention that absent/negative-index `X_m` are zero.

Thus every trace principal-part coefficient `(3)` is a polynomial expression in `p`-derivatives of finitely many Puiseux coefficients of `X`.

## 4. The simple-pole coefficient is one explicit derivative

Taking `h=1` in `(3)` and then `(10)` at `n=k eB` gives

```text
A_(k,1)
 = k eB q_(k eB)
 = -kappa eB
   partial_p X_[e((k+1)B-A)](p).              (11)
```

Therefore

```text
boxed:
[(d-b)^(-1)](-Res_gamma(y^k dQ/(Q-d)))
 = -kappa eB partial_p X_[e((k+1)B-A)](p).    (12)
```

This is the first orbit-summed scalar to compute. It visibly contains `kappa` and it is instance-varying: unlike the packet-02 envelope, it depends on the actual post-face branch coefficient `X_[e((k+1)B-A)]`.

Equation `(12)` is also the clean interface with `R17_RESIDUE_METHOD_BOUNDARY`. R17's off-slope obstruction names a later coefficient of the same branch expansion; R27-A is new only if the complete target-orbit sum of `(12)`, or one of the higher coefficients `(3)`, contains information not already equivalent to that R17 scalar.

## 5. Orbit-summed target

Let one Chau-compatible target orbit over generic `p` have values

```text
b_1(p),...,b_ell(p),  ell=m r.
```

For the corresponding source punctures, the simple-pole part of the trace contribution is

```text
S_k(p,d)
 = -kappa * sum_i
     e_i B_i partial_p X^i_[e_i((k+1)B_i-A_i)](p)
       /(d-b_i(p)),                            (13)
```

with punctures kept distinct if several lie over the same target branch.

The exact next mathematical question is now no longer "compute a trace". It is:

```text
Does the Galois-symmetric sum (13) reduce to the already-known
R17 branch residue data, or does it contain a genuinely new symmetric
function of the post-face coefficients?
```

If it is old data, R27-A reaches its planned kill condition. If it is new, its pole at the unique point at infinity of the Chau component can be compared with the `(m r,m s)` parameterization.

Higher poles, when needed, are given without further geometry by `(3)` and `(10)`.

## 6. Scope and controls

What is established here, pending independent review:

```text
A_(k,h)=(k eB/h)[sigma^(k eB)](Q-b)^h,
E | k eB => exact local pole order k eB/E,
Q_sigma=-kappa eB sigma^[e(A-B)-1] X_p,
A_(k,1)=-kappa eB partial_p X_[e((k+1)B-A)].
```

The formulas preserve separate punctures and therefore do not make the forbidden inference that aggregate residues replace individual missing places.

What is not established:

- noncancellation of `(13)` over a target orbit;
- incompatibility with Chau's component degrees;
- a universal RNS exclusion;
- JC2.
