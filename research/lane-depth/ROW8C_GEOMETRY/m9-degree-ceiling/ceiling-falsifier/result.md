# No-crossing m=9 equation ledger at the 24 threshold

25 September 2026. **REFUTED at equation-ledger scope; actual-source ceiling
remains open.** This sharpens the candidate `C24`: whether the complete
m=9 all-root contact/source-Jacobian/Riemann–Hurwitz equations, together with
the reviewed no-crossing scope, force `mu < 24` for every remaining profile.
They do not. The counterassignment below is a complete numerical ledger for
those equations, not a finite-normalizer realization or an actual Keller
source.

## Frozen equations and target rows

Use the reviewed frame
\[
\varphi_0(z)=\frac7{16}z^2(8z^2+1),\qquad
\varphi_1(z)=\varphi_0(z)+\frac1{16}.
\]
Both degrees are four; their disjoint finite root multiplicities are
`(2,1,1)` and `(1,1,1,1)`. For every selected point on a boundary prime `B`,
the full ledger keeps
\[
e_b(m_i-k_i)=\rho_b+1-\beta_b,\qquad
S_{i,B,b}=e_bm_i=\sum_D c_{i,D}I_b(C_B,D),
\]
and sums to `delta_B*d_i` over the complete root divisor. The full boundary
map has total ramification `2*delta_B-2`, including finite nonroot values
and infinity. The generic DVR identity is
`mu=sum_B epsilon_B*delta_B`; the actual-source adapter is
`epsilon_B=r_B+1`. The separation theorem forbids finite `B`--`M_i`
crossings for distinct actual missing primes. The profile below has no such
crossing and assigns its contacts to retained components.

## Exact equation-level profile

Take the degree-six rational map
\[
q(s)=s^6+2:\mathbb P^1_s\longrightarrow\mathbb P^1_z,
\qquad \delta=6.
\]
The value 2 is not in either finite root set:
`phi_0(2)=231/4` and `phi_1(2)=925/16`. Thus every selected root `alpha`
has six distinct unramified preimages. The only ramification is index six
at `s=0` above the finite nonroot value 2 and index six at infinity, so the
complete RH sum is
\[
(6-1)+(6-1)=10=2\delta-2.
\]

At each selected preimage, assign
`e_b=1`, `k_i(alpha)=m_i(alpha)-1`, and `rho_b=beta_b=0`. The marked
components have no incidence with `B`: set `I_b(C_B,M_i)=0`. Assign the
complete local contact to a retained pullback component with coefficient
one and intersection multiplicity `m_i(alpha)`; all other local divisor
terms are zero. Then `S_{i,B,b}=m_i(alpha)`, with every retained, missing,
and exceptional term accounted for. This is compatible with the no-crossing
control because it uses no `B`--`M_i` contact.

The summed entries are:

| Row | `n_i` | `d_i` | `K_i` | `nu_i` | `rho_i, beta_i` | `R_i` | `delta(d_i-K_i)=rho_i+nu_i` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `i=0` | 3 | 4 | 1 | 18 | 0, 0 | 0 | 18 = 18 |
| `i=1` | 4 | 4 | 0 | 24 | 0, 0 | 0 | 24 = 24 |

For both rows, selected-root ramification is zero, finite nonroot
ramification is five over 2, and infinity ramification is five; equation
(4) reads `0+5+5=10`. For the union of both root sets,
`delta*(n-d_0-d_1+K)=6*(7-4-4+1)=0`; the complete equation (5) reads
`0+5+5=10`. The full contact totals are
`sum_b S_{i,B,b}=delta*d_i=24` for each `i`, including the double root.
Thus equations (1)--(7) and the complete per-prime RH partition hold.

For the DVR row, set `r_B=3`, hence `epsilon_B=4`, and include this one
formal row in the degree sum. It gives `mu=epsilon_B*delta=24`. This
assignment does not use the conditional two-mark cost and has no finite
marked crossing.

## Scope boundary and first missing restriction

This refutes only the implication `complete local equations + no-crossing
=> mu<24`. It does not refute an actual-source theorem asserting `mu<24`.
The rational map `q` is an equation-level residue-map assignment; it is not
claimed to be the residue map of a prime in one finite normalizer. The table
does not construct the common degree-24 field extension, the original open
plane in its normalizer, a polynomial pair with `J(P,Q)=1`, or the single
projective source boundary whose divisors realize all assigned retained
contacts and `r_B`.

**First missing geometric restriction:** compatibility of this full
`(epsilon_B, delta_B, q_B, rho, beta, T)` row with the same original plane
source and its complete finite-normalizer prime decomposition. The current
equations put no source-wide cap on the resulting
`sum_B (r_B+1)*delta_B`; no actual source realizing this ledger, or forcing
it away, is supplied.

**Closest control:** the reviewed degree-three all-root profile is an
equation-compatible curve ledger but carries two marked incidences. The
actual-prime separation review excludes those crossings when the primes are
distinct and missing. This profile removes both marked incidences, leaves
all `T` contacts in retained terms, and moves RH ramification to one finite
nonroot and infinity. It does not turn the rational-map control into an
actual source.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`.

**Sharpness:** L2 before; L3 after, for the tested equation-derived `C24`
claim. The candidate is now explicit with a full no-crossing ledger; the
source-realization and source-wide capacity gap remains.

**Next test:** determine whether an actual missing prime over `Gamma_3` can
have the unramified root map and retained-contact table above under the same
open-plane, full-Jacobian, and complete-boundary hypotheses; in either
case, derive a bound on the complete weighted DVR sum across all primes.

**Non-claims:** no actual-source `mu=24` example; no source-valid unbounded
family; no `mu<24` or `mu>=24` actual-source estimate; no `m=9` exclusion;
no JC2 conclusion.
