# R30 branchwise nonresonant native-band pivot

20 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED.** This note
isolates a ramified version of the newest-band pivot. It is a local
first-variation lemma; it does not prove a contact-capacity theorem, a source
adapter, or JC2.

## Setup

Let

```text
Psi(s,v)=A(v)+sum_{j>=1} s^j C_j(v),
F=Psi_v,
G=M*Psi-s*Psi_s,
```

and let a normalized formal branch of `F=0` be

```text
s=tau^n,   v=v(tau),   v(0)=alpha,
```

with `n>=1`. Add a first-order newest-band perturbation
`epsilon*s^k*R(v)`. Assume a first-order formal branch lift exists, so that
`F_epsilon(tau^n,v_epsilon(tau))=0`, and write a dot for the coefficient of
`epsilon` at zero. Put

```text
phi_epsilon(tau)=Psi_epsilon(tau^n,v_epsilon(tau)),
g_epsilon(tau)=G_epsilon(tau^n,v_epsilon(tau)).
```

## Lemma

Along the unperturbed branch, `Psi_v=0`, so the branch variation cancels from
the first variation of the value:

```text
dot(phi)(tau)=tau^(n*k)*R(v(tau)).                 (1)
```

The Euler restriction is an identity on every normalized branch,

```text
g_epsilon=M*phi_epsilon-(tau/n)*phi_epsilon'.     (2)
```

Writing `R(v(tau))=R(alpha)+O(tau)` and differentiating (1)--(2) gives

```text
dot(g)(tau)=(M-k)*R(alpha)*tau^(n*k)+O(tau^(n*k+1)). (3)
```

Thus a new band of order `k` is an affine-linear pivot on that branch whenever
`k!=M` and `R(alpha)!=0`. The only Euler rank drop at the leading order is
`k=M`; no division by `M-k` is legal on that stratum. If `R(alpha)=0`, the
first nonzero jet of `R(v(tau))` must be retained instead of treating the
band as a scalar pivot.

## Proof

Differentiate `Psi_epsilon(tau^n,v_epsilon(tau))` at epsilon zero. The direct
perturbation contributes `tau^(nk)R(v(tau))`; the branch-motion term is
`Psi_v*dot(v)` and vanishes because the base branch lies in `F=0`. This proves
(1). Equation (2) follows from `s*partial_s=(tau/n)*partial_tau` along
`s=tau^n`. If `R(v(tau))=R(alpha)+O(tau)`, then

```text
dot(phi)=R(alpha)*tau^(nk)+O(tau^(nk+1)),
dot(phi)'=nk*R(alpha)*tau^(nk-1)+O(tau^(nk)),
```

and substitution in (2) gives (3).

## Use and failure boundaries

For several branches, (3) supplies the diagonal evaluation entries of the
newest-band map; the remaining conditions are the ordinary or confluent
Hermite compatibility relations between the values and jets at their root
positions. It is therefore a branchwise input to the contact-staircase
matrix, not a global rank theorem.

The lemma assumes a formal branch lift under the perturbation and finite
first-order expansions. It does not handle a branch that splits in a way not
represented by the chosen normalization, a common polar component, omitted
branches, later-band feedback, `k=M`, or the conversion of local contacts to
the global polar budget. Those are separate strata and must not be removed by
division.

## Exact replay

`check_branchwise_nonresonant_band_pivot.py` tests (3) over a grid of exact
integer ramification indices, Euler weights, band orders, root values and
first jets. It also checks the resonant coefficient is zero at `k=M` and that
the first-root-jet shift is detected when `R(alpha)=0`.

The result is a reusable local pivot rule for the open contact-ideal and
Hermite-absorption programmes, not a uniform obstruction.
