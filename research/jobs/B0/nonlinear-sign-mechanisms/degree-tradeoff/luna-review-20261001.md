# Independent Luna review: marked boundary budget

Date: 2026-10-01. Consumer: `B0_NEW_GLOBAL_INPUT`. Review only; no graph
promotion.

## Frozen input and conclusion

Reviewed `astra-ultra-wave-20260926/result.md`, `freeze.json`, and the
source-cross path. Frozen author base:
`ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`; patch SHA-256:
`323b421d04568ecd360321067d2d0b459972b05f28bc87122d66be45c5a92f65`.
The local marked identity and its stated pointwise consequences are valid.
The global degree/conductor bound and B0 application remain open.

## Audited identity

In the stated local coordinates, write `Fbar*g=s^e A` and
`omega=s^(e-1) B ds wedge dt`. Taking residues in the pulled-back Jacobian
identity gives

`e phi^*nu = kappa (B|E)/(A|E) dt`.

At a point of ramification index `b`, the differential order on the left is
`b ord_q(nu)+b-1`; the right order is `w-a`. Therefore

`b-1+a = w-b ord_q(nu)`,

and at finite target points this is `b-1+a=w+bc`, with the full local
conductor term. Summing over finite target branches gives
`R_E,fin + A_E,fin = W_E,fin + f sum_q c_q`. The point markings and signed
`w` terms must be retained. Keeping the actual meromorphic residue order at
infinity is necessary. Summing over all of `E` reduces to
`sum(b-1)=2f-2` and yields no additional bound.

At a smooth finite target point with no other boundary incidence, this
forces `b=1` and `a=0`. With one incident boundary component `C`, it gives
`b<=k_C+1`; if `C` is contracted there, `b<=k_C`; if `C` also dominates
the same target curve, such an incidence is impossible. These are genuine
restrictions on an actual complete marked source resolution.

## Exact remaining scope

The controls with unbounded residue degree or conductor payment have only
one polynomial output, so they do not falsify a restriction from simultaneous
polynomial membership of both outputs. The lemma supplies no bound on the
marked `W`, residual intersections `A`, or singular and infinite strata
jointly. Its transfer to the B0 factor/sign ledger still requires a
same-source adapter to each `T_i` and its complete branch marking. No such
adapter or B0 sign inequality is proved here. The source-global residual is
to bound these marked terms from both polynomial outputs and the full
Jacobian identity; for source-cross, the explicit target remains
`sum_{p in B_fin} c_p >= (d-3) sum_{p in B_fin} ell_p`.

No check script was run. No proof-graph or queue status was changed.
