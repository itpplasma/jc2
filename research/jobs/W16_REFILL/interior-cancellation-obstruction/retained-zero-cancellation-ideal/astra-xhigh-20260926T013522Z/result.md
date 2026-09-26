# Exact cancellation ideal and a nonperiodic derivative-denominator tower

**AUTHOR-LEVEL — independent Astra xhigh review required.**
Worker 3.4; consumer `W16_SCOPE_ASSEMBLY`; 26 September 2026.
Mode: exact narrowing and finite-termination obstruction, conditional on one
actual hypothetical Keller source. No source exclusion or promotion.

## Delta and domination check

The proposed first-order scalar mechanism is dominated by the reviewed
Fitting/trace-dual results. More precisely, the simultaneous cancellation
ideal for **any fixed generating list of the reduced boundary ideal** equals
the reflexive different, exactly, including at closed points. Source-open
saturation does not produce a smaller principal denominator in `A`.

The new continuation is an all-order theorem: if `C_k` clears both commuting
Keller derivations through order `k` on that fixed list, then

```
C_k = O_Y(-D_k),    D_k = sum_{i: e_i>1} (k e_i - 1) M_i.             (1)
```

These are also the exact scalar denominator ideals for derivatives through
order `k` of **every element of A**. They never repeat up to rational scalar
rescaling when there is ramification. In particular the first-order different
raised to its kth reflexive power is insufficient: its required orders fall
short by `k-1` at each ramified missing prime. This eliminates a uniform
finite stabilization mechanism, without asserting that W16 needs one.

## Fixed carrier, numerator ideal, and exact first-order answer

Keep `S=C[x,y]`, the same polynomial `P,Q` with `J(P,Q)=kappa in C*`,
literal `R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, and its actual finite
normalization `R subset A subset S`. Keep the reviewed open
`X=Spec(S) subset Y=Spec(A)` and **all** missing prime divisors `M_i`.
Let `p_i=I(M_i)`, `b=intersection p_i=(g_1,...,g_m)` be reduced, and
`e_i` the actual normal ramification indices. Write
`delta_P=J(-,Q)/kappa`, `delta_Q=J(P,-)/kappa`.
No source, target, or cover field is substituted. All unramified missing
primes and retained source divisors remain present. This argument requires
no selected `q,e,beta` profile and changes no chart endpoint condition.

Let `F_alpha(T)=T^d+sum_{j<d} r_alpha,j T^j` be the monic minimal
relation over `R`, and `D=D_b=product F_alpha'(g_alpha) != 0`. Define

```
n_alpha,epsilon = D delta_epsilon(g_alpha)
  = -(D/F_alpha'(g_alpha)) sum_j (partial_epsilon r_alpha,j) g_alpha^j,
N = (n_alpha,epsilon : all alpha, epsilon=P,Q) subset A,
J = (D)+N,
C_1 = ((D):_A N) = ((D):_A J).
```

Thus `c in C_1` means exactly `c delta_epsilon(g_alpha) in A` for all
indices; it does not mean `c` divides `D`. Adding `D` to `N` does not change
this colon and prevents irrelevant common zeros of the derivatives from
being confused with a denominator obstruction.

Put `D_1=sum_i(e_i-1)M_i`. Then, as actual fractional ideals/modules,

```
C_1 = O_Y(-D_1) = Fitt_0(Omega_A/R)**,
J** = D O_Y(D_1).                                                   (2)
```

Here `**` is the rank-one reflexive hull and `O_Y(-E)` means its global
sections inside `L`. Equation (2) claims equality of the colon with the
reflexive Fitting ideal, not with the possibly smaller point-local Fitting
ideal. Normality makes the scalar membership test exact at closed points;
it does not compute the unsaturated numerator module there.

For explicit retained-zero saturation, write
`div_Y(D)=H+sum_i d_i M_i`, with `H` supported on retained primes. Then

```
J : b^infinity = (D) : b^infinity = A intersect D S = O_Y(-H).         (3)
```

At every retained prime `q`, all numerators have
`v_q(n_alpha,epsilon) >= v_q(D)`: these are precisely the requested
simultaneous source-regular divisibilities. Nevertheless (3) is nonprincipal
if some `d_i>0`. Indeed a generator `h` would have `div(h)=H`, so
`div(D/h)=sum_i d_i M_i`, a nonzero effective boundary-only principal
divisor, impossible on an affine-plane open. Thus the exact retained
cancellation ideal is principal on `X`, but not on `Y`.

