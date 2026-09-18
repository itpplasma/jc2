# R27-A — exact trace-pole bound on an RNS split cluster

18 September 2026. **OPEN — controller derivation awaiting independent review.** Terminal verdict: **JC2 OPEN**.

This packet feeds the independently passed R22 split-cluster theorem into the trace/residue bridge of packet 01. It produces the first exact RNS consequence of R27-A.

The result is deliberately modest but sharp: at a finite-target puncture above a nonzero repeated first-face root, `x^k` contributes no finite target pole at all, while the pole order contributed by `y^k` is bounded by

```text
floor(k*u/(v-u))
```

in the R22 orientation `v>u`. The chart parameters, source ramification index, face multiplicity and parameter-sensitivity order all disappear from the final bound.

This is not yet a contradiction. Because the final number is weight-determined, the uniformity filter forbids treating it as a terminal closer. Its value is that it identifies exactly which trace powers can first see the target-monodromy survivor and how many principal-part coefficients Step 2 must actually compute.

## 1. Consume only the reviewed R22 data

Use the notation of `research/r22-split-cluster/01-branchwise-finite-limit.md`. In the orientation `v>u`, a normalized subbranch over a nonzero root `alpha` of the shared face is

```text
tau = sigma^e,
x   = tau^A X = sigma^(e A) X(sigma),
y   = tau^(-B) = sigma^(-e B),
X(0)=alpha != 0,
```

with `A,B,e>0`. If the chosen face root has multiplicity `mu`, put

```text
delta = r(Bv-Au) > 0,
q = ord_tau(partial X/partial p).
```

The independently passed R22 theorem gives

```text
ord_sigma(dQ/dsigma)=e(q+A-B)-1,              (1)
q >= delta/(r mu) = (Bv-Au)/mu,               (2)
1 <= mu <= u < v.                             (3)
```

It also proves that `Q` has a finite limit `b=b_gamma(p)` on every such subbranch.

Since the branch is nonconstant in `Q`, `(1)` integrates in characteristic zero to

```text
E := ord_sigma(Q-b)=e(q+A-B) >= 1.             (4)
```

No identification of source ramification `e` with target orbit degree is made.

## 2. Feed the branch into the trace/residue bridge

Packet 01 proves the following local fact. If at a finite-target puncture

```text
ord_sigma(Q-b)=E
```

and a polynomial `f` has pole order `M` there, then

```text
ord_(d=b) Res_gamma(f dQ/(Q-d)) <= floor(M/E). (5)
```

Here `ord_(d=b)` means pole order in the target variable `d`.

### 2.1 The `x^k` traces are invisible at this puncture

Because `alpha!=0`,

```text
x^k=sigma^(k e A) X(sigma)^k
```

is holomorphic and in fact vanishes at the puncture. Thus its pole order is `M=0`, and `(5)` gives

```text
boxed:
Res_gamma(x^k dQ/(Q-d)) = 0                  (6)
```

for every `k>=1`.

So this RNS infinity chart can only be detected by coordinate powers carrying a pole there, namely `y^k` (or mixed polynomials with a sufficiently large `y` part).

### 2.2 Exact `y^k` pole bound

For `f=y^k`,

```text
M=k e B.
```

Equations `(4)`--`(5)` give the exact branchwise bound

```text
ord_(d=b) Res_gamma(y^k dQ/(Q-d))
 <= floor(k B/(q+A-B)).                       (7)
```

Using `(2)`,

```text
q+A-B
 >= (Bv-Au)/mu + A-B.                         (8)
```

The right side is decreasing as a function of `mu` because `Bv-Au>0`. By `(3)` its minimum occurs at `mu=u`, where

```text
(Bv-Au)/u + A-B = B(v-u)/u.                  (9)
```

Therefore

```text
boxed:
ord_(d=b) Res_gamma(y^k dQ/(Q-d))
 <= floor(k*u/(v-u)).                         (10)
```

This bound is independent of `A,B,e,mu,q,r,s`.

The sharper pre-uniform version `(7)` should be retained in any actual coefficient computation; `(10)` is the worst-case envelope over all R22 split clusters in this orientation.

## 3. Immediate visibility threshold

If

```text
k*u < v-u,
```

then the right side of `(10)` is zero, hence

```text
boxed:
Res_gamma(y^k dQ/(Q-d))=0.                   (11)
```

Thus the first coordinate-power trace that can possibly see this finite escape satisfies

```text
k >= ceil((v-u)/u).                           (12)
```

For example, when `v>2u`, `Tr(y)` is automatically blind to every finite-target split branch in this chart. One must pass to a higher power before the trace bridge contains any local principal part.

This does **not** say that every nonproper component of the global map is invisible below `(12)`: the other infinity chart and any other punctures must be treated separately. It is a local theorem for the R22 cluster under discussion.

## 4. Combine with target monodromy without conflating degrees

R22 note 02 proves that a finite target limit can have orbit degree

```text
ell=[C(p,b):C(p)]=m r,  1<=m<=mu.             (13)
```

This `ell` is the degree of the first target coordinate on the corresponding component of `A_F`; it is not the source ramification index `e` in `(4)`.

For generic `p=c`, an orbit of degree `ell` supplies `ell` conjugate finite values of `b`. Each one has local pole order bounded by `(7)`, hence by `(10)`. Consequently the finite trace contribution associated to that orbit is a rational function of `d` whose denominator, after taking a common denominator over the conjugates, has total `d`-degree at most

```text
ell * floor(k*u/(v-u))
 = m r * floor(k*u/(v-u)).                    (14)
```

Equation `(14)` is only a complexity bound. It is fully compatible with the rational Kummer control `q^r=p^s`, so it supplies no exclusion by itself.

## 5. What Step 2 has become

The finite trace detector from packet 01 says that a nonfinite generically finite map of degree `N` must have a finite pole in at least one of

```text
Tr(x^k), Tr(y^k), 1<=k<=N.
```

On the present RNS chart, `(6)` removes all `x^k`, while `(10)` says exactly how many Laurent coefficients of each `y^k` branch can matter. Therefore the next computation should **not** expand an arbitrary trace. It should:

1. start at the first visible power `k=ceil((v-u)/u)`;
2. use the full R22 branch expansion to compute the first nonzero coefficient in

   ```text
   Res_gamma(y^k dQ/(Q-d));
   ```

3. sum it over a complete Chau-compatible orbit of size `m r`;
4. decide whether the resulting symmetric coefficient is determined by the old face/Liouville data or depends on genuinely free post-face coefficients.

The decision criterion is now exact:

- if every such coefficient reduces to the already-known R17 residue constraints, R27-A has hit its advertised kill condition and must be retired;
- if a new coefficient survives and its `p`-dependence is incompatible with the `(m r,m s)` polynomial parametrization of `A_F`, that is a new universal restriction;
- if it survives compatibly, its free-coefficient count is the quantity to compare with `(14)`.

## 6. Scope

Established here, pending independent review:

```text
R22 split cluster + trace bridge
=> x^k finite-escape residue = 0,
=> pole_order_d(y^k contribution) <= floor(k B/(q+A-B)),
=> pole_order_d(y^k contribution) <= floor(k u/(v-u)).
```

Not established:

- cancellation or noncancellation over a full target orbit;
- any contradiction with Chau's component theorem;
- any all-RNS exclusion;
- JC2.
