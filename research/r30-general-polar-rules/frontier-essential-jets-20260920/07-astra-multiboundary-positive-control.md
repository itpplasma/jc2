# A polynomial positive-essential control with three missing divisors

20 September 2026. **AUTHOR-DERIVATION; independent review required.**
Synchronized base: `f04d0a28aa1242279aa6f63f9b41ae20c5672eb5`.
This expands the distinct polynomial pair in
`../frontier-survivor-gluing-20260919/156-astra-essential-jet-contraction-author.md`.
It does not repeat or change that note's nonpositive-jet contraction theorem,
transfer its review status, or promote its associated-graded paragraph.
The intended reader is the coordinator or independent mathematical reviewer.
All computations below are written derivations, not CAS receipts.

TERMINAL CLAIM: unrestricted polynomial Keller invertibility remains OPEN.
ESTABLISHED INPUT: the finite-normalizer open factorization for a dominant
quasi-finite polynomial plane map; no Keller boundary-classification theorem
is applied to the non-Keller map below.
FIRST GAP: constant Jacobian has not been shown to force the specialization
contraction in section 5 for the remaining positive-essential records.
FALSIFIER: the explicit degree-12 source below refutes exclusions based only
on simultaneous polynomial membership and finite-boundary polar primitives.
FORBIDDEN INFERENCES: a graded unit is not a source unit; polar exactness is
not whole-fiber exactness; an actual polynomial source need not be Keller.
CHECK: exact equations, all finite-target missing valuations, and the
whole-fiber obstruction; no PLAN, graph, script, or review changes.

## 1. New candidate mechanisms

**A. Simultaneous source-section membership.** For missing valuations
`v_1,...,v_h` on the SAME source ring `S=C[x,y]`, define

    S_v={f in S: v_i(f)>=0 for every i}.

The laws `v_i(fg)=v_i(f)+v_i(g)` and
`v_i(f+g)>=min(v_i(f),v_i(g))` make this one algebra, not independent
local choices. Actual target polynomials belong to it. The table in section
4 realizes three positive-essential valuations simultaneously with both
target polynomials in `S_v`. Even the graded relation `in(x)^2 in(y)=1`
at the first divisor comes from the nonunit `x^2y=1+zP` in `S`.
Verdict: simultaneous membership and graded invertibility alone do not
exclude essential jets. No finite-generation claim is needed.

**B. One polynomial for all finite-boundary polar primitives.** On smooth
formal charts of the missing primes, take meromorphic differentials modulo
regular differentials, and quotient their direct sum by the diagonal image
of `dS`. Call the class of the tuple `x dy` the polar class. For an actual
Keller map, `Q dP+x dy=dR_0` and regularity of `P,Q` on those charts force
this class to vanish. Source primitive changes add one diagonal `df`;
chart changes preserve regularity. In our control the single polynomial
`R_0=2xy` kills the polar class at ALL three missing primes. Nevertheless
`x dy` is not exact on one whole normalized fiber component.
Verdict: simultaneous finite-boundary polar exactness survives; its
replacement by whole-fiber exactness is strictly stronger on this source.

**C. Boundary values of the full Jacobian.** Whenever the quotient

    j_E=(dP wedge dQ)/(dx wedge dy) mod E

is regular, a global identity `J(P,Q)=kappa` forces every `j_E=kappa`.
This follows by substituting the SAME source polynomial `J`, including
all its coefficients, rather than comparing only vanishing orders.
Our three values are `-2,-3,6`; constant target rescaling cannot equalize
them. Verdict: this rejects the displayed control as Keller, but no
universal rule forcing unequal boundary values for positive jets is proved.
The mandatory controls are tested against A--C in section 6.

## 2. Chosen mechanism

We retain B together with its whole-fiber differential class. The new
evidence is a single quasi-finite polynomial plane with three actual
missing primes over the same node, one polynomial cancelling all their
polar parts, and an exact obstruction on a companion fiber component.
This is stronger source fidelity than separate local covers or the g1
curve control, but weaker than the full Keller and finite-cycle record.
It tests the distinction between finite-boundary gluing and polynomial
primitives on all branches without claiming a universal new exactness law.