Proof of (3): on `X`, `J O_X=D O_X`, because each derivative belongs to
`S` and `D` is included in `J`. Saturation by `b` contracts this equality
from the finite principal cover `D(g_alpha)` of `X`. In detail, localization
membership gives powers `g_alpha^n_alpha`; a sufficiently large power of
the finitely generated ideal `b` is contained in their generated ideal.
Consequently contraction is exactly the displayed saturation. Normality of
`A` and `S` identifies this contraction with the retained valuation ideal.
Do not replace `J` by `N` in (3): the raw derivative ideal can have its own
zeros. Also `C_1:b^infinity=A` deletes its boundary support; it says nothing
about whether `1` belongs to `C_1` before localization.

## Proof of the all-order theorem

For every integer `k>=1` set

```
M_k = A + sum_{alpha, 1<=a+b<=k} A delta_P^a delta_Q^b(g_alpha),
C_k = (A:_L M_k) = {c in A : c M_k subset A}.
```

These are finite fractional modules and nonzero denominator ideals. The
condition is a finite list of rational-function membership tests in normal
`A`, hence is exactly the intersection of its height-one tests. In
particular `C_k` is already reflexive; no unsupported codimension-two
extension is inserted.

At a missing prime the reduced ideal localizes to `b A_p=t A_p`, so at
least one of the fixed generators has order one. Use the reviewed adapted
completed DVR `ell[[t]]` after a **constant** invertible target recombination
`(U,V)`, with `V=z`, `U=H(t,z)`, and

```
H_t=t^(e-1) h(t,z),  h(0,z)!=0,
delta_U=H_t^(-1) partial_t,
delta_V=partial_z-(H_z/H_t) partial_t.                              (4)
```

The coefficient field is finite separable over `C(z)`. Both frame
derivatives preserve `ell[[t]]`, and the inverse differential matrix has
coefficient orders at least `1-e`. For any Laurent series of order `m`,
either Keller derivation therefore has order at least `m-e`; on a regular
series its first derivative has the sharper bound `1-e`.

Suppose `e>1`. Iterating the first bound on a generator of order at least
one gives order at least `1-ke` for every word of length at most `k`.
For a chosen order-one generator `g=t u(t,z)`, the leading term of its
pure normal iterate is exactly

```
delta_U^k(g) = u(0,z) h(0,z)^(-k)
               product_{j=0}^{k-1}(1-j e) t^(1-k e)
               + terms of strictly higher order.                  (5)
```

Every displayed factor is nonzero in characteristic zero for `e>1`.
Formula (5) follows inductively: differentiating the lowest power gives
the factor `1-je`, while differentiating its higher-order unit terms cannot
reach that power. Since `delta_U` is a constant linear combination of the
commuting original derivations, its kth power is a linear combination of
their order-k mixed iterates. Some mixed iterate therefore attains `1-ke`.

If `e=1`, the inverse matrix in (4) is regular, so all iterates remain
regular. At every retained prime the polynomial Keller derivations likewise
preserve the local source ring at all orders. The `A` summand in `M_k`
gives minimum order zero at all these primes. Hence

```
(M_k)** = O_Y(D_k),       (A:M_k) = O_Y(-D_k),
```

proving (1) simultaneously at every actual prime. For an arbitrary
`a in A`, its first derivative has order at least `1-e`, and subsequent
ones lose at most `e` each; this proves the same upper pole bound for all
of `A`. The fixed generators already attain it, so the scalar denominator
ideal for the larger derivative family is exactly `C_k` too.

For `k=1`, these orders prove (2): at a missing prime the numerator ideal
augmented by `D` has order `d_i-(e_i-1)`; at retained primes it has order
`v_q(D)`. The identity with the reflexive Fitting ideal uses its reviewed
height-one orders. Thus no independent first-order class restriction is
being advertised.

## Uniform failure of finite scalar stabilization

Let `B_ram=sum_{e_i>1} M_i` and `E_ram=sum_{e_i>1} e_i M_i`. Then

```
D_k = k D_1 + (k-1) B_ram,
D_(k+l)-D_k = l E_ram.                                             (6)
```

The reviewed nonempty-boundary carrier has some ramified missing prime;
equivalently use that as the explicit hypothesis of the following corollaries.
No nonzero effective boundary divisor is principal: if `div(f)` were such
a divisor, normality gives `f in A`, and `f|X` has neither zeros nor poles,
hence is a unit of `C[x,y]`, a constant. Apply this to (6):

