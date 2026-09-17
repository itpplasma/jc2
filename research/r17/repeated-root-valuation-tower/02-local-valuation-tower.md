# Local repeated-root valuations and the constant-row multiplicity classifier

Status: `PROVED-HERE` unless otherwise marked.

Retain the notation of `01-native-kth-row-recurrence.md` and put

\[
N=ru,\qquad M=su,\qquad K=N+M-1,
\]

with `a` monic and nonconstant. The preconstant corrected rows satisfy

\[
uaT_k'-(M-k)a'T_k=0\qquad(1\le k<K), \tag{1}
\]

and the constant row gives, for

\[
W=a^rT_K,\qquad c=\kappa/r\ne0,
\]

\[
\boxed{uaW'-a'W=ca.} \tag{2}
\]

The point of this note is that (2), unlike the homogeneous rows, contains the nonzero Keller constant and has a sharp repeated-root consequence.

## 1. The constant-row W is automatically polynomial

A priori `T_K` and `W` lie in `C(y)`. Equation (2) removes every finite pole of `W`.

At a point where `a` is a unit, suppose `W=Cz^{-n}+...`, `n>=1`. Then `uaW'` has a unique term of valuation `-n-1`; the term `a'W` has valuation at least `-n`, while `ca` is regular. Contradiction.

At a root of `a`, write

\[
a=z^mA(z),\quad A(0)\ne0,
\]

and suppose again `W=Cz^{-n}+...`, `n>=1`. The two left terms of smallest valuation combine to

\[
-(un+m)A(0)C\,z^{m-n-1},
\]

whose coefficient is nonzero. The right side has valuation `m`. Contradiction.

Thus `W` has no finite poles. Since it is rational,

\[
\boxed{W\in\mathbf C[y].} \tag{3}
\]

No division by `a`, `a'`, or `W` was used before separating the corresponding strata.

## 2. Exact multiplicity at a root of a

Fix a root `alpha` and use `z=y-alpha`:

\[
a=z^mA(z),\qquad W=z^tB(z),\qquad A(0)B(0)\ne0. \tag{4}
\]

The leading term on the left of (2) is

\[
(ut-m)A(0)B(0)z^{m+t-1}. \tag{5}
\]

If `t=0`, (5) has order `m-1`, impossible against `ca` of order `m`.

If `t>=2` and `ut!=m`, the left order is `m+t-1>m`, again impossible. If `t>=2` and `ut=m`, the displayed leading term cancels and the order rises further, still impossible.

Hence `t=1`. If now `m=u`, the leading term cancels; writing `a=z^uA`, `W=zB` gives explicitly

\[
uaW'-a'W=z^{u+1}(uAB'-A'B), \tag{6}
\]

of order strictly larger than `u`, while `ca` has exact order `u`. Therefore `m=u` is impossible.

We obtain the sharp local theorem

\[
\boxed{
\operatorname{ord}_\alpha W=1,
\qquad
m\ne u,
\qquad
W'(\alpha)=\frac{c}{u-m}.
} \tag{7}
\]

This is `PROVED-HERE`.

### Immediate consequence for the known hostile stratum

The current RNS negative control has

\[
u=2,\qquad a=(y^2+1)^2.
\]

Every root of `a` has multiplicity `m=2=u`. Equation (7) therefore excludes extension of that three-row control to an actual full Keller RNS solution.

This is a genuine all-depth obstruction: it uses the actual nonzero constant Jacobian row, not a finite prefix search. The earlier control remains valid as a `NEGATIVE-CONTROL` against claims based only on the first three rows.

## 3. Every zero of W is simple

Let `gamma` be a zero of `W` at which `a(gamma)!=0`. If the zero had order `t>=2`, the left side of (2) would vanish at `gamma`, while `ca(gamma)!=0`. Hence it is simple. At such an extra zero,

\[
W'(\gamma)=c/u. \tag{8}
\]

Together with (7), **every zero of W is simple**.

For every zero `gamma` of W define

\[
m_\gamma=\operatorname{ord}_\gamma(a),
\]

where `m_gamma=0` is allowed for an extra W-zero. Equations (7)-(8) combine into

