# Independent review: forced degree drop in every contact polynomial

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed packet:
`research/frontier-parallel-20260920/B0/38-forced-contact-degree-drop.md`.
Reviewed commit: `ef361d8f2570879ab26fe9eff18d08b481cb2e69`.

## Verdict

The componentwise leading cancellation is correct:

    lc(q_alpha)^r=beta^r lc(p_alpha)^s,
    deg(q_alpha^r-beta^r p_alpha^s)<=m'_alpha*r*s-1.

It holds for every actual nonproper component in the literal RNS target
coordinates and survives the legal generic recentering.  Thus equality in the
raw packet-33 capacity bound is impossible componentwise.

The theorem supplies one forced degree of cancellation.  It does not imply the
terminal inequality `D<=mu-2`; packet 39 correctly shows that the one-degree
loss is sharp under the target-side hypotheses alone.

## Independent reconstruction

Make a generic linear change of **source** variables so that the total degrees
of `P,Q` equal their degrees in one selected source variable.  This is an
auxiliary frame for applying Chau's theorem; the target coordinates and the
target nonproper set are unchanged.

If `h` is the nonzero leading coefficient of the transformed homogeneous form
`H`, the literal RNS top forms give

    A=h^r,       B=beta*h^s.

The checked Chau theorem supplies every nonproper component with a polynomial
parametrization having target-coordinate leading terms

    A eta^(M_alpha*r),       B eta^(M_alpha*s).

Factor this map through the proper normalization parametrization
`(p_alpha(xi),q_alpha(xi))` by `xi=phi(eta)`.  If `h_alpha=deg phi` and
`c=lc(phi)`, degree comparison gives `M_alpha=h_alpha*m'_alpha`, while leading
coefficient comparison gives

    A=lc(p_alpha)*c^(m'_alpha*r),
    B=lc(q_alpha)*c^(m'_alpha*s).

Raising these equations to powers `s` and `r` cancels the identical power
`c^(m'_alpha*r*s)` and yields

    lc(q_alpha)^r/lc(p_alpha)^s=B^r/A^s=beta^r.

Both terms of `G_alpha=q_alpha^r-beta^r p_alpha^s` have degree
`m'_alpha*r*s`, so their leading terms cancel.  The generic-centred cusp is
not a component of the nonproper set (its origin lies outside that set), hence
`G_alpha` is nonzero and its degree is at most one less.

Source translation preserves the highest homogeneous forms and target
recentring changes only constants.  Therefore the same calculation applies in
the generic-centred frame of packets 35--36.

## Scope boundary and terminal consumer

The reviewed conclusion is exactly one universal cancelled coefficient.  It
improves the generic-centre ledger to

    D=sum_alpha m_alpha*d_alpha
      <=r*s*sum_alpha m_alpha*m'_alpha-sum_alpha m_alpha.

This upper bound is still compatible with `D>=mu-1`, `R_fin>=1`, E2, and the
reviewed monodromy-generation inequality.  No B0 or JC2 conclusion follows.

The next load-bearing theorem must use additional same-source literal RNS data
to prove

    D<=mu-2,

or an equivalent contradiction such as `R_fin=0`.  Another componentwise
loss that leaves `D>=mu-1` feasible is not a terminal advance.

