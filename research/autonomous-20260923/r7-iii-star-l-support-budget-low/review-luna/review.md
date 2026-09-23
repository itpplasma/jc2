# Independent Luna review: degree-nine support counteraction for actual III* (L) presentation

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for the finite group-only counterexample to the support-only implication. It is not a Keller counterexample. |
| Frozen input | `proof.md` SHA256 `395120b5995de4bf1578f8dacddd93c55e16f6817c51f3a2465f68732a5eb3f1`; base `471bded6192a30024ac9cfe607c4f0661b59c6d2`; frozen patch SHA256 `1149b93c4e5109f5f190c84a8a5422f6a28f23ba5085f9dc6370c9f9869295bb`. `freeze.json` agrees. The source `L_c1.g` hash also agrees with the frozen input manifest. |
| Claim reviewed | The degree-nine tuple is a transitive, both-active permutation representation of the literal six-strand III* (L) complement presentation, with support sum 8, while every correctly based mutual-node pair has disjoint supports (and the D self-node pair does too). Thus those group hypotheses do not imply support sum at least 9. |
| Scope boundary | No actual plane Keller pair is produced. The same tuple violates the actual-source budget after the cusp excess term is included: support 8 plus excess at least 3 is 11, whereas `mu-1=8`. |
| First bad bridge | The retired implication itself: mutual-node support disjointness (even adding the tested D self-node condition, transitivity, both-active and K2) does not force `|supp(a)|+|supp(b)| >= mu`. No earlier premise in that finite group claim fails. |
| GAP replay | Not run in this environment because `gap` is unavailable. I independently parsed and evaluated the literal words in a separate Python check described below; the packet's Python oracle also ran successfully. |

## Presentation, markings, and replay

The cited carrier is exactly `research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g`: its six generators, 21 unsimplified relators and seven based local entries. It is the `a=2` representative of the (L) stratum in bb6, namely `D: y^2=x^3-3a^2x/4-a^3/4`, paired with the fixed cuspidal `C: y^2=x^3`. The bb6 source identifies (L) as the nodal-D stratum with two affine mutual points, one cusp on C, and one self-node on D. In the literal LOC list the exponent-2 entries are 1, 3 and 4: 1 and 3 are the mutual points and 4 is D's self-node. Their based words are used without changing stems. Entries 5 and its exponent 3 mark C's cusp.

I parsed all 21 relators and all seven LOC entries directly from `L_c1.g`, then evaluated the submitted images using right-action permutation multiplication. Every relator evaluates to identity. The generated orbit of 1 has all nine points. The marked C meridian `x2` has support 6; the marked D meridian `x0` has support 2, so both are active and their support sum is 8. Direct evaluation of the based node pairs gives support sets `{8,9}` and `{2,3,4,5,6,7}` at LOC 1; `{1,2,5,6,8,9}` and `{4,7}` at LOC 3; and `{3,4}` and `{1,9}` at LOC 4. Each pair is disjoint. Thus the stem/basepoint concern does not expose a hidden failure.

The submitted `verify.py` independently reports the same literal-relator, transitivity, activity, support and node results, and confirms K2. In the cusp LOC 5, the two nontrivial local orbits have sizes 6 and 3, with respective nontrivial C-meridian cycle lengths 4 and 2. The resulting lower-bound excesses are 2 and 1, total 3. Hence the actual-source accounting is at least `8+3=11>8=mu-1`. This is precisely why the group representation cannot be transferred to a Keller source under the reviewed source budget; omitting excess and claiming a Keller counterexample would be invalid.

The independent packet replay command `python3 .../verify.py` completed and reported no failed relators for the degree-nine action. The deliberate mutation also fails literal relators 3, 4 and 5, so the check detects a nontrivial corruption. The review-opus result for bb6 supplies the source-level support/excess interpretation and notes the required Riemann-Hurwitz step converting the registered budget to a support bound; the present packet retains the stronger cusp excess obstruction. The finite degree-eleven search and degree-at-most-twelve census are not needed for this witness and support no all-degree conclusion.

## Disposition

Accept the exact degree-nine witness as a refutation of the support-only group implication for this actual III* (L) complement presentation. Record it as group-only evidence. It does not exclude or exhibit an actual Keller source: the supplied tuple is ruled out for such a source by the cusp excess budget, and III* (L) at `mu>=9` remains open at the Keller level.
