# Independent Luna LOW review: m=7 source ideal

**Verdict: PASS for the exact named-scope ideal and local branch-length claims; NARROWED overall.** The finite-normalizer globalization is valid from the frozen source identities. The result supplies no actual source-incidence census, no values for singular normalization defects, and no bound on the individual cubic residuals (T_{iB}). It does not close a parent claim.

## Freeze and source verification

Reviewed at base `7cbec3cf9e09ff3fbeab7935191d982dea2bfb44` (the checked-out `HEAD`). The freeze manifest, candidate, and candidate patch hashes match the task packet:

- `freeze.json`: `c3a6751b888abf710d4e88350b8918a8bd8920420735eebd80fab89a08899477`
- `result.md`: `3cfe647a632c3b96c4262b54c82df355b5edcbbbf33f0bb20c4bf569e9286bdf`
- `candidate.patch`: `f22036e8543bca9f5eadb6cb049f797c9ab5b9cf2ed52090d1a437ef1eff32b4`

Every file listed under `input_sha256` in `freeze.json` was rehashed; all 15 entries match. This includes the m=7 source-frame/multichart result, source-bound and contact ledgers and reviews, branch-correspondence continuation, vertical-incidence result, and pinned graph/queue authorities. The manifest scope correctly excludes an incidence census and a (T_{iB}) bound.

## Audit in dependency order

1. **Target ideal equalities (PASS).** With (g_i=R(Y)+(X-x_*)k_i) and (g_1-g_0=cf), (c\ne0), both inclusions in ((f,g_i)=(f,R)) and ((g_0,g_1)=(f,R)) hold in the polynomial ring, without taking radicals.
2. **Extension and restriction (PASS).** Ring homomorphisms extend equal ideals to (mathcal O_Y) and carry the same generators to every quotient defining (B), its normalization, or a resolution. No flatness or smoothness is required. The statement concerns the restricted ideal; it does not equate the entire divisor of an individual (h_i) with the line divisor.
3. **Local branch multiplicity (PASS).** At a normalization branch, the local ring is a DVR; (R(Q_B)) has order (m_\omega e_b), so the colength of ((\Delta_B,R(Q_B))) is 
   \(\min(s_b,m_\omega e_b)\). Root multiplicity, branch order, and the coefficient three on (M_i) remain distinct. This counts branches separately and does not determine their distribution on the finite normalizer.
4. **Normalization/conductor correction (PASS).** For (A\subset\bar A) and (C=\bar A/A), the natural map (A/J\to\bar A/J\bar A) has kernel ((J\bar A\cap A)/J) and cokernel (C/JC\simeq\bar A/(A+J\bar A)). The resulting four-term exact sequence and length correction (7)–(8) are correct. The terms need not vanish at a singular actual (B); their evaluation is not supplied.
5. **Incidence-ledger compatibility (PASS, conditional on the cited reviewed carrier).** The branch-correspondence formula retains each source branch and all vertical/exceptional terms. The vertical-only trichotomy follows from the common-ideal minimum identity plus (h_1-h_0=c\Delta_B). It is correctly restricted to points with no same-resolution affine-fibre branch; it does not assign vertical contact to a cubic component.

## Scope, surviving claim, and first gap

The exact conclusion that survives is
\[
(\Delta,h_0,h_1)\mathcal O_Y=(h_0,h_1)\mathcal O_Y
=(\Delta,h_i)\mathcal O_Y=(\Delta,R(Q))\mathcal O_Y,
\]
for the reviewed actual m=7 carrier, together with its scheme restrictions and the stated DVR branch colengths. Equations (7)–(8) correctly prevent identifying singular-curve length with normalized branch counts absent defect data.

**First unsupported bridge for any stronger source obstruction:** no source-specific incidence table evaluates the branch labels, individual cubic orders, or singular normalization defects for every actual (B\to\Gamma_3); off the line the common ideal imposes no condition on individual cubic zeros. Hence no bound on the complete (T_{iB}), and no exclusion of the m=7 carrier, follows. The claimed consumer remains (ROW8C\_GEOM\_CONSUMPTION/NORMALIZER\_DIVISOR\_BRIDGE), m=7 only.

No edits were made outside this review directory; no commit, push, or promotion was performed.
