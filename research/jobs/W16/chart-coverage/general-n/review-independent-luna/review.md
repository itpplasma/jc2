# Independent review: W16 q=1 general-n exact-J leading form

25 September 2026. **PASS WITH SCOPE.** The arbitrary-`n`, arbitrary-`beta`
leading-form and legal target-shear argument is valid in the fixed q=1
same-field embedding under the exact constant source-Jacobian hypothesis.
It reaches the stated coprime nondividing terminal form and proves no further
exclusion or integrality result.

## Frozen inputs

The pinned base is `638e6689db33b17fec5a14e9947e5e32feec6b5d`. The candidate
result SHA-256 is
`d5f391e01d363e2a95a539fdc541c50c788aaa486c1f73be1f049e74710cc35e`.
Its result-only worktree patch is reproduced as a new-file diff
(`git diff --binary --no-index /dev/null <result.md>`): 7,205 bytes, SHA-256
`3fc273d4ecfa2b8c1b6cafa4eeab7c954b37721078c83f1e9808ceebf206ee6e`.
The candidate's freeze.json has SHA-256
`e10effdca8782cfaf129084f43d4bc1ec7343638414949d4a83f15cb9dd7fd4e`.
All seven listed source inputs match their hashes when read from the pinned
base commit.

## Coordinate Jacobian and arbitrary-beta intersection

In the fixed common field, `u=s^(-1)` and `c=s^n*t+beta(s)`, so the inverse
rational substitution is `s=u^(-1)`, `t=u^n(c-beta(u^(-1)))`. In output order
`(s,t)` and variable order `(c,u)`,

```text
J_(c,u)(s,t) = det [[0,-u^(-2)],[u^n, d(t)/du]] = u^(n-2).
```

The beta derivative is in the lower-right entry and does not affect the
determinant. Reversing the variable order gives `J_(u,c)(s,t)=-u^(n-2)`.
For `A=P o theta`, `B=Q o theta`, the chain rule therefore gives
`J_(c,u)(A,B)=u^(n-2)*(J_(s,t)(P,Q) o theta)`. Since q=1 makes this a
birational change of coordinates, substitution is injective, so the full
identity `J_(c,u)(A,B)=kappa*u^(n-2)` is equivalent to
`J_(s,t)(P,Q)=kappa`.

The earlier arbitrary-beta result supplies the all-degree coefficient
criterion for `I=S intersect T`: write `G(u,c)=sum p_j(u)c^j`, substitute
`c=s^n*t+beta(s)`, and require every resulting `t`-coefficient to be in
`C[s]`. Its explicit generator description is a separate special case
(`beta=s`); the candidate correctly uses the general coefficientwise
criterion and does not assert the special generator list for arbitrary beta.
The new claim here is the exact-J leading-form/shear extension for arbitrary
`n>=2` and beta, not the intersection theorem itself.

## Leading coefficients and degree bound

For nonzero `F=sum_(j=0)^D p_j(u)c^j` in `I`, its top source
`t`-coefficient is `a_D(s)=s^(nD)*p_D(1/s)`. No lower `c`-power contributes
to that `t`-degree; the coefficient is nonzero. Membership in `C[s,t]`
forces `a_D` to be polynomial, and because `p_D(1/s)` has only nonpositive
powers of `s`, `deg_s(a_D)<=nD`. This also proves `deg_t(F)=D` and
`I intersect C[s]=C`.

For a pair with exact nonzero constant Jacobian, neither `t`-degree can be
zero: a degree-zero member of `I` is constant. Write the positive degrees as
`p,q` and the leading coefficients as `a(s),b(s)`. In
`J_(s,t)(P,Q)=P_s Q_t-P_t Q_s`, the coefficient of `t^(p+q-1)` is exactly
`q*a'*b-p*a*b'`; terms below either leading degree contribute only smaller
powers. Since `p+q-1>=1`, that coefficient vanishes. Thus
`(a^q/b^p)'=0`, and characteristic zero gives `a^q=lambda*b^p` for a
nonzero constant. With `d=gcd(p,q)`, `p=dh`, `q=dk`, and `gcd(h,k)=1`,
valuation comparison at every irreducible in `C[s]` yields
`a=alpha*r^h`, `b=beta0*r^k` for one polynomial `r` and nonzero constants.
The top-coefficient bounds `deg_s(a)<=np`, `deg_s(b)<=nq` imply
`deg_s(r)<=nd`, including constant `r`.

## Lawful shears and termination

When `h=1`, `p=d` divides `q=dk`, and
`Q <- Q-(beta0/alpha^k)P^k` cancels its top `t`-term. This is a triangular
polynomial automorphism of the target coordinates with determinant one. It
leaves `C[P,Q]` unchanged, keeps both outputs in the ring `I`, and preserves
the source Jacobian. The new degree of `Q` strictly drops. It cannot become
zero or degree zero, since that would make the new output constant and the
Jacobian zero. When `k=1`, the symmetric shear
`P <- P-(alpha/beta0^h)Q^h` has the same properties. This includes `h=k=1`.
Each operation strictly lowers the positive integer `p+q`, so the process
terminates. At termination neither degree divides the other, hence `h,k>=2`
and the stated common key form remains. No shear past this terminal case is
claimed.

## Actual admission and stopping point

The algebraic proof is conditional on the fixed embedding, `P,Q in I`, and
`J_(s,t)(P,Q)=kappa`; it does not itself admit an actual source chart. For an
actual-source application, the reviewed adapter requires an actual Keller
pair, its actual finite normalization and missing prime, with the partial
surface `V` connected, affine and normal and reduced boundary
`M ~= A1`. It supplies a whole-chart morphism, original-source coordinates,
polynomial pullbacks, `n=q+e`, and the exact Jacobian; smoothness of `V` is
not assumed. The actual chart also has the adapter's beta restrictions,
including an interior coefficient. An arbitrary formal q=1 embedding is
not thereby an admitted normalizer chart.

The same-field argument depends on `q=1`: for `q>1`, only `u^q=1/x` is
guaranteed in the source field. The candidate correctly makes no q>1 transfer.
Its precise remaining algebraic gap is the terminal coprime nondividing
leading form. No next shear, contradiction from the remaining coefficients
and intersection constraints, literal-ring monic equation, actual source
construction, or W16 promotion is established.

**First invalid bridge:** None within the stated algebraic scope.

**Nonclaims:** No universal source-frame entrance into this q=1 class, no
q>1 transfer, no terminal key-form exclusion, no literal integrality, and no
JC2 or W16 conclusion.