* `C_(k+l)` cannot be a rational scalar multiple of `C_k` for any `l>=1`.
  Such a multiple would give a principal divisor `l E_ram`. Thus a finite
  catalogue of denominator ideals, even up to rational rescaling, cannot
  cover all derivative orders.
* The ideals `C_k` strictly decrease and their intersection is zero. No
  fixed nonzero scalar clears all iterates. A finite fractional `A`-module
  containing the fixed `g_alpha` cannot be stable under both derivations:
  its valuations are bounded below, whereas (5) is unbounded below.
* Every nonzero element of every `C_k` has a retained zero. Full cancellation
  of retained zeros by an element of `A`, while keeping every quotient in
  `A`, cannot yield any nonzero scalar denominator with boundary-only zeros.
  The obstruction cannot disappear by taking a positive reflexive power:
  `n D_k` is again a nonzero effective boundary divisor.

These are conditional obstructions to the stated scalar/module mechanisms.
They are consistent with all iterates being polynomials in `S`, since `S`
need not be finite over `A`. No derivative-stability premise has been added.
Nonperiodicity does not rule out a finitely generated graded/Rees algebra or
a finite formula for the sequence; only the specified finite catalogues up
to scalar and finite derivation-stable modules are excluded.

## Hostile controls and reproducible evidence

The reviewed trace-dual localization continuation already identifies the
first-order reflexive derivative module with the codifferent; (2) is its
finite-boundary-list realization, not a new first-order exclusion. The
compatible target-infinity and two-prime ledgers remain compatible: (3)
explains exactly why retained zeros cannot be scalar-cancelled globally.
No formal ledger is being promoted to a polynomial source.
The earlier retained-reciprocal module no-go starts with `1/x` outside `S`;
here every iterate is a source polynomial, its pole is at a missing prime,
and the extra conclusion is nonperiodicity even after rational rescaling.

`oracle.py` performs independent exact rational differentiation with SymPy
1.14.0 over `Q(t,z)`. Run `timeout 120s python3 oracle.py` in this directory.
It passed for `H=z+t^e(1+z+t)`, `g=t(2+z+zt)+t^3`, all derivative words
through order three, and `e=1,2,3,5`. The minimum orders for `e=2,3,5` are
respectively `(-1,-3,-5)`, `(-2,-5,-8)`, `(-4,-9,-14)`; for `e=1` they
are `(0,0,0)`. These are finite formula checks, not universal proof.

The deliberately false power rule is rejected already by the exact local
control `H=t^2`, `g=t`: `delta_U^2(g)=-1/(4t^3)`, so a first-order
denominator squared leaves a pole. The mutated input `g=t^2` gives second
derivative zero; the valuation-one generator hypothesis is essential for
attainment. These rational controls do not satisfy the global polynomial
source adapter and are used only to audit local formulas. The universal
proof is (4)-(6), with retained/source regularity supplied by the same Keller
pair throughout.

## First gap, surviving suffix, and next action

**First gap:** no actual-source identity has been proved that forces one
`C_k` to be principal, or two distinct `C_k` to be rationally isomorphic.
The complete derivative system instead forces their nonperiodic classes.
Regularity on `X` supplies no such identity, and saturation erases precisely
the boundary information needed to test it.

**Surviving conditional suffix:** any independently source-derived
principalization or periodicity of these exact ideals would exclude the
nonempty ramified boundary. The reviewed reciprocal-integrality contradiction
consumer also survives unchanged; nothing here produces its hypothesis.

**Strongest next discriminator / changed action:** stop the scalar saturation
and reflexive-power iteration for this consumer. A proposed replacement must
use data discarded by these ideals (the full two-column derivation lattice,
unsaturated numerator relations, or global polynomial termination/infinity)
and prove an actual incompatibility, not merely reproduce (1). The exact test
for any claimed finite scalar stabilization is (6). This transfers uniformly
to all admitted `q,e,beta` profiles, including `q>1` and quotient points, in
`K_source` only; it gives no point-local Fitting formula on a Kummer cover.

Provenance: base `8d79d4c75b1371c08145689836c485408e20c8ab`; `freeze.json`
pins the exact input, result, oracle, and result/oracle patch hashes. No
shared state, commits, pushes, other workers' files, or hosts were changed.
