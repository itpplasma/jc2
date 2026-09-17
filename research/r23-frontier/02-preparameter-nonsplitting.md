# R23 pre-parameter nonsplitting and common-root prefix

17 September 2026. Terminal verdict: **OPEN**.

This note sharpens the next frontier after `01-terminal-synthesis-and-divisibility.md`. The local nonsplitting lemma below is **AUTHOR-PROOF** pending hostile review. The row identities are exact symbolic algebra and are covered by `check_preparameter_prefix.py`; they do not prove the Newton-factor field-degree argument or JC2.

Literature discipline: this mechanism should **not** be advertised as novel. Chau, arXiv:0710.5212, develops associated Newton-Puiseux sequences for dicritical series and tracks the degree ratios through nonsingular prefixes. The repository did not previously index that arXiv identifier in the checked corpus. The useful new task here is an RNS/native-support adapter, not rediscovery of Newton-Puiseux prefix machinery.

## 1. Exact toric recurrence

In the primitive `(1,2)` chart

```math
x=t z,\qquad y=t^{-2}z^{-1},\qquad \delta=2v-u>0,
```

write

```math
P=t^{-r\delta}p(t,z),\qquad
Q=t^{-s\delta}q(t,z),
```

with

```math
p(t,z)=\sum_{i\ge0}p_i(z)t^i,\qquad
q(t,z)=\sum_{j\ge0}q_j(z)t^j,
```

and

```math
p_0=C^r,\qquad q_0=\beta C^s.
```

Since

```math
\det\frac{\partial(x,y)}{\partial(t,z)}=t^{-2}z^{-1},
```

the coefficient form of `J(P,Q)=\kappa` is

```math
E_k:=\sum_{i+j=k}
\Big((r\delta-i)p_iq_j'-(s\delta-j)p_i'q_j\Big).
```

Let

```math
K=(r+s)\delta-1.
```

Then

```math
E_k=0\quad(k<K),\qquad E_K=-\frac{\kappa}{z}.
```

This is the exact place where the nonzero Jacobian endpoint enters in this chart.

## 2. The first low rows after `p_1=0` reconstruct a common root

Consume the strongest even-`u`, maximal-span squarefree consequence from the preceding packet:

```math
p_1=0.
```

Because `v>u>0`, in this `(1,2)` chart one has `\delta=2v-u\ge3`.

### Row 1

The first homogeneous row is

```math
\delta Cq_1'-(s\delta-1)C'q_1=0.
```

At a simple root of `C`, a nonzero regular solution would have integral order

```math
s-\frac1\delta,
```

which is impossible. Hence

```math
q_1=0.
```

### Row 2

Define

```math
D_2=rq_2-s\beta C^{s-r}p_2.
```

The exact row-2 identity is

```math
E_2=C^{r-1}\Big(\delta C D_2'-(s\delta-2)C'D_2\Big).
```

Since `\delta\ge3`, a nonzero regular homogeneous solution would have order `s-2/\delta`, again nonintegral. Therefore

```math
D_2=0,
```

so

```math
\boxed{q_2=\frac{s}{r}\beta C^{s-r}p_2.}
```

This is exactly the second-order coefficient relation obtained by expanding a common approximate root `A` in

```math
p=A^r,\qquad q=\beta A^s.
```

### Row 4 is not a new obstruction

The simple-cluster theorem gives locally

```math
p_2=C^{r-1}h.
```

At row 4 the nonlinear `(2,2)` interaction is

```math
F_{22}=
\frac{s\beta(s-r)}{r}C^{s-r-1}p_2
\Big((r\delta-2)C'p_2-\delta C p_2'\Big).
```

For

```math
D_4=rq_4-s\beta C^{s-r}p_4,
```

the common-root particular solution

```math
\boxed{
D_4^{\rm part}
=\frac{\beta s(s-r)}{2r}C^{s-2}h^2
}
```

satisfies identically

```math
C^{r-1}\Big(\delta C(D_4^{\rm part})'
-(s\delta-4)C'D_4^{\rm part}\Big)+F_{22}=0.
```

Thus raw row 4 does **not** force `p_2=0`. It reconstructs the quadratic binomial correction of a common root. A homogeneous resonance may additionally occur when `\delta|4`; similarly row 3 has a resonance at `\delta=3`.

**Strategic consequence:** marching through low homogeneous rows without separating common-root corrections from branch-splitting data is likely to reproduce formal power identities rather than shrink the survivor.

## 3. Pre-parameter nonsplitting lemma

### Lemma (AUTHOR-PROOF; local and scoped)

Assume:

