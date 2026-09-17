# R23 terminal synthesis: Faber guard, corrected residue, and simple-cluster divisibility

17 September 2026. Repository: `itpplasma/jc2`.

**Terminal verdict: OPEN.** The new theorem in Section 4 is **AUTHOR-PROOF** pending independent hostile review. The algebraic controls below were checked by the R23 audit suite (251/251 exact assertions), but finite regressions do not promote the theorem automatically.

This note is the durable integration of the additional R23 audit after the live-branch reconciliation on `main`. It does not reopen the already closed zero-root or split-limit questions.

## 1. Scalar Faber/native-support conclusion: dimension filter, not low-mode erasure

Let

```math
g=u+v,
N=rg,
E=sg,
\widehat P(X,Y)=P(X+Y,Y).
```

For the scalar Faber mode

```math
\Phi_m(P)=\left[\widehat P^{m/N}\right]_{Y\ge 0}\big|_{X=x-y,Y=y},
```

the degree-`m` homogeneous piece before undoing the shear is

```math
L_m(X,Y)=\sum_{j=0}^{m}\binom{um/g}{j}X^jY^{m-j}.
```

After returning to native coordinates, the coefficient of `x^a y^(m-a)` is

```math
(-1)^{m-a}\binom{um/g}{a}\binom{um/g-a-1}{m-a}.
```

Set

```math
d=\gcd(u,v),
h=g/d,
c=s\min(u,v).
```

Then the highest homogeneous piece fits the native `Q` rectangle exactly when

```math
m\le c \quad\text{or}\quad h\mid m.
```

This is universal in the admissible parameters and is not merely the old `g=16` census.

The correct consumer is a filtered dimension bound

```math
\dim(\mathcal F_E(P)\cap\mathcal R)
\le c+1+s d-\lfloor c/h\rfloor,
```

not coefficientwise erasure in a full scalar Faber sum. At homogeneous degree `m`, the actual descending equation is

```math
c_m\,\pi_{\rm out}(L_m)
=-\sum_{j>m}c_j\,\pi_{\rm out}((\Phi_j(P))_m).
```

Lower homogeneous pieces of higher Faber modes can therefore force a nonzero `c_m`.

### Exact support-only countercontrol

For

```math
(u,v,r,s)=(1,15,2,3),
P=x^2y^{30}+a y^{10},
```

direct positive-part extraction gives

```math
\begin{aligned}
\Phi_{48}(P)&=x^3y^{45}+\frac32a xy^{25}
 +\frac38a^2(x^4-5x^3y+10x^2y^2-10xy^3+5y^4),\\
\Phi_4(P)&=-\frac{77}{2048}x^4+\frac{105}{512}x^3y
 -\frac{495}{1024}x^2y^2+\frac{385}{512}xy^3+\frac{1155}{2048}y^4.
\end{aligned}
```

Thus

```math
Q=\Phi_{48}(P)+\frac{768a^2}{77}\Phi_4(P)
```

has literal native `Q`-rectangle support although `c_4\ne0`, `4>c=3`, and `16\nmid4`. This pair is **not Keller**; it refutes only the support-only inference from the associated graded filter to `c_m=0`.

A narrower actual-coordinate vanishing theorem does survive:

```math
s\max(u,v)\le m\le sg,\quad h\nmid m
\quad\Longrightarrow\quad c_m=0.
```

Below that band, keep the inhomogeneous triangular equation instead of erasing the coefficient.

## 2. Correct toric residue and cluster trace

For the primitive `(1,2)` chart

```math
x=t z,\qquad y=t^{-2}z^{-1},
```

one has exactly

```math
x\,dy=-2t^{-2}\,dt-t^{-1}\frac{dz}{z}.
```

If `t=\sigma^2` and

```math
z=\alpha+w\sigma+b\sigma^2+\cdots,
```

then

```math
\operatorname{Res}(x\,dy)
=-\frac{2b}{\alpha}+\frac{w^2}{\alpha^2}.
```

The inherited transverse formula which drops the `z^{-1}` factor is therefore not correct in this toric chart.

For an actual polynomial Keller pair there is a polynomial primitive

