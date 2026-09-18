# R24/R27 packet 07 — multiple-root leakage jet filter

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. Companion checker: `check_multiple_root_leakage_jet_filter.py`.

This packet extends packet 06 from a simple root of the terminal derivative gcd to the first two jet layers at a multiple root. It is deliberately local/terminal: it does **not** prove a native RNS support contradiction. Its value is that the multiple-root branch is no longer an undifferentiated escape.

## 1. Setting

Use the terminal system of packet 06

```text
P(t,W)=A(W)+sum_(j>=1) A_j(W)t^j,
Q(t,W)=B(W)+sum_(j>=1) B_j(W)t^j,
J_(t,W)(P,Q)=kappa t^(Delta-2)/z(t,W),
z(0,W)=alpha != 0,

deg A=r, deg B=s, C(A,B)=C(W),
g=gcd(A',B'), A'=g a, B'=g b, gcd(a,b)=1.
```

After polynomially gauging rows below the first leakage order `m` to zero,

```text
A_m=a h,  B_m=b h,  g does not divide h.
```

Fix a root `omega` of `g`, translate it to zero, and assume the leakage class is supported there. Write

```text
e=ord_0(g)>=1,  k=e+1,
ell=ord_0(h)<e.
```

At least one of `a(0),b(0)` is nonzero. Exchange `P,Q` if necessary and assume `a(0)!=0`. Then

```text
A(W)-A(0)=c W^k+O(W^(k+1)), c!=0.
```

This packet treats exactly `ell=0` and `ell=1`. For a double root (`e=2`) these exhaust every possible nonzero class modulo `g`.

Put

```text
L=Delta-1,  d=Delta-2=L-1.
```

The homogeneous branch of packet 03 gives `m<=L/2`.

## 2. Weighted primitive lemma

Give `W,t` weights

```text
wt(W)=m,  wt(t)=k-ell.
```

The first weighted part of `P-A(0)` is, after rescaling nonzero constants,

```text
ell=0: P0=W^k+t^m,
ell=1: P0=W^k+W t^m.
```

For both `ell=0,1`, `gcd(P0_W,P0_t)=1`. Hence `P0` is not a nontrivial univariate composition. In characteristic zero the polynomial kernel of its Hamiltonian derivation

```text
D0 = P0_t d/dW - P0_W d/dt
```

is `C[P0]`: `D0(F)=0` implies algebraic dependence with `P0`, and the absence of a nontrivial composition makes `P0` the closed generator.

Consequently every lower weighted component of `Q` whose bracket vanishes can be removed by a legal triangular target shear `Q -> Q-F(P)`. Iterating up to the first nonzero Jacobian weight leaves one weighted component `Q*` satisfying

```text
D0 Q* = K t^d,   K!=0.                              (1)
```

This is the local weighted primitive problem. Since the right side is a single monomial, its preimage lies on one finite monomial chain; the chain gives the arithmetic below.

## 3. Zeroth-jet leakage: ell=0

Now

```text
P0=W^k+t^m.
```

To produce the monomial `t^d`, equation (1) must start with

```text
t^(L-m) W.
```

Cancellation of the unwanted partner term forces successively

```text
t^((q-1-j)m) W^(j k+1),  j=0,...,q-1,              (2)
```

and the chain terminates polynomially if and only if

```text
boxed: m | L,   q=L/m >=2.                           (3)
```

Indeed, if `L` is not a multiple of `m`, the last nonnegative `t` exponent leaves a nonzero partner whose required predecessor has negative `t` exponent.

Writing the coefficient of the `j`th monomial in (2) as `c_j`, the cancellation recurrence (after normalizing the two coefficients of `P0`) is

```text
c_0=K/m,
c_(j+1) = k(q-1-j)/((j+1)k+1) * c_j.              (4)
```

Every coefficient is nonzero. Therefore after the lower target shears the first local term of `B` that is not a function of `A` has order

```text
N0=(q-1)k+1.                                         (5)
```

### Collision budget

The germ `A(X)=A(Y)` has `k-1=e` non-diagonal analytic branches through `(0,0)`, with tangents `Y=zeta X`, `zeta^k=1`, `zeta!=1`. Subtracting a polynomial in `A` from `B` does not change `S_B` on `S_A=0`, where

```text
S_A=(A(X)-A(Y))/(X-Y),
S_B=(B(X)-B(Y))/(X-Y).
```

On every non-diagonal branch, the first non-gauge term (5) gives collision order at least `N0`; if `zeta^N0=1`, cancellation only raises the order. Hence

```text
I_(0,0)(S_A,S_B) >= e (N0-1)
                  = e(e+1)(q-1).                    (6)
```

Since `C(A,B)=C(W)`, `S_A,S_B` are coprime. Global Bezout therefore yields

```text
boxed: e(e+1)(q-1) <= (r-1)(s-1).                   (7)
```

