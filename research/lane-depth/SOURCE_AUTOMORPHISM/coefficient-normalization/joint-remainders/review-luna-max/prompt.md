Independent mathematical audit (no repository access required)

Audit this frozen AUTHOR-PROOF from scratch. Reconstruct the coefficient argument rather than echoing it. Check the exact all-k Jacobian coefficient formula; the top two coefficient identities and the equation for Delta; the inference about polynomial parts and Euclidean remainders when leading coefficients are constant or nonconstant; the exceptional (d,e)=(1,1) case and its N=1 control; the common-shear iff condition; the cases with a zero x-degree; and the claimed chart-jet cutoff. Identify the first invalid bridge if any. If the argument is valid, give PASS-WITH-SCOPE and state exactly which pair class/cutoffs are covered and what remains open. Distinguish an actual automorphism control from any noninvertible Keller source. Do not infer a JC2 result. No code execution is requested.

Frozen base commit: 69dce916f1e872fe61059446686550cb1ce9d60f
Candidate SHA-256: 2ae28471de0abc6244c54426df7dfcdfb15ec0284f3f8264c4a6ad2c134c1efe
Reviewed chart source: research/connector-20260924/marked-shear-normal-form/proof.md, SHA-256 604d7458464c9153faccfdf975bd80f1d80b74c9e517991b41db908f552224ec

FROZEN CANDIDATE FOLLOWS

# One legal shear for both subleading coefficients

25 September 2026. AUTHOR-PROOF; independent Luna review pending. Scoped
coefficient lemma for `SOURCE_AUTOMORPHISM`; no authoritative node is promoted.

## Claim and boundary

Let `P,Q in C[x,y]` satisfy `J(P,Q)=kappa` with `kappa in C*`. If both have
positive `x`-degree, write

```text
P = sum_(i=0)^d a_i(y) x^i,       a_d != 0,
Q = sum_(j=0)^e b_j(y) x^j,       b_e != 0.
```

For an integer cutoff `N >= 2`, divide in `C[y]`:

```text
a_(d-1) = d*a_d*q_P + r_P,        deg_y(r_P) < deg_y(a_d),
b_(e-1) = e*b_e*q_Q + r_Q,        deg_y(r_Q) < deg_y(b_e).
```

If a leading coefficient is constant, its remainder is zero. A zero
subleading coefficient gives quotient and remainder zero. Let `T_N(q)` be
the sum of terms of `q` of degree at least `N`. Then the full constant
Jacobian condition forces

```text
T_N(q_P) = T_N(q_Q).
```

Consequently the single polynomial shear

```text
h(y) = -T_N(q_P) = -T_N(q_Q)
```

has `h(0)=0` and makes both new Euclidean quotients have degree less than
`N`. This holds for every such pair with `d+e >= 3`; when `d=e=1`, it holds
for every `N >= 2`. The cutoff can be raised as needed to preserve any
specified finite list of the displayed chart jets. This is a result inside
the legal high-tail shear subgroup; it does not certify unspecified global
coordinate-bound marks.

If one output has `x`-degree zero, it has no subleading `x`-coefficient to
normalize. The other output has `x`-degree exactly one and constant leading
coefficient, so its single quotient can be normalized by its own high tail.
Both `x`-degrees cannot be zero for a nonzero constant Jacobian.

## Full Jacobian coefficient equations

For every `k >= 0`, the coefficient of `x^k` in the Jacobian is

```text
C_k = sum_(i+j=k+1) ( i*a_i*b_j' - j*a_i'*b_j ).
```

Terms outside `0 <= i <= d`, `0 <= j <= e` are absent. Thus the exact
equations are `C_0=kappa` and `C_k=0` for all `k >= 1`. In particular,

```text
d*a_d*b_e' - e*a_d'*b_e = 0.                         (1)
```

When `d+e >= 3`, the next coefficient also vanishes:

```text
d*a_d*b_(e-1)' -(e-1)*a_d'*b_(e-1)
+(d-1)*a_(d-1)*b_e' - e*a_(d-1)'*b_e = 0.            (2)
```

These identities are in `C[y]`; the rational functions below are only a
convenient derivation device, not source-coordinate substitutions. Put

```text
u = a_(d-1)/(d*a_d),   v = b_(e-1)/(e*b_e),
Delta = v-u,           A = a_d'/a_d.
```

Dividing (1) by `a_d*b_e` gives `b_e'/b_e=(e/d)*A`. Dividing (2) by
`a_d*b_e` and substituting this equality gives

```text
d*Delta' + A*Delta = 0,
equivalently (a_d * Delta^d)' = 0.                    (3)
```

No root or nonvanishing assumption on `a_d(y)` at an individual value of
`y` is used; identities are in the field `C(y)`.

