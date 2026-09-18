# R27-A — first orbit-resolved residue is the terminal leakage detector

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**.

This packet performs the first genuinely orbit-resolved calculation requested by
`PLAN.md` in the strongest simple-root terminal chart.  It uses the R24 terminal
coordinates rather than summing the `r` target poles first.

The outcome is a route merger.  At the first branchwise-visible trace power,
the residue is either the canonical push-forward differential on the Chau
normalization, or (in the even-`u` sector) it is exactly the derivative of the
R24 ramification-leakage quotient `h_1/g`.  Thus the first orbit-resolved R27
layer does **not** create an independent obstruction in the polynomially tangent
case; its only noncanonical information is precisely the already-isolated R24
leakage mechanism.

## 1. Terminal chart and an exact branchwise trace formula

Work in the R24 simple-root sector with primitive signed normal `(1,2)`.  Put

```text
Delta = 2v-u >= 3,
z = z_*(t) + t^Delta W,
P(t,W) = A(W) + A_1(W)t + A_2(W)t^2 + ...,
Q(t,W) = B(W) + B_1(W)t + B_2(W)t^2 + ... .
```

The reviewed terminal normalization gives

```text
deg A=r,  deg B=s,  C(A,B)=C(W),
```

and R24 gives the exact transformed Keller equation

```text
J_(t,W)(P,Q) = kappa t^(Delta-2)/z.                (1)
```

Fix a generic fibre value `P=p`, and let `W_i(t,p)` be one normalized branch,
with

```text
A(w_i)=p,   W_i(0,p)=w_i.
```

Because `P_W(w_i,0)=A'(w_i)` is nonzero generically, differentiation along the
fibre gives

```text
W_i' = -P_t/P_W,

dQ/dt = Q_t + Q_W W_i'
      = - J_(t,W)(P,Q)/P_W.
```

Using `y=t^-2 z^-1`, (1) therefore yields the **exact branchwise identity**

```text
boxed:
y^ell dQ
 = -kappa t^(Delta-2-2ell)
   dt/(z^(ell+1) P_W)                              (2)
```

on `P=p`.  Hence

```text
boxed:
c_(ell,i) := Res_(gamma_i)(y^ell dQ)
 = -kappa [t^(2ell-Delta+1)]
   ( z^(-ell-1) P_W^(-1) )|_(P=p).                (3)
```

A negative coefficient index means zero.  Formula (3) keeps the target pole
label `b_i=B(w_i)` and therefore does not suffer the all-cluster cancellation
of packet 07.

The first branchwise-visible power is

```text
ell_0 = ceil((Delta-1)/2).                        (4)
```

## 2. Odd `Delta`: the first layer is canonical

If `Delta` is odd, write `Delta=2h+1`.  Then `ell_0=h` and the coefficient
index in (3) is zero.  Since `z(0,W)=alpha`,

```text
boxed:
c_(ell_0,i)
 = -kappa alpha^(-ell_0-1)/A'(w_i).               (5)
```

Thus the complete degree-`r` target-orbit contribution is

```text
boxed:
R_odd(p,D)
 = -kappa alpha^(-ell_0-1)
   sum_(A(w)=p) 1/(A'(w)(D-B(w))).                 (6)
```

This is the ordinary push-forward of the rational differential
`dW/(D-B(W))` along `A`.  It is target-geometric data, not a new native
support restriction.

In particular, on the exact Kummer control

```text
A=W^r,  B=beta W^s,  gcd(r,s)=1,
```

let `n_0` be the unique integer `0<=n_0<r` with

```text
s n_0 == -1  (mod r),
```

and put

```text
q_0=(s n_0-r+1)/r.
```

Then direct reduction modulo `W^r-p` gives

```text
boxed:
sum_(w^r=p) 1/(r w^(r-1)(D-beta w^s))
 = beta^n_0 p^q_0 D^(r-n_0-1)
   /(D^r-beta^r p^s).                              (7)
```

So the first odd-`Delta` orbit layer is realized exactly by the standing
Kummer target geometry.  It cannot be a universal contradiction by itself.

## 3. Even `Delta`: the first layer is exactly `h_1/g`

Now assume the strongest R24 sector `u` even.  Then `Delta` is even and
`ell_0=Delta/2`.  The simple-cluster first-row theorem gives `p_1=0`, hence the
common prefix has

```text
z_*(t)=alpha+O(t^2).                              (8)
```

The coefficient index in (3) is one.  Along `P=p`,

```text
W_i'(0)=-A_1(w_i)/A'(w_i),
```

and therefore

```text
(d/dt P_W)|_(t=0,P=p)
 = A_1' - A_1 A''/A'.                             (9)
```

