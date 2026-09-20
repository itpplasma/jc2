# C0/C27: the Path-E jet divisor on the actual retained/missing source

20 September 2026. **SCOPED AUTHOR/RESEARCH RESULT; not an independent review or
promotion.** This is the requested C27 same-source calculation. It uses the
actual finite normalization of the polynomial plane and the actual generic
`P`-fiber; it does not use an anonymous cover or a target-only period.

Frozen base: `33a38cdbc37166321b371a668c277231a94923b1`.

## 1. Common source and notation

Let

    F=(P,Q): U=A^2 -> Y=A^2,
    R=C[P,Q] subset S=C[x,y],
    A=normalization of R in L=Frac(S),
    X=Spec(A),  Delta=X minus U,
    pi:X->Y,
    mu=[L:Frac(R)].

Use target coordinates `(r,s)=(P,Q)` after the legal generic-direction
choice for which every irreducible component `D_i` of the exact reduced
nonproper image `pi(Delta)` is finite over the `r`-line. Write

    Delta = disjoint_union_j E_j,
    pi(E_j)=D_(i(j)),
    e_j = divisorial ramification index along E_j,
    f_j = [C(E_j):C(D_(i(j)))],
    lambda_i = [C(D_i):C(r)] = deg(P|D_i^nu),
    M_i = sum_(j:i(j)=i) e_j f_j.

Here `lambda_i` is the horizontal degree of the target nonproper curve; it
is not the field degree `mu`. The same finite normalizer supplies all of
these labels. The source record gives

    mu - 1 = sum_i M_i + epsilon,
    epsilon = sum_(j,t) b_j(t) >= 0.                       (C27.1)

The `b_j(t)` are the retained-sheet corrections at finite exceptional
points. They are retained rather than silently discarded.

Let `k=C(r)`, let `C=Xbar_eta` be the smooth projective model of the actual
geometrically integral generic `P`-fiber, and let

    U_eta = C minus S,       q=Q in k(C),       g=genus(C).

Split the complete reduced complement `S` over a finite separable extension,
as in the Path-E record, and write `S=S_fin disjoint_union S_inf`. At a finite
marked point `b`, write `q=alpha_b+unit*z_b^(e_b)`; at an infinity point `a`,
write `q=unit*z_a^(-m_a)`. Put

    E_Q=sum_(a in S_inf) m_a[a],
    Z_Q=sum_(b in S_fin) e_b[b],
    s=#S.

Residue-degree weights are understood before splitting. The complete-source
adapter is the generic-fiber Lemma 1.3 in `docs/generic-fiber-mordell-weil.md`:
the finite points of `X_eta` omitted from `U_eta` are exactly the `E_j`, with

    deg_k(E_j)=f_j lambda_(i(j)).                         (C27.2)

The remaining points of `C` outside `X_eta` are exactly the poles of `q`.
Thus the finite marked points in Path-E are precisely the generic `P`-fiber
intersections with the actual finite-normalization boundary, including
unramified missing points (`e_b=1`).

## 2. The shared degree calculation

On the generic `P`-fiber, the local ramification index of `q` at the closed
point `E_j` is the same `e_j` as the transverse divisorial index of `pi`.
This is the local DVR statement used in Proposition 6.1 of the generic-fiber
record. Combining it with (C27.2) gives the exact identity

    deg(Z_Q)
      = sum_j e_j deg_k(E_j)
      = sum_j e_j f_j lambda_(i(j))
      = sum_i lambda_i M_i.                              (C27.3)

This is the source-faithful bridge: `M_i` must be pulled back through the
generic `P`-degree `lambda_i`. Replacing the right side by `sum_i M_i` is
only valid when every `D_i->A^1_r` is degree one.

The Path-E divisor calculation gives the same number independently. Since
`q` has degree `mu`, `deg(E_Q)=mu`; since `dq` is nonzero on `U_eta`,

    div(dq) = sum_(b in S_fin)(e_b-1)[b]
              -sum_(a in S_inf)(m_a+1)[a].                (C27.4)

Taking degrees on `C` yields

    deg(Z_Q)=mu+2g-2+s.                                   (C27.5)

Equations (C27.3) and (C27.5) are the new joint degree identity:

    sum_i lambda_i M_i = mu+2g-2+s.                       (C27.6)

No vanishing of the distinguished Path-E jet class is used here.

## 3. The same defect as an Euler characteristic

The finite map `X_eta -> A^1_s` has total local length `mu` on every fiber,
and the length is one on `U_eta`; at a generic boundary point `E_j` it is
`e_j`. Integrating the constructible fiber-length function gives the actual
source identity

    chi_c(U_eta) = mu - sum_j e_j deg_k(E_j)
                  = mu - sum_i lambda_i M_i.              (C27.7)

This is the generic-fiber specialization of the retained/missing finite
normalization calculation, not an abstract covering assertion. On the other
hand, the projective curve gives

    chi_c(U_eta)=2-2g-s=mu-deg(Z_Q),                       (C27.8)

