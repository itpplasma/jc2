# Shared coefficient constraints from actual W16 primes

25 September 2026. Conditional source-side theorem for one unchanged polynomial
Keller pair in the reviewed common linear source frame. It couples the full
chart membership equations across every actual missing prime and derives a
common leading-coefficient bound that sees the residue classes of each
un-normalized beta. It does not exclude the pair or produce literal-ring
integrality.

## Theorem and scope

Let `S=C[x,y]` be the source of one hypothetical pair `P,Q in S` with
`J_(x,y)(P,Q)=kappa in C*`. Assume the reviewed per-prime admissions and
common-frame theorem for its finite, nonempty set of actual missing primes
`M_i`, with at least two distinct primes `M_i,M_j`. In that one linear
source frame, write the admitted charts as

```text
x=w_i^q_i,       u_i=w_i^(-1),
c_i=w_i^n_i*y+beta_i(w_i),       n_i=q_i+e_i,
beta_i in w_i*C[w_i],       q_i,e_i >= 1.
```

Keep the full common Kummer field `E=K_source(z)`, where
`L=lcm_i(q_i)`, `z^L=x`, and `w_i=z^(lambda_i)` with
`lambda_i=L/q_i`. In particular, for `q_i>1`, `E` contains an auxiliary
Kummer element: it is not identified with `K_source`. The pair `P,Q` and its
coefficient arrays in `(x,y)` are fixed throughout.

For either unchanged output `F=P` or `F=Q`, write
`F(X,Y)=sum_(j=0)^D f_j(X)Y^j`, where `D=deg_Y(F)`. The reviewed
q>1 source/chart intersection formula (also valid at q=1) says that its
pullback belongs to the chart ring exactly when, for every `0<=ell<=D`,

```text
H_(i,ell,F)(w) = sum_(j=ell)^D binom(j,ell)
                  f_j(w^q_i)*(-beta_i(w))^(j-ell)*w^(n_i*(D-j))
deg_w H_(i,ell,F) <= n_i*D.                         (M_i,ell,F)
```

The zero polynomial has degree `-infinity`. These are imposed for both
outputs and every actual `i`, on the same polynomials `f_j`. For `q_i>1`
this is the original-source image criterion, not merely membership in
`C[w_i,y]` or in the cover intersection.

Then:

1. Both `p=deg_y(P)` and `q=deg_y(Q)` are positive. Their leading
   coefficients `a_p(X)=[Y^p]P` and `b_q(X)=[Y^q]Q` satisfy
   `q*a_p'*b_q-p*a_p*b_q'=0`. Consequently, if
   `d=gcd(p,q)`, `p=d*h`, `q=d*k`, and `gcd(h,k)=1`, then
   `a_p=alpha*rho^h` and `b_q=gamma*rho^k` for one nonzero
   `rho in C[X]` and nonzero constants `alpha,gamma`.
2. Each actual prime imposes on this same `rho` the bounds

   ```text
   q_i*deg(rho) <= n_i*d.                             (top row)
   ```

   There is a sharper beta-sensitive bound from the next row. Decompose
   `beta_i(w)=sum_(r mod q_i) beta_(i,r)(w)`, where `beta_(i,r)` contains
   the monomials whose exponents are congruent to `r mod q_i`. For every
   nonzero component with `r != n_i mod q_i`,

   ```text
   deg(beta_(i,r))+q_i*h*deg(rho) <= n_i*d*h,
   deg(beta_(i,r))+q_i*k*deg(rho) <= n_i*d*k.          (off-residue rows)
   ```

   The inequalities from all actual primes therefore constrain one common
   polynomial `rho`; independent per-prime coefficient models could choose
   unrelated leading factors and would miss this coupling. If the indicated
   off-residue components vanish, only the top-row bounds follow here.

## Derivation

The common-field substitutions are

```text
u_i=z^(-lambda_i),
c_i=z^(lambda_i*n_i)*y+beta_i(z^lambda_i).
```

Substituting a single coefficient array `f_j(z^L)` gives every row
`(M_i,ell,F)` in the common field. No `P_i,Q_i` are introduced. This is the
complete cross-prime coefficient system: the row index ranges over the full
degree `D`, and every actual prime remains present.

If an output has `Y`-degree zero, its pullback is `f_0(w_i^q_i)`. Membership
in `C[u_i]` forces this polynomial in `w_i` also to be a polynomial in
`w_i^(-1)`, hence constant. That output would make the Jacobian zero, so
`p,q>0`. The coefficient of `Y^(p+q-1)` in the unchanged source identity
`J(P,Q)=kappa` is
`q*a_p'*b_q-p*a_p*b_q'`; it vanishes since `p+q-1>0`. Thus
`(a_p^q/b_q^p)'=0`, so this ratio is a nonzero constant. Comparing orders
at every linear factor in the UFD `C[X]` gives the displayed common `rho`
and exponents `h,k`.

For an output `F` of degree `D` with leading coefficient `f_D`, the top
membership row is `H_(i,D,F)=f_D(w^q_i)`. Its degree bound gives
`q_i*deg_X(f_D)<=n_i*D`.

The next row is exactly

```text
H_(i,D-1,F)(w)=w^(n_i)*f_(D-1)(w^q_i)
                 -D*beta_i(w)*f_D(w^q_i).
```

