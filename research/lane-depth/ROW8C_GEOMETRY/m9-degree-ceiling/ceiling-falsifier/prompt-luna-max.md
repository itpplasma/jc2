# Independent audit prompt: m=9 ceiling candidate C24

Use Luna Max effort. Audit the numerical inference below from the complete
all-root source-Jacobian/contact/Riemann-Hurwitz ledger. The candidate is
`C24`: every remaining m=9 no-crossing profile satisfies `mu < 24`.
Test whether the frozen equations force this ceiling. Do not use the
impossible marked-crossing cost for two distinct actual missing primes.

The exact normalized target data are
\[
\varphi_0=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=\varphi_0+\tfrac1{16}.
\]
Both have degree 4. Their disjoint finite root sets have multiplicities
`(2,1,1)` and `(1,1,1,1)`, respectively. For each actual prime `B` over
`Gamma_3`, the reviewed source equations retain
\[
e_b(m_i-k_i)=\rho_b+1-\beta_b,\quad S_{i,B,b}=e_bm_i,
\]
the complete divisor sum `sum_b S_{i,B,b}=4 delta_B`, all aggregate
identities (2)--(7) in the reviewed all-root packet, and full
`P^1 -> P^1` Riemann--Hurwitz `sum(e_b-1)=2 delta_B-2`, including every
finite nonroot value and infinity. For actual primes, the degree formula is
`mu=sum_B epsilon_B delta_B`, and the source adapter gives
`epsilon_B=r_B+1`. No-crossing removes affine `B`--`M_i` intersections only
when `B` and `M_i` are distinct actual missing primes; retained and
exceptional contacts remain in `S`.

Test this no-marked-crossing equation-level ledger:

* Let `q(s)=s^6+2`, a degree-6 map `P^1_s -> P^1_z`, so `delta=6`.
  Since no root of either `phi_i` equals 2, every selected root has six
  unramified preimages (`e=1`). The only ramification is index 6 over the
  finite nonroot value 2 and index 6 over infinity, contributing
  `5+5=10=2 delta-2`.
* At each selected point set `k_i=m_i-1`, `rho=beta=0`, hence the local
  source-Jacobian identity reads `1=1`. Put no incidence with either
  `M_i`; assign the full contact `S=m_i` to retained divisor terms, which
  no-crossing permits.
* Then `K_0=1`, `nu_0=18`, `K_1=0`, `nu_1=24`. Check the aggregate
  identities: `6(4-1)=18` and `6(4-0)=24`; selected-root ramification is
  zero, with the RH remainder 5 at value 2 and 5 at infinity for each
  index. Complete contact is `delta*d_i=24` in both rows.
* Assign one formal prime `B` the source coefficient `r_B=3`, hence
  `epsilon_B=4`, yielding the DVR ledger value `mu=epsilon_B*delta=24`.

Check every stated equation and identify any hidden conflict with the exact
frozen controls. State clearly whether this refutes an equation-derived
ceiling only or constructs an actual source. Do not call `q` an actual
Keller source, do not synthesize data from unrelated controls, and do not
claim variable coefficients for one fixed source. Return a compact audit:
verdict, first missing source-geometric restriction, closest control, and
the precise equation-level scope.