For `e=1`, (7) is exactly packet 06.

## 4. First nilpotent leakage jet: ell=1

This case exists only for `e>=2`. Now

```text
P0=W^k+W t^m,  k=e+1.
```

A monomial `t^i W^j` satisfies

```text
D0(t^i W^j)
 = (m j-i) t^(m+i-1) W^j
   - k i t^(i-1) W^(k+j-1).                         (8)
```

The chain producing `t^d` starts at `j=0,i=L-m` and then has

```text
j_n=n e,
i_n=L-(n+1)m.                                       (9)
```

Again polynomial termination forces

```text
boxed: m | L,  q=L/m.                                (10)
```

The coefficient used to cancel the incoming term at stage `n` is proportional to

```text
n k-(q-1).                                           (11)
```

Thus there is a genuine internal resonance obstruction:

```text
boxed: if k | (q-1), no polynomial weighted primitive exists.}  (12)
```

If `k` does not divide `q-1`, the chain reaches `i_(q-1)=0`, and the first non-gauge `B` term has order

```text
N1=e(q-1).                                           (13)
```

As above, each of the `e` non-diagonal `A`-collision branches contributes at least `N1-1`. Therefore

```text
boxed: e( e(q-1)-1 ) <= (r-1)(s-1).                 (14)
```

Equations (10), (12), and (14) are necessary conditions for a first-jet multiple-root leakage survivor.

## 5. Consequences in the strongest even-Delta sector

There `L=Delta-1` is odd, so `q=L/m` is odd. Packets 06-07 now give a finite local list before any native lattice chain is computed.

### (r,s)=(2,3)

Here `deg A'=1`, so every root of `g` is automatically simple. Packet 06 already excludes simple leakage. Therefore

```text
boxed: the (2,3) terminal sector has no ramification leakage at any row.}
```

The remaining problem in that sector is the immersed endpoint after all leakage has been gauged away, not a hidden multiple-root branch.

### (r,s)=(3,4)

Here `(r-1)(s-1)=6` and `e<=2`.

- simple `e=1`: packet 06 allows only `q=3`;
- double root, `ell=0`: (7) gives `6(q-1)<=6`, impossible for `q>=3`;
- double root, `ell=1`: (14) gives `2(2(q-1)-1)<=6`, hence exactly `q=3`.

So the **only** double-root leakage passport is

```text
(e,ell,q)=(2,1,3),                                   (15)
```

and it saturates Bezout.

The same double-root conclusion holds for `(r,s)=(3,5)` except that simple roots also allow the packet-06 quotients permitted by its larger budget.

## 6. Sharp double-root control

The survivor (15) is real terminal geometry, not an artefact. For arbitrary `m>=1`, set

```text
P=W^3+W t^m,
Q= -t^(2m)/(2m) - (3/m)t^m W^2 - (9/(4m))W^4.       (16)
```

A direct calculation gives

```text
J_(t,W)(P,Q)=t^(3m-1).                               (17)
```

Thus `Delta=3m+1`, `q=3`, and at `t=0`

```text
A=W^3, B=-(9/(4m))W^4, C(A,B)=C(W).
```

Moreover

```text
g=gcd(A',B') ~ W^2,
ord_0 h=1,
```

and the divided-difference curves have local intersection multiplicity six, exactly `(r-1)(s-1)` for `(3,4)`.

So no argument using only terminal collision geometry can remove this passport. Literal native RNS support must enter.

## 7. Strategic consequence

The multiple-root branch should no longer be treated as one generic fallback.

1. `e=1` is packet 06.
2. `e=2` is completely split by this packet into `ell=0` and `ell=1`; the `(3,4)` double-root survivor is uniquely `(2,1,3)`.
3. Higher `e` still has deeper nilpotent leakage jets `ell>=2`; those are genuinely open and should be attacked only if the first two jet layers do not already exhaust the relevant degree budget.
4. A uniform native `q=3` chain now has two indispensable sharp controls: the simple-root `(2,5)` packet-04 control and the double-root `(3,4)` control (16). Any proposed support monotone must handle both.

The next highest-value native calculation is therefore the q=3 chain with the ramification jet `(e,ell)` retained as a parameter, starting with `(1,0)` and `(2,1)`. A proof that treats only the simple-root chain is not yet a full q=3 closer.

## 8. Scope

Established here at **AUTHOR-PROOF** scope: the weighted primitive reduction for `ell=0,1`, divisibility `m | (Delta-1)` in those layers, the internal resonance obstruction (12), the Bezout budgets (7),(14), the complete double-root `(3,4)` passport classification, and the sharp control (16)-(17).

Not established: deeper multiple-root jets `ell>=2`, a native support contradiction for q=3, the immersed endpoint, the odd-Delta endpoint resonance, a polynomial inverse, or a Keller counterexample.
