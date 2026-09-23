# Independent Luna review: all-degree (V) node-support theorem

**Verdict: INDEPENDENT-PASS-WITH-SCOPE for the abstract all-degree permutation-action theorem and the actual (V) Keller exclusion under the repository's exact Sage/libbraiding Zariski–van Kampen source contract.** I independently reproduced the literal Sage carrier and checked the based local-pair convention, including its conjugator ambiguity. The prior Opus review did not itself certify the exact three based V node pairs against its geometric tracker pair-by-pair; that gap is closed here by the reproducible source run and mapping-class argument below. I treat Sage 10.9's documented braid-monodromy output as the exact presentation input, as the repository's ZvK contract does. No additional unverified local-pair premise remains.

## Frozen inputs and provenance

Author base: `61429badcff86f435f563947530f8a8eb6d02574`. Frozen worktree patch SHA256: `b7ea5c41ad641ff1d4c2827481450884b3f1a48af2d14fc06c228f2c262367e7`. Author proof SHA256: `86dafbb425f27be142e557bb618fa40cab7140efe2715d3ed13719486c894e2a`. The proof's `freeze.json` pins `V_c1.g` at `4171b85718e132aeb821fbf58d9f3eadc38b5a99915d6307d83b8e55bad20c1a`, and pins the prior Opus review at `ee972bf7fd45d170574ae6b65f719c48379197e39ee33302267e2334fc97b5e6`.

I ran `timeout 120 sage research/coord-20260922/bb6-r7-equal-kappa-strata/localbm.sage 0 0 0 1 1 /tmp/v_c1_reproduced.g` under SageMath 10.9. It completed in 6 seconds, and the output was byte-for-byte identical to frozen `V_c1.g`. It reports six strands, seven critical fibres, component labels `{0:1,1:0,2:1,3:0,4:0,5:1}`, and local types `(3,1,1),(2,0,1),(1,1,1),(3,0,0),(2,1,0),(2,0,1),(1,0,0)`. Thus LOC entries 2, 5, and 6 are exactly the three mutual nodes in this computed presentation.

The exact library provenance is Sage 10.9's `zariski_vankampen.py` (SHA256 `d1acc5fbbfe1dc58eded355e3def6dd2a67d91e8963f7717236ea37c7121c`) and `groups/braid.py` (SHA256 `366ee537381a064d11b260df9f9a92ead8e229486f44fa8bb02261c0fdb169c1`). The former specifies that `braid_monodromy` returns images of a geometric basis of the discriminant complement and the strand-to-component dictionary. The latter specifies `conjugating_braid`'s exact convention: output `w` satisfies `other = w^-1 * self * w`. In the local construction, a node's positive local braid is conjugate to `sigma_i^2`; the two standard local strand meridians transported to the geometric basis by this conjugating braid are `x_i*w,x_{i+1}*w`, exactly the frozen `LOC` formula.

There is no unresolved choice of algebraic conjugator here. If `w,w'` both conjugate `sigma_i^2` to the same local braid, their quotient centralizes `sigma_i^2`, the Dehn twist about the curve enclosing the two node strands. A centralizer element preserves that curve setwise. Its restriction inside the curve is a two-strand braid, acting on the two peripheral meridians by a Hurwitz move; its outside part changes their common stem by simultaneous conjugation. In the complement group the node pair commute, by the local node relation, so the internal Hurwitz move reduces to swapping the pair. Thus any permitted conjugator changes the based local pair only by simultaneous conjugation and swap. Both preserve disjointness of permutation supports. This establishes the needed invariance rather than relying on the chosen output of libbraiding. The exact geometric continuation itself remains an input of Sage's braid-monodromy computation.

The original Opus review does **not** independently reconstruct those three exact based pairs: it says the local pairs from `w^-1 s^e w` are well-defined up to simultaneous conjugation and swap and compares a separate geometric tracker by census counts. This is useful corroboration, but equality of finite-filter counts is not pair-by-pair certification. My byte-level regeneration and library-convention check supply the missing reproducibility bridge; they are independent of Opus's floating numerical oracle. No floating oracle is load-bearing here.

## Presentation-to-support reconstruction

Running `timeout 120 sage -gap -q transport.g` reproduces the four simplified generators, original-generator images `(a d a^-1,a,c,b,a,d)`, and the literal three LOC node words. The resulting five relators are exactly

`[c,a]=1`, `[b,d]=1`, `bab=aba`, `cdc=dcd`, and `[b,c^-1 a d a^-1 c]=1`.

