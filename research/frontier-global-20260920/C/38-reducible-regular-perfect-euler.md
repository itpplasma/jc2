# Reducible source-Euler exclusion with inactive-meridian propagation

20 September 2026. **AUTHOR PROOF; independent review pending.**
Sol-low discovery, integrated by the controller.
Source pin: `jc2@eae8d02e`. This uses the C2 retained/missing condition and
the **AUTHOR-PROOF** affine-open/local-retention theorem C/31. It extends the
regular-normal-perfect idea of the **AUTHOR-PROOF** C/34. It is not a review
or promotion of any of these inputs.

## Setup and exact retained-degree range

Let `f:A2 -> A2` be a hypothetical polynomial Keller map of generic degree
`mu>1`, and let `D=union_{i=1}^m D_i` be its complete reduced nonproper
divisor. Assume every component normalization is `A1`; allow arbitrary
finite singularities and arbitrary branch incidence. Put `S=Sing(D)` and

    b_q = number of analytic branches of D at q,
    v = sum_{q in S}(b_q-1),
    beta_i = #(normalization(D_i)^(-1)(S)),
    w_i = max(beta_i-1,0),
    z = #{i: beta_i=0}.

Let `d_i` be C/31's generic retained degree over `D_i`. For the *actual
complete nonproper divisor*, not an arbitrary auxiliary curve,

    1 <= d_i <= mu-1.                                      (1)

The lower bound is the C2 retained-sheet condition. For the upper bound,
let `Y -> A2` be the finite normalization in the source function field and
`X=A2` the Keller source embedded as the C/31 affine open. Because `D_i` is
an actual component of the nonproper set, some prime divisor of `Y\X`
dominates `D_i`; otherwise finite normalization plus `X` open would make the
map proper over a generic open of `D_i`, so `D_i` would not be a component
of the nonproper set. At the generic transverse disk, that missing prime
occupies at least one of the `mu` sheet labels (a ramified orbit occupies
all labels in its cycle). Hence not all labels are retained, proving the
upper bound. This argument uses completeness of `D`; it is false for an
arbitrarily enlarged discriminant.

Suppose the finite complement monodromy contains a nontrivial subgroup `Q`
which is normal, perfect, and regular on the `mu` sheets. Partition

    A = {i: the D_i meridian is a nonidentity sheet permutation},
    T = {i: the D_i meridian is the identity sheet permutation}.

The collection of component meridians normally generates the plane-curve
complement group, so `A` is nonempty. No individual meridian is silently
declared nontrivial.

Put `a=floor(mu/5)` and

    u_i = a       for i in A,
          mu-1    for i in T.

Then the sharpened degree range is

    1 <= d_i <= u_i.                                      (2)

Indeed, for `i in A`, choose a retained fixed sheet `o` and identify the
sheets with `Q` via `x |-> x.o`. Normality makes the meridian an automorphism
`alpha` of `Q`. It is nonidentity, so `Fix(alpha)` is proper. Its index is at
least five: an index at most four gives a nontrivial perfect subgroup of the
solvable group `S_4`. Thus `d_i<=|Fix(alpha)|<=mu/5`, hence (2). In
particular the hypotheses themselves force `a>=1`.

## Sharpened lower exclusion

Normalization and Euler additivity give `chi(A2\D)=1-m+v`. C/31 supplies

    1 = mu(1-m+v) + sum_i (1-beta_i)d_i + sum_{q in S} n_q, (E)

where `n_q=#f^{-1}(q)` is the retained local-group fixed-sheet count.
Using `d_i>=1` on positive coefficients, `d_i<=u_i` on negative
coefficients, and `n_q>=0`, (E) implies

    1 >= L := mu(1-m+v) + z
              - a sum_{i in A} w_i
              - (mu-1) sum_{i in T} w_i.                  (L)

Therefore `L>=2` excludes the source. This sharpens the corresponding coarse test: isolated normalized components contribute their forced retained
sheet, while inactive negative terms cost only `mu-1`, not `mu`.

## Incidence-propagated upper exclusion

For each singular point let `I(q)` be the set of global components having an
analytic branch at `q`. C/31's local formula gives

    0 <= n_q <= min_{i in I(q)} d_i.                       (3)

Thus an active component caps the local fiber even across every incident
inactive-meridian component. This is the precise propagation obtained here;
it does **not** turn the inactive meridian into a nonidentity permutation and
does not bound its generic retained degree by `a`.

