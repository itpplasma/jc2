# Nullstellensatz certificates for GGV (3.8), B = 16 ODE, d = 6

Packet ggv-ode-certs (Sonnet), 14 September 2026. EXACT-COMPUTATION-SELF-AUDIT
evidence. A certificate here is a proof of the emptiness (over C, with
mu0 != 0 saturated) of the ONE fixed chart system it names, and of nothing
else (`AGENTS.md`, Evidence discipline). No status of PLAN section 2
changes; see `../../ggv-b16-ode-certificates-sonnet-20260914.md` for the
full note.

Each `d6_chart{N}_system.ms` is the msolve input for GGV's equation (3.8)
with the corrected 3rd initial condition, chart `N` (weight order
c5,c4,c3,c2,mu3,mu2 = charts 0..5), built fresh by
`../../check_ggv_b16_ode_certificates.py`'s `chart_system(6, N)` -- not
copied from any other note's system. `d6_chart{N}_cofactors.txt` holds one
cofactor per line, in the generator order of the `.ms` file, produced by
Singular 4.4.1 `liftstd` over Q and normalised (divided) by the unit
constant `liftstd` returned for `J[1]`, so that

    sum_i c_i f_i = 1   in   Q[a2,...,a12,<chart's free variables>,mu0,t]

Verification (a different engine from the producer: SymPy 1.14.0 sparse ring
arithmetic over Q, exact expansion, no numerical evaluation), both by this
packet's own checker and by the repository's existing, unmodified
`../../controller-uniform/cas-pipeline/verify_cofactors.py`:

```
$ python3 ../../controller-uniform/cas-pipeline/verify_cofactors.py \
      d6_chart2_system.ms d6_chart2_cofactors.txt
generators 23, nonzero cofactors 22, expansion 1 monomials, 11.9s
CERTIFICATE VERIFIED: sum c_i f_i == 1
```
(PASS likewise for charts 3, 4, 5.)

| file | bytes | SHA256 |
|---|---|---|
| d6_chart2_system.ms | 2517 | 983ebf8ab480a22df224fe5309972172bda05ac25c4722251b2a78d2e2dd1b30 |
| d6_chart2_cofactors.txt | 3200436 | df32e7049f3e0cd2404c7ea4e66d6e00c76f3ed4629ef0cfd5bb6a70a1e52e98 |
| d6_chart3_system.ms | 1705 | 8cfffebd5bc04434f68e217f3c302b61004f956960467dcbc37351179e804d92 |
| d6_chart3_cofactors.txt | 439710 | 2797eb00958b4b492795bacbfda01d21ba4d6ce6d9bc90b3ca1572c8a2197b26 |
| d6_chart4_system.ms | 1180 | 0ffb369de3daf976710caf0e56d837f77515eb3cf7c0f1369f3b8fbee9f76282 |
| d6_chart4_cofactors.txt | 7503 | c69e29a402035b25cffac85e3807ec60f8f204b4ca11fd9dacb417e365bb23e5 |
| d6_chart5_system.ms | 965 | 87702436fff807bf13e9ae0f492a8d58c7062392a40dcaf8b151e42eec23714f |
| d6_chart5_cofactors.txt | 8650 | e8c744a7870523e662339bb51fcb0c0416b16aabf8cb0eeb6d7ea4c53100cdab |

## Repaired 14 September 2026 (packet ggv-ode-certs-repair, Sonnet)

`d5_chart0_system.ms`, `d6_chart0_system.ms`, `d6_chart1_system.ms` and
`d8_chart0_system.ms` are now ARCHIVED here -- the exact input regenerated
byte-for-byte by `chart_system(d,chart_index)` in
`../../check_ggv_b16_ode_certificates.py` (unchanged since the 14 September
note) and self-consistency checked against that rebuild by the checker's
`verify_archived_system()`. None of the four has a cofactor file: their
Singular 4.4.1 `liftstd` cluster jobs were still **RUNNING** when this
repair was committed (30-37 min elapsed of a 6-12h budget; see the note's
"Cluster jobs" table for job ids). Archiving the input is NOT a certificate
and does NOT decide emptiness by itself; the char-0 msolve `[1]` result
already in the note remains a real, reproducible fact but, per
`../../controller-uniform/cas-pipeline/cas-pipeline-howto.md` ("What `[-1]`
means"), not a certificate object on its own. These four charts are
reported PENDING in the note and the checker, not decided.

| file | bytes | SHA256 |
|---|---|---|
| d5_chart0_system.ms | 3010 | 4243eb8059478926d722fdfdd42325f9e9c815d0574961c7c9de68ecad22eebe |
| d6_chart0_system.ms | 5296 | 2a4292d6c46efb54b4abc78dfd76d6bd52954a39bfe6527dd77c13fc8a297278 |
| d6_chart1_system.ms | 3649 | ca550cddf27de0d74a8a6eeb3edee8604949d8a7b41d24c934f84fa822f5f81c |
| d8_chart0_system.ms | 13030 | 3bc48d85da3c2f8a7ba0b04e45adac0ea34db02466396d7f12d84dca21a2410e |

Scope. The four d=6 CERTIFIED charts (2-5, above) say nothing about d != 6,
about the two d=6 charts still pending, about d=5 or d=8 (evidence-only, no
certificate), or about the repository's own literal chart (the GGV-to-repo
Newton-polygon translation is a separate, still-open bridge: see the note's
Section 6 "Scope caveat").
