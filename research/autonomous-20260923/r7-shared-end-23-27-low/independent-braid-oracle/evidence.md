# Independent behavioral oracle: shared ends (2,3)/(2,7)

Status: numerical independent corroboration, with exact algebra on the resulting presentations. This does not replace the certified Sage presentations or promote any theorem. The unchanged author proof and Luna review remain the universal evidence.

## Inputs and independence

The two tested pairs use exactly the author's rational A2/A6 and A1/A6 equations, reconstructed directly from the parametrizations:

- C1=(t²,t³) or (t²,t³−t).
- C2=(s²+1/3,s⁷+s⁶/5+2/7).

No author JSON presentation is read. The oracle adapts the earlier independent `research/coord-20260922/bb5-shared-end-product/review-opus/bm_oracle.py`. SymPy computes the implicit equations and discriminants over QQ. Numpy tracks roots, extracts braid crossings, and applies the Hurwitz action to generate a presentation. GAP simplifies this new presentation, preserving images of the original component meridians. Sage is used only to supply its installed Python/numpy/SymPy and GAP executables; Sage's fundamental-group and sirocco routines are never called.

The successful projection is old x=x+2y, old y=y, so the new projection coordinate is old x−2 old y. The fibre has ten strands. To avoid catastrophic cancellation near the A6 cusp, roots are computed in the normalization parameter and mapped to the fibre, rather than by rooting the expanded implicit polynomial in y. The implicit discriminant still independently determines the critical values. Deterministic star-loop selection uses random seed 7.

## Results

A2/A6: the exact mutual x-resultant is squarefree of degree 14. There are 22 distinct critical values; the independent presentation has 91 relations on ten fibre generators. GAP simplifies to four generators. In GAP's printed original-generator names the partitions are {f1,f7} and {f2,f3}; all four pairwise cross commutators are literal relators up to inversion/cyclic conjugation. Every marked meridian belongs to its corresponding generated subgroup. Low-index subgroup counts through index seven are [1,3,5,9,7,28,47]; 37 permutation actions have both components nontrivial, and none has noncommuting cross images.

A1/A6: the exact mutual resultant is squarefree of degree 14. There are 23 critical values and 97 relations on ten fibre generators. GAP simplifies to three generators, partitioned {f1} and {f4,f7}, with both cross commutators present. All marked meridians belong to their corresponding subgroup. Low-index counts are [1,3,4,7,6,12,41]; 28 actions have both components nontrivial, none with noncommuting cross images.

`verify_words.py` checks the exact sufficient group-theoretic criterion on GAP's exported words, not on the author's data: singleton meridian images supply a partition of every remaining generator, every cross pair has a commutator relator, and deleting the letters in the assigned part of each meridian leaves a freely trivial word. Because the two generated subgroups commute and generate the entire group, both are normal. Because each contains singleton meridians generating it and every marked meridian lies in it, these subgroups equal the two meridian normal closures. Thus the normal closures commute in each independently generated presentation. This conclusion is stronger than the low-index corroboration and does not infer an infinite group property from finite quotients.

## Controls and retained failures

Positive calibration: the cusp (t²,t³) gives the two-generator braid relation f2 f1 f2 = f1 f2 f1, hence B3.

Negative calibration: the two parallel parabolas (t,t²) and (t,t²+1) simplify to F2 with no relators. Among actions through index seven, 4908 have both components nontrivial and 4880 have noncommuting cross images. The oracle therefore does not systematically manufacture a direct product for two components.

Deliberate mutation: deleting all length-four cross-commutator relators from each successful simplified presentation makes the exact sufficient-criterion verifier reject it. This is a verifier control, not a claim that the mutated groups fail the property.

Two failed numerical attempts are retained with nonzero exit codes in runs.json: rooting the implicit factors fails by step underflow on A2/A6 at both the old review projection (5/17,−3/19) and the new (2,0) projection. Minimum critical-value separations were about 0.000447 and 0.000644 respectively. Replacing factor-rooting by normalization-parameter rooting resolves these failures without changing the sample curves. The final code can reproduce these attempts with BM_PARAMETER=0.

## Scope and reproducibility

Run from the repository root:

    python3 research/autonomous-20260923/r7-shared-end-23-27-low/independent-braid-oracle/run_oracle.py

Every individual calculation is wrapped in `timeout 120`. runs.json records the exact commands, environment overrides, exit codes and durations. The .g files retain raw presentations, simplification inputs and exact word exports. The logs preserve every loop and group output. provenance.json pins the source HEAD and SHA256 hashes, including the author proof, author checker, prior review and reused original oracle.

The braid tracking is floating point, not interval-certified. Its adaptive sampling and crossing extraction are not a rigorous certificate of the geometric braid. The exact group consequences are therefore conditional on the numerically obtained presentations being correct. This evidence independently corroborates the existing certified computation for the hardest cusp/cusp stratum and one other stratum; it does not independently certify all fourteen strata or the global topological-family transport, and establishes no new actual Keller-source theorem. No authority file, prior proof, prior review, commit or push was changed.