## 3. Strongest theorem candidate

Over `C`, set

    P=x^3y-x,                 Q=y^4P-y.                       (1)

This is a dominant quasi-finite polynomial map of field degree 12. Its
nonproper-value divisor is exactly `{PQ=0}`. Its actual finite normalizer
has exactly three missing prime divisors, with target degrees all 1 and
ramification indices `2,3,6`. They have positive-essential coordinate jets.
The fiber over `(0,0)` consists of their three smooth boundary points and
the source point `(0,0)`, with local lengths `2,3,6,1`.

One source polynomial `2xy` matches the polar parts of `Q dP+x dy` along
all three missing divisors. It is an exact primitive on the entire reduced
fiber `P=0`. On the component `y^3P=1` of `Q=0`, however, `x dy` has no
rational primitive. The full Jacobian is nonconstant and has boundary
values `-2,-3,6`. These are author-level claims for (1), not JC2 claims.

## 4. Proof

### Polynomial source and degree drops

The triangular intermediate tower gives

    P y^4-y-Q=0,             y x^3-x-P=0.

Each fiber is finite: neither equation is the zero polynomial, even at
`P=0` or `y=0`, because its linear coefficient is `-1`. The generic
degrees of `C(x,y)/C(y,P)` and `C(y,P)/C(P,Q)` are 3 and 4. For example,
over `C(y)` the polynomial `yX^3-X-P` is irreducible with `P` an
indeterminate: quotienting by it gives the domain `C(y)[X]`, and its
leading coefficient is a unit. The quartic argument is identical.
Thus the field degree is 12. Direct differentiation gives

    J=(1-3x^2y)(1-4y^3P),
    J-1=-3x^2y-4y^3P+12x^2y^4P.                              (2)

In particular `J(0,0)=1`, but `J` is not constant.

### Exhaustive finite-target boundary valuations

At a missing prime, at least one of `x,y` has negative valuation;
otherwise the source coordinates extend the valuation to the original
affine plane, and separatedness of the finite normalizer puts its center
in the source. Write `a=v(x), b=v(y)` and require `v(P),v(Q)>=0`.
If `b>=0`, cancellation in `P` forces `b=-2a>0`. If `b<0`, cancellation
in `Q` forces `v(P)=-3b`, and the cubic equation then gives either
`a=-3b` or `2a+b=0`. The other strict comparison `3a+b<a` is inconsistent
with `v(P)=-3b`. A finite morphism cannot contract a boundary curve, so
the remaining target coordinate is nonconstant on each prime.

The following exact charts establish existence, uniqueness within each
case, and primitive normalization of these valuations. Their axes map
isomorphically to their target axes. Every displayed implicit equation
has nonzero derivative in its last unknown along its axis.

    E_A: x=z^-1, y=z^2+z^3P,
         Q=P(z^2+z^3P)^4-z^2-z^3P.

    E_B: y=z^-1, x=z^3h, P=z^3(1+Qz),
         z^5h^3-h-1-Qz=0,              h(0,Q)=-1.

    E_C: x=t, y=t^-2(1+t^5h), P=t^6h,
         h(1+t^5h)^4-(1+t^5h)-Qt^2=0, h(0,Q)=1.           (3)

Off their axes these charts are source charts. Their target fibers are
finite, including on the axes. Restricting to their smooth loci and using
the finite-normalizer open factorization identifies actual neighborhoods
in that normalizer. Each axis is missing because a source coordinate has
a pole; the complement of the source in each such neighborhood is only
that axis. Thus distinct missing axes cannot collide in these charts.
The valuation classification proves that there are no other missing primes.

| Prime | `v(x),v(y)` | `v(P),v(Q)` | Target image | Index | `j_E` |
| --- | --- | --- | --- | --- | --- |
| `E_A` | `-1,2` | `0,2` | `Q=0` | 2 | -2 |
| `E_B` | `3,-1` | `3,0` | `P=0` | 3 | -3 |
| `E_C` | `1,-2` | `6,0` | `P=0` | 6 | 6 |

