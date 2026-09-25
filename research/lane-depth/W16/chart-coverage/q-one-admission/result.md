# W16 q=1 chart admission: exact scope of the n=3, beta=s cell

25 September 2026. Predicate-level scope reconstruction from the reviewed
singular-normalizer adapter and the independently reviewed q=1 algebra
consumer. This is an admission/scope table, not a source-exclusion theorem.

## Frozen claim and source frame

Start with one actual plane Keller pair, its actual finite normalization
`Y`, and one actual missing prime `M`. The cited adapter assumes
`V=X union M`, `X=A2`, is connected, affine and normal, with
`M_red ~= A1`; it does **not** assume `V` smooth. The repaired review supplies
the source coordinate with a pole along `M`. Write

```text
q = -v_M(x) >= 1,     e = normal ramification index at M,     n=q+e,
beta(w) in w*C[w].
```

The residue degree `f` is arbitrary and is not `q`, `e`, or the tangential
stabilizer `g`. The reviewed chart is an actual whole-chart morphism
`lambda:A2_(c,u)->V`, with

```text
x=u^(-q),       y=u^n(c-beta(u^(-1))),
A=P o lambda,    B=Q o lambda in C[c,u],
J_(u,c)(A,B)=-q*kappa*u^(e-1).
```

The chart coordinate `u` need not be in the original source field when
`q>1`; the guaranteed source-field element is `u^q=1/x`. The selected
two-chart coefficient carrier instead requires the same-field `q=1` case.

## Predicate table

| Predicate in the fixed admitted frame | Consequence for the selected cell | Status |
|---|---|---|
| Actual `M`, with `V` connected affine normal and `M_red ~= A1` | Repaired BGV adapter supplies the retained Kummer chart and polynomial `A,B`; no smoothness assumption is needed | Required carrier hypothesis |
| `q=1` | `x=1/u`; source and chart lie in one function field, so the q=1 intersection theorem applies | Required for the selected same-field algebra |
| `e=2` | `n=q+e=3` | Required for `n=3`; if `q=1,e!=2`, an admitted q=1 chart still exists, but it is a different `n` |
| `beta(w)=b_1w+b_2w^2+w^3H(w)` with `b_1!=0`, `b_2=0` | The lawful source shear `y -> y+H(x)` removes the high tail; scaling `c,y` normalizes `b_1` to 1, yielding `beta(w)=w` | Exactly enters the selected `q=1,n=3,beta=s` cell |
| Same, but `b_2!=0` | The cited source shear changes beta only by `w^3*C[w]`; it cannot remove the quadratic coefficient | Does not enter this selected chart by the recorded operations; not an exclusion of the source |
| `b_1=0`, `b_2!=0` | The same allowed operations cannot create a linear term or remove the quadratic term | Does not enter this selected chart by the recorded operations; not an exclusion of the source |
| `b_1=b_2=0` | Then beta is divisible by `w^3` and the source shear removes it; the affine-chart argument would produce a closed complete `P1` in affine `Z_0` | Incompatible with the admitted BGV chart hypotheses; this is not a residual source class |
| `q>1`, even if `n=3` (e.g. `q=2,e=1`) and beta is linear | The chart remains admitted, but is a Kummer cover ramified over the retained source line; only `u^q` is guaranteed in the source field | Fails the selected same-field q=1 consumer; no q>1 transfer follows |
| Stabilizer `g=gcd(q,{n-k:b_k!=0})` | `q=1` forces `g=1`; for `q>1`, a nontrivial stabilizer can leave the isolated quotient point `1/g(1,-e mod g)` at `c=0` | The selected cell has no nontrivial quotient stabilizer; the general adapter explicitly retains it |

Here `b_1,b_2` are the coefficients after expressing beta in the fixed base
coordinate `w` and reducing high terms by the recorded original-source
shears. For `q=1,n=3`, the full allowed shear increment is exactly
`w^3*C[w]`, so the low class is `b_1w+b_2w^2`. Scaling preserves the zero /
nonzero pattern. The selected cell is therefore characterized in this
fixed frame by

```text
q=1,  e=2,  n=3,  b_1!=0,  b_2=0,
```

followed by the permitted normalization `b_1=1`. The same chart then reads
`s=u^(-1)`, `t=u^3*c-u^2`, `c=s^3*t+s`, and its actual transformed
Jacobian is `J_(c,u)(A,B)=kappa*u` (opposite sign in order `(u,c)`).

## What the table does and does not say

The adapter admits arbitrary `q>=1`, `e>=1`, and polynomial beta subject to
the stated normalizer hypotheses and `n=q+e`. It also proves at least one
interior coefficient `b_k` with `1<=k<n`; otherwise an original-source
shear would linearize the transition and contradict affineness of `Z_0`.
For `q=1`, the separately reviewed exact intersection criterion covers
arbitrary `n>=2` and arbitrary beta. The explicit intersection
`C[t,st,s^2*t,c]` and the downstream selected coefficient equations apply
only to `n=3,beta=s`.

Thus “fails the n=3,beta=s entrance” means only that the **chosen** marked
projection/frame does not satisfy the displayed predicates. The cited work
does not show that a source failing them in one frame cannot admit a
different permissible projection or source-coordinate frame satisfying
them. Nor does it force any hypothetical source into this subcell. In
particular, sources with `q=1,e=2,b_2!=0` remain chart-admitted; their
arbitrary-beta q=1 intersection is available, but the selected
`beta=s` coefficient analysis has not been transferred to them. The quotient
stabilizer is `g=1` in the selected q=1 cell; for `q>1`, the reviewed
adapter retains the possible isolated quotient point rather than smoothing
or discarding it.

## Frontier record

- **Established:** Under the reviewed actual-source and BGV hypotheses, the
  full Kummer chart, `n=q+e`, exact chart Jacobian, and polynomial pullbacks
  are available. The selected same-field cell has the exact predicate above.
- **First gap:** No source-wide theorem proves that some missing prime and
  source frame meet `q=1,e=2,beta mod w^3 C[w] = b_1w` with `b_1!=0`.
  Alternative-frame changes of the low beta class have not been classified.
- **Falsifier for an asserted universal entrance:** an admissible source
  frame with `q>1`, `q=1,e!=2`, or (at `q=1,e=2`) nonzero quadratic beta
  coefficient satisfies the actual chart-admission hypotheses but not the
  selected coefficient-chart predicates. This falsifies only that
  framewise implication, not a theorem allowing a different frame.
- **Next test:** classify all source polynomial automorphisms and marked
  chart changes that can alter the low beta class, then determine whether
  the q=1 arbitrary-beta intersection admits a coefficient consumer without
  normalizing beta to `s`.
- **Nonclaims:** no realization of a noninvertible Keller map, no universal
  selected-chart entrance, no q>1 transfer of the same-field intersection,
  no literal integrality,
  and no JC2 conclusion.
