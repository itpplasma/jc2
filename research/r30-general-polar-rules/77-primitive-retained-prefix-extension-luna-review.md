# Luna Max review — primitive retained-prefix extension

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
`74-primitive-retained-prefix-extension.md` and its checker. The exact
finite-kernel controls and the six-parameter `(1,1,2,2)` cell pass after two
scoped checker repairs. The result remains a canonical primitive-slice
control, not the primitive uniform theorem, a translated-prefix theorem, or
a source/Keller bridge. No PLAN or proof-graph edit was made.

## Frozen packet and hashes

The reviewed repository base is

```text
c6fe97d9bfccad4f99d0d52d00af15e44bb7f253
```

The current exact SHA-256 hashes of the reviewed extension and checker are

```text
0b50f3afb3905ec58315710db460ff5c207fe3b80c475bbc93c6ba88bcd5f235  74-primitive-retained-prefix-extension.md
4903b1d272593d1295228480d1f5b728089f118b57e1ece646a341a1400cbdc0  check_primitive_retained_prefix_extension.py
```

The imported base inputs remain

```text
134a88922e4392092ed3cf1536f6d781b37453afa19889c11d9545fa6d6fe446  70-primitive-retained-prefix-candidate.md
44cf261d72a412b928b229c44ee367b0e3931f77d3be15a5286c17b63f9be583  check_primitive_retained_prefix.py
```

These are uncommitted review inputs; the hashes identify the exact bytes
replayed at the stated base.

## Literal kernel and row-convention audit

For a rectangle monomial, the declared map gives the exact identity

```text
T(x^i*y^j)=sum_h binomial(j,h)
             t^(b*i-a*j+a*k*h)*w^h.
```

Thus the checker row `(e,h)` has entry `binomial(j,h)` precisely when
`e=b*i-a*j+a*k*h`, and zero otherwise. The row-key set includes every
occurring `e<=b`, including negative exponents; no negative row is discarded.
The extension imports this constructor rather than replacing it with a
generic rank test.

For `(a,b,k,r)=(1,1,2,2)`, the rectangle has `M=2,N=6`, the row matrix has
20 distinct rows, and its exact rational nullspace has dimension 6. The
checker constructs the nullspace basis, combines it with symbolic
`q0,...,q5`, and obtains exactly

```text
Delta = q0*(x*y-1) + q1*x^2 + q2*(x^2*y-x) + q3*(x^2*y^2-1)
      + q4*(x^2*y^3-2*x*y^2+y)
      + q5*(x^2*y^4-2*x*y^3+y^2).
```

Direct substitution with `x=t`, `y=t^(-1)+t*w` confirms each displayed
direction has no row with `e<=1`; for example the first three begin at
`t^2*w`, `t^2`, and `t^3*w`, respectively. The exact matrix product is zero,
and the six directions are independent. This verifies the complete kernel
claim for this cell under the literal row convention.

## Projective resultant valuation and symbolic six-parameter cell

The extension constructs the literal sparse base plus the above `Delta`,
homogenizes with the stated total degree `D`, and uses

```text
F=Phi_X,
G=D*Phi-sigma*Phi_sigma-X*F.
```

An independent exact symbolic replay gives

```text
Res_X(F,G)
 = sigma^9*(-4 - 8*q1*sigma - 8*q5*sigma^2 + O(sigma^3)).
```

In particular, the valuation is exactly 9 for every six-parameter
specialization, because the coefficient `-4` is a nonzero constant. The
extension checker now explicitly asserts all three displayed coefficients:
`sigma^9=-4`, `sigma^10=-8*q1`, and `sigma^11=-8*q5`. It also asserts the
top support coefficient and the claimed `x,y` degrees for each added control.
No degree-drop or common-factor branch is silently used in this cell; the
nonzero leading resultant coefficient is uniform in the six kernel
parameters.

## Three new primitive controls

The extension checker was rerun exactly:

```text
python3 research/r30-general-polar-rules/check_primitive_retained_prefix_extension.py
PASS primitive retained-prefix extension controls
additional controls: [(1, 1, 2, 2, 6, 20, 9, 9),
 (2, 3, 2, 2, 17, 78, 41, 41),
 (1, 1, 3, 2, 9, 22, 11, 11)]
symbolic small cell: {'parameters': (1, 1, 2, 2),
 'kernel_dimension': 6, 'primary_order': 9,
 'leading_resultant_coefficient': -4, 'next_coefficient': -8*q1}
symbolic coefficients: sigma^9=-4, sigma^10=-8*q1, sigma^11=-8*q5
broader primitive-kernel formula and source/Keller bridge: OPEN
```

The imported canonical checker was also rerun. It independently returns the
five earlier primitive orders `27,71,135,64,115`, the nonprimitive order
`32` versus the old `34`, and the base-cover values `ord_t=64` and
`ord_s=ord_sigma=32`. Its translated q=3 control has primary order `27` but
canonical leakage `t^-2=1` and `t^-1*w=-2`.

## Scoped repairs

The mathematical candidate did not require repair. I made only these
verifier-level repairs in the extension checker and synchronized its wording:

1. each of the three additional controls now asserts `deg_x(P)=M`,
   `deg_y(P)=N`, and `[x^M y^N]P=1`, matching the note's support claim;
2. the symbolic cell now asserts the claimed `sigma^10` and `sigma^11`
   coefficients, not only the leading `-4` coefficient;
3. the note now states exactly which symbolic coefficients and support facts
   the checker verifies.

Both extension and base checkers pass after these repairs. No PLAN,
proof-graph, or base-candidate edit was made.

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: literal canonical low-jet kernel construction; complete
  six-parameter (1,1,2,2) basis; exact uniform primary order 9 in that cell;
  and the three new primitive full-kernel controls with their stated orders.
FIRST UNSUPPORTED IMPLICATION: extending the finite cells to every primitive
  (a,b,k,r) or every specialization in the literal kernel, or identifying
  this canonical coefficient slice with every source-faithful q=3/RNS/Keller
  object. The translated-prefix extension and source/Keller bridge remain
  OPEN.
CONDITIONAL SUFFIX: the checked finite controls may be used as local
  evidence that kernel deformations can preserve the sparse primary budget;
  they do not supply a general finite-local factorization.
NON-CLAIMS: no uniform primitive theorem, no arbitrary translated theorem,
  no mate, no Keller pair, no global proper-intersection statement, and no
  JC2 conclusion.
```
