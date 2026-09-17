# R22 split-cluster working packet

17 September 2026. Mode: **DISCOVER**. This packet fixes the claim and the
falsifiers before any new symbolic computation. It does not promote an
evidence status.

## TERMINAL CLAIM

For the first mixed face of an RNS survivor, fix a nonzero root `alpha` of
`C(X)` of multiplicity `mu`, so the local face of `P-p` has multiplicity
`k=r*mu`. Remove the total-ramification hypothesis from
`R20_DICRITICAL_RAMIFIED`: normalize every Puiseux sub-branch of

    Phi(X,tau;p)=Phi_0(X,tau)-p*tau^delta=0,
    delta=B*d-n,

compute the limit of `Q` on it, and decide whether at least one sub-branch
sweeps a polynomial graph over the `P`-value. The quantifiers are arbitrary
coprime `1<r<s`, arbitrary positive unequal `u,v` in the RNS rectangles,
arbitrary nonzero root and every zero-coefficient stratum beyond the face.

Closing `R20_HGEN_GAP` requires both a finite target limit and a graph
component forbidden by `DERIVED-NOGRAPH`. A finite algebraic cover of the
`p`-line is not a graph.

## ESTABLISHED

After exchanging variables, `v>u`. The first edge has coprime positive normal
`(A,B)`, `d=rv`, `n=Aru`, `delta=Bd-n=r(Bv-Au)>0`, and
`Phi(X,0)=C(X)^r`. The shared-face theorem gives `deg C=u`. Hence a nonzero
root of multiplicity `mu` has local multiplicity `k=r*mu` with `mu<=u`.
For a polynomial Keller mate, on every normalized branch of `P=p`,

    dQ=-kappa*dx/P_y.

The total-ramification packet proves the special case in which the entire
`k`-cluster is one branch. Chau's theorem forbids a polynomial graph in
`A_f` when `r>=2`.

## FIRST GAP

The exact first unsupported implication is:

    finite Q-limits on all split branches
       => one limit is a single-valued polynomial q_i(p).

Splitting permits monodromy in the parameter `p`; an individual limit can be
algebraic and the union can have `P`-degree greater than one. The old proof
does not distinguish finiteness from single-valuedness.

Before reaching that gap, the per-branch pole order itself must be proved
without replacing the full local polar by the face derivative
`C^(r-1)C'`. Pairwise contacts between split branches contribute to
`Phi_X`.

## PREDICTION BEFORE COMPUTATION

Write a branch as `tau=sigma^e` and let

    q=ord_tau(partial X / partial p).

Implicit differentiation should give

    ord_tau(Phi_X)=delta-q,
    ord_sigma(dQ/dsigma)=e*(q+A-B)-1.

The first `p`-dependent Newton term is predicted to obey `q>=delta/k` because
the local equation retains the monic point `(k,0)` while `p` first occurs at
`(0,delta)`. Since

    delta/k=(Bv-Au)/mu >= (Bv-Au)/u > B-A,

every split branch should have a finite `Q`-limit. This prediction is
strictly about valuation and does not predict that the limits are polynomial
in `p`.

The recorded example

    P=x^2*y^4-6*x*y^3+(9+x^3)*y^2

should have two index-one branches with `q=1`, and the formula should give
order zero for `dQ/dsigma` on both. The formal boundary `r=1` should retain
finite limits but must not trigger the `r>=2` graph contradiction.

## FALSIFIER

The valuation theorem is false if an exact local equation of the displayed
form has a Puiseux branch with `q<delta/k`, or if direct differentiation of
the original chart disagrees with `e(q+A-B)-1`.

The proposed closure is false if finite limits can have nontrivial algebraic
monodromy over `p` and form an allowed component of degree `(mr,ms)` rather
than a graph. A checker must therefore include a split Kummer model, not only
the recorded quadratic example.

The standing rational controls must retain their poles. They are not in the
polynomial RNS ring and cannot be used to refute a theorem whose proof uses
the original support inequalities.

## FORBIDDEN INFERENCES

- Do not replace the full `Phi_X` by the derivative of the first face after a
  cluster splits; contacts with all other branches remain.
- Do not infer that a finite branch limit is in `C[p]`; it is initially only
  algebraic over `C(p)`.
- Do not identify source ramification index, number of split branches, and
  degree of the image curve.
- Do not promote a fixed local or rational model to a polynomial Keller
  counterexample.
- Do not use the zero-root face; it is the separate
  `R20_ZERO_ROOT_FACE_GAP`.

## CHECK

1. Derive the exact chart identity for `P_y` and the per-branch order formula.
2. Prove the Newton lower bound `q>=delta/k`, preserving all sub-branches.
3. Replay the recorded split example, a totally ramified model, a hierarchical
   split model, the `r=1` boundary, and a Kummer-monodromy model with an
   independent symbolic oracle.
4. Determine the field of each finite limit. If graph production fails, stop
   at that first gap and record the exact obstruction instead of declaring
   `R20_HGEN_GAP` closed.