```math
dR=Q\,dP+\kappa x\,dy.
```

For example

```math
R(x,y)=\int_0^xQ(s,y)P_x(s,y)\,ds
      +\int_0^yQ(0,t)P_y(0,t)\,dt.
```

Hence every normalized branch of a fibre of `P` has zero residue of `x dy`.

If locally

```math
F(t,z)=C(z)^r+t p_1(z)+O(t^2),
C(\alpha)=0,
C'(\alpha)\ne0,
\alpha\ne0,
```

then the whole local cluster satisfies

```math
\sum_\gamma\operatorname{Res}_\gamma(x\,dy)
=\operatorname{Res}_{z=\alpha}\frac{p_1(z)}{z C(z)^r}\,dz.
```

This identity remains valid on the degenerate stratum `p_1(\alpha)=0` and is the correct replacement for reusing a transverse formula outside its hypotheses.

For `r=2`, writing

```math
C=c_1\zeta+c_2\zeta^2+\cdots,
\qquad
p_1=a_0+a_1\zeta+\cdots,
```

with `\Delta=2c_2a_0-c_1a_1`, zero cluster residue gives

```math
\Delta+\frac{C'(\alpha)}{\alpha}p_1(\alpha)=0.
```

## 3. Repaired `(r,s)=(2,3)` coupled-row theorem

In the `B-A=1` oblique sector, take

```math
p_0=C^2,
q_0=\beta C^3,
```

and regular local rows. Put

```math
D_1=2q_1-3\beta C p_1.
```

The row-1 equation is

```math
C\bigl(\delta C D_1'-(3\delta-1)C'D_1\bigr)=0.
```

After cancellation as a germ, evaluation and differentiated evaluation at a simple nonzero root give

```math
D_1(\alpha)=D_1'(\alpha)=0.
```

The row-2 constant is then

```math
E_2(\alpha)
=\frac{3\beta}{2}(2\delta-1)C'(\alpha)p_1(\alpha)^2.
```

Polynomial regularity forces

```math
p_1(\alpha)=0.
```

The corrected cluster-trace relation then gives

```math
p_1'(\alpha)=0.
```

Thus the previous `(2,3)` double-vanishing conclusion survives, but the proof must retain the allowed `\delta=1` row-1 kernel and use the cluster trace on the zero stratum. The `(2,5)` row remains a negative control: its second-row term is regular and does not force the same vanishing.

## 4. Simple-cluster first-row divisibility for arbitrary `r`

### Theorem (AUTHOR-PROOF; scoped)

Assume the literal RNS hypotheses,

```math
1<r<s,
\gcd(r,s)=1,
v>u>0,
```

and a shared face of primitive normal `(1,2)`. In the toric chart write

```math
\delta=2v-u,
\qquad
t^{r\delta}P(tz,t^{-2}z^{-1})
=C(z)^r+\sum_{j\ge1}p_j(z)t^j.
```

Let `\alpha\ne0` be a simple root of `C`. Consume the independently reviewed split finite-limit theorem and the R23 Chau adapter: the simple cluster consists of exactly `r` source branches, all of index one, with `r` distinct finite target values forming a degree-`r` orbit.

Write those branches as

```math
z_i(t)=\alpha+a_i t+O(t^2).
```

Because

```math
\operatorname{Res}_{\gamma_i}(x\,dy)=-\frac{a_i}{\alpha}
```

and the polynomial primitive forces every individual residue to vanish, every `a_i=0`. Thus the local Weierstrass factorization has

```math
F(t,z)=V(t,z)\prod_{i=1}^r(z-z_i(t)),
\qquad
V(0,\alpha)\ne0,
\qquad
z_i(t)-\alpha=O(t^2).
```

Removing one factor of `z-\alpha` costs at least two powers of `t`. Consequently

```math
\operatorname{ord}_{z=\alpha}p_j
\ge \max\{0,r-\lfloor j/2\rfloor\},
\qquad 1\le j<2r.
```

In particular

```math
\boxed{\operatorname{ord}_{z=\alpha}p_1\ge r.}
```