If `a_d` is nonconstant, (1) implies `b_e` is nonconstant as well. Each
Euclidean remainder ratio `r_P/(d*a_d)` and `r_Q/(e*b_e)` is then strictly
proper. Equation (3) says `a_d*Delta^d` is a constant. If that constant is
zero then `Delta=0`; if it is nonzero then `Delta` is strictly proper at
infinity. In either case its polynomial part is zero. Since the polynomial
part of `Delta` is `q_Q-q_P`, this proves `q_Q=q_P`.

If `a_d` is constant, (1) forces `b_e` constant; both division remainders
are zero, and (3) says `q_Q-q_P` is constant. Thus for `d+e >= 3` the two
quotients always have the same terms of every positive degree. This proves
the asserted cutoff compatibility for all `N >= 1` in this degree range.

## The exceptional degree pair `(d,e)=(1,1)`

Here the coefficient of `x` gives `a_1*b_1'-a_1'*b_1=0`, so
`b_1=lambda*a_1` for some `lambda in C*`. The constant coefficient is

```text
a_1*b_0' - a_0'*b_1 = kappa.
```

As `a_1` divides the nonzero constant `kappa`, `a_1` and `b_1` are
constants. With `q_P=a_0/a_1` and `q_Q=b_0/b_1`,

```text
(q_Q-q_P)' = kappa/(a_1*b_1),
q_Q-q_P = (kappa/(a_1*b_1))*y + c,    c in C.
```

The linear discrepancy is below every cutoff `N >= 2`, so the high tails
still agree. It cannot be ignored at `N=1`: `P=x`, `Q=x+y` has `J=1`,
`q_P=0`, and `q_Q=y`. A shear in `y*C[y]` that makes both quotients
constant would have to be both `h=0` and `h=-y`. This exact automorphism
control shows that cutoff one is insufficient for this exceptional degree
pair; increasing the cutoff to two repairs the issue while still imposing
`h(0)=0`.

## Shear action and chart cutoff

For `phi_h(x,y)=(x+h(y),y)`, the two leading `x`-coefficients stay fixed,
and the subleading coefficients become

```text
a_(d-1)^h = a_(d-1) + d*a_d*h,
b_(e-1)^h = b_(e-1) + e*b_e*h.
```

Therefore their Euclidean data is exactly

```text
q_P^h=q_P+h,  r_P^h=r_P;       q_Q^h=q_Q+h,  r_Q^h=r_Q.
```

More generally, for a requested normal quotient degree `<N`, a common legal
`h in y^N*C[y]` exists if and only if `T_N(q_P)=T_N(q_Q)`; it is then the
unique such shear. This is an equality of polynomial quotients and does not
assume either leading coefficient is a unit.

For the reviewed marked chart

```text
t=xy, B=x^(m+1)y^m, x=B/t^m, y=t^(m+1)/B,
E: B=c+t*s, M: s=ell+t*w,     m>=2, c!=0,
```

if `h in y^N*C[y]`, then `epsilon=h(y)/x` has order at least
`L=(m+1)N+m` at the specified finite nonzero-`B` centre. The reviewed exact
substitution gives `t'/t=1+O(t^L)`, `B'-B=O(t^L)`, `s'-s=O(t^(L-1))`,
and `w'-w=O(t^(L-2))`. Thus choose `N >= max(2,N_mark)`, where `N_mark`
is large enough for the finite chart jet being retained. In the displayed
`m=2` chart this reads `L=3N+2`, with `s'-s=O(t^(3N+1))` and
`w'-w=O(t^(3N))`. The shear is polynomial, determinant one, and belongs to
the named-residue subgroup because `h(0)=0`.

## Zero `x`-degree and coefficient vanishing cases

If `d=0`, then `P=a_0(y)` and `J=-a_0' Q_x=kappa`. Since `kappa!=0`,
`a_0'` is nonzero and `Q_x` is independent of `x`; hence `e=1`. The
identity `-a_0'b_1=kappa` makes both factors nonzero constants. There is no
subleading `x`-coefficient of `P`; the quotient of `Q` alone changes by
`h`, and its tail can be removed by a legal `h in y^N*C[y]`. The case
`e=0` is symmetric, and `d=e=0` gives zero Jacobian. For positive degrees,
`a_d` or `b_e` can have roots and `a_(d-1)` or `b_(e-1)` can vanish
identically; the polynomial divisions and the field identities above
already cover these cases. An identically zero `a_d` or `b_e` is excluded
by the definition of the exact degrees `d,e`.

## Consumer and frontier

The result supplies a common coefficient-normalizing representative for the
whole pair inside the sufficiently high upper-shear subgroup. The current
`SOURCE_AUTOMORPHISM` consumer may use it once the required finite chart
cutoff is fixed. The first remaining gap is legality under any additional,
unspecified coordinate-bound global mark and any all-word termination or
selection rule beyond this subgroup. The `N=1`, `(1,1)` control is the
falsifier for a claim that the displayed result works at cutoff one.

The theorem assumes a polynomial pair already satisfying the full constant
Jacobian identity. It constructs no noninvertible Keller pair, supplies no
source-global estimate from finite jets or raw support width, and closes no
part of the unrestricted JC2 target. Parent status remains open.
