# Independent audit: retained-prime scope in the m=9 pencil continuation

25 September 2026. **VERDICT: REFUTED AS WRITTEN; CURVE-LEVEL SUFFIX SURVIVES.**
The frozen candidate digest and its 14 declared input digests match. Its decisive source-boundary transfer is too broad: the cited rationality theorem applies to missing/boundary primes (B\subset Y\setminus X), not to every actual prime over \(\Gamma_3\). In particular it does not apply to the marked retained primes (B_i\).

## Freeze and provenance

- Candidate: `continuation-20260925/result.md`, SHA-256 `fc976f64281ec246d3cc6a81217fa0050a1925820fba2f2e3a04fd0394cfb2a3` (matches the requested digest and its freeze).
- Declared base: `fa05a2d86e2c48285ea1786edc3142394d5947f4`.
- The 14 declared frozen input hashes (excluding the separately checked candidate) all match their live file bytes. The candidate freeze and the source-boundary result/review were read; the latter states its scope explicitly as (B\subset Y\setminus X).

## First bad implication and source-scope check

The first invalid bridge is the candidate's assertion that “the source-boundary result gives \(\overline B\simeq\mathbb P^1\) for every actual B.” The cited proof obtains rationality because a prime in (Y\setminus X) has strict transform among the components of the total transform of the original source line at infinity. That reasoning requires the prime's generic point to lie outside (X). It says nothing about a retained prime whose generic point lies in (X\).

The retained-prime classification used by this continuation says exactly that each marked simple-root incidence lies on a unique retained (B_i\), with generic point in (X\), \(\epsilon_{B_i}=1\), and local index (e_{b_i}(\bar q_{B_i})=3\). It also permits (B_0=B_1\). Therefore the theorem does apply to actual missing primes, but not to the marked (B_i\); the requested critical scope distinction was not respected.

Consequently these candidate steps are unsupported for retained (B\):

1. \(\overline B\cong\mathbb P^1\) by the source-boundary theorem;
2. total ramification \(\sum_b(e_b-1)=2\delta_B-2\);
3. the derived “finite ramification budget” \(\delta_B+r_B-2\), and any use of \(2k\le2\delta_B-2\) for a retained prime.

For a retained normalization of genus (g_B\), the correct general Riemann–Hurwitz identity is
\[
\sum_b(e_b-1)=2g_B-2+2\delta_B.
\]
Writing the pole fiber as \(\sum_{j=1}^{r_B}f_j[b_j]\), its ramification contribution is \(\delta_B-r_B\), so the finite ramification away from that fiber is \(2g_B+\delta_B+r_B-2\), not \(\delta_B+r_B-2\). No bound on (g_B\) for retained primes is supplied by the cited theorem.

## Valid suffix and controls

The following map and divisor calculations do not require \(\overline B\cong\mathbb P^1\), so they survive for retained and missing primes, given the stated finite normalization map:
\[
h_B=\varphi\circ\bar q_B,\qquad \deg h_B=4\delta_B,\qquad
(h_B)_\infty=4\bar q_B^*[\infty]
=4\sum_j f_j[b_j],\qquad \sum_j f_j=\delta_B.
\]
Thus the actual pencil pole orders are \(4f_j\), while their support size and partition remain uncontrolled. The marked adapter also independently supplies the local index-three incidences and \(\delta_{B_i}\ge3\).

The explicit polynomial maps \(q_n\) are valid rational-map controls: for each \(n\ge6\), with the stated noncancellation choices, they have degree (n), exact index three over the two selected simple roots, pole fiber (n[\infty]), and total RH defect (2n-2). The assigned all-root equations are numerically compatible: \(k_i=m_i-1,\rho=e-1,\beta=0,S=e m_i\) makes the pointwise equation an identity, and the full scalar contact sum is (4n) for each output. The marked rows have (e=3), so assigning their full contact to the coefficient-three (M_i) slot is arithmetically consistent. The candidate correctly disclaims actual source realization and says these assigned local terms are not derived from source divisors. This demonstrates no ceiling from the *rational-map scalar ledger* alone; it cannot repair or replace the missing retained-source geometry.

There is no valid source-level RH ceiling for all actual primes in the candidate as written. For missing primes, the P1/RH suffix remains valid. For retained primes, the curve map, its full pole divisor, marked local indices, and numerical-control calculation survive, but the genus-dependent RH identity must replace the P1 formula. Neither version yields a source realization, m=9 exclusion, or JC2 implication.

## Minimal repair

Split the actual-prime discussion by status. State rationality and the (2\delta_B-2) budget only for (B\subset Y\setminus X) (missing primes). For retained primes (B_i\), retain the actual map and complete pole divisor, record \(e_{b_i}=3\) and \(\delta_{B_i}\ge3\), and write RH using their as-yet-uncontrolled genus (g_{B_i}\). Keep the arbitrary-degree rational Hurwitz family explicitly as a curve-only control for the scalar identities. The first missing datum for a common all-prime bound is a source-valid genus/ramification constraint on retained prime normalizations, in addition to the full residue-map and divisor data already identified.

No candidate or shared authority file was edited. This review artifact is independent of the two prior reviews and confined to the requested directory.
