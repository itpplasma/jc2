# G17: joint Newton-edge / source-link adapter pilot

- **Date:** 24 September 2026
- **Mode:** FALSIFY / bounded literature adapter
- **Status:** Conditional theorem transfer verified; no route-specific source adapter obtained.
- **Scope:** Artal Bartolo–Cassou-Noguès–Maugendre, Theorem 1.3; no JC2 proof or source exclusion.

## Frozen inputs and read depth

- Base checkout: `de4c2a107186eeec260021c83740fa3a409a2290` (`main`, equal to `origin/main` at intake).
- The canonical `literature/` directory has no copy of this paper. Used only the already-frozen local analysis copy `research/coord-20260924/strategy-round/synthesis/literature-extracts/artal-cassou-maugendre-2003.pdf`, publisher version, SHA-256 `21b7c38131cafa3e69e640cdddb535d317642ea04915b8efe69ae4a1add8c308`. No third-party PDF was copied into this packet.
- Read printed pp. 399–404 for the global hypotheses, definitions, Theorem 1.3, and its Example 1.4 calibration. Read/extracted pp. 408–421 for Lemma 2.9 and the global proof; visually checked pp. 408–409, 412–413, 416–421 where formula extraction was weak. The proof decomposes the compactified source boundary over the four target axes in `P¹×P¹`, identifies signs of linkings by the containing boundary piece, and reduces Newton slopes to local discriminants on those pieces.
- The paper is already listed broadly in `docs/literature.md` (Artal Bartolo–Cassou-Noguès–Maugendre 2003, DOI `10.5802/aif.1948`). This is an applicability audit, not a novelty claim.

## Exact theorem and Keller transfer

Write an article-map as `φ=(f,g): C²→C²`, with target coordinates `(a,b)`. The article assumes (a) `φ` is dominant and (b) for every `a₀,b₀∈C`, `f-a₀` and `g-b₀` have no common component. Let `J` be the Jacobian locus, `Δ=φ(J)` the discriminant curve, `S` the complete nonproper-value locus, and `C=Δ∪S`. Its reduced equation defines the total Newton polygon. For each counter-clockwise edge `γ=[A,B]`, the paper uses

\[
q(\gamma)=(y_B-y_A,\;x_A-x_B),
\]

and takes its ray modulo **positive** rational scaling; signs are therefore retained. `Q_st` is the set of these classes in sign sector `(s,t)`. The source set `Q_st^∞` is formed in the same ordered `(f,g)` frame from the classes of

\[
c(v)=\bigl(\operatorname{lk}(\rho_v,L_{f,0}^{\infty}),\
             \operatorname{lk}(\rho_v,L_{g,0}^{\infty})\bigr)
\]

over vertices of the minimal Eisenbud–Neumann graph of the **joint** link at infinity of `f⁻¹(0)∪g⁻¹(0)`, omitting `(0,0)`. Theorem 1.3 states

\[
Q_{st}^{\infty}=Q_{st}\quad\text{if }s=+\text{ or }t=+,
\qquad
Q_{st}^{\infty}\subseteq Q_{st}\quad\text{otherwise}.
\]

For any plane Keller pair `φ=(P,Q)` with `[P,Q]=κ∈C*`, these literal hypotheses hold:

1. `dP∧dQ=κ dx∧dy≠0`, so `P,Q` are algebraically independent and `φ` is dominant.
2. If an irreducible curve divided both `P-a₀` and `Q-b₀`, then both differentials would annihilate its generic tangent, forcing `dP∧dQ` to vanish on that curve. This contradicts the nonzero constant Jacobian. Thus no shifted pair of fibres has a common component.
3. `J=∅`, hence `Δ=∅` and the article’s full target curve is exactly `C=S`, the complete nonproper-value locus. It cannot be replaced by only the ramified or presently enumerated missing-value components.

Consequently the exact necessary condition for a Keller pair is the displayed signed set equality/inclusion with `Q_st` computed from the reduced equation of **all** of `S`, and `Q_st^∞` computed from both zero-fibre links in one unchanged frame. This is a set-valued joint constraint, not one of the repository’s scalar width/capacity/polar identities; I have not proved logical independence from all existing results. It gives no raw width bound.

Translations `(a,b)↦(a-a₀,b-b₀)` change which two source fibres and which Newton polygon are compared. The article records invariance only for specified `++` parts; it does not license mixing a link graph from one pair of fibre values with edges from another translation.

## Tests and the failed source adapter

### Polynomial automorphism

For `φ(x,y)=(x,y)`, the inverse is itself, the Jacobian is `1`, and `S=Δ=∅`. The reduced equation of `C` is the constant `1`, so it has no Newton edges and every `Q_st` is empty. The two source links are the coordinate-circle Hopf link in one `S³`; its minimal graph has no rupture vertex contributing a nonzero class to `Q_st^∞`. Thus all sets are empty and Theorem 1.3 is satisfied, but vacuously. This checks the empty-boundary case and both source markings; it gives no obstruction for noninvertible maps.

