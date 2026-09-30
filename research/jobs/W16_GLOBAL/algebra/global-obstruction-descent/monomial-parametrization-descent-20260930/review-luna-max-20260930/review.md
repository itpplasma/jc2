# Independent proof audit: monomial parametrization descent

30 September 2026. Review assignment requested `gpt-6-luna` with reasoning
effort `max`. Serving identity was not independently queried. This review
preserves the candidate and its frozen inputs; it does not promote W16 or JC2.

## VERDICT: PASS WITH SCOPE

**REVIEWED SCOPE:** Theorem 1 for all `A,B in C[u,c]` with
`J_(u,c)(A,B)=k*u^(e-1)`, the complete affine-normal finiteness theorem, and
the stated conditional application to an admitted actual-source chart.

**FIRST BAD BRIDGE:** None in the reviewed claims. The source application is
conditional on the admitted chart and its actual-source embedding, as stated.

## Evidence

The candidate patch, result, verifier, and bounded-check output match the
assigned freeze. The proof below is reconstructed from the equations; the
verifier and its finite checks are not used as proof evidence.

For Theorem 1, the nonzero Jacobian makes `A,B` algebraically independent.
Over `F0=C(c)`, their field `F0(A,B)` is a nonconstant intermediate field
of `F0(u)`. Lüroth gives a rational generator. The restricted valuation at
`u=infinity` is the unique pole place of this field over the pole of a
nonconstant polynomial component; its residue field is `F0`. Choosing that
rational place as infinity gives a generator `h in F0[u]`. A rational
function of `h` that is polynomial in `u` cannot have a finite pole, since
every finite value of a nonconstant polynomial `h(u)` is attained over an
algebraic closure. Thus the polynomial members used here are in `F0[h]`.
Normalize `h` to be monic with `h(0)=0`; its degree is the stated generic
parametrization degree `n`.

Write `A=p(c,h)` and `B=q(c,h)`. Differentiation in `c` includes the
coefficient derivatives and the `h_c` terms, which cancel in the determinant:

```text
J_(u,c)(A,B) = h_u (p_h q_c - p_c q_h).
```

The second factor is in `F0[u]`, so `h_u` divides `k*u^(e-1)` there. Every
divisor of this monomial is a scalar times a power of `u`; degree and the
normalization of `h` then force `h=u^n`. The exact chain rule gives
`n*u^(n-1)*J_(v,c)(Abar,Bbar)(u^n,c)=k*u^(e-1)`, hence `n|e` and the
claimed descended Jacobian. Grouping the original polynomial coefficients
by their `u`-exponents gives `Abar,Bbar in C[v,c]`; it introduces no rational
`c`-coefficients. Also `F0(A,B)=F0(u^n)`, so the descended parametrization is
birational. The displayed generators are the same elements of the same
embedded literal ring `R`.

The integrality equivalence follows in both directions from `v=u^n` and the
monic equation `T^n-v`. For finiteness, `C[u,c]` is finite over `C[v,c]`;
conversely `C[v,c]` is an `R`-submodule of the finite `R`-module `C[u,c]`,
so is finite because `R=C[A,B]` is Noetherian. This proves both advertised
equivalences without identifying the descended polynomial ring with a
separate source ring.

For Theorem 2, if `A=a(c)`, coefficient comparison in
`-a'(c)B_u=k*u^(e-1)` forces `a'` to be a nonzero constant. Then `c` and a
monic equation for `u` lie over `R`, giving finiteness. Otherwise write
`A=alpha(c)u+b(c)`. If `m=e-1` and `B` has `u`-degree `j>m`, its top
coefficient satisfies `alpha*beta_j'-j*alpha'*beta_j=0`, so
`beta_j=C*alpha^j`. Subtracting `C*A^j` preserves both `R` and the
Jacobian and lowers the degree. After finitely many steps, for `m>=1`,
`deg_u B=m` and its top coefficient satisfies
`alpha*beta'-m*alpha'*beta=k`. For `m=0`, the reduced equation is
`alpha B'=k`; both factors are constant and the map is a polynomial
automorphism.

For `m>=1`, if `deg alpha=a>=1` and `deg beta=d`, the leading term of the
ODE either cancels with `d=ma` or has degree `a+d-1`, which must be zero.
In the cancellation case subtracting another scalar multiple of `A^m`
lowers `deg beta` below `ma`; the nonzero leading term then forces
`a+deg beta=1`. Thus `alpha` is constant or linear.