Choose any incident assignment

    sigma:S -> {1,...,m},    sigma(q) in I(q),

and put `r_i(sigma)=#{q:sigma(q)=i}` and
`c_i(sigma)=1-beta_i+r_i(sigma)`. From (3),
`sum_q n_q <= sum_i r_i d_i`. Maximizing independently over (2) yields

    1 <= U_sigma := mu(1-m+v)
          + sum_i [ u_i*c_i(sigma) if c_i(sigma)>=0,
                    c_i(sigma)     if c_i(sigma)<0 ].       (U_sigma)

This holds for **every** incident assignment `sigma`. Consequently the source
is excluded if one can find an incident assignment with

    U_sigma <= 0.                                          (U)

Equivalently, use `min_sigma U_sigma<=0`. This is a finite weighted
orientation/assignment problem on the component-branch incidence hypergraph,
not a cover or quotient enumeration.

A simpler, weaker closed form follows by bounding each local term separately.
Let

    S_A={q: I(q) meets A},
    z_A=#{i in A:beta_i=0},   z_T=#{i in T:beta_i=0}.

Then

    1 <= mu(1-m+v) + a(z_A+|S_A|)
          + (mu-1)(z_T+|S\S_A|) - sum_i w_i.               (U0)

The final `-sum_i w_i` is forced by `d_i>=1`. The assignment bound can be
stronger because several singular fibers can be charged to one
high-incidence component before its coefficient becomes positive.

## Concrete all-degree ranges

1. Two smooth `A1` components meeting transversely at `r>=2` points, both
   meridians active. Here `m=2`, `v=r`, `w_1=w_2=r-1`, `z=0`, so

       L = (r-1)(mu-2 floor(mu/5)).

   Since the active retained sheet forces `mu>=5`, this is at least `3`.
   The divisor is excluded. If one meridian is inactive, the formula
   deliberately gives no blanket conclusion.

2. Three smooth `A1` components with ordinary transverse incidence graph a
   triangle, all meridians active. Then `m=3`, `v=3`, `w_i=1`, and

       L = mu-3 floor(mu/5) >= 2

   for every `mu>=5` (write `mu=5k+s`, `0<=s<=4`: the value is `2k+s`).
   Hence this configuration is excluded at every degree. If `t` meridians
   are inactive, the exact lower expression becomes

       L = mu-(3-t)a-t(mu-1),

   displaying rather than concealing the loss caused by trivial meridians.

3. More generally, if every component meets `S`, (L) reads

       L=mu(1-m+v)-a sum_A(beta_i-1)
                         -(mu-1)sum_T(beta_i-1).

   This includes multiple branches of one component at one point and
   arbitrary finite branch number; ordinary-node graph language is not used.

4. For `m=1` with a nonempty singular set, `T` is empty and
   `beta_1=|S|+v`, so

       L = mu*v - floor(mu/5)(|S|+v-1).

   The coarser consequence `4v-|S|>=1` recovers C/34's stated range. When
   `beta_1=0` (a smooth `A1` divisor), the threshold was never intended to
   apply: the correct lower expression is `L=1`, giving no exclusion.

## Scope and first gap

The theorem is all-degree and uses no fibre-connectivity claim or small
quotient scan. Its actual-source dependencies are C2 for `d_i>=1` and C/31
for (E), (3), and absence of extra smooth exceptional strata. C/31 and C/34
remain author evidence at this pin and require fresh independent review.

The new incidence propagation is only local: an inactive component meeting
an active one inherits `n_q<=a`, but not `d_i<=a`. A stronger claim would
require a source-faithful transport or connectivity theorem and is not made.
The next question is whether actual marked nonproper divisors force an
assignment with `U_sigma<=0`, or enough active meridians to make `L>=2`.

## Frontier record

    MODE / RESULT: DISCOVER / sharpened reducible all-degree criterion.
    CLAIM AND SCOPE: exact intervals (2), lower bound (L), and incidence
      assignment upper bounds (U_sigma).
    EVIDENCE: C2 + C/31 author inputs and elementary regular-perfect action.
    FIRST GAP: independent review; no universal active-incidence theorem.
    SURVIVING CONDITIONAL SUFFIX: L>=2 or some U_sigma<=0 excludes.
    NON-CLAIMS: inactive meridians need not activate across incidence; no
      fibre connectivity, quotient enumeration, universal C theorem, or JC2.
    NEXT DISTINCT ACTION: source-faithful active-incidence/assignment lemma.

