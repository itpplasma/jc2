# R24/R27 packet 08 — deep multiple-root leakage jets are impossible

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. Companion scoped checker: `check_deep_leakage_jet_exclusion.py`.

This packet closes the part of packet 07 that was left as “deeper nilpotent leakage jets `ell>=2`”. The closure is local/terminal, not a native RNS support contradiction. The point is that the weighted Hamiltonian used in packet 07 has no extra polynomial first integrals even when its two partial derivatives have a common power of `W`; once that kernel issue is repaired, every deep jet is killed by a visible `W`-divisibility obstruction.

## 1. Setting

Use packet 07 verbatim. After polynomially gauging all rows below the first leakage order `m` to zero, fix a root of the terminal derivative gcd and translate it to `W=0`. Write

```text
e=ord_0(g)>=1,
k=e+1,
ell=ord_0(h),
0<=ell<e,
```

and, after exchanging `P,Q` if necessary, assume `a(0)!=0`. The first weighted part of `P-A(0)` is therefore, after nonzero rescaling,

```text
P0(W,t)=W^k+W^ell t^m.                               (1)
```

Give `W,t` the packet-07 weights

```text
wt(W)=m,
wt(t)=k-ell.
```

Put `L=Delta-1`, so the first nonzero Keller term is a nonzero scalar multiple of `t^(L-1)`.

Packet 07 proved the weighted primitive reduction for `ell=0,1` by observing that `gcd(P0_W,P0_t)=1`. For `ell>=2` that gcd is not one, so one has to check that no extra polynomial kernel appears before using the same reduction. That is the only missing point.

## 2. The binomial `P0` is indecomposable for every leakage jet

The partial derivatives are

```text
P0_t = m W^ell t^(m-1),
P0_W = k W^(k-1) + ell W^(ell-1)t^m.
```

Hence

```text
gcd(P0_W,P0_t)=1                    if ell=0,
gcd(P0_W,P0_t)=W^(ell-1)            if ell>=1,          (2)
```

up to a nonzero scalar.

Suppose, for contradiction, that

```text
P0=R(H),   deg R>=2,
```

with `R in C[T]` and `H in C[W,t]`. Then `R'(H)` divides both partial derivatives, hence divides the gcd in (2).

- If `ell=0`, the gcd is a unit, impossible because `R'(H)` is nonconstant.
- If `ell>=1`, every divisor of `W^(ell-1)` is `c W^a`, so

  ```text
  R'(H)=c W^a.
  ```

  Differentiate with respect to `t`:

  ```text
  R''(H) H_t=0.
  ```

  Since `deg R>=2`, the polynomial `R''` is nonzero (constant when `deg R=2`), hence `R''(H)` is nonzero in the domain `C[W,t]`. Therefore `H_t=0`, so `H` and then `R(H)` depend only on `W`, contradicting the term `W^ell t^m` in (1).

Thus

```text
boxed: P0 is not a nontrivial univariate composition for every 0<=ell<e.  (3)
```

Use the same polynomial-centralizer lemma already consumed in packet 07: if the Hamiltonian derivation

```text
D0=P0_t d/dW-P0_W d/dt
```

kills a polynomial `F`, then `J(P0,F)=0`, so `P0,F` have a common polynomial right component; (3) forces that component to be `P0` itself. Therefore

```text
boxed: ker(D0 on C[W,t])=C[P0] for every leakage jet ell.}       (4)
```

This is exactly the kernel statement needed by the packet-07 weighted elimination. Every lower weighted `Q` component with zero bracket is a polynomial in `P0` and is removed by the corresponding legal triangular target shear `Q -> Q-F(P)`. Consequently, at the first nonzero weighted Jacobian level one again obtains

```text
D0 Q* = K t^(L-1),   K!=0.                            (5)
```

No new non-gauge kernel mode appears when `ell>=2`.

## 3. Every deep jet has an unavoidable `W` factor

For a monomial `t^i W^j`, direct differentiation gives

```text
D0(t^i W^j)
 = (m j-ell i) t^(m+i-1) W^(ell+j-1)
   - k i t^(i-1) W^(k+j-1).                          (6)
```

If `ell>=2`, then every term on the right of (6) is divisible by `W^(ell-1)`. Hence

