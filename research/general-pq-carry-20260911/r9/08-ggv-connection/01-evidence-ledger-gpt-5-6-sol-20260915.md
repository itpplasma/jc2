# R9-08 evidence ledger: exact scopes before new deductions

Branch `worker/r9-08-ggv-connection-20260915`, base main `2eee20e8262c66033c8242ba76061f175d71436d`.

Status of this file: AUDIT / reconstruction plan only. It does not promote unregistered R7/R8 notes. The only imported theorem labels below are either explicit reviewed R6 results, or are restated as CANDIDATE identities that will be independently rederived before use.

## Reviewed load-bearing source

`controller-uniform/reviews/r6-mixed-moment-astra-opus.md` gives a CONDITIONAL-PASS, on the inherited reviewed scalar reconstruction/contact hypotheses, to:

1. the exact identity

   `E + 4 A y F_T = [(3/8)q^2 + (3/2)A(R-2)] K`,

   with `K=q^2-2mq+4by-4AR`, hence `E=0 <=> F_T=0` on `K=0`;
2. rational-kernel injectivity for `L_T=d/dy-6yT^2` in the presence of a finite contact pole;
3. for `m=0`, the full-system degree bound

   `2d <= 6h + u + 2s + 1`;
4. for `m!=0`, the full-system degree bound

   `d <= 6h + 3s - 1`.

The review explicitly says these are bounds only and the mixed sector remains open.

The reviewed contact classification used by that review comes from `r3-resj-uniform-astra-c2-20260914.md`: nonzero q-roots are exhaustive among contact / simple-A / regular-noncontact types, with full contact principal part and residue-one simple-A pole. I will not rely on any stronger unpublished interpretation.

## Unregistered but reconstructible candidate identities

The following current-main notes are in the registration queue and therefore are LEADS, not accepted inputs. Their formulas are algebraic enough to reconstruct directly from the definitions.

### Infinity-rigidity lead

`r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md` proposes, for reduced `T=N/P`,

- `R=1-2yT`, `J_T=2yT'+T+2yT^2`;
- the formal half-connection `U` satisfying
  `U'/U = 3yT^2 + R'/(2R)` and `U=y^d+...` at infinity;
- `q_T=[U]_{positive powers}+m_T`, `m_T=-theta*u_0/(1-2theta)`;
- `u_1=0` as the marked `q'(0)=0` condition;
- `Astar=(q_T^2-2m_Tq_T)/(4R)` and
  `beta_T=-R^2(L_T Astar+(3/2)m_Tq_T T)/(yJ_T)`;
- full lift iff `u_1=0`, `d(beta_T)=0`, `beta_T!=0`, with reconstructed
  `A=(q_T^2-2m_Tq_T+4beta_T y)/(4R)`.

The note also gives the polynomial identity for `T=N/P`, `D=P-2yN`,

`QJ=2y(N'P-NP')+NP+2yN^2`,

and `beta_T=-Xi/(4yP QJ)` for an explicit `Xi`.

These formulas will be independently re-expanded from the original square before they are used as R9 results.

### Odd critical-map lead

`r7-ggv-odd-critical-map-gpt-6-astra-pro-20260915.md` proposes on `y=x^2`

`Z=D(x^2)/(2xN(x^2))`, `Z+x=P(x^2)/(2xN(x^2))`,
`J_T(x^2)=-Z'(x)/(2(Z+x)^2)`.

It gives `deg Z=2 ell` for `ell=deg P`. Riemann-Hurwitz alone is explicitly non-terminal.

### Ramification-defect lead, m=0

`r7-ggv-ramification-defect-gpt-6-astra-pro-20260915.md` proposes, for `q=y^k HJ`, `P=H^2S`,

`QJ = theta(2theta-1) y^(2k-2) [J^2/rad(J)] G`,

with `deg G = 6h+2s-2d+u+1 >=0`, and a full-residual split of `G` between repeated zeros of `N` / `q'` and a finite-critical connection polynomial `K_T`.

This is useful structural bookkeeping but not an exclusion; the note itself leaves nonconstant `G` and `G=1` open.

### Nonzero-m lead

`r7-ggv-nonzero-m-dynamics-gpt-6-astra-pro-20260915.md` explicitly warns that the m=0 critical orders do not transfer. It proposes a different residual factorization with exceptional simple-A multiplicities 1 and 2 retained. No m!=0 ramification factorization will be imported without a fresh derivation.

### R8 source-order lead

`r8-mixed-origin-dichotomy-astra-20260916.md` proposes that for `m!=0`, if `ell0=ord_0(q-m)>=2` and `nu=ord_0 T`, then either `nu=2` or

`nu=2 ell0-1`, `tau=ell0*eta^2/[m^2(2ell0-3)]`.

The same note records full formal odd-order lifts, so local-source order alone cannot close the global problem.

### R8 denominator-square correction

`r8-m0-denominator-square-gpt-6-astra-pro-20260916.md` explicitly retracts the false inference `P|q^2 => S=1`: because `S|J`, every simple-A location is already a q-root. That overreach is forbidden here.

## Nonduplication / live-branch audit

Search of the current remote branch namespace for `ggv` returned only this R9 branch; the historical R7/R8 worker branches cited by ingested notes are no longer live remote branches. Their merged files on current `main` are the evidence to audit. The queue states that an unregistered note on main is not an accepted result.

## Prediction record before new algebra

Before any R9 symbolic computation I predict:

P1. Direct expansion of the ORIGINAL square plus `K=0` reproduces the reviewed `F_T` identity with no division by `m`, `b`, roots or discriminants.

P2. Differentiating the proposed odd map reproduces exactly `J_T(x^2)=-Z'/(2(Z+x)^2)`; no strict obstruction arises from the total Riemann-Hurwitz degree alone.

P3. Any genuinely new universal obstruction must use the constancy of the reconstructed `beta_T` (or an equivalent full-residual identity), not merely the already-reviewed local pole orders and the R6 degree bound.

P4. The most promising strict global place to look is the divisor of the *logarithmic derivative of beta_T*: for a putative full solution `beta_T=b` is a nonzero constant, so numerator and denominator divisors in `beta_T=-Xi/(4yP QJ)` must agree with exact multiplicity. Combining that equality with the forced factorization of `QJ` may yield placewise constraints stronger than Riemann-Hurwitz. Prediction is deliberately falsifiable: if all forced valuations of `Xi` match those of `yP QJ` identically by the source equation, this route adds no information and must pivot.

## Persistence decision

**FOLLOW THROUGH.** The reviewed and unregistered boundaries are now separated. Next executable step: rederive the `beta_T` numerator identity from the original square and compute its valuations at contact, simple-A, regular-noncontact, origin and infinity. If the divisor equality is tautological at every marked point, record that failure immediately and pivot to canonical infinity coefficients / Laguerre recurrence.