When `alpha` is constant, in coordinates `(A,c)` the equation is
`(B_c)|A=k*alpha^(-m-1)*(A-b(c))^m`. If `b` has positive degree `ell`,
integration gives `B` degree `m*ell+1` in `c` with nonzero constant leading
coefficient, yielding a monic equation for `c` over `R`; then `u` is
integral. If `b` is constant, the boundary `u=0` maps to one point, exactly
the collapsed case excluded by the theorem's hypothesis.

When `alpha` is linear, the stated affine changes give `A=cz`, with
`z=u+h(c)`, and `D B=k(z-h(c))^m` for `D=c*partial_c-z*partial_z`.
The kernel is `C[cz]=C[A]`. After subtracting that target polynomial,
`D` acts diagonally on monomials by `j-i`; every resonant right-hand
coefficient must vanish because a polynomial solution exists. For
`ell=deg h>=1`, the solution has pure `z^m` coefficient `-k/m`, pure
`c^(m*ell)` coefficient `k*(-h_ell)^m/(m*ell)`, and all other exponents
satisfy `j<=(m-i)*ell`. Therefore `c^m B(A/c,c)` is polynomial in `c` with
degree `m*(ell+1)` and nonzero constant leading coefficient; the other
terms have lower degree. Likewise `z^(m*ell) B(z,A/z)` is polynomial in
`z` with degree `m*(ell+1)` and nonzero constant leading coefficient, from
the pure `z^m` term. These give monic equations for `c` and `z` over `R`
after division by nonzero constants. Hence `u=z-h(c)` is integral and
`C[u,c]` is finite over `R`. The excluded case `h=0` is collapsed. These
certificates are polynomial identities, not conclusions from localization.

The generic degree `n` is the field degree over `C(c)`, not the chart
integer `n_i=q_i+e_i`, the source field degree, `q`, residue degree, or
stabilizer. In the actual-source adapter, the theorem's `e` is precisely
`e_chart`, the exponent in `J=k*u^(e_chart-1)`; the chart factor `-q*kappa`
is absorbed into `k`. The admitted-chart evidence gives
`e_chart=s*e_M`. Thus the proved divisibility is **`n|e_chart` only**; no
divisibility of `e_M` is established or used. The strict decrease `e -> e/n`
is a decrease of this chart Jacobian exponent.

For an admitted chart, the line `u=0` maps nonconstantly to the actual
missing prime, whose image under the finite normalizer map is a target curve.
Thus the noncollapsed-boundary hypothesis is available. A finite chart
gives `u` integral over the literal `R`; consequently `u^q=1/x` is integral
over `R` and over `S=C[x,y]`. It lies in the source field, so normality of
`S` gives the stated contradiction. For `q>1`, this argument uses only
`u^q` in the source field: it does not identify `C[v,c]` or `C[u,c]` with
`S` or its fraction field. Polynomial target automorphisms preserve `R`,
the generic degree, boundary nonconstancy, and the power-Jacobian form up
to a nonzero constant, so the stated coordinate test is invariant.

## Conditional suffix that survives

Every actual-source chart with a target coordinate of `u`-degree zero or
generic degree `n` would contradict source normality. After Theorem 1, a
chart not caught by that test has both descended component degrees at least
two in `v` (and original degrees at least `2n`). The primitive residual
`n=1` with both normal degrees at least two remains open. The candidate does
not claim every chart enters the affine-normal class and does not solve that
residual.

## UNNECESSARY DEPENDENCIES

The bounded symbolic checks are corroborative only and are not needed for
the proof. Classical Lüroth is the sole field theorem used; the polynomial
form needed here is justified by the one-pole argument above.

## NON-CLAIMS

No JC2 conclusion, universal affine-component selector, resolution of the
primitive degree-at-least-two residual, identification of a chart cover with
the original source, or relation `n|e_M` is proved. Per-prime source
coverage does not imply that the residual chart class is empty.

## REOPENING CONDITION

Reopen this route if a new source-derived theorem forces an affine-normal
coordinate in every admitted chart (after an allowed target automorphism),
or if a uniform producer resolves the primitive residual while retaining
the actual source embedding, every relevant prime, and `K_source` versus
`K_cover`. Keep the chart exponent `e_chart=s*e_M` explicit in any such
application.
