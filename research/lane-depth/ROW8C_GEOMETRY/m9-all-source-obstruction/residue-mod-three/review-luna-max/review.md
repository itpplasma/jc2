# Independent audit: residue degree modulo three

VERDICT: PASS

REVIEWED SCOPE:
The frozen `result.md` at base `286aa91d74e69f8725c4f5f8ad7f40e85d690210`: the finite residue-map divisibility lemma, its application to the complete root-fiber contacts in the actual m=9 carrier, and the degree-five curve control. This review does not extend the curve control to the Keller source.

FREEZE VERIFICATION:
`HEAD` equals the frozen base. The current result SHA-256 is `513c17804a49014db3c13403eda65105ec77e83c4cbcc9149926b7eccd432722`, matching `freeze.json`. Reconstructing the add-file patch with `git diff --binary --no-index /dev/null research/lane-depth/ROW8C_GEOMETRY/m9-all-source-obstruction/residue-mod-three/result.md` gives SHA-256 `ddd594834d36219a376db773ee938e6e8c10e0bbba63f69aaf35cd282ad640f8`, also matching the freeze. All 15 pinned input hashes match. I read the exact pinned source and review dependencies, including the retained-prime adapter, complete-sheet identity, source-boundary RH result, and m=9 profile review.

FIRST BAD BRIDGE: none in the stated conditional descent or its scoped actual-source conclusions.

EVIDENCE:

1. **Finite-map descent.** For a finite degree-\(\delta\) map of smooth projective curves over \(\mathbb C\), the fiber divisor is
   \[
   q^*(m[\alpha])=\sum_{b\mapsto\alpha}m e_b[b],\qquad
   \sum_{b\mapsto\alpha}e_b=\delta.
   \]
   If every coefficient is divisible by three, then pushing forward gives \(\delta m[\alpha]\) divisible by three. Thus \(3\nmid\delta\) implies \(3\mid m\). More locally, if the full coefficients are divisible by three and one index \(e_b\) is a unit modulo three, then \(3\mid m\) directly. These are valid hypotheses and implications.

2. **Required full-contact hypothesis.** In the actual normalizer the frozen identity is
   \(S_{i,B,b}=\sum_{D\ni b}c_{i,D}I_b(C_B,D)=e_bm_i(\alpha)\), with every retained, missing, and exceptional divisor term and its full coefficient included. The transfer applies only if these complete \(S_{i,B,b}\) are divisible by three at every point of the fixed root fiber (or at least at one point whose \(e_b\) is prime to three). A single known coefficient-three contact does not supply that premise: at the marked point the reviewed adapter gives \(m_i(\alpha_i)=1\), \(e_{b_i}=3\), and \(S_{i,B_i,b_i}=3\), but says nothing that makes every other point's complete contact divisible by three.

3. **Actual m=9 input.** The pinned root profile is \((2,1,1)\) for \(Z_0\) and \((1,1,1,1)\) for \(Z_1\); all root multiplicities are units modulo three and each sums to four. The reviewed retained-prime adapter supplies \(\epsilon_{B_i}=1\), the marked index-three point, and only \(\delta_{B_i}\ge3\). It leaves \(B_0=B_1\) open and determines neither degree modulo three. The source-boundary RH theorem is scoped to missing primes and is not transferred to these retained primes. No actual input supplies a coprime index elsewhere in a marked fiber.

   The conditional consequence in the packet is correct: if \(3\nmid\delta_{B_i}\), then the other indices above its marked root sum to \(\delta_{B_i}-3>0\), which is nonzero modulo three. At least one other index is therefore not divisible by three, and its full contact is also nonzero modulo three because \(m_i(\alpha_i)=1\). More generally, for any actual \(B\) with \(3\nmid\delta_B\), every root fiber has a unit index, so its full contact sum is \(4\delta_B\equiv\delta_B\pmod3\). Since the named \(M_i\) contributions have coefficient three, the remaining complete contacts must supply this residue. This is an incidence constraint, not a contradiction or a degree determination.

4. **Degree-five control.** With \(\kappa=\alpha_1-\alpha_0\ne0\), the stated polynomial has degree five and
   \[
   q-\alpha_0=\kappa u^3(6u^2-15u+10),\quad
   q-\alpha_1=\kappa(u-1)^3(6u^2+3u+1),\quad
   q'=30\kappa u^2(u-1)^2.
   \]
   Both quadratics have discriminant \(-15\), and neither has the marked triple root, so each marked fiber has contacts \((3,1,1)\). The finite ramification contributions are two at 0 and two at 1; the polynomial map has index five at infinity, contributing four. The total eight equals \(2\cdot5-2\). Thus this curve cover realizes the stated two-mark local/RH profile with \(\delta=5\), including the additional unit-index contacts. It is only a map of projective curves: it gives no actual prime, finite normalizer, open plane source, complete source divisor table, or Keller Jacobian.

CONDITIONAL SUFFIX THAT SURVIVES:
The pushforward descent under full fiberwise divisibility, and the sharper unit-index version, are valid. If an actual marked degree is coprime to three, an additional nontriply weighted contact is forced over each marked root. The full-root sum remains \(4\delta_B\); no cancellation or transfer between primes is used.

UNNECESSARY DEPENDENCIES:
The descent itself needs only a finite map of smooth projective curves over \(\mathbb C\) and the stated fiberwise divisibility/index condition. Rationality of missing boundary primes and their boundary RH estimate are not needed and do not apply to the retained marked primes.

NON-CLAIMS:
No actual \(\delta_{B_i}\bmod3\), actual unit-index point beyond the known marked branch, full root-fiber contact table, \(m=9\) exclusion, or JC2 conclusion is established. The degree-five cover is not an actual Keller source.

REOPENING CONDITION:
For the fixed \((F,Y,\pi)\), determine each marked \(\delta_{B_i}\) and list every point and ramification index above each root together with the complete retained, missing, and exceptional contact sum. A curve-level cover or the single known \(e=3\) contact does not supply this source data.