For the three node pairs, conjugating simultaneously by `k1=adc`, `k2=(adcb)^2a`, and `k3=adcbad` gives respectively `(b,c^-1 a d a^-1 c)`, `(d,b)`, `(a,c)`. I checked the word certificates with `timeout 120 sage -gap -q certificate.g` and `timeout 120 python3 check_transport.py`; both exited zero. The independent checker reconstructs the reductions using only the four braid/commutation relators, with respectively 0, 4, 0, 3, 0, and 1 relator moves for the six entries. Every conjugating stem is present in the frozen transport words. I find no dropped stem or hidden use of the fifth relator.

## All-degree argument

Write supports as `A,B,C,D` for `a,b,c,d`. The three local conditions are `A∩C=∅`, `B∩D=∅`, and `B∩D^(a^-1 c)=∅`. The arbitrary-permutation braid lemma is valid: if `p` and `p^u` are fixed by `v`, evaluate `uvu=vuv` at `p` to get `p^(u²)=p^u`, hence `p^u=p`. Thus a point outside `supp(v)∪supp(v)^(u^-1)` is outside `supp(u)`, giving `supp(u)⊆supp(v)∪supp(v)^(u^-1)`. Applying this same argument to `u^-1,v^-1` gives the other inclusion `supp(u)⊆supp(v)∪supp(v)^u`. It uses no finite-order or cycle-type assumption.

The disjoint-block lemma also holds for right actions. Partition into `supp(s)`, `supp(t)`, and their complement. Since these are disjoint invariant blocks for both permutations, `st` restricts on each block to `s`, `t`, or the identity. The assumptions `V∩W=∅` and `V∩W^(st)=∅` then imply `V∩W^s=V∩W^t=∅` blockwise.

Apply it to `(s,t,V,W)=(a^-1,c,B,D)`. This gives `B∩D^(a^-1)=B∩D^c=∅`. The braid inclusion for `(c,d)` gives `C⊆D∪D^c`, hence `B∩C=∅`. Conjugating the first new disjointness by `a` gives `B^a∩D=∅`; the braid inclusion for `(a,b)` gives `A⊆B∪B^a`, hence `A∩D=∅`. Together with the original conditions, all cross-support intersections vanish. Therefore `<a,b>` and `<c,d>` commute elementwise and have disjoint support. They are normal in the full image because they commute and generate it. If both component meridians are active, both support unions are nonempty; they are disjoint invariant subsets, contradicting transitivity. This proves the abstract claim for arbitrary, including infinite, permutation actions.

## Keller consumer, controls, and limits

At this carrier the two irreducible target components have three affine mutual nodes: solving `y=1/2` gives `x^3=1/4`, three distinct transverse points. For an actual plane Keller map with exactly these two ramified components, Theorem A gives source missing curves that are pairwise disjoint and unibranch, so at a point over each mutual node the local cover factors through at most one component meridian group. This yields the three disjoint-support conditions. The source may have any finite normalizer; the finite normalization is an integral closure in a field, hence irreducible, meeting Theorem A's dense-open scope. Additional inactive target components cause no issue: their meridians act trivially, and the reviewed SP source-local argument shows their local orbit is fixed. The two ramified component meridians are nontrivial, and the three nodes supply the contradiction above. Theorem A's reviewed source contract is adequate for this consumer.

`timeout 120 sage -gap -q certificate.g` also verifies the S4 mutation against every original relator: it has node-support intersections `[ [1,2], [], [] ]`, so dropping the first transported node condition invalidates the conclusion. Its inactive-component S3 positive control is transitive and satisfies all relators and node conditions, as expected. The author's degree-nine enumeration reports 124 transitive classes, 88 with both components active, and zero satisfying all three node conditions; this is finite corroboration only and is not used in the proof.

The genuinely plane-specific input is Theorem A's disjoint-unibranch missing curves and the plane complement presentation. This argument does not extend dimension-freely; the normalized three-dimensional Keller control has no corresponding plane-curve mutual-node theorem. The result excludes exactly the vertical cuspidal pair `(V)` at the complete two-active-support contract. It does not close `(L)`, nodal III*, additional active components, or JC2.

## Runs and scope

- `timeout 120 sage -gap -q transport.g`: exit 0; original presentation images and three transported pairs reproduced.
- `timeout 120 sage -gap -q certificate.g`: exit 0; six word identities, S4 mutation, and inactive S3 control passed.
- `timeout 120 python3 check_transport.py`: exit 0; independent free-word certificate passed.
- `timeout 120 sage localbm.sage 0 0 0 1 1 /tmp/v_c1_reproduced.g`: exit 0 in 6 s; exact byte match with frozen input.
- `timeout 120 sage -gap -q search.g`: author log records exit 0 and counts `[124,88,0]`; reviewed only as finite corroboration, not independently rerun as a theorem check.

The review does not independently rederive Sage's numerical continuation internals or Theorem A from first principles. Those are the repository's exact ZvK source contract and the existing reviewed Theorem A dependency. Within that contract, I found no invalid bridge; no separate condition is needed for the (V) Keller consumer.
