# R27-A — local trace freedom and exact Kummer orbit control

18 September 2026. **AUTHOR-PROOF / EXACT NEGATIVE CONTROLS.** Terminal verdict: **JC2 OPEN**.

Packets 01--03 derive the trace/residue bridge and the exact branch coefficients. This packet tests the next proposed implication: can the first orbit-summed coefficient be forced by the Liouville residue and the `(mr,ms)` degree of a nonproper component alone?

The answer is **no**. Two exact controls isolate the missing input. Locally, the Keller 2-form identity plus `Res(x dy)=0` leaves the simple-pole trace coefficient arbitrary. Globally, the rational Kummer control has a complete Chau-compatible `(r,s)` orbit whose simple-pole orbit sum has the expected polynomial numerator. Therefore any successful R27-A continuation must use information absent from both controls: simultaneous original-plane polynomiality / native support (or an equivalent global source condition).

## 1. Exact local symplectic freedom for `A<B`

Fix integers `0<A<B`, `kappa!=0`, a local parameter `sigma`, and an along-branch parameter `p`. Let

```text
X(p,sigma)=alpha + sum_{m>B-A} c_m(p) sigma^m,
x=sigma^A X(p,sigma),
y=sigma^(-B),
P=p.
```

The coefficient of `sigma^(B-A)` in `X` is zero, so

```text
Res_sigma(x dy)=0.                              (1)
```

Choose an arbitrary algebraic/rational function `b(p)` and define

```text
Q=b(p)
  - kappa B sum_{m>B-A}
      c_m'(p)/(m+A-B) sigma^(m+A-B).            (2)
```

Every exponent in `(2)` is positive, hence `Q` has finite limit `b(p)` at `sigma=0`. Direct differentiation gives

```text
Q_sigma=-kappa B sigma^(A-B-1) X_p.            (3)
```

But

```text
dx ^ dy
 = -B sigma^(A-B-1) X_p dp ^ d sigma,
```

so `(2)` satisfies the exact local Keller identity

```text
dP ^ dQ = kappa dx ^ dy.                       (4)
```

This is not a global polynomial map; it is a local Laurent/formal control. Its purpose is to test which conclusions really follow from the local Keller identity and the Liouville residue.

Packet 03 gives for the simple pole of the `y^k` trace contribution

```text
A_(k,1)
 = -kappa B partial_p X_((k+1)B-A).            (5)
```

The coefficient `c_((k+1)B-A)(p)` is completely free in `(1)`--`(4)`. Thus, even after imposing

```text
Keller 2-form identity + finite target limit + Res(x dy)=0,
```

the first trace coefficient can be prescribed arbitrarily (up to being a `p`-derivative).

**Consequence.** The R27-A simple-pole coefficient is not determined by the R17 Liouville scalar at the local level. Any proof that reduces the orbit sum to R17 must use additional global/native information.

## 2. Exact global Kummer orbit sum

Use the rational bracket-one control from R22. For coprime `1<r<s`, `alpha!=0`, put

```text
w=y(xy-alpha),
P=w^r,
Q=w^s-(kappa/r) y^(-r)(xy-alpha)^(1-r).
```

Then `J(P,Q)=kappa` exactly. On an escaping branch with

```text
w=xi,  xi^r=p,  sigma=1/y,
```

one has

```text
x=alpha sigma + xi sigma^2,
y=sigma^(-1),
Q=xi^s-(kappa/r) xi^(1-r) sigma.               (6)
```

Hence

```text
b=xi^s,
a=-(kappa/r) xi^(1-r),
Q-b=a sigma,
```

and the packet-03 formula says the entire `y^k` finite principal part on this branch is just

```text
a^k/(d-b)^k.                                   (7)
```

For `k=1`, let `u` be the inverse of `s mod r`, chosen with `1<=u<=r-1`, and let

```text
s u + r v = 1.
```

Since `xi= b^u p^v` and `xi^(1-r)=xi/p`, the branch residue coefficient is

```text
a=-(kappa/r) p^(v-1) b^u.                     (8)
```

The target values are the `r` roots of

```text
G_p(d)=d^r-p^s.
```

Using

```text
sum_(b^r=p^s) b^u/(d-b)
 = r p^s d^(u-1)/(d^r-p^s),                   (9)
```

we obtain the complete orbit-summed simple-pole contribution

```text
boxed:
S_1(p,d)
 = -kappa p^(s+v-1) d^(u-1)/(d^r-p^s).        (10)
```

Moreover

```text
t:=s+v-1
  =[s(r-u)-r+1]/r >= 1,                       (11)
```

so the numerator in `(10)` is an honest polynomial in `p,d`.

Thus a full Chau-compatible orbit of degree `(r,s)` can carry a perfectly regular symmetric trace numerator. Orbit summation and the `(r,s)` target degree alone do not contradict the trace bridge.

This control is deliberately **not** a plane Keller counterexample: the source pair has poles, and in the displayed chart

```text
Res(x dy)=-alpha !=0,
```

so it also violates the polynomial-Keller Liouville invariant. That is exactly why sections 1 and 2 are complementary controls rather than one combined countermodel.

## 3. What the two controls prove strategically

The first proposed R27-A orbit comparison has now been calibrated on both sides:

1. local Keller + Liouville-zero does **not** determine the simple-pole trace coefficient;
2. global `(r,s)` target-orbit geometry does **not** make the symmetric simple-pole coefficient impossible.

Therefore a universal contradiction cannot come from either datum separately, or from a coefficient count that sees only those data. The load-bearing missing input is the simultaneous original-source polynomial realization that ties the local coefficients `c_m(p)` to native RNS support across the whole orbit.

In particular, the next useful object is not another unrestricted local Laurent coefficient. It is the descended orbit numerator

```text
H_k(p,d)/G(p,d)^h
```

computed from an **actual native polynomial RNS packet**, with a source-support/degree bound on `H_k` that fails for at least one of the two controls above.

## 4. Exact next target

For the first visible `k` of packet 02:

1. form the complete orbit numerator `H_k(p,d)` using packet 03;
2. express the needed `X_m(p)` coefficients through the literal native rows of `P`, not merely through the local branch equation;
3. derive a support or `p`-degree bound on `H_k` from original-plane polynomiality;
4. compare that bound with the Chau component equation.

If no such native bound exists, R27-A should be retired and R27-B promoted, because the local trace machinery has then reached its exact structural boundary.

## 5. Scope

Established here:

```text
local Keller + finite Q + Res(x dy)=0
  does not constrain A_(k,1) beyond a p-derivative;

rational Kummer orbit q^r=p^s
  gives S_1=-kappa p^(s+v-1)d^(u-1)/(d^r-p^s),
  with s+v-1>=1.
```

Not established:

- a native support bound for the actual RNS orbit numerator;
- noncancellation among several distinct dicritical source places over the same target component;
- an RNS exclusion;
- JC2.
