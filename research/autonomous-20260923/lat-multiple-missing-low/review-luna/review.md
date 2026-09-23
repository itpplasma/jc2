# Fresh independent review: componentwise LAT for several missing curves

## Frozen inputs

- Base commit: `3b450b37f4eb5cf7e227326eb9d2e531506301ee`.
- Candidate patch SHA256: `186b158f37f5612808a33dc1490b17c9d2c11fca10a3f7cda17051d6aa6e8a22`.
- Target: `research/autonomous-20260923/lat-multiple-missing-low/proof.md` (proof SHA256 in `freeze.json`).
- Dependencies audited: LAT §1 and its Opus review; Theorem A and its Sonnet review; the C×C* and RK controls; `docs/control-normalization.md`.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for Theorem MLAT as stated. I found no bad bridge in exceptional-fibre incidence, the integral boundary basis, or the componentwise injection. The theorem applies to a normal irreducible affine surface containing the original plane as a dense open subset and with pairwise disjoint irreducible complement curves. Its actual Keller-normalizer application is within this scope: the integral closure is a domain, the original plane is open and dense in it, and Theorem A supplies the disjointness. The Sonnet review's caveat about Theorem A's broader literal statement (which omitted irreducibility/density) does not affect this application.

The conclusion is a necessary lattice restriction only. The conditional two-link consumer requires actual distinct singular points on the same missing curve with the specified finite link groups. The theorem does not produce those points or germs for arbitrary R7 data and does not imply JC2.

## Reconstruction and hostile checks

For each singular point `z`, the exceptional fibre `Gamma_z` is proper over `z`, hence compact and closed in the compactification `V`. Since the resolution is an isomorphism over the smooth locus, `Gamma_z` lies wholly in `Y~`; therefore it misses every component of `V minus Y~` at infinity. Distinct exceptional fibres are disjoint. If `z` lies on `Zi`, then `Gamma_z` can meet only the strict transform `T_i`: incidence with `T_j` for `j != i` would map to `z in Zi intersect Zj`, contrary to the pairwise disjointness hypothesis. Taking closure of `T_j` in `V` introduces no new point in the open subset `Y~`, because `T_j` is already closed there. Thus closure at infinity creates no additional exceptional incidence. This verifies all incidence claims needed in Lemma 1.

Let `D=V minus A^2` with its reduced curve structure and include every strict missing-curve transform, every exceptional component, and every infinity component. Lefschetz duality for the compact oriented four-manifold `V` gives `H_k(V,D;Z) ~= H^(4-k)(A^2;Z)=0` for `k=2,3`. The pair sequence therefore identifies `H_2(D;Z)` with `H_2(V;Z)`. For a compact reduced curve, its irreducible component classes freely generate `H_2(D;Z)` even when components meet or its dual graph has cycles. Consequently those complete boundary classes form an integral basis of `H_2(V;Z)`. Poincare duality gives a unimodular intersection form. In particular, the exceptional blocks are coordinate sublattices in this one boundary basis; each block and their sum are primitive as abelian subgroups. No independent compactifications or blockwise gluing assumption is being smuggled in, and cross-pairings with other boundary components remain visible in the unimodular ambient form.

Fix `Zi` and take `lambda=sum lambda_z` over singular points on it, with `lambda_z in L_z^*`. Pairing with each exceptional component is integral by the dual-lattice condition on its own fibre and zero against other fibres. Pairing with every `Zbar_j`, `j != i`, and every infinity component is zero by the incidence check. If `sum lambda_z . Zbar_i` is integral, then `lambda` pairs integrally with every element of the full boundary basis, hence lies in `N^*=N`. Since that basis is integral and `lambda` is supported on the selected exceptional coordinates, each selected coefficient is integral, so every `lambda_z` lies in `L_z`. This proves the kernel is zero. Changing a representative by `L_z` changes the displayed pairing by an integer, so the homomorphism is well-defined. The finite subgroup of `Q/Z` is cyclic; hence each `A_z` is cyclic and orders on a fixed `Zi` are pairwise coprime. The product over `i` gives the stated rank bound. This also handles nonprimitive or cross-coupled concerns: primitiveness follows from the full boundary basis, while cross-couplings are incorporated in the ambient pairing rather than discarded.

Theorem A's independently reviewed proof establishes disjoint missing curves for the actual normalizer. Its review flags only the general theorem's missing density/irreducibility hypothesis; MLAT states that hypothesis explicitly, and the normalizer is the spectrum of an integral closure inside a field, hence irreducible. The established finite-link identification is used only when the consumer has finite `H_1(link)`: the plumbing exact sequence then kills the free `H_1` of the exceptional divisor and identifies the link group with `A_z`. The proof does not make that identification for arbitrary infinite link homology.

## Controls and limits

The `C x C*` and RK controls lack the original `A^2` as the open source, so the vanishing relative groups and unimodular boundary basis used above are not available. This agrees with the reviewed LAT and RK controls. The three-dimensional control has a different-dimensional boundary and no curve-generated middle-dimensional lattice of the kind used in Lemma 2; the argument gives no conclusion about its invertibility. No dimension-free assertion is made.

The exact change is a componentwise extension of LAT from one missing curve to several, relying on Theorem A's pairwise disjointness. It supports the stated conditional consumer when same-component placement and local finite groups are independently supplied. It does not establish such placement/germs in arbitrary source data.
