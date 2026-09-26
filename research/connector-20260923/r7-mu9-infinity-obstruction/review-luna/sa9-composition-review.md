# Independent Luna review: SA9 actual-source composition

Date: 23 September 2026.

## Frozen inputs

- Candidate commit: `45b3fd8d73c77e7577536949998fcc677f58bed7`.
- Candidate `proof.md` blob: `3d197c0eb74cec91d08f9dfd5e58b8479b8f72a8`.
- Separate infinity lemma commit: `a0d4b370926efe5e652fc66da93cada64ff6cd0f`.
- `infinity-obstruction.md` blob, unchanged at both commits: `fbff1eef9f3efa267fe6145ee9d3c4f7c0722f4d`.
- Read-only source base named by the candidate: `7a64bc9b6f2e787069f13407053c52b011b05fa5`.
- SA7 proof/review blobs: `c82b563b9997b804ee4969ead32ecca9abebce62` / `9bb253eb24322687b6a9aaee278dc8b08b60cc30`.
- SA8 proof/review blobs: `b2910bf63b8e5632a02247940372767c682074d4` / `fd50d2b0af79f3b8c74f457c8dae357c648b62dd`.
- One-curve LAT proof/review blobs (used by SA8 at `u=0`): `39e7f3939a10e5c6622eacdb4136cce49ae7df00` / `f0f7251d879911196d79e76fc3e3a1c648f0b851`.
- Theorem A proof/review blobs for the link-rational-homology input: `5cec797ec878944b78d38f1fba2b96997436aeb7` / `4c58a231493fb48dd6f30123027df6157ab19fe5`.

The four SA7/SA8 blobs are identical at the cited read base and the candidate commit. This review audits the composition and its use of the infinity implication; the standalone general INF lemma remains a separate review scope.

## Verdict

**PASS at the stated SA9 scope.** Given INF as proved in the separately frozen `infinity-obstruction.md`, I found no unsupported source-admission or composition bridge for the sole-active, projection-degree-three, field-degree-nine case. The source hypotheses supplied to INF are those of the same curve and the same transitive degree-nine representation produced by the Keller map.

## Reconstruction

For the actual plane source, the reviewed MG inequalities at `mu=9` give `s<=4` and `3(s-c)>=8`; hence `s=4,c=1`, so a generic meridian is one 4-cycle. The reviewed cusp budget gives `9<=3s-2c-1-u=9-u`, hence `u=0`. The SA7 review covers the cubic normalization projection and its exceptional-fibre cases at its stated `r=3` sole-active scope: the total-ramification, smooth-tangency, and multibranch alternatives are excluded, leaving two unibranch transverse `(2,n)` cusps on distinct projection fibres. Its reviewed local support bound gives `U>=mu-s+c=6` at each. The full defect budget is `mu-1-u-s=4`; each cusp costs `U-s>=2`. Thus both costs equal two, both local active orbits have size six, and no other positive defect remains.

The SA8 proof's finite classification of 4-cycle cusp pairs, and its independent review of that classification and its all-order consumers, leave the two local types stated in SA9: type 6a has `ord(ab)=3` and type 6b has `ord(ab)=5`. I checked that the SA8 review card expressly passes the `mu=9` survivor reduction and the all-`n` `(6b,6b)` exclusion; its proof and review are unchanged from the pinned input. No finite `6a` homology formula is used.

For a type-6a cusp, the two nearby colliding strands can be chosen as the first two entries of an actual positive geometric basis of the same regular three-point fibre; transport conjugates the pair together. Write their images `a,b`, and the third meridian image `g`. The cusp data give `|supp(a) union supp(b)|=6` and `ord(ab)=3`. A fixed point of `ab` within that union must lie in `supp(a) intersect supp(b)`, which has size two; therefore the order-three permutation `ab` has type `(3,3)` on the union. Transitivity forces `g`, a 4-cycle, to move all three points outside that union, so its fourth moved point is inside. Multiplying the overlapping cycles gives boundary product `abg` of type `(6,3)`, of order six. This is the product for the actual geometric basis, not an independently rewhiskered local pair.

The hypotheses of the same-curve INF adapter hold. The normalization map is birational and polynomial, with `deg p=3`. Repeated triangular shears `q -> q-H(p)` remove leading terms whose degrees are divisible by three; a constant remainder would make the curve smooth and is incompatible with a cusp. Thus the resulting nonconstant `d=deg q` satisfies `3 not | d`, so `gcd(3,d)=1`. The degree-nine monodromy is transitive from the connected finite cover over the complement of the complete nonproper divisor. Inactive meridians act trivially, so its representation factors through `pi_1(C^2-W)` with the same transitive image. A generic `W`-meridian still has support four, coprime to nine. INF therefore applies to this same `W` and this same representation and forces `(abg)^d=1`. Since `ord(abg)=6`, this gives `6|d`, contradicting `3 not | d`.

This removes every case with a type-6a cusp. In the remaining `(6b,6b)` case, the two distinct cusps give distinct singular points on the unique ramified missing curve (there is one ramified generic meridian cycle and `u=0`). The reviewed SA8 all-`n` result says for each type-6b link that either `H_1` is infinite or its finite order is divisible by three. The first alternative contradicts the reviewed rational-homology-sphere link input. In the second, each discriminant group has 3-torsion, so their direct sum contains `C_3 direct_sum C_3`, which cannot inject into `Q/Z`; the reviewed one-curve LAT consumer applies on this same missing curve. The cited Theorem A review has a literal irreducibility/density caveat for arbitrary ambient surfaces, but the actual normalizer here is the integral closure of a domain in `C(x,y)`, hence is irreducible, and the original `A^2` is dense in it. Thus its actual use is within the reviewed scope, and the `(6b,6b)` pair is excluded.

## Audit limits and surviving scope

The two permutation programs are exact corroboration, not proof of the universal infinity or all-`n` claims. The cycle-splicing step above is elementary and does not rely on their finite Hurwitz census. I have checked the application of INF here; this composition review does not substitute for the separate review of the full general INF proof.

The SA7/SA8 review records note that some input theorems (including MG and SA7/SA8 themselves) are not individually represented as proof-graph nodes. This is an evidence-registration item for the coordinator, not a defect in the reviewed source implication. No graph or PLAN status is changed by this review.

The result remains limited to `mu=9`, a sole active branch component, and a polynomial normalization projection of degree three. It does not close higher degrees, other R7 supports, Row 8c, or JC2.

```text
REVIEWED SCOPE: SA9 actual-source composition at the frozen commits above, conditional only on the separately reviewed INF theorem and the cited unchanged SA7/SA8 scopes.
FIRST BAD BRIDGE: none.
REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: the link-lattice step is exactly the previously reviewed all-n SA8 consumer.
UNNECESSARY DEPENDENCIES: finite S9 Hurwitz census and the unproved 6a link-H1 formula.
NON-CLAIMS: general INF beyond its separate review; mu>=10; projection degree >=4; arbitrary R7; unrestricted JC2.
REOPENING CONDITION: a changed source application, a changed cited SA7/SA8 input, or a defect in the separate INF proof.
```