The fibre parameter enters at order `r\delta`; since `v>u>0`, `\delta\ge3`, so it is absent throughout the displayed range.

### Native support consequence

A row-1 native monomial has

```math
(i,j)=(ru-1-2\ell,rv-1-\ell),
\qquad
0\le\ell\le L=\left\lfloor\frac{ru-1}{2}\right\rfloor.
```

Hence

```math
p_1(z)=z^{r(u-v)-L}R_1(z),
\qquad \deg R_1\le L.
```

For a maximal-span face write `d=\lfloor u/2\rfloor` and

```math
C(z)=z^{u-v-d}F_d(z),
\qquad
\deg F_d=d,
\qquad F_d(0)\ne0.
```

If `F_d` is squarefree, the local theorem at all its roots gives `F_d^r\mid R_1`. Therefore:

- if `u` is even, `L=rd-1<rd`, so **`p_1=0` identically**;
- if `u` is odd, with `k=\lfloor(r-1)/2\rfloor`, then
  ```math
  p_1=C^r z^{-k}T(z),\qquad \deg T\le k.
  ```

At `r=2` this reduces to `p_1=\lambda C^2`.

**Boundary:** repeated roots, the zero root, shorter faces, and other primitive slopes are not covered by the strongest global consequence. This does not imply later rows vanish, that `P` is a power, or that a formal root correction is a legal polynomial descent.

## 5. Target monodromy is still the first unsupported implication

For `\mu=1`, write

```math
M_p(T)=\prod_{i=1}^r(T-q_i(p)).
```

The Chau parametrization already implies

```math
M_p(T)=T^r+b_1(p)T^{r-1}+\cdots+b_r(p),
\qquad b_k(p)\in\mathbb C[p],
```

with

```math
\deg b_k\le\left\lfloor\frac{ks}{r}\right\rfloor.
```

These facts alone do not exclude the Kummer polynomial

```math
T^r-\beta^r p^s.
```

There is also a simultaneous-polynomial zero-Jacobian control. For even `u=2d`, `v>u`, and distinct nonzero `\alpha_j`, set

```math
H_E=y^{v-d}\prod_{j=1}^{d}(x^2y-\alpha_j),
\qquad
P=H_E^r,
\qquad
Q=\beta H_E^s.
```

It has literal rectangles, a maximal squarefree `(1,2)` face, scalar Faber form, `p_1=0`, and a degree-`r` Kummer target orbit, but `J(P,Q)=0`. Thus support, scalarity, the new first-row divisibility, and target monodromy remain mutually compatible until the nonzero-Jacobian equations are used.

The first unsupported implication is therefore still

```math
\text{complete native polynomial support}
+\text{scalar Faber equations}
+\text{first-row divisibility}
+J(P,Q)=\kappa\ne0
\Longrightarrow
[\mathbb C(p,q_i):\mathbb C(p)]<r
```

or an equivalent legal strictly decreasing polynomial move.

## 6. Next minimal calculation

Do not attack target eliminant polynomiality again; it is already available and Kummer-compatible. Do not infer low Faber coordinate erasure from the associated graded filter.

The next useful calculation is the **first inhomogeneous coupled row after the new `p_1` restriction**, carried out simultaneously with the scalar/native-support equations. In the maximal squarefree even-`u` `(1,2)` sector, substitute `p_1=0` into the exact all-row RNS recurrence and ask whether the first surviving row:

1. forces another native row to vanish to a strictly increased order;
2. kills a branch-distinguishing scalar Faber mode;
3. forces a proper subfield for a target value; or
4. produces a legal polynomial subtraction with a strictly decreasing invariant.

If none occurs, use the resulting equations to construct the exact polynomial survivor rather than accumulating equivalent necessary identities.

For Faber evaluation on split branches, expand each mode as a Laurent series first:

```math
\Phi_m(P)|_{\gamma_i}=\sum_\nu a_{i,\nu,m}(p)\sigma^\nu.
```

Impose cancellation of every negative exponent in the complete scalar sum and use

```math
q_i(p)=\sum_m c_m a_{i,0,m}(p).
```

Do not interchange limit and scalar sum unless individual mode regularity has been proved.