# R16-D1 working packet

Date: 2026-09-16. Worker: GPT-6 Astra Pro.
Branch: worker/r16-d1-stable-lattice-different-20260916.
Base: main 9da00616268507be84b6c548bdf1ef222c43dde5, fetched through GitHub.
Only the assigned worker ref may be advanced. Main and sibling branches remain untouched.

## TERMINAL CLAIM

For arbitrary P,Q in C[x,y] with J(P,Q)=kappa in C*, construct a full finite integral lattice stable under delta=J(P,-)/kappa at every finite Q-place of the ORIGINAL field C(x,y), and prove unrestricted JC2 with all four polynomial inverse identities. Alternatively, if the proposed inverse-different/principal-part argument fails, supply an exact ramified local falsifier and identify the missing original-plane global datum. An auxiliary falsifier is NOT a JC2 counterexample.

## RINGS AND ESTABLISHED INPUTS

R=C[x,y], K=C(P), F=C(x,y), S=K tensor_{C[P]}R. Let B be the normalization of K[Q] in F. Do not identify B with S: B is finite, whereas S is the actual generic affine source and can omit finite Q-places of Spec B. The given derivation preserves S. Preservation of B is the target, not an input.

The main AGENTS.md, PLAN.md and complete compact proof graph were read at the base SHA. Exact R12-01 stable-order Theorems 4-5 were read at 39e33fe4faa96de370ff17f57253df5a8c3da988. They consume a finite stable lattice; they do not produce one. Exact R15-P1 LC, TS, DI, RI, BV were read at fetched head b91484183ef88ad999f395a528b1a02dda18b2c6. Its finite-P residue-field different must not be confused with the present finite-Q different in F/K(Q). U2 head was fetched as 041f533d5d13027f2395a35e04ce250125de9e8d; its continuation and remaining R10/R11/R13 and one-shot files are still to be read. A final provenance file will distinguish inspected exact statements from merely fetched heads.

## FIRST GAP

Does strict enlargement B^vee/B create a NONZERO differential principal part detected by P1 when multiplied by dQ? P1's exact theorem concerns pp(f dQ), not poles of f alone. Polynomiality in the generic-source localization must not be substituted for polynomiality in the original R.

## PREDICTIONS BEFORE COMPUTATION

1. At a geometric finite place, q-a=t^e (e>=2), O=k[[t]], A=k[[q-a]], delta=(e t^(e-1))^-1 d/dt. Predict O^vee=(e t^(e-1))^-1 O and delta(O)=O^vee in the completed formal sense.
2. Predict O^vee*dq=O*dt. Thus every inverse-different element yields a regular, locally exact differential; its differential principal part and residue vanish. The strict trace-dual enlargement is not by itself a P1 obstruction.
3. Distinguish the A-linear derivative lattice sum A delta^j(O) from the O-module it generates. Predict the former has the R12 fractional-character growth r(e-1); the latter has least valuation 1-re for r>=1. Do not call the former an algebra.
4. Original-field control: for each e>=2 set P=x+x^(e+1)y and q0=x^(-e)/e. Predict J(P,q0)=1, F=C(P,t) with t=1/x, S=K[t,t^-1], y=P*t^(e+1)-t^e, q0=t^e/e. This has genuine finite q0-ramification in the ORIGINAL field, not on an auxiliary cover. q0 is NOT in C[x,y]; that failure must be retained.
5. Predict rho(f)=Res_(t=0)(f*dq0) maps the actual polynomial R onto C[P], and obeys the local P1 derivative and moment identities. The literal source identity can hold as a rational identity even when one proposed native column is not polynomial.
6. Attempt to remove the rational-mate defect by q0+h(P). Predict that regularity on the two components of P=0 is incompatible: one forces a pole of h at 0, while the other forbids it. Prove this for all rational h, not merely tested examples.

## FORBIDDEN INFERENCES

No H9/H10 saturation reopening; no Newton-face substitution; no auxiliary field substituted for F; no finite computation promoted to an all-degree proof; no claim that a local model satisfies global original-plane polynomiality. No claim of unit different from exactness of dq. No promotion beyond AUTHOR-PROOF without independent review.

## DELIVERY AND EXECUTION

Git transport from the container failed at DNS resolution. GitHub connector reads/writes work. Checkers will run locally on explicitly materialized files; commits and non-force worker-ref advances use the connector. No full-repository gate or independent review is claimed unless actually run. Final output must report whether the terminal theorem was established and name any first remaining implication exactly.
