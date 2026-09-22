# Cassou-Nogues chart rings and the simple-pole adapter

22 September 2026. Literature/source-adapter audit only. This is neither an
A1 proof nor a promotion. Base inspected: `5fb673206e91347fda3b56266829a8f804c22e86`.
The adapter has an [independent scoped pass](../surface-scope-crosswalk/review-luna-20260922/review.md),
including the indexed-generator clarification below.

## Primary result actually read

Pierrette Cassou-Nogues, *The effect of rational maps on polynomial maps*,
Ann. Polon. Math. 76 (2001), 21--31, printed pp. 22--23, Theorems 1--2,
was downloaded from [IMPAN](https://www.impan.pl/shop/en/publication/transaction/download/product/85201).
PDF SHA-256:
`646102f0f7b6effa66627000a5f526bbb5f9cb1a71aeb45ec8d15a0b451f43ab`.

For integers `N,m>=1`, `0<=k<N`, and constants `a_1,...,a_(m-1)`, put

    x=v^(-N),
    y=a_1 v^N+...+a_(m-1)v^(N(m-1))+v^(Nm-k)w,
    p=x^(m-1)y-a_1x^(m-2)-...-a_(m-1).

Theorem 1 says exactly that the polynomials `H in C[x,y]` whose pullback is
in `C[v,w]` form the displayed generated subring

    C[g_j (0<=j<m),
      x^h p^r : 1<=r<=N, 0<=h<=N-k, (N-k)r-Nh>=0],
    g_j=x^j*y-sum_(i=1)^(j-1) a_i*x^(j-i),

where empty sums are zero. Thus `g_0=y`, `g_1=xy`, and for `m>=2`,
`p=g_(m-1)-a_(m-1)`; the last summand of `g_(m-1)` is
`-a_(m-2)*x` when `m>=3`.

Theorem 2 gives the corresponding generators on the `(v,w)` side, including
`v^((N-k)r-Nh) w^r` for the same pairs and the successive affine-linear
expressions in `w`. Thus this is an exact finite generating description of
the source polynomial intersection for precisely this monomial-tail chart;
the paper does not supply relations among these generators. Coefficients
`a_i` may be zero; neither theorem asserts they are nonzero. The printed
statement only says `k<N`; its formula remains meaningful for `k=0`. The
case `m=1` cannot match the A1 chart below because it would require `k=-e`.

## Exact comparison with the actual A1 chart

The initial reviewed A1 source-admission chart is

    x=u^(-q),
    y=u^n(c-beta(u^(-1))),  n=q+e, e>=1,
    beta in w C[w],

with no degree bound on `beta`. Identifying the paper variables by
`N=q`, `v=u`, and `w=c` would require

    q*m-k=q+e,                         (1)
    beta(t)=sum_(j=1)^(m-1) b_j t^(q+e-jq).   (2)

Equivalently, write `s=ceil(e/q)`. Then necessarily

    m=s+1,  k=sq-e  (0<=k<q),

and the support of `beta` must be contained in

    {e, e-q, ..., e-(s-1)q},

after omitting nonpositive exponents. In this convention `a_j=-b_j` at the
matching exponent. Condition (2) is the required support hypothesis in
these displayed coordinates. It does not follow from the existence of the
cover chart or its nonzero interior coefficient.

The special cases are useful for avoiding false shortcuts:

* `k=0` is allowed exactly when `q` divides `e`; it causes no defect in the
  displayed generator inequalities.
* If `e<q`, then `m=2`, `k=q-e`, and only the single term `beta=b_1 t^e`
  is admitted. It is valid to have `b_1=0` in the paper, though the actual
  A1 geometry separately requires some coefficient in degrees `1,...,n-1`.
* `m=1` is impossible for `e>0`, since (1) gives `k=-e`.

The existing W16 source-admission control already supplies the closest
falsifier to universality: `q=2`, `e=1`, `n=3`,
`beta(t)=t+t^4`. The paper parameters forced by (1) are `(N,m,k)=(2,2,1)`,
which admit only a `t^1` term. The `t^4` term makes
`y=c u^3-u^2-u^(-1)` and is explicitly retained by the chart control; it
cannot be removed by the permitted source translation. This is a chart
support control, not a Keller counterexample or an affine-carrier example.
Its exact record is
`research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/check_controls.py`
(lines 70--85), with the scope review at
`research/frontier-prompts-20260922/W16-SOURCE-ADMISSION/review-luna-20260922/review.md`.

The initial admission chart permits arbitrary polynomial `beta`. The later
same-source normalization does prove the narrower bound
`0<deg beta<n+q` in
`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`,
Theorem 1 and its proof. The displayed control has degree four, below
`n+q=5`, so that degree bound alone does not imply the paper's support
condition. The control does not satisfy every actual-source hypothesis of
the normalized theorem and is not a refutation on that full class.

## Every simple-pole chart admits the ring description

There is a positive actual-source adapter after an allowed coordinate
change. Set `w=1/u` and apply the original-source polynomial automorphism

    x_new=x,   y_new=y+h(x),   h in C[x].

The transition becomes

    y_new=u^n(c-beta_new(w)),
    beta_new(w)=beta(w)-w^n h(w^q).                  (3)

This is the shear subgroup already identified in the
[singular-chart review](../../autonomous-20260922/singular-chart/review-luna/review.md).
It preserves the literal source ring `S`, the functions `P,Q` and their
target subring `R`, and the same `u,c` chart. In fact, expressing
`P_new(x,y_new)=P(x,y_new-h(x))` and likewise for `Q` leaves the chart
polynomials `A,B` unchanged. Displayed source degrees can change; no claim
preserves a separate minimal-degree normalization.

If `q=1`, then `n=e+1`. Choose

    h(x)=sum_(j>=n) b_j x^(j-n),   beta(w)=sum b_j w^j.

Equation (3) removes every term of degree at least `n`. All remaining
exponents are in `{1,...,e}`, exactly (2) with `m=e+1,k=0`. Consequently
Cassou-Nogues Theorems 1--2 give the finite generating description for
**every actual q=1 chart**, after this lawful same-source shear. The
reviewed affine-source argument ensures a nonzero interior term but is not
needed to perform the coordinate change.

For general `q`, this shear removes just the high exponents congruent to
`n mod q`. It yields the paper's support precisely when all nonzero beta
exponents have that congruence. For the nonzero beta of an actual chart,
this is equivalent to

    g=gcd(q,{n-j:b_j!=0})=q.                         (4)

This is the reviewed stabilizer notation, not the gcd of the beta degrees
themselves. For `q>1`, the other source constraints on `g,e` still apply;
(4) does not assert the existence of a Keller source. No change on the
cover that fails to descend to `C[x,y]` is used.

## Consequence and exact limit

This is a source-intersection description for the entire simple-pole
subclass `q=1`, and the stated `g=q` subclass, not universal A1 coverage.
After (3), its meaningful checkpoint is

    theta(C[x,y]) intersection C[c,u]

with its finite generators explicitly transported from Theorems 1--2.
For an actual Keller pair, `A=P o theta` and `B=Q o theta` lie in that ring;
this may support a separate theorem exploiting the finite generating
description.

It does **not** show `C[A,B]` equals the intersection, does not make `u`
integral over `C[A,B]`, and supplies no monic eliminant over that literal
target ring. It therefore cannot trigger the retained-reciprocal argument
by itself. The known RL consumer still needs its own target-ring integrality
producer. The high-degree chart control prevents the raw support or degree
bound alone from supplying universal coverage; a stronger actual-source
theorem could still do so. The next useful `q=1` implication must exploit
the finite generating ring and exact Jacobian to reach the smaller literal
target ring, rather than identify those two rings without proof.

## Prior local treatment

`rg` and all-history `git log -G` searches found no prior use of this 2001
Theorem 1/2 or its `Nm-k` chart presentation. The older dicritical dossier
recorded only an unsuccessful access attempt for this paper, so this audit
also resolves that access status. No PLAN, proof graph, route ledger, or
literature registry was changed.