```text
D0(C[W,t]) subset W^(ell-1) C[W,t].                   (7)
```

But the right side of (5), `K t^(L-1)`, is not divisible by `W`. Therefore (5) has no polynomial solution for any `ell>=2`.

Thus the local leakage class at any multiple root satisfies

```text
boxed: ell in {0,1}.                                  (8)
```

This removes all deeper nilpotent leakage jets, at arbitrary multiplicity `e`.

## 4. Packet 07 is now exhaustive

Combining (8) with packet 07, every possible first leakage at a root of multiplicity `e` is on exactly one of two passports.

### Zeroth jet `ell=0`

```text
m | L,
q=L/m>=2,
e(e+1)(q-1) <= (r-1)(s-1).                       (9)
```

### First jet `ell=1`

Necessarily `e>=2`, and

```text
m | L,
q=L/m>=2,
e+1 does not divide q-1,
e( e(q-1)-1 ) <= (r-1)(s-1).                         (10)
```

There is no third jet family.

In the strongest even-`Delta` sector, `L` and hence every surviving quotient `q` are odd. For the primary `q=3` resonance the exhaustive local filters reduce to

```text
ell=0:  2 e(e+1) <= (r-1)(s-1),
ell=1:  e>=2 and e(2e-1) <= (r-1)(s-1).              (11)
```

The internal resonance condition in (10) is automatic for `q=3, e>=2`, because `e+1>=3` cannot divide `2`.

Thus the native `q=3` calculation no longer needs an unbounded nilpotent-jet parameter. It has only two local templates: the zeroth jet and the first jet.

## 5. Sharp zeroth-jet control at every multiplicity

The zeroth-jet collision budget in (9) is not improvable from terminal geometry alone. For arbitrary

```text
e>=1,
k=e+1,
m>=1,
q>=2,
```

set

```text
P=W^k+t^m,
Q=(1/m) int_0^W (P-X^k)^(q-1) dX.                   (12)
```

After substituting `P=W^k+t^m`, `Q` is a polynomial in `(t,W)`. At fixed `P`,

```text
(dQ/dW)|_P=(1/m)(P-W^k)^(q-1)=t^(m(q-1))/m,
```

and therefore

```text
J_(t,W)(P,Q)=t^(mq-1).                               (13)
```

At `t=0`,

```text
A=W^k,
deg B=(q-1)k+1,
C(A,B)=C(W)
```

because `gcd(k,(q-1)k+1)=1`. The local divided-difference intersection is

```text
e(e+1)(q-1)=(r-1)(s-1),                             (14)
```

with `r=k`, `s=(q-1)k+1`. Hence (9) is sharp for every multiplicity `e`, just as packet 06 was sharp at `e=1`.

This family is a terminal control, not an original-plane Keller counterexample.

## 6. Strategic consequence

The multiple-root branch is no longer an open tower of deeper jets. The complete local first-leakage alternatives are (9) and (10). Therefore the primary R27-A native-support attack can parameterize `q=3` only by

```text
(e,ell) with ell=0 or 1,
```

subject to (11), and can use the simple `(e,ell)=(1,0)` packet-04 control and the double-root `(2,1)` packet-07 control as mandatory sharp tests. Any proposed native support monotone that introduces separate `ell>=2` cases is solving a branch that cannot occur.

The remaining gap is genuinely native: prove that the literal RNS lattice chain for every surviving `q=3` passport reaches a missing incoming mode, or construct an indefinitely compatible native family. After that, treat `q=5` under the same two-jet classification. Odd-`Delta` endpoint resonance remains separate.

## 7. Scope

Established here at **AUTHOR-PROOF** scope: indecomposability (3), the all-jet polynomial kernel (4), exclusion of every `ell>=2` first leakage jet (8), exhaustiveness of packet 07's two passports, and the sharp zeroth-jet family (12)-(14).

The companion checker is finite exact corroboration of the derivative/gcd formulas, kernel behavior in representative deep-jet cells, the image divisibility, and the sharp zeroth-jet controls. It is not an independent review of the universal quantifiers.

Not established: the native `q=3` missing-mode theorem, exclusion of the surviving `ell=0,1` passports, the immersed endpoint after leakage is absent, the odd-`Delta` endpoint resonance, a polynomial inverse, or a Keller counterexample.
