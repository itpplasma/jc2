# Independent Luna review: maximal cyclic boundary and the index-four budget

20 September 2026. **PASS, with the explicit conditional scope below.** This
is a fresh proof audit of
`maximal-cyclic-boundary-and-index-four-budget.md`, including the requested
quotient calculation, its coupling to the same-source Euler identity, and the
`e=4 => N>=8` consumer. It does not promote the author note, edit `PLAN.md`
or `docs/proof-graph.yaml`, or close any JC2 node.

## Frozen packet

The repository was clean at the requested base

    main@f18ef30dd71a1b213d1c99669025e546682a2992

No PLAN, proof-graph, route-ledger, or frozen-registry file was edited. The
reviewed note says it was written against an older short hash; the full hash
above is the freeze used here.

| input | SHA-256 |
|---|---|
| `maximal-cyclic-boundary-and-index-four-budget.md` | `80a9ce9f8bdcc1e7c6a5c889ca4919fe88c67b0c8ddc4014dc9bab2cb19bb64b` |
| `06-global-euler-missing-sheet-identity.md` | `dc971cae9e4cfee3fc0d15f76686f4e37bd516db897b157d739fae88bb3cf048` |
| `02-polynomialization-kummer-and-boundary-points.md` | `35a6bedd959df8f87eb7643da05574b7ad1b98b06d3bdcf2264c2f23160908f3` |
| `03-horizontal-degree-and-common-source-survivor.md` | `de6c50fd932f775450e88a03a153e0cd33332c2ab4d3dabab05e388436f8dfd6` |
| `frontier-essential-jets-20260920/graph-additions.yaml` | `00155481569b8e05a25c582b5fedeb1f3683a14adcde4b48ebd5fa4b25ccf878` |
| `docs/proof-graph.yaml` | `bb196906881b5cdb0fecdaab213f6c19c0db804b70d0c2e62ea2a00453075caf` |
| `algebraic-root-realization-of-the-generic-chart.md` | `e0bb9bc03186ed7e28240e6af0a1a3ebe9daed182c2d8226f9108a56a8698953` |
| `165-y2-algebraic-chart-review/165-y2-algebraic-chart-review.md` | `032d2873f3bf0777aae130ff907037a4352b8e98b2d34d0a20dc3ec537c2c6c5` |
| `164-y2-polynomialization-review/164-y2-polynomialization-review.md` | `846dd86064895f4773262bf40396cab3e68b8ed1afd39ca843ae206e875e3590` |
| `164-y2-horizontal-budget-review/164-y2-horizontal-budget-review.md` | `fc13066647db0c5ab1af02d6f6b7c763dbcaf1349082bf7684a5ced8704f62f1` |
| `165-y2-global-euler-review/165-y2-global-euler-review.md` | `82525a24f9b06afd0a0c714e8573c7cb2dcb6ba0887b922886c4795e403ed246` |
| `165-y2-global-euler-repair-review/165-y2-global-euler-repair-review.md` | `a80b3ede6e388d728a868f4162fa9f3c9b698b139d60d93c3b10a4dd2078baab` |
| `frontier-survivor-gluing-20260919/04-finite-cycle-and-stabilizer-rigidity.md` | `36161a93c7a2c2a691005b951cebb20596b842973dd05fd706823981c4ea591b` |
| `134-finite-cycle-stabilizer-review/134-finite-cycle-stabilizer-review.md` | `c460556d4fd39ad8b3d3551becb0c94423c37de1bd72f62428f86fa8496c5c02` |

The canonical graph scopes inspected at this freeze are
`R30_Y2_ALGEBRAIC_ROOT_CHART_ADAPTER`,
`R30_Y2_KUMMER_BOUNDARY_POLYNOMIALIZATION`,
`R30_Y2_HORIZONTAL_FIELD_DEGREE_RESTRICTION`,
`R30_Y2_SIMULTANEOUS_MISSING_SHEET_BUDGET`,
`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`, and
`R30_FINITE_CYCLE_STABILIZER_FILTER`. They all state conditional source,
normal-form, or imported-curve hypotheses; none is an unrestricted JC2 node.
The older `graph-additions.yaml` is a candidate handoff, not canonical
authority. Note 03 is not used in the arithmetic of the reviewed note; its
horizontal-degree result remains a conditional, separate restriction.

## Exact claims audited

The local claim is: for a cyclic quotient `1/g(1,-1)`, `e=g+1`, a smooth
lifted boundary curve, finite `pi`, no other local ramification divisor, and
`J=u^g` times a unit on the cover, the selected branch has

    Puiseux pair (r, g*r-1),  k_q=1,
    d_q=g*r,                  epsilon_q=g*(r-1)-1,

with `r>=2`. The global claims additionally assume the actual finite
normalizer, the note-02 boundary classification, the exact note-06 identity,
and the imported SG04/Chau facts that every actual nonproper component has
normalization `A1`, is not algebraically `A1`, and that the actual nonproper
curve has a finite identification cycle.

