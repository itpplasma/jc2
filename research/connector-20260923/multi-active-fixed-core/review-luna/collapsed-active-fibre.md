# Independent Luna review: collapsed active fibre

Date: 2026-09-23.

## Frozen input and verdict

- Candidate: `research/connector-20260923/multi-active-fixed-core/collapsed-active-fibre.md`
- Source commit: `8fdf9465085020a818f856eae535165a3713d936`
- Candidate SHA-256: `5685ff52ef539696a73a82f8091c32fd7df09715e6be5bfbae3e0909237a8989`

**INDEPENDENT-PASS-WITH-SCOPE.** I found no invalid bridge. The packet proves that a noninvertible actual plane Keller source cannot have a common target-coordinate fibre of its complete active branch support supported at one target point, under the stated polynomial-normalization hypotheses. It allows several active components, several normalization points in each selected fibre, arbitrary index-one omissions, and a singular finite normalizer. It does not produce such a collapsed fibre for a general active support.

## Lemma N and its budget input

For the actual finite normalizer π:Y→T, with T a smooth surface, Y is a normal surface and hence Cohen–Macaulay. At each target point, the finite local algebra is a maximal Cohen–Macaulay module over a two-dimensional regular local ring. Miracle flatness makes π finite locally free of rank μ. Thus the local fibre lengths over any target point sum to μ.

The reviewed whole-boundary result `C_20260922_KELLER_GENUS_DROP_BUDGET` gives

    μ - 1 = Σ_j a_j + Σ_(j,t) (ℓ_j(t) - a_j),

where a_j is the generic ramification index on the original missing curve M_j and ℓ_j(t) is the local fibre length at its point z=ν_j(t). The actual-source boundary theorem supplies the disjoint A1-normalized missing curves, no isolated omissions, and χ_c(X)=1 for the marked original plane. The boundary theorem’s broader abstract-surface wording has a scoped density issue, but its actual finite-normalizer application is covered: Y is integral, being the normalization in the source function field. The registered budget and its boundary input are IPWS at this scope. The budget proof itself is coordinate-free; selecting a Kaliman direction for the later genus argument does not restrict its use here.

That reviewed formula alone already proves Lemma N. Its corrections ℓ_j(t)-a_j are nonnegative. Hence each boundary point has ℓ_j(t)≤μ-1; a point of X has local length 1<μ. A singleton fibre of π would have its sole local length equal to μ, which is impossible. For a finite normal map, the local monodromy orbits of a small complement around a target point correspond to the distinct points of its full fibre. Thus no full local group acts transitively when μ>1.

The candidate also refines the reviewed budget to

    μ - 1 = Σ_j a_j f_j + Σ_(j,t) b_j(t),
    b_j(t)=ℓ_j(t)-a_j k_j(t),

where f_j is the degree of M_j^ν→D_j^ν and k_j(t) its local degree. The old budget review does not itself certify the stronger inequality ℓ_j(t)≥a_jk_j(t). The candidate supplies that missing pointwise argument: split the finite-flat local algebra near z into its local summand of rank ℓ_j(t), approach along the target branch selected by t, and take a generic nearby point. The local polynomial map ψ_j has k_j(t) distinct preimages near t; each corresponding generic boundary point contributes local degree a_j. They all lie in the summand, so ℓ_j(t)≥a_jk_j(t), including at singular points. With Σ_t(k_j(t)-1)=f_j-1 for a polynomial of degree f_j, the displayed refined identity follows. This refinement is valid at the stated boundary hypotheses, though it is not needed for Lemma N.

## Collapsed-fibre transfer and corollaries

For every active component, p_i is a nonconstant polynomial, so B_i is finite over the x-line and has a monic equation in y. The reduced product equation for the whole active support B is monic as well. If every t with p_i(t)=a has q_i(t)=b, all roots of every p_i(t)=x approach the selected finite preimages as x→a, and their q_i-values approach b. There is no finite-base escape. On a sufficiently close regular vertical line, all punctures and their meridians with chosen arcs lie inside one small ball about (a,b).

For a monic affine plane curve, the generic vertical-fibre group surjects onto π_1(T\B): after removing the finitely many discriminant values, the projection is a punctured-line bundle, and base meridians die using a section at sufficiently large y over each compact x-disk. This argument applies to the reduced product, so it needs no irreducibility. Since the fibre generators lie in the local ball, the whole local complement group at (a,b) surjects onto π_1(T\B). The cover π^{-1}(T\B)→T\B is connected, finite and etale, so its degree-μ monodromy is transitive. The local group would therefore act transitively, contradicting Lemma N. This uses the whole local group; it does not split branch factors and rewhisker them independently.

C1 follows by taking a root a of nonconstant C and b=A(a); every root of p(t)=a then has q(t)=b. C2 is the same argument at a common root with common value. For C3, if C were constant, the lower-degree term C h could not contribute the leading degree of q, so deg q=deg A(p), divisible by deg p; the stated nondivisibility forces C nonconstant. Polynomiality and the common-value conditions are essential as stated.

## Scope, controls, and novelty

The carrier is the same marked original plane and full finite normalizer as in `proof.md`. B is the full active branch support (all images of missing primes with index greater than one), not the complete reduced nonproper divisor D. Index-one omissions remain in the whole-boundary budget and are etale over T\B. No completeness assumption on D or irreducibility assumption on B is used, and the original source is never reset to a selected open surface. The degree-one endgame in `proof.md` supplies invertibility when μ=1.

C/267’s reviewed local monic-fibre argument already permits multiple normalization preimages, while its source exclusion was for complete irreducible nonproper support. The concurrent one-fibre active-core result at `1fb50c18` handles one active component with a singleton normalization fibre and arbitrary inactive decorations. The present contribution applies the old full-boundary budget to the whole collapsed target point, allowing multiple parameter preimages and multiple active components. Lemma N and the monic-fibre surjection are not new, and the packet provides no producer for a collapsed fibre on a general R5/R6/R7 source.

The fold-cusp control is valid: its etale source is C×C*, with Euler characteristic zero, so the Keller-source budget cannot be reset to χ=1. The three-dimensional control has a boundary surface and a correction supported on a G_m stratum of Euler characteristic zero; the plane finite-point budget does not extend to it. These controls identify the dimension-two and marked-source limits used by the proof.
