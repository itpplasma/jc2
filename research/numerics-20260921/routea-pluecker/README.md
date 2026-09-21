# Route-A nonlinear collar/Pluecker test

21 September 2026. Exact discovery control; not a proof, source exclusion, or
JC2 result. Named consumer: `A_20260921_SINGLE_MISSING_TRACE_REGULARITY`.

## Contract and source boundary

The adjacent reviewed Route-A packet proves an all-parameter **linear**
countercontrol: for collar-integral polynomials, `1` is a linear combination
of two Poisson brackets. Its surviving question is whether the fibre of

```text
        Lambda^2(V_integral)  ->  C[x,y]
        (P wedge Q)            |-> {P,Q}
```

over `1` meets the decomposable (Pluecker) cone. This packet runs the first
small exact nonlinear test rather than another bracket-rank sweep.

Source/revision pin: the collar model and linear stopping rule are taken from
`research/numerics-20260921/routea-coframe/README.md` (its recorded source pin
is `293d91bc84f6cf8a10592d9e493cdcf877dadc5e`), with the independent audit
frozen at its recorded `991ceef1` input. The live consumer and its dependency
scope are `A_20260921_SINGLE_MISSING_TRACE_REGULARITY` in the current proof
context; this packet does not alter that node.

The frozen collar is the pure first-order profile

```text
    x=t^(-1),       y=t^2+t^3 z,
    a=2,             m=2,
    deg_xy(P),deg_xy(Q) <= 4.
```

For the ambient monomial basis of degree at most four, `V_integral` is the
exact `QQ`-kernel of every negative Laurent coefficient after this
substitution. The resulting basis is

```text
1, y, xy, x^2 y, x^3 y-x, y^2, xy^2, x^2 y^2, y^3, xy^3, y^4.
```

The main test writes arbitrary `P,Q` in this 11-dimensional space and solves
all coefficient equations of `{P,Q}=1` by an exact characteristic-zero
Groebner calculation. This is equivalent to testing the decomposable cone:
every nonzero decomposable two-vector is `P wedge Q`, and the bracket-one
equation excludes the zero wedge.

The collar is a local valuation model inherited from the Route-A source
packets; it is not itself a proof that a finite normalization with exactly one
missing prime exists. The equation `{P,Q}=1` does impose the polynomial
constant-Jacobian condition on a hypothetical pair, hence is the available
global-etale condition in this bounded coefficient model. We do **not** encode
the actual finite normalizer, residue-degree passport, completeness of the
one-prime source, invertibility, or extension data at all other divisors.
Those omissions are decisive and remain open.

## Exact result

For `a=m=2`, the first degree at which the linear bracket image reaches `1`
is degree four:

| degree bound | `dim V` | bracket-image rank | augmented rank | nonlinear Groebner basis |
|---:|---:|---:|---:|---|
| 1 | 2 | 0 | 1 | `[1]` |
| 2 | 4 | 2 | 3 | `[1]` |
| 3 | 7 | 9 | 10 | `[1]` |
| 4 | 11 | 21 | 21 | `[1]` |

Thus degree four is the first genuine nonlinear discriminator: the linear
fibre is nonempty, but its decomposable part is empty in this finite collar
space. The degree-four system has 22 coefficient variables and 23 exact
`QQ` equations. The independent Sage/libSingular reconstruction uses the
coordinate identity

```text
    {P,Q}_{x,y}=1  <=>  P_t Q_z-P_z Q_t+t=0,
```

and returns the same unit Groebner ideal.

The linear witness is the already reviewed identity

```text
    {y, x^3 y-x} - 3 {xy, x^2 y} = 1.
```

In the four-dimensional subspace ordered as
`(y, x^3y-x, xy, x^2y)`, the exact linear fibre has wedge coordinates
`(1,0,0,0,0,-3)`. Its Pluecker value
`w12*w34-w13*w24+w14*w23` is `-3`, so this displayed witness is genuinely
nondecomposable. The full 11-dimensional Groebner result rules out a hidden
degree-four decomposable witness outside that four-space as well.

The precise residual is therefore:

> A smallest pure collar-integral space can have `1` in the linear bracket
> image while its full decomposable fibre is empty. A possible surviving
> Route-A mechanism is a valuation/initial-form obstruction to the Pluecker
> cone, but this packet gives no statement for higher degree, higher index,
> arbitrary tails, or an actual one-prime normalization.

The search stops here because the first structurally informative nonlinear
case and its closest linear control have both been obtained. Increasing the
degree would be a new task only after a source-faithful invariant or a
coverage theorem is supplied.

## Controls and mutations

* **Positive collar-linear control:** the displayed two-bracket identity is
  checked directly, and the full degree-four bracket matrix has rank equal to
  its augmented rank.
* **Positive ambient control:** after dropping collar integrality,
  `P=x,Q=y` has bracket `1`.
* **Negative bounded controls:** degrees 1, 2, and 3 have augmented rank one
  larger than the bracket rank; their nonlinear ideals are also `[1]`.
* **Deliberate equation-coverage mutation:** retaining only the polynomial
  constant coefficient accepts `(P,Q)=(y,H)`, `H=x^3y-x`, because its full
  bracket is `1-3x^2y`, not `1`. The complete 23-equation system rejects it.
* **Pluecker control:** the four-space linear solution above has nonzero
  Pluecker quadric `-3`; treating the linear span as if it were a single
  bracket is therefore detected as a false promotion.

The author implementation and the clean-room oracle are separate:
`pluecker_groebner.py` constructs `V` and the bracket equations in `QQ[x,y]`
with SymPy; `independent_oracle.sage` reconstructs the Laurent kernel and
transports the bracket to `(t,z)` before using Sage/libSingular. Neither
imports the other.

## Non-claims and handoff

This packet does not prove trace regularity, annihilate the connecting class,
exclude any unrestricted Keller source, or advance JC2. It is an
`EXACT-COMPUTATION-SCOPED` discovery control only. The actual one-prime,
globally etale source question remains the named consumer's open implication;
the omitted finite-normalizer and source-realization hypotheses must be added
before interpreting this as a Route-A theorem.

No PLAN, proof graph, route ledger, existing packet, commit, or push was
changed by this task.
