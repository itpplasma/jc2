# R24/R27 packet 05 — one-step difference identity and conditional resonance trap

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. Companion checker: `check_degenerate_cusp_resonance_trap.py`.

Packet 04 shows that literal native support does not exclude the first degenerate-cusp leakage class. This packet extracts the next useful invariant from that failure. It is a local deformation statement inside the exact terminal row system, valid at arbitrary row index; it is not a fixed-degree enumeration.

## 1. Difference of two terminal jets

Use the R24 terminal system

```text
D_k = sum_{i+j=k+1} i (A_i B_j' - B_i A_j').
```

Let `n>=2`. Let two jets agree through rows `<n` and first differ at row `n` by

```text
(delta A_n, delta B_n)=(X,Y).
```

Writing

```text
L(X,Y)=X B'-Y A',
```

the first two changed Jacobian rows are exactly

```text
delta D_(n-1) = n L(X,Y),                              (1)

delta D_n = A_1 Y'-B_1 X'
            + n(X B_1'-Y A_1')
            + (n+1)L(delta A_(n+1),delta B_(n+1)).     (2)
```

The last term in (2) is the only freedom from the next row. Modulo `g=gcd(A',B')` it vanishes identically.

## 2. Normalize one simple degenerate critical point

Let `omega` be a simple root of `g` and suppose the first row leaks there:

```text
A'=g a, B'=g b,
A_1=h a, B_1=h b,
h(omega)!=0.
```

The homogeneous self-interaction condition from packet 03 gives

```text
Wr(a,b)(omega)=0.
```

At least one of `a(omega),b(omega)` is nonzero. After a constant invertible linear target change we may assume

```text
a(omega)!=0,  b(omega)=0.
```

The Wronskian condition then gives

```text
b'(omega)=0.                                           (3)
```

This target change preserves `g` up to a unit, the leakage scalar `h`, and the nonvanishing statements below.

## 3. Resonance-trap lemma

Assume a solved prefix has a row-`n-1` defect `R(W)` which a first change at row `n` is meant to cancel:

```text
n L(X,Y) = -R.                                         (4)
```

Suppose

```text
ord_omega R >= 2,
rho := ((R/g)')(omega) != 0.                           (5)
```

Because `g` has a simple zero, (4) divided by `g` is

```text
n(Xb-Ya)=-R/g.
```

Evaluate at `omega`. By (3) and `(R/g)(omega)=0`,

```text
Y(omega)=0.
```

Differentiate and evaluate once more. Again using (3),

```text
Y'(omega)=rho/(n a(omega)).                            (6)
```

Now reduce (2) modulo `g`, i.e. evaluate at the simple root. Since

```text
B_1(omega)=B_1'(omega)=Y(omega)=0,
A_1(omega)=h(omega)a(omega),
```

all terms except the first disappear and (6) gives

```text
boxed:
delta D_n(omega)=h(omega) rho/n != 0.                 (7)
```

But every row-`n+1` correction contributes `(n+1)L`, which is divisible by `g` and therefore vanishes at `omega`. Thus it cannot cancel (7).

**Corrected lemma (total obstruction).** Formula (7) is the CHANGE in the next row, not its total residual. Put `E_j=D_j-D_j^(Keller)`. After repairing `R=E_(n-1)`, the actual next cokernel class is `Theta_n(omega)=E_n(omega)+h(omega)*((R/g)'(omega))/n`. Only `Theta_n(omega)!=0` obstructs later correction with the lower prefix fixed. The derivative summand alone is insufficient. An exact literal-native falsifier is recorded in packet 06: the old next residual is `-2`, the forced change is `+2`, and both rows are solved. The original conclusion remains valid under the additional premise `E_n(omega)=0`; in particular its packet-04 row-11 application survives.

This is the first post-leakage obstruction that is not a weight-only row identity: it is a *difference invariant* depending on the actual instance through `h(omega)` and `((R/g)')(omega)`.

## 4. Exact application to packet 04

For the literal native control of packet 04, after the allowed correction

```text
Q -> Q+(2/7)x^7,
```

the terminal defect first occurs at

```text
D_10-D_10^(Keller)=-21 W^2.
```

Here

```text
g=W,
omega=0,
h(0)=c,
n=11,
rho=(( -21 W^2/W )')|_(W=0)=-21.
```

The lemma predicts that any row-11 correction which cancels `D_10` creates the unavoidable next class

```text
boxed:
delta D_11(0)=-21 c/11.                              (8)
```

The native row-11 direction is visible explicitly:

```text
x^9 y-x^7 = t^11 W (1+O(t^4)).
```

Adding

```text
lambda(x^9y-x^7)
```

to `Q` changes the row-10 defect to

```text
-(21+22 lambda)W^2.
```

The unique cancellation is `lambda=-21/22`; at the next row its constant defect is exactly

```text
2 c lambda=-21c/11,
```

as (8) predicts. Since `im L` is divisible by `W`, no row-12 correction can remove it.

Thus packet 04's prefix is not merely non-Keller: **once its rows through 10 are fixed, it admits no higher-row repair to a Keller jet.** The obstruction is the cokernel transport (7), not absence of a native monomial.

## 5. What remains open

This does not yet exclude every leakage jet. A different literal native prefix can change the first post-endpoint defect before condition (5) is reached. The universal task is now sharply stated:

> Starting from the actual RNS/native rows, prove that every nonzero leakage class eventually produces a defect `R` with `((R/g)')(omega)!=0` at some simple root of `g`, or construct an infinite compatible chain that avoids this derivative class.

That is a uniform resonance-propagation question. It is preferable to another support-only divisibility claim: packet 04 already falsifies the latter, while (7) survives that control and gives the exact obstruction one row later.

For multiple roots of `g`, replace evaluation by the corresponding class in `C[W]/(g)` and its `g`-adic filtration; no such extension is claimed here.