## Local quotient audit

The quotient calculation is sound at its displayed germ scope.

* Invariant monomials for `(a,b) -> (zeta*a,zeta^(-1)*b)` have exponent
  difference divisible by `g`. For `g>=3`, the only invariant terms below
  degree `g` are powers of `ab`; for `g=2`, the displayed quadratic
  determinant equations force the two quadratic forms to have no `v^2`
  term and a generic combination factors as `u*(alpha*u+beta*v)`. This gives
  an invariant target coordinate `U=ab` with a nodal quadratic part.
* The tangent step is valid but should be read with its group action: for
  `g>=3`, the tangent line of the invariant smooth lifted `E` at the fixed
  point is one of the two eigendirections; for `g=2`, the available factor
  `alpha*u+beta*v` can be chosen to be the tangent line. Choosing the factor
  tangent to `E` gives `a=H(b)`, `ord(H)=ell>=2`, and equivariance gives
  `ell=-1 (mod g)`. The note's phrase “compatible nonempty open conditions”
  is imprecise here (tangency is a selected closed condition), but the
  eigendirection/factor argument supplies the missing sentence and is not a
  change of hypotheses.
* In `L=b*d_b-a*d_a`, the right side of
  `L(V)=(a-H(b))^g A(a,b)` has a resonant diagonal term exactly when
  `ell=g-1`; its coefficient `-g*c*A(0,0)` is nonzero. Hence that case is
  impossible. Together with `ell=-1 (mod g)` and `ell>=2`, this gives
  `ell=g*r-1`, `r>=2`.
* Restriction to the two axes gives orders `g` and `g*ell`, so
  `I_0(ab,V)=g(ell+1)`. The degree-`g` uniformizing cover then gives
  `g*d_q=g(ell+1)` and `d_q=ell+1=g*r`. The argument uses multiplicativity
  of local degrees for the finite cover; it does not assume the quotient map
  is flat.
* After a diagonal target shear, restriction to `a=c*b^ell` has coefficient
  `c^g*S_g(ell)`, where

      S_g(ell) = sum_j (-1)^j*binom(g,j)/((ell+1)*j-g).

  Reindexing the elementary partial fraction identity with
  `alpha=-1/r` gives
  `S_g(ell)=g!/((ell+1)*alpha*(alpha+1)*...*(alpha+g))`, nonzero for
  `r>=2`. Dividing the two covering orders by `g` gives target orders `r`
  and `ell`; their gcd is one, so the local curve degree is `k_q=1`.

The compatible germ (8) is consistent with these formulas. The following
bounded exact control was run in the frozen checkout (Python 3.14.6,
SymPy 1.14.0):

    python3 - <<'PY'
    import sympy as s
    from math import comb
    a,b,c=s.symbols('a b c')
    for g in range(2,7):
      for r in range(2,6):
        ell=g*r-1
        V=sum(s.Rational(comb(g,i),ell*(g-i)-i)*(-c)**(g-i)
              *a**i*b**(ell*(g-i)) for i in range(g+1))
        J=s.diff(a*b,a)*s.diff(V,b)-s.diff(a*b,b)*s.diff(V,a)
        assert s.simplify(J-(a-c*b**ell)**g)==0
        assert s.Poly(V.subs({a:0,c:1}),b).degree()==g*ell
        assert s.Poly(V.subs({b:0,c:1}),a).degree()==g
        S=sum(s.Rational((-1)**j*comb(g,j),(ell+1)*j-g)
              for j in range(g+1))
        alpha=s.Rational(-1,r)
        rhs=s.factorial(g)/((ell+1)*s.prod(alpha+j for j in range(g+1)))
        assert s.simplify(S-rhs)==0 and S!=0
    print('PASS: 20 compatible-germ/partial-fraction cases')
    PY

Result:

    PASS: 20 compatible-germ/partial-fraction cases

This is only a finite algebra control; the proof of the all-`g,r` statement
is the displayed symbolic argument, not the bounded run.

## Coupling to the same-source Euler identity

For the same actual source, note 06 gives

    N-1 = sum_j e_j*f_j + sum_q epsilon_q,
    epsilon_q = d_q-e_j*k_q >= 0.

At the quotient point, `e_j=e=g+1`, `f=f_j`, `k_q=1`, and the local theorem
gives `epsilon_q=g*(r-1)-1`. Therefore

    N >= e*f + (e-1)*(r-1).                         (A)

For `f>=2` or `r>=3`, (A) implies `N>=2e`. The only case not already at
least `2e` is `f=1,r=2`, where equality in the weaker bound would be
`N=2e-1`. Equality in the Euler identity then forces exactly one missing
component and no other excess: the displayed component spends `e+(e-2)` of
the `N-1=2e-2` budget. This use of equality is valid because all omitted
terms in note 06 are nonnegative and refer to the same finite normalizer.