The first term is supported in exponent class `n_i mod q_i`. The product
`beta_(i,r)(w)*f_D(w^q_i)` is supported in class `r mod q_i`. For
`r != n_i mod q_i` it cannot cancel against the first term or another
residue class. Its degree is exactly
`deg(beta_(i,r))+q_i*deg_X(f_D)`, so the bound on the complete next row
forces this degree to be at most `n_i*D`. Apply this first to
`f_D=a_p=alpha*rho^h` and then to `f_D=b_q=gamma*rho^k`; the stated
inequalities follow. Since they hold for every actual `i`, they share the
same `rho` obtained from the exact source Jacobian.

## Common-field Jacobian check

The transformed exact Jacobian does not by itself add a relation on the
chart parameters. In `(z,y)` coordinates,

```text
Jac_(z,y)(u_i,c_i) = -lambda_i*z^(lambda_i*(n_i-1)-1),
Jac_(u_i,c_i)(P_i,Q_i) = -q_i*kappa*z^(-lambda_i*(e_i-1)).
```

Their product is `L*kappa*z^(L-1)` for every `i`, because
`n_i-e_i=q_i` and `lambda_i*q_i=L`. The equality is forced by the same
source pair and is a consistency check, not a new equation on
`(q_i,e_i,beta_i)`. Likewise, the common-field chart transition

```text
c_j = z^(lambda_j*n_j-lambda_i*n_i)
      *(c_i-beta_i(z^lambda_i))+beta_j(z^lambda_j)
```

only rewrites the same `F(x,y)`; its coefficient identities are tautological
after substituting the shared `f_j(z^L)`. The source-side information beyond
that identity is the simultaneous polynomial membership system above and its
common-leading-factor consequences.

## Closest controls, gap, and non-claims

The closest exact input is the independently reviewed q>1 source/chart
intersection: it proves the all-coefficient degree predicate and the sign and
exponent of `Jac_(u,c)=-q*kappa*u^(e-1)`, while retaining the invariant source
image and the quotient point. The reviewed common-frame construction supplies
the embeddings `w_i=z^(L/q_i)`; it does not identify an individual q>1 chart
field with `K_source`. The reviewed general-n q=1 reduction supplies the
single-chart leading-coefficient argument, but it does not establish these
simultaneous q>1 rows.

The sibling q>1 character test has a fresh independent PASS: deck invariance
of the two outputs is compatible with the forced chart Jacobian because that
Jacobian transforms by the determinant character of the chart change. The
character comparison therefore supplies no forbidden-source-character
contradiction, even with all source-membership rows imposed. This packet uses
the exact rows themselves; it does not treat character compatibility as a
solution of them.

This result respects the direct-resultant control: chart membership or a
nonmonic eliminant gives no literal reciprocal integrality. It also does not
retry the finite derivation-stable module ruled out by the retained-pole
control. The all-row resultant and presentation-syzygy controls show why a
fixed coefficient prefix or intrinsic presentation alone is not a global
separator; neither control gives an equation between the complete coefficient
arrays at distinct actual primes. Wronskian zeros are not used as critical
points. No quotient point is assumed smooth.

The proved narrowing is conditional on the reviewed actual-prime charts and
their common source frame. The inequalities can hold with constant `rho`,
so they are not a contradiction. The complete lower membership rows and the
remaining exact-J rows have not been eliminated. No formula only in the
chart data is obtained, no actual pair is constructed or excluded, no
integrality of a chart reciprocal over literal `C[P,Q]` follows, and neither
W16 nor JC2 is promoted. The reciprocal consumer must keep its separate
retained-source-divisor pole; chart nonmembership of the source coordinate
at a missing boundary is not that pole argument.

**First gap:** there is no proof that the full stacked rows and the exact-J
coefficient system have no solutions. In particular, the shared degree bound
can survive with constant `rho`, so it cannot replace the remaining
same-pair coefficient elimination. **Falsifier:** a direct expansion of an
admitted source output with all membership rows satisfied but violating one
of the displayed top or off-residue degree bounds would refute the derivation;
the first check is the `c_i^D` or `c_i^(D-1)` coefficient above.

## Exact inputs

- `docs/target.md`; W16 section of `docs/proof-graph.yaml`; `docs/queue/w16.yaml`.
- `research/jobs/W16/strategy-astra-max-20260925/children/shared-linear-frame/result.md`
  and its independent review.
- `research/lane-depth/W16/chart-coverage/q-greater-one/result.md` and its
  independent review.
- `research/jobs/W16/chart-coverage/general-n/result.md` and its independent
  review; `research/jobs/W16/chart-coverage/general-beta/result.md` and its
  independent review.
- `research/jobs/W16/all-row-algebra/resultant-integrality/result.md` and its
  independent reviews; `research/jobs/W16/all-row-algebra/intersection-syzygies/result.md`
  and its independent review.
- `research/jobs/W16/strategy-astra-max-20260925/children/derivation-finiteness/result.md`
  and its independent review.
- `research/jobs/W16/equality-strictness/strict-wronskian-divisor/review-independent-luna/review.md`.

No literature theorem is imported in this coefficient derivation. The actual
chart admission and common-frame inputs retain their own reviewed hypotheses.