1. the simple nonzero face root `\alpha` has multiplicity `\mu=1`;
2. the reviewed Chau adapter applies, so the cluster contains exactly `r` index-one source branches;
3. every target limit `q_i(p)` belongs to the single degree-`r` target orbit:
   ```math
   [\mathbb C(p,q_i):\mathbb C(p)]=r;
   ```
4. the local fibre equation is
   ```math
   F_p(t,z)=C(z)^r+\sum_{j\ge1}p_j(z)t^j-p\,t^{r\delta}=0,
   ```
   with `C'(\alpha)\ne0`.

Then the `r` source roots cannot split into two proper Newton-Puiseux subclusters at any root order `\nu<\delta`.

Equivalently, after ordering the index-one branches,

```math
z_i(t,p)=z_*(t)+O(t^\delta),\qquad i=1,\dots,r,
```

where

```math
z_*(t)=\alpha+a_1t+\cdots+a_{\delta-1}t^{\delta-1},
\qquad a_j\in\mathbb C.
```

### Proof

Suppose the first genuine split occurs at root order `\nu<\delta`. Translate by the common prefix preceding that order. The initial factor is a unit times `Z^r`. At weight `\nu`, the source term `-p t^{r\delta}` has strictly larger weighted order than the terms producing the split, because

```math
r\nu<r\delta.
```

Therefore the characteristic polynomial `\Psi(W)` governing that first split is independent of `p` and has coefficients in `\mathbb C`.

A genuine split means `\Psi` has at least two distinct roots. Since `\mathbb C` is algebraically closed, the roots separate into nonempty proper groups. Newton-Hensel factorization then factors the local degree-`r` cluster polynomial over `\mathbb C(p)((t))` into factors of degrees

```math
k_1,\dots,k_m<r,\qquad \sum k_j=r.
```

A source branch lying in a degree-`k_j` factor has coefficient/residue field over `\mathbb C(p)` of degree at most `k_j`. Its finite target limit lies in that residue field, hence

```math
[\mathbb C(p,q_i):\mathbb C(p)]\le k_j<r,
```

contradicting the reviewed degree-`r` target orbit. Thus no split can occur before order `\delta`. Before the parameter appears, every successive characteristic root is a complex constant, giving the stated common prefix. `\square`

### Boundary

This is a local field-degree argument. It does **not** say that the common toric recentering is a legal polynomial source automorphism. It does not cover repeated roots or prove a global approximate root in `\mathbb C[x,y]`.

## 4. Terminal Newton pair at the parameter scale

The lemma says the first possible degree-`r` splitting is exactly when the fibre parameter can enter. Set

```math
z=z_*(t)+t^\delta W.
```

The leading finite map at `t=0` has the form

```math
P=A(W)+O(t),\qquad Q=B(W)+O(t),
```

where the source equation is `A(W)=p`. In the surviving simple-root model the target normalization has

```math
\deg A=r,\qquad \deg B=s,\qquad
\mathbb C(A,B)=\mathbb C(W).
```

The transformed coordinate determinant is

```math
\det\frac{\partial(x,y)}{\partial(t,W)}
=\frac{t^{\delta-2}}{z}.
```

Hence the exact Keller condition becomes

```math
J_{t,W}(P,Q)=\frac{\kappa}{z}t^{\delta-2}.
```

This identifies the next useful endpoint calculation. All coefficients of `t^0,\dots,t^{\delta-3}` in the transverse wedge must vanish; after quotienting the corresponding tangent reparametrizations, the coefficient of `t^{\delta-2}` should yield a polynomial Bezout-type transverse relation involving `A'(W)` and `B'(W)`.

A bare Bezout relation can at most force an immersed normalization (`gcd(A',B')=1`); it does not by itself exclude nodal self-intersections. Any terminal use must therefore combine the transverse equation with native RNS degree/support data or another global polynomial restriction.

## 5. Revised next target

The next producer is **not** raw row 4. It is:

```text
PRE-PARAMETER NONSPLITTING
        +
GLOBAL NATIVE COMMON-ROOT PREFIX
        +
TERMINAL NEWTON TRANSVERSE EQUATION.
```

Concretely:

1. map the local common prefix to Chau's associated Newton-Puiseux sequence and identify exactly what is already prior art;
2. prove that the common coefficients through order `delta-1` assemble, under literal native RNS support, into a polynomial/Laurent approximate-root object with a sharply bounded allowed support;
3. derive the terminal pair `A(W),B(W)` and the first nonzero transverse Keller equation at order `t^(delta-2)`;
4. intersect its polynomial solutions with the native-support/Faber restrictions;
5. succeed only if this lowers the target field degree, forces a legal polynomial descent, or yields an actual polynomial Keller survivor.

If the transverse equation merely says `gcd(A',B')=1`, that is a useful classification step but not terminal closure.