The imported finite-cycle statement is about the actual nonproper divisor
`D`, not automatically about the branch divisor `B`. In this equality case
there is only one missing component and hence only one `D`; the SG04 graph
cycle is therefore a self-identification of two distinct points of
`D^nu=A1`. Since `f=1`, the two points lift to two distinct points of `E`.
The local inequality from note 06 gives at least `e` fiber length at each,
so finite flatness gives `N>=e+e=2e`, contradicting `N=2e-1`.
Thus `N>=2e` is correct under the stated imported package. No residue degree
has been silently set to one before the equality case: `f` is retained in
(A), and only then forced to one in the sole borderline case.

## The index-four consumer

Assume an actual missing prime has `e=4` and `N<8`. The budget gives
`4*f<=N-1<=6`, hence `f=1`. A finite self-identification of its image would
have two distinct normalization preimages, each with local fiber length at
least four, impossible for `N<8`. Because the imported no-`A1` theorem applies
to each actual nonproper component, the injective normalization image `D`
must instead have a singular individual (unibranch) branch.

The note-02 arithmetic is also used correctly. Actual normalized charts have
`d=gcd(m,e,J)=1`, so `gcd(g,e)=1`; note 02 gives `g<e` for `g>1`. For
`e=4`, the only nontrivial possibility is `g=3`. The already audited
maximal-quotient result (`g=e-1`) excludes this when `N<8`; all remaining
points of `E` are smooth in `Y`.

At a selected singular branch point `q`, the local alternatives are valid:

1. If `d*pi(q)` has rank one, analytic coordinates give
   `pi=(a,V(a,b))`, `E={a=H(b)}`, `ord(H)=t>=2`, and
   `V_b=(a-H(b))^3` times a unit. Thus
   `d_q=ord_b V(0,b)=3t+1>=7`. Since `f=1`, `k_q=1`; the Euler budget spends
   `4+(d_q-4)=d_q>=7`, contradicting `N<8`.
2. If the rank is zero, both coordinate germs have order at least two. The
   exact Jacobian order three forces one order to be two. If both orders are
   two, their quadratic initial forms have zero Jacobian and are proportional;
   a linear target shear raises one order to at least three. In either case,
   finite intersection multiplicity gives `d_q=I_q(U,V)>=2*3=6`. This is
   legitimate because the map is finite, so the two germs have no common
   component, and a target shear preserves both the ideal and Jacobian order.
   For `N<=6`, the budget `N-1>=4+(d_q-4)=d_q>=6` is already impossible.
   For `N=7`, equality forces `d_q=6`, no other missing component, and no
   other positive excess. The SG04 cycle then requires a self-identification
   of `D`, which would consume at least eight sheets, contradicting `N=7`.

There is no hidden smoothness assumption in the rank split: the quotient
case was excluded first, and note 02's boundary classification leaves only a
smooth `Y` along `E`; rank one and rank zero are exhaustive for a map to a
smooth surface.

## Verdict and boundary

VERDICT: PASS

REVIEWED SCOPE: The local theorem, the conditional same-source implication
`g=e-1 => N>=2e`, and the conditional index-four implication `e=4 => N>=8`
are correct under their displayed local hypotheses, the exact note-06 Euler
identity, note-02's actual normalized chart/boundary classification, and the
SG04/Chau finite-cycle/no-`A1` inputs. The tangent-line sentence noted above
is an exposition repair, not a mathematical change of scope.

FIRST BAD BRIDGE: none inside that conditional scope. For unrestricted use,
the first unsupported implication remains

    every hypothetical polynomial Keller source
      => the full reviewed generic-to-algebraic boundary package
         (actual divisorial normal form, d=1 chart, all finite endpoint
          coverage, disjoint smooth missing lines, and no-A1 D-components).

That bridge is explicitly conditional in the canonical graph and is not
proved by this note. Note 03's horizontal-degree result is not a premise of
the cyclic-budget arithmetic and cannot repair this bridge.

CONDITIONAL SUFFIX THAT SURVIVES: The local Puiseux/correction formula and the
two numerical budget consumers remain usable as necessary conditions for any
source independently certified to satisfy the packet. In particular, an
actual index-four prime cannot occur at `N=6` or `N=7` under those hypotheses.

UNNECESSARY DEPENDENCIES: note 03 is route-adjacent but unused by the reviewed
proof. The target also does not need the horizontal degree `n`, central curve,
or torsor conclusions.

NON-CLAIMS: No exclusion of `g=1`, other ramification indices, arbitrary
positive essential jets, field degrees `N>=8`, or JC2 follows. A local
compatible germ is not a Keller pair. The graph's conditional statuses are
not promoted by this review.

REOPENING CONDITION: Supply an independent source-to-packet theorem for all
actual missing primes, or retain the packet as an explicit hypothesis in any
later application; then recheck the exact SG04/no-`A1` scope for the same
source before using the self-identification step.