The table and (3) give the exact nonproper divisor, not a branch-divisor
equality. At the origin the sole source solution is `(x,y)=(0,0)`.
Its local length is 1. The boundary local equations have leading terms
`-z^2`, `z^3`, and `t^6`, uniformly in the transverse coordinate. Their
lengths sum with the source length to `2+3+6+1=12`.

### Essential jets and retained endpoints

The first chart has `m=1,e=2,phi=z^2`. For the last two use the
orientation-preserving source coordinates `(y,-x)`. At `E_B`,

    -x=z^3+Qz^4+O(z^8),        m=1, e=3, phi=z^3.

At `E_C` choose the local root `y=z^-2`. Then

    x=z+(1/2)z^6+(1/2)Qz^8+O(z^11),
    m=2, e=6, phi=-z-(1/2)z^6.                               (4)

The last coefficient is absorbed into the formal transverse coordinate
at order `m+e`; these are expansions, not finite polynomial coordinate
changes. The other leading root `x~-z` is obtained by `z -> -z` and is
the SAME valuation `E_C`, as the rational `t=x` chart proves. Every
displayed jet has a positive essential exponent and no `c_m` term.

The retained source curve `R: x^2y=1` in `P=0` has in the first chart

    x=z^-1, y=z^2, (P,Q)=(0,-z^2), J|_R=-2.

Its closure meets `E_A` transversely over the target node. The other end
of `R` maps to target infinity. The other component `x=0` of `P=0` maps
by `Q=-y`. At `E_B,E_C`, the transverse retained germ is `Q=0`; its
nonlinear source component is `H: y^3P=1`. The other component is `y=0`.
Thus this endpoint is not inferred from a retained-sheet theorem.

### Simultaneous polar cancellation and its exact limitation

At `E_A,E_B`, both `x dy` and `d(2xy)` are regular, including their
transverse differential coefficients. At `E_C`, (3) gives

    x dy=-2t^-2 dt+regular,   d(2xy)=-2t^-2 dt+regular.

Consequently ONE polynomial `R_0=2xy` cancels every finite-boundary polar
part of `Q dP+x dy`. The companion polynomial is `PQ-xy`, since
the two proposed primitives must sum to `PQ+xy`. On all of `P=0`,
`Q dP+x dy=d(2xy)`: it vanishes on `x=0` and equals `2 dz` on `R`.
But the full source identity fails exactly by

    d(Q dP+x dy)=(1-J) dx wedge dy != 0.                     (5)

There is also a whole-fiber certificate. On `H`, put `a=x^2y`. Then

    x^5=a^3(a-1),       x dy=d(2xy)-da/x.                    (6)

The function field has degree five over `C(a)`: the simple zero at
`a=1` forces denominator five in the valuation of `x`. If `da/x`
had a rational primitive, averaging under `x -> zeta x`, `zeta^5=1`,
would produce one of the form `b(a)/x`, with `b in C(a)`. Necessarily

    b'-(1/5)(3/a+1/(a-1))b=1.                               (7)

A pole of order `k>=1` at an ordinary finite point gives an uncancelled
derivative pole. At `0` and `1` its respective coefficients are
`-k-3/5` and `-k-1/5`, also nonzero. Hence `b` is polynomial; regularity
of (7) forces `b(0)=b(1)=0`. Its degree `d>=2` then gives an uncancelled
term of degree `d-1`, with coefficient `d-4/5`, impossible for (7).
The zero polynomial fails as well. This proves the nonexactness claim.
The three ends of `H` lie over `a=0,1,infinity`: the first two are
`E_B,E_C`, while the last maps to target infinity. Their `da/x` orders
are respectively `1,3,-2`. At infinity, `a=s^-5` gives
`da/x=-5s^-2(1-s^5)^(-1/5) ds`, so all three residues vanish. Infinity
and whole-curve exactness cannot be replaced by finite-endpoint residues.