### Polynomial-map calibration from the article (not a Keller source)

The paper’s Example 1.4 is the polynomial pair obtained from `s=xy+1`, `p=xs+1`, `u=s²+y` by `f=p²u+ps+3`, `g=ux+1`. It has `S={a-b²=0}` and `Δ={a²-8ab+4b²+12b³=0}`. The reduced full-curve equation is

\[
(a-b^2)(a^2-8ab+4b^2+12b^3)
=a^3-a^2b^2-8a^2b+20ab^3+4ab^2-12b^5-4b^4.
\]

The exact script `check_edge_calibration.py` independently recomputes the support and convex hull in the stated counter-clockwise convention. It gets vertices `(0,4),(1,2),(3,0),(2,2),(0,5)` and edge vectors

\[
(-2,-1),\;(-2,-2),\;(2,1),\;(3,2),\;(-1,0),
\]

so the ray classes are `Q_{++}={(2,1),(3,2)}`, `Q_{--}={(-2,-1),(-1,-1)}`, and `Q_{-0}={(-1,0)}`; `Q_{0-}` is empty in this frame. The article’s Figure 2 labels the joint source-link vertices by `(-2,-1),(-1,-1),(2,1),(3,2)` and supplies the corresponding positive-sector equalities and strict `Q^∞_{-0}⊂Q_{-0}`. The link labels are transcribed from the paper’s graph, not independently rebuilt here. Its displayed map has nonconstant Jacobian

\[
-(x^2y+x+1)^2(x^2y^2+2xy+y+1),
\]

so this is only an in-scope polynomial calibration of the article’s theorem, not a Keller-source result. Exact output is `edge-calibration.json`.

### Closest adverse control: rational full-J row-8c model

The reviewed control `research/coord-20260924/row8c-negative-sector/proof.md` has rational outputs with `J_xy(P,Q)=1` on `U≅(C*)²`, a selected nodal missing prime of index `e`, and the complete omitted set `M∪N` with `M∩N≠∅`. It is deliberately close to the proposed local-J input, but Theorem 1.3 does **not** apply: its outputs have poles on `A²`, its carrier is `U` rather than `C²`, and it is not a polynomial map `C²→C²`. Clearing denominators changes the map, critical locus and marked links; it is not a valid adapter. The control therefore blocks importing the theorem from local/rational-J data alone, while leaving open an adapter using one actual polynomial plane source.

### Live source packet attempted: row-8c split first-free source

The reviewed `research/coord-20260924/row8c-global-active-support/proof.md` is an actual-original-plane Keller-source result. It supplies the common output coordinates `(P,Q)`, the reviewed positive-`xy` capacity identity over actual missing primes, and the two split-face primes. Its companion application `research/coord-20260924/row8c-actual-adapter/proof.md` identifies the two corresponding literal cubic image curves when distinct. But the current packet does not give (i) the joint link graph of the two fixed source fibres `P⁻¹(0),Q⁻¹(0)`, or (ii) the reduced equation/Newton polygon of the **complete** target nonproper locus `S`. Other active components and nonpositive-`xy` primes survive; the two known cubic images need not exhaust `S`. The CAP identity is only a one-sign scalar ledger and does not fill either missing input. Replacing the missing source links with missing-prime labels, or the complete `S` with the two known images, would change the objects in Theorem 1.3.

This is the adapter’s first missing bridge: **one common original-plane compactification carrying (i) both marked output-zero fibres, (ii) the complete nonproper-value curve in the same target frame, and (iii) the existing missing-prime/polar data.** The selected live packet supplies part of (iii), not (i)–(ii). Hence the theorem supplies a new-in-principle joint condition, but this bounded pilot does not produce a source-specific compatibility test or an exclusion. This is an applicability no-go for the selected packet, not a redundancy theorem and not a refutation of Theorem 1.3.

## Cycle record

- **Result:** Keller transfer of Theorem 1.3 is valid; useful new joint invariant identified; no actual-source consumer/admission obtained.
- **First gap:** a source-derived, common marked graph for `P⁻¹(0)∪Q⁻¹(0)` and full `S` on one live carrier.
- **Surviving suffix:** once such a graph and full `S` equation are established, the theorem yields the exact sector constraints above; compare them against the already-known prime/polar data.
- **Non-claims:** no JC2 proof, no source exclusion, no width bound, no generic-polar conclusion, and no independent recomputation of the paper’s Example 1.4 link graph.
- **Next action:** stop this bounded pilot. Reopen only when a live carrier supplies the missing common marked source/target package; then have a fresh reviewer independently compute both `Q^∞` and `Q`.

## Provenance

Input proof/review hashes and the uncommitted candidate patch digest are pinned in `freeze.json`. No PLAN, proof graph, route ledger, literature registry or status file was changed.