by (C27.5). Hence Path-C and Path-E compute the same Euler defect in two
ways, and both give (C27.6).

The Riemann--Roch jet sequence records the same defect as an Euler-characteristic
difference:

    0 -> O_C(E_Q-Z_Q) -> O_C(E_Q) -> O_{Z_Q}(E_Q) -> 0,

so

    chi(O_C(E_Q))-chi(O_C(E_Q-Z_Q))
      = deg(Z_Q)
      = sum_i lambda_i M_i.                              (C27.9)

The sequence is exact even when the distinguished class in its evaluation
cokernel is nonzero. The class controls solvability of the lift; its Euler
defect is the fixed degree in (C27.9).

## 4. A genuinely new inequality, and what it does not close

Combining (C27.1) with (C27.7) gives the common-source formula

    chi_c(U_eta)
      = 1 + epsilon - sum_i (lambda_i-1)M_i.              (C27.10)

On the high-genus branch `g>=2`, the affine generic fiber has `s>=1`, hence

    sum_i (lambda_i-1)M_i
       = 2g+s-1+epsilon
       >= 4+epsilon.                                     (C27.11)

Thus a high-genus actual source must carry at least four units of weighted
horizontal nonproper degree, plus every retained-sheet correction. This is a
same-source restriction: `lambda_i`, `M_i`, `epsilon`, `g`, and `s` are all
read from the one finite normalization/generic-fiber record.

It is not yet a contradiction. The existing Path-C budget controls
`sum_i M_i+epsilon=mu-1` without the factors `lambda_i-1`; the current
records provide no source-uniform upper bound on
`sum_i(lambda_i-1)M_i`, nor a bound relating it to `mu` alone. The first
unsupported bridge for C27 is therefore:

    actual polynomial Keller source
      -> an upper bound incompatible with (C27.11)
        (equivalently, a new bound on the weighted horizontal defect).

Do not infer this bound by dropping the `lambda_i`, by identifying target
curve degree with field degree, or by setting `epsilon=0`. None is justified.

## 5. Mandatory controls and scope boundaries

* **Automorphism:** `Delta` is empty, `mu=1`, `M_i=epsilon=0`; a coordinate
  `P` has `g=0`, `s=1`, so (C27.6)--(C27.10) read `0=0` and `chi=1`.
* **Unramified missing labels:** `e_j=f_j=1` components remain in `M_i` and
  in `Z_Q`; deleting them changes (C27.3). Equal finite `q`-values remain
  separate marked factors before any value polynomial is formed.
* **Vertical/omitted components:** if some `D_i` is vertical, `lambda_i` is
  undefined and the adapter fails. The legal generic target-direction choice
  is a hypothesis, not a post hoc change after the fiber is fixed.
* **Localized etale controls:** the odd-`n` Path-E examples are not sources
  `A^2` and have different whole-source Euler characteristic; they cannot
  test (C27.7) or supply a Keller contradiction.
* **No Keller closure:** (C27.6)--(C27.11) do not prove `mu=1`, do not prove
  vanishing of the Path-E jet class, and do not address JC2. They also do not
  assert that `lambda_i=1` or that every retained correction vanishes.

The current frontier context was replayed with

    PYTHONDONTWRITEBYTECODE=1 python3 scripts/proof_context.py --frontier --deps 1

at the frozen base. It reports `R30_POSITIVE_BRANCH_TRACE_KELLER_GAP` OPEN and
`R30_TIME_DEGREE_MISSING_SHEET_BUDGET` INDEPENDENT-PASS-WITH-SCOPE. Those
statuses are context only; this note does not alter the proof graph or PLAN.

## 6. Frozen source hashes

At base `33a38cdbc37166321b371a668c277231a94923b1`:

    docs/generic-fiber-mordell-weil.md
      786f5e3a584595c9b2686b08ba2f2c13b439748aa5cc83369a4f3d1fd3d51ae7
    docs/normalization-boundary-budget.md
      c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74
    docs/proof.md
      fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534
    research/r30-general-polar-rules/path-e-high-genus-20260920/01-logarithmic-lift-obstruction.md
      4fff8d0d07aa00dc9284e7c02a5a32f0149e0ed49f67491a972ae52221842a89
    research/r30-general-polar-rules/path-e-high-genus-20260920/04-luna-review.md
      03ad9df510138ffafeddb9e87ca38e92607f39d6451b0c6aae0019a65494915e
    research/r30-general-polar-rules/frontier-essential-jets-20260920/06-global-euler-missing-sheet-identity.md
      dc971cae9e4cfee3fc0d15f76686f4e37bd516db897b157d739fae88bb3cf048
    PLAN.md
      7cf86599984dd460a6efcfb219db0633df857eaafb9d9021573bc391cdbb3acd
    scripts/proof_context.py
      88b1debd83ac1b0334e60e9260c26e2c8492db0b731c23e17e39ff6d9695ca55

This is a scoped C27 author/research artifact only. It leaves PLAN, the proof
graph, and the route ledger untouched.