Using (8) in (3) gives

```text
boxed:
c_(ell_0,i)
 = kappa alpha^(-ell_0-1)
   (A_1'A'-A_1A'')/(A')^3  evaluated at w_i.       (10)
```

Now consume only the first R24 transverse row.  Write

```text
g=gcd(A',B'),  A'=g a,  B'=g b,  gcd(a,b)=1.
```

The equation `D_0=0` is

```text
A_1B'-B_1A'=0,
```

so there is a polynomial `h_1` with

```text
A_1=a h_1,   B_1=b h_1.                           (11)
```

Substituting (11) into (10) yields the exact cancellation

```text
A_1'A'-A_1A'' = a^2(g h_1'-h_1 g'),
```

and hence

```text
boxed:
c_(ell_0,i)
 = kappa alpha^(-ell_0-1)
   ((h_1/g)'(w_i))/A'(w_i).                       (12)
```

This is the promised bridge: the first orbit-resolved trace coefficient is
literally the derivative of the R24 leakage quotient.

## 4. Polynomially tangent versus leakage

R24 proves that the first terminal row is removable by a polynomial tangent
reparametrization exactly when

```text
g | h_1.                                          (13)
```

The terminal scaling also gives

```text
deg A_1 <= r,  deg B_1 <= s.                     (14)
```

Indeed a factor `W^m` in the coefficient of `t^1` after
`z=z_*(t)+t^Delta W` costs at least `m Delta`; after division by the leading
`t^(r Delta)` (respectively `t^(s Delta)`), one must have `m<=r`
(respectively `m<=s`).

Since `deg a=r-1-deg g`, (11) and (14) imply

```text
deg h_1 <= deg g + 1.                            (15)
```

Therefore if (13) holds,

```text
k_1:=h_1/g
```

is affine.  Equation (12) reduces to

```text
boxed:
c_(ell_0,i)
 = lambda kappa alpha^(-ell_0-1)/A'(w_i),         (16)
```

where `lambda=k_1'` is a constant (possibly zero).  The whole orbit is again
a scalar multiple of the canonical push-forward (6), and the Kummer formula
(7) shows exact compatibility.

If `g` does **not** divide `h_1`, then (12) is noncanonical and the same datum
is exactly the first R24 ramification leakage.  No separate first-layer R27
obstruction exists: the two routes meet at the quotient `h_1/g`.

## 5. Relation to packet 07

For the even-`u` sector, packet 07's cluster-summed simple coefficient vanishes
at the earlier unlabelled layers by the global residue theorem.  Equation
(12) explains what survives before summing the target poles: the weights are
values of one rational function on the `r` roots of `A(W)=p`.

In the tangent case (16),

```text
sum_(A(w)=p) 1/A'(w)=0                           (17)
```

for `r>=2`, so the leading numerator coefficient cancels exactly as packet 07
predicts, while the pole-resolved rational function (6) is generally nonzero.
Thus there is no conflict between the raw-fibre cancellation and the present
orbit-resolved calculation.

## 6. Strategic consequence

The first `mu=1` orbit-resolved layer is now classified.

```text
odd Delta:
    canonical push-forward; Kummer-compatible.

even Delta, g|h_1:
    scalar canonical push-forward; Kummer-compatible.

even Delta, g not|h_1:
    exactly the R24 first-leakage quotient derivative.
```

Therefore the next high-value calculation is **not** another free trace
coefficient.  It is to decide the leakage branch using simultaneous original
polynomiality:

1. test whether the rational weight `(h_1/g)'` can occur on a polynomial
   nonproper component without creating a forbidden pole/degree pattern in
   the orbit numerator;
2. if the first row is tangent, repeat the calculation at the first possible
   leakage order `m`, retaining the Jacobian of the polynomial tangent
   normalization rather than silently dividing by `g`;
3. if all lower rows are tangent, R24 already forces `g=1`, and the trace lane
   should move to the immersed-node/target-collision data rather than redoing
   the tangent rows.

A proof that original native support forces `g|h_m` for every pre-endpoint row
would simultaneously close `R24_FIRST_LEAKAGE_DIVISIBILITY` and remove the
only noncanonical first-layer R27 mechanism.

## 7. Scope

Established here at AUTHOR-PROOF scope:

```text
branchwise residue formula (3),
canonical odd-Delta first orbit (5)-(7),
even-Delta leakage identity (12),
canonical reduction (16) when g|h_1.
```

Not established:

- `g|h_1` or `g|h_m` from native support;
- exclusion of the leakage rational weight;
- exclusion of the immersed terminal normalization;
- a polynomial inverse or a Keller counterexample.