## 5. FIRST UNSUPPORTED IMPLICATION

For every hypothetical nonproper polynomial Keller source with the full
forced-endpoint record and normalized positive-essential charts,
`J(P,Q)=1 => rho_{0,E}(C[P,Q])=C for at least one missing E`, where
`rho_{0,E}(f)=f(z^-m,phi_E(z))`, remains unsupported.

## 6. Falsifier

Pair (1) is an exact falsifier of positive-essential impossibility from
A and B alone, including their simultaneous use on one polynomial source.
It is NOT a falsifier of the Keller implication in section 5. The test of
C excludes it, and (7) excludes whole-fiber primitive exactness for it.

| Mandatory control | Test against A, B, and C; verdict |
| --- | --- |
| All-order localized J=1 node family | Localized target expressions need not lie in the fixed whole `C[x,y]`; B and C may hold exactly. No source-section or source-unit conclusion follows. |
| Cyclic and separate-cyclic nodes | Local sections and polar primitives pass; equal coframe quotients are compatible. A product is not one polynomial plane. |
| Cubic cusp `(u,v^3+uv)` | Full Jacobian `u+3v^2` is nonconstant. Removing its zero divisor changes the source. Sheet switching is retained, not excluded by A or B. |
| Unibranch cusp | B is a differential quotient, not an invented local two-cycle. No branch-count or node transport conclusion is imposed. |
| Triangular automorphisms | Exact source primitives and C hold; there are no actual missing primes. Arbitrary infinity charts cannot substitute for them. |
| Boundary-unit and `B_*` controls | Localization can supply units and exact primitives absent from `C[x,y]`; A has a different ring. No localized unit is promoted. |
| `P=x^2y^2-y`, depth `d_k=6k-2` | Coherent finite normal depth is preserved at its recorded scope; no finite shadow supplies exact C or whole-fiber exactness. The older `Q=x+x^2P` has `J|_{x^2y=1}=-1`, not constant full J. |
| Nonmonic g1 curve control | Its curve primitives and first normal Jacobian pass, not full C; whole-source quasi-finiteness and multibranch nonproperness remain unsupplied there. |
| `F_m=(x,xy^m+y)` and `G_N=(xy,y^N)` | Both are non-Keller at the relevant degrees; the latter permits contracted curves. No Keller consequence of A--C is imposed. |
| Positive-essential pair (1) | A and finite-boundary B pass simultaneously; C and whole-fiber exactness fail by (2), (5), and (7). |

## 7. Exceptional strata

The degree drops `P=0,y=0` were included, and all boundary leading units
in (3) stay nonzero at the node. Root collisions in (4) do not double
the divisor count. The retained curves, both their ends, and the extra
fiber components are explicit. All valuations used are discrete;
no irrational or nondiscrete semigroup assertion is made. This example
contains no `e=1` missing prime and gives no exclusion of that stratum.
It has no cusp or singular boundary point requiring an adapter, and makes
no universal assertion about such special points or branch switching.
Its target axes form no finite graph cycle. Moreover its critical-value
set is not asserted to equal its nonproper divisor: it is not an etale
cover of the complement needed for the full same-source Keller record.

## 8. Luna handoff

- Check (2), the tower degrees, and both degree-drop fibers independently.
- Check all charts (3), their finite-normalizer embeddings, and completeness
  of the three valuation cases; verify the four fiber lengths at the node.
- Check (4), its root identification, retained incidence, and the diagonal
  polar cancellation by `2xy`, including transverse differential terms.
- Check the degree-five field, rational-function pole argument in (7), and
  all three ends of `H`; keep zero residues separate from exactness.
- On any supplied positive-essential Keller candidate, compute the actual
  specialization algebras, boundary Jacobian values, and whole-fiber
  differential classes. No request to search for a universal theorem.

## 9. Strategic verdict

CENTRAL IDEA FALSIFIED, WITH USEFUL SURVIVOR CLASS