\[
\boxed{
m_\gamma=u-\frac{c}{W'(\gamma)}\in\mathbf Z_{\ge0},
\qquad m_\gamma\ne u.
} \tag{9}
\]

The positive `m_gamma` are exactly the roots of `a` with their multiplicities.

## 4. Global classification of the constant-row equation

Away from zeros of `aW`, equation (2) may be written

\[
\frac{a'}a=u\frac{W'}W-\frac cW. \tag{10}
\]

Because W is square-free, the partial fraction expansion of the right side has at a zero `gamma` the residue

\[
u-\frac{c}{W'(\gamma)}=m_\gamma. \tag{11}
\]

There is no polynomial part. Therefore, after imposing monicity of `a`,

\[
\boxed{
a(y)=\prod_{W(\gamma)=0}(y-\gamma)^{m_\gamma},} \tag{12}
\]

with zero exponents omitted. Conversely, any square-free polynomial W for which all numbers in (9) are nonnegative integers produces by (12) a monic polynomial `a` satisfying (2). Thus (9)-(12) are an exact classification of the single-edge constant-row equation.

This classification is useful because it shows both what has been proved and what has **not** been proved: repeated roots are restricted, but they are not eliminated.

## 5. Moment identities for the multiplicities

Let `d=deg W` and let its distinct zeros be `gamma_1,...,gamma_d`. For `d>=2`, Lagrange interpolation gives

\[
\sum_{i=1}^d\frac{\gamma_i^j}{W'(\gamma_i)}=0,
\qquad 0\le j\le d-2. \tag{13}
\]

Using (9),

\[
\boxed{
\sum_{i=1}^d \gamma_i^j\,(u-m_i)=0,
\qquad 0\le j\le d-2.
} \tag{14}
\]

In particular

\[
\sum_i m_i=ud. \tag{15}
\]

Since the left side is `deg a=v`, every solution with `deg W>=2` satisfies

\[
\boxed{v=u\,\deg W.} \tag{16}
\]

For `deg W=1`, direct leading-coefficient comparison replaces (16).

These moment equations are exact finite global constraints on the repeated-root multiplicities and positions. They may be valuable when coupled to the exchanged y-edge, but they alone do not imply square-freeness.

## 6. Exact repeated-root survivor of the constant row

The repeated-root obstruction does not disappear completely at the constant row. Take

\[
u=2,\qquad a=y(y-1)^3,
\qquad W=-c\,y(y-1). \tag{17}
\]

Direct substitution gives

\[
2aW'-a'W=ca. \tag{18}
\]

The multiplicities are `1` and `3`, neither equal to `u=2`, and (15) reads `1+3=2*2`.

More generally, for the one-root local model `a=z^m` with `m!=u`,

\[
W=\frac{c}{u-m}z \tag{19}
\]

solves (2) exactly.

These are `NEGATIVE-CONTROL`s against the stronger claim that the constant row by itself excludes all repeated roots. They are not Keller pairs and do not satisfy the second edge or the complete native finite-support system.

## 7. Consequences for valuation growth

For a preconstant nonzero homogeneous channel, note 01 gives

\[
\operatorname{ord}_\alpha T_k=\frac{m(M-k)}u. \tag{20}
\]

This is an exact corrected-row valuation, but it is **not** an increasing lower bound on the native `p_j`. The corrected `T_k` contain rational combinations of several native rows and powers of `a^{-1}`. In particular, no implication

\[
\operatorname{ord}_\alpha(p_1)\ge \lceil m/2\rceil
\quad\Longrightarrow\quad
\operatorname{ord}_\alpha(p_1)\ge m
\]

has been proved here.

For `(r,s)=(2,3)`, the existing `AUTHOR-PROOF` still gives only

\[
a\mid p_1^2,
\]

hence locally `ord_alpha(p_1)>=ceil(m/2)`. The full constant row now excludes the sub-stratum `m=u`, but the explicit model (17) shows that multiplicities different from `u` remain algebraically compatible with the constant-row equation.

The remaining target is therefore not simply “iterate the homogeneous valuation inequality”; it must use the native polynomial rows, finite original support, the second edge, or a literal U2 divisibility consumer.