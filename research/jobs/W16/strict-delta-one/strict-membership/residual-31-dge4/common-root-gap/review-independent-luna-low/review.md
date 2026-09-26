# Independent Luna review: common-root second-Wronskian compression

**Verdict: PASS WITH SCOPE.** I find the second-Wronskian compression and the
polynomial eigenfunction identities correct under the frozen [3,1] selected
carrier hypotheses in `result.md`. This review establishes a necessary exact
reformulation of the same finite-array problem. It does not solve that problem,
prove a contradiction, or construct a full pair.

## Reconstruction

Use `A,B in C[s,z]`, with z-degrees at most p,q, and
`B^h-A^k=z^D G`, where `D=p+q-2`. In the fraction field `C(s)`, A is a unit
at z=0. Setting `V=(B^h-A^k)/A^k` and taking the unique formal hth root gives
`B=A^(k/h)(1+V)^(1/h)` with the prescribed constant term. Differentiating
in z yields

`N=h*A*B_z-k*B*A_z=A*B*V_z/(1+V)`.

Since `V=O(z^D)`, `ord_z N>=D-1`. The z-degree is at most D: the only
possible term at degree p+q-1 has coefficient `(h*q-k*p)A_p*B_q=0`.
Therefore `N=z^(D-1)(n0+n1*z)` exactly, including cases where either
coefficient vanishes. The stated `n0,n1` are the reviewed D+1 formulas after
substitution of the [3,1] profile and `T=S*A1/A0`; the formulas are also
polynomial by the reviewed divisibility consequence.

For `C=h*A*B_s-k*B*A_s`, the same expression in terms of V, with
differentiation in s, gives `ord_z C>=D`. Its degree is at most p+q=D+2.
Thus `C=z^D(c0+c1*z+c2*z^2)` exactly. The top coefficient uses the actual
bottom array entries, `c2=h*A_p*B_q'-k*B_q*A_p'`; no endpoint cancellation
was assumed.

Writing `K=A_s*B_z-A_z*B_s`, direct expansion gives
`N_s-C_z=(h+k)K`. Direct substitution of
`P=t^p A(s,1/t)`, `Q=t^q B(s,1/t)` into the Jacobian gives
`J(P,Q)=t^(p+q-1)*(-d*C-z*K)`. Consequently `J(P,Q)=kappa` is equivalent
to `-d*C-z*K=kappa*z^(D+1)`. Eliminating K gives

`z*N_s-z*C_z+(D+2)C=-(h+k)*kappa*z^(D+1)`.

The coefficients of z^D and z^(D+1) yield
`c0=-n0'/2` and `c1=-n1'-(h+k)*kappa`; at z^(D+2), the c2 terms cancel.
No constraint on c2 follows. The stated `P=s,Q=t` check also confirms this
sign convention (with general h,k, it gives c1=-k for kappa=1).

For the eigenfunction form, the substitutions
`U=-n0*t-n1`, `V=-n0'/2*t^2+(-n1'-(h+k)*kappa)*t+c2` agree with
`U=h*P*Q_t-k*Q*P_t` and `V=h*P*Q_s-k*Q*P_s`. Using the product rule and
`J(P,Q)=kappa` gives `U*P_s-V*P_t=h*kappa*P` and
`U*Q_s-V*Q_t=k*kappa*Q`. Conversely, the two eigenfunction identities,
when accompanied by `J(P,Q)=kappa`, form an invertible 2-by-2 linear system
for U,V (determinant a nonzero scalar multiple of J) and recover those
Wronskians. The divergence is `(h+k)*kappa`; it is a consequence, not a
replacement for the Jacobian condition.

The parent `R,J` formulation supplies the Jacobian: from
`W=Q^h-P^k` (or its stated scalar-normalized version),
`J(P,W)=h*Q^(h-1)J(P,Q)`; cancellation of the nonzero polynomial factor is
valid in the integral domain `C[s,t]`. No sign or endpoint gap appears in
this transfer.

## Scope boundary

The compression leaves c2 as the actual bottom Wronskian of the same arrays.
It does not force c2=0. The polynomial eigenfunction equations, even with
their divergence identity, are not an existence or exclusion result without
the complete power relation, all literal H membership rows, finite support,
and terminal equations imposed on those same arrays. The formal common-root
zero coefficients are necessary support constraints, not free jets or a
completion. No full pair, contradiction, source admission, chart transfer,
or promotion follows.

## Freeze

The reviewed working input is base commit
`d9de6753627dde177fcb79b293289e8f2ed78125` plus the scoped patch. Frozen
hashes:

| Artifact | SHA-256 |
|---|---|
| `common-root-gap/result.md` | `7b5bbff9cf4804d2187ebf53b0682c2ed0df0ff601984f36a1d854ed87594fa4` |
| `common-root-gap/candidate.patch` | `6f07a6aaae81cd0f080e60c8f52332e695335959aaa09906ca1a253980a65523` |
| `common-root-gap/freeze.json` | `ff989ea7298e5c5c71ee49bd7c738413b49e04cebe1f7ee3a14c14feacf19f33` |
| parent `dplus1.md` | `0bafd3583e325d8d56b1014f3b30acd203a612030ead7a4c45d92cf9925024e0` |
| parent `continuation.md` | `c3c14240ba95ccf889f3dc4b09908c77015bc50a92287b223717204475ed0b23` |
| parent independent D+1 review | `381d51b5da30b60e994a98d3de42ecdace5a84977bf0d5b4e9c0a9471702c4ea` |

This review file is the only output of this review and is confined to the
assigned `review-independent-luna-low/` directory.
