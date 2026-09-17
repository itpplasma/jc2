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

The constant row gives an exact multiplicity classifier. The full triangular recurrence gives a second, independent theorem: the first native lower row has at least half of the full `a^r` multiplicity at every repeated root.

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

This classification is useful because it shows both what has been proved and what has **not** been proved: repeated roots are restricted, but they are not eliminated by the constant row alone.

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

For `deg W=1`, direct leading-coefficient comparison replaces (16). In that case W has one zero and (12) shows that `a` is a pure power of one linear factor; its multiplicity is `v!=u`.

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

## 7. Exact homogeneous-row valuations

For a preconstant nonzero homogeneous channel, note 01 gives

\[
\operatorname{ord}_\alpha T_k=\frac{m(M-k)}u,\qquad 1\le k<M, \tag{20}
\]

and `T_M` is constant because its homogeneous equation is `ua T_M'=0`.

Equation (20) by itself is only a corrected-row valuation; it cannot be read directly as a native `p_j` divisibility statement. The next theorem obtains such a statement by using the **exact triangular relation between native and corrected rows**, rather than by iterating (20) informally.

## 8. All-row half-divisibility theorem

### Theorem

For every RNS pair with

\[
r,s>1,\qquad \gcd(r,s)=1,
\]

and every root `alpha` of `a`, if

\[
m=\operatorname{ord}_\alpha a,
\qquad n=\operatorname{ord}_\alpha p_1,
\]

then

\[
\boxed{2n\ge rm.} \tag{21}
\]

Equivalently,

\[
\boxed{a^r\mid p_1^2.} \tag{22}
\]

This is `PROVED-HERE` and uses rows through `k=M=su`; it is not a finite-prefix extrapolation.

### Proof

Put `t=x^{-1}` and

\[
H(t)=1+\sum_{i\ge1}A_i t^i,
\qquad A_i=\frac{p_i}{a^r}. \tag{23}
\]

The formal rectification is

\[
\xi=xH^{1/N}.
\]

Define native residual coefficients by

\[
Q-\beta P^{s/r}=x^M\sum_{k\ge1}R_k t^k. \tag{24}
\]

Since

\[
Q-\beta a^s\xi^M=\sum_{j\ge1}T_j\xi^{M-j},
\]

we have the exact triangular generating identity

\[
\boxed{
\sum_{k\ge1}R_k t^k
=
\sum_{j\ge1}T_j t^j H^{c_j},
\qquad
c_j=\frac{M-j}{N}=\frac{su-j}{ru}.
} \tag{25}
\]

Assume for contradiction that `2n<rm` and set

\[
d=rm-n>\frac{rm}{2}. \tag{26}
\]

Then

\[
\operatorname{ord}_\alpha A_1=-d. \tag{27}
\]

For `i>=2`, polynomiality of `p_i` gives only the crude but sufficient bound

\[
\operatorname{ord}_\alpha A_i\ge-rm. \tag{28}
\]

Consider a monomial contributing to `[t^ell]H^c` with `e_1` copies of `A_1` and `q` factors among `A_i`, `i>=2`. Its weighted degree condition gives

\[
\ell-e_1=\sum_{i\ge2}i e_i\ge2q. \tag{29}
\]

Its valuation relative to the pure `A_1^ell` valuation `-ell d` is at least

\[
(\ell-e_1)d-qrm\ge q(2d-rm)>0. \tag{30}
\]

Thus whenever the pure `A_1^ell` coefficient is present, it is the unique lowest-valuation contribution; even when that generalized-binomial coefficient vanishes, (30) still yields the lower bound

\[
\operatorname{ord}_\alpha [t^\ell]H^c\ge-\ell d. \tag{31}
\]

For the **raw** power `H^{s/r}`, the pure coefficient never vanishes: since `r>1` and `gcd(r,s)=1`, `s/r` is not an integer, so

\[
\binom{s/r}{k}\ne0\quad\text{for every }k\ge0. \tag{32}
\]

Hence the coefficient `R_k` in (24) contains a unique lowest-valuation contribution from `A_1^k`, of valuation

\[
V_k=sm-kd, \tag{33}
\]

provided this number is negative; the polynomial `q_k` cannot cancel a negative valuation.

Now take exactly

\[
k=M=su. \tag{34}
\]

By (26),

\[
V_M=sm-Md<0. \tag{35}
\]

For each `1<=j<M`, the homogeneous equation gives, when `T_j` is nonzero,

\[
\operatorname{ord}_\alpha T_j
=
\frac{m(M-j)}u
=
sm-\frac{jm}{u}. \tag{36}
\]

Combining (31) and (36), every correction term on the right of (25) contributing to `R_M` has valuation at least

\[
sm-\frac{jm}{u}-(M-j)d. \tag{37}
\]

Subtracting (33) at `k=M` gives

\[
j\left(d-\frac{m}{u}\right)>0, \tag{38}
\]

because `d>rm/2>=m/u` for `r>=2,u>=1`, with strictness supplied by (26).

Finally `T_M` itself is a constant, hence has nonnegative valuation. Therefore the unique negative-valuation term of `R_M` from (33) cannot be canceled anywhere in the exact triangular identity (25). Contradiction.

This proves (21), and factor-by-factor valuation gives (22).

### Consequences

1. The earlier second-row conclusion `a^{2r-s}|p_1^2` in the sector `r<s<2r` is strictly superseded by
   \[
   a^r\mid p_1^2.
   \]
2. For `r=2`,
   \[
   \boxed{a\mid p_1} \tag{39}
   \]
   for every admissible coprime `s>1`, with no square-free hypothesis on `a`.
3. In particular, the repeated-root loophole in the `(r,s)=(2,3)` third-row analysis is completely closed, but (21) is stronger and does not rely on the explicit third-row formula.
4. For `r>2`, (21) gives the exact local lower bound
   \[
   \operatorname{ord}_\alpha p_1\ge\left\lceil\frac{r\,\operatorname{ord}_\alpha a}{2}\right\rceil,
   \]
   but does not by itself supply the all-row divisibility pattern required by U2/BP.

The surviving global problem is therefore no longer the first repeated-root row. It is propagation from this native half-divisibility plus the monomial short-edge theorem to the complete source-line/all-row hypotheses required by a terminal consumer.