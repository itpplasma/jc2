# Independent scope audit: paired m=9 incidence no-go

24 September 2026. **VERDICT: NARROWED TO BOUNDARY/MISSING PRIMES.**

## Frozen inputs checked

The old paired-incidence candidate and its PASS-WITH-SCOPE review were read at the exact declared source snapshot `81d564b813eeea483bf0dd88f844d3b4380bdefe`. The candidate and review are frozen worktree artifacts (not blobs at that base); their exact content and patch digests match the two manifests below. All ten input blobs in the old candidate freeze were hash-checked at their declared commits. Its historical source-interface dependency was read at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, as declared.

The later retained-prime result and PASS review were read under their exact freeze at base `06d08b08e42b43ca7d16b8492f40c9781ff07461`. All 20 listed input blobs were hash-checked against that base. The source-prime correspondence result cited by both packets is reconstructed from its exact frozen blob at `81d564b813eeea483bf0dd88f844d3b4380bdefe`; this is the relevant snapshot for the paired no-go, even though the correspondence packet's own earlier authoring freeze names `89ff1de7aa86db6d54fa4953728f41499f7f41cd`.

| Artifact | Frozen revision | SHA-256 |
|---|---|---|
| Paired candidate `research/coord-20260924/queue/contact/m9-source-incidence/result.md` | base `81d564b8…` plus hashed worktree patch | `a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074` |
| Paired candidate patch | same | `96a8dfcb2269f13cc2b880e3344f3f2b0ffe97b5289fb63894a52055a4fe1252` |
| Paired PASS review | same | `3beb9ee889646accba85b3a284bb13501e79817de7db1a854b8fc6dc6a03f807` |
| Paired candidate freeze | same | `d25596c5a633b924e8ccc3b7422f9da6e4f4c63b404a248086b41d1a95beabdf` |
| Paired review freeze | same | `b104160faaf6b3b9812f07919e5c78bbedad43e08e82e392022c2063a992b103` |
| Source-prime correspondence `.../source-boundary-rh/result.md` | frozen blob at `81d564b8…` | `114d91760fa98b0dd04fc3da5788311eb78e9fa1e3bd976ef56986918e08b702` |
| Historical actual-source interface | `c63b7036…` | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| Retained-prime result | base `06d08b08…` plus hashed worktree patch | `78a65a399702ef25b98bb8c6026a161e746a906bbb774d398543be605c025915` |
| Retained-prime patch | same | `46311aa41cf0c52cdb7d12412b2556bb2631a49fe074f84c39da7022f748a347` |
| Retained-prime PASS review | same | `0ba193d924746817f2263ebfabf9400c6339010f272ef2657403e306af4e6ac7` |
| Retained-prime freeze | same | `f2f9dd235b075edd2e90a12e6f7a00e20fe9082fe3da4ea69b70563aea172e2e` |

## Scope comparison

The paired candidate states: “Let … $B$ [be] one actual finite-normalizer prime over Γ₃,” then applies the boundary dual-tree argument to its strict transform $C_B$. That graph argument itself is sound for a boundary component: $M_0,M_1$ are distinct leaves attached at distinct points of $E$; after excluding $E$ by its negative $(P,Q)$-orders, no other boundary vertex can meet both.

But the exact pinned source-prime correspondence input does **not** put every normalizer prime over Γ₃ in this graph. Its quantified hypothesis is “For any prime divisor $B\subset Y\setminus X$ mapping dominantly to Γ₃.” Its proof then says the strict transform is a boundary component because its generic point lies outside $X$. The missing-locus condition $B\subset Y\setminus X$ is the precise hypothesis that places $C_B$ in the boundary graph. The paired candidate's all-prime wording drops that condition; the PASS review repeats the same transfer when it says the correspondence identifies “each actual $B$” with a source-boundary valuation. The cited input only establishes this for missing/boundary primes.

The new reviewed adapter establishes, at each marked simple-root point $p_i\in M_i$, a unique component $B_i\mid\Gamma_3$ with coefficient ε=1 and generic point in $X$. It is **retained**, not a boundary component. Locally it has $I(B_i,M_i)=1$, residue ramification $e=3$, and $T=0$. Thus the marked-root incidence that feeds the paired profile is assigned to a retained component; the missing-prime estimate ε\ge4) and the boundary-tree argument do not apply to that component.

## Can the results coexist?

Yes, after narrowing. The old graph proof still excludes a **single missing/boundary** $B$ from carrying both selected incidences. The retained adapter says $B_0$ and $B_1$ may be equal or distinct; it does not prove either alternative is realized. If they are distinct, each retained prime carries one marked incidence and the boundary no-go is irrelevant. If they coincide, that same retained curve can meet $M_0,M_1$ at two points without being a vertex of the boundary graph; the reviewed degree-three rational-map control also satisfies the two local index-three conditions, but remains only a curve/local model, not an actual Keller source. No full-source counterexample to the old restricted theorem is produced.

Therefore the first unsupported bridge is exactly:

> finite-normalizer prime over Γ₃ ⇒ missing prime / boundary component of the source completion.

It needs the additional condition $B\subset Y\setminus X$, or a new theorem proving that the particular prime carrying both marked roots is missing. The retained-prime result proves the marked-root components are retained under the same literal m=9 carrier hypotheses, so that extra theorem cannot be inferred from the current local data.

## Valid suffix and disposition

**Preserve:** on the stated actual source completion, no missing/boundary prime $B\mid\Gamma_3$ has $C_B$ meeting both (M_0) and (M_1); hence the exact paired profile is impossible if it requires one such boundary prime. The local retained-prime classification $(\epsilon,I,e,T,\rho,\beta)=(1,1,3,0,2,0)$, δ≥3 also survives.

**Narrow:** the paired-incidence no-go has not established impossibility for every finite-normalizer prime, in particular not for retained primes. Whether one retained $B$ is $B_0=B_1$, and whether a complete global m=9 profile occurs on one actual retained prime, remain open.

No graph/queue promotion or JC2 conclusion is made by this audit.
