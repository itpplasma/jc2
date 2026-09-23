# Independent Luna review: Orevkov Lemma 5.2 adapter

**Verdict: INDEPENDENT-PASS-WITH-SCOPE (IPWS)** for the stated adapter. The same-normalizer and multiplicity bridges hold for an actual plane Keller pair. I found no invalid bridge in the route to smoothness of each selected branch. The R4 consequence is therefore IPWS under the exact bb6 R1/R2 carrier already reviewed: it removes cuspidal branches of D' in that carrier. It does not imply that D' is globally smooth or that its normalization is injective; nodes and other collisions of smooth branches remain possible.

## Frozen inputs and source

Reviewed `proof.md` at SHA-256 `3a728e01923758c4388c21cb2f2780fea219f4d05feff0b605f5ac1157173c62`, with the stated base `16d879d4b1305d3b4bcb72c3a07e047fc79f33df` and patch SHA-256 `472a3f46ddb04049b659e96b13559718e619634714c99df61be3f0542789d0ac`. The source PDF hash is `f80d4a7d7e04987ce7dece58f33cff20ea9210183ca3ffd4488f39a2147532db`. I checked Lemma 5.2 and its proof on printed pp. 8–9, the §2 construction and Lemma 2.1, and the §4 definitions of \(\mu_x f^*\) and \(\mu_l f^*\). The lemma is stated for the locally invertible polynomial map introduced in §1; it has no N=3 hypothesis. Its conclusion is smoothness of the selected image branch, not injectivity of its normalization.

## Same-normalizer bridge

Let \(W=h^{-1}(T)\) for Orevkov's resolved projective map \(h:V\to\mathbb P^1\times\mathbb P^1\). This is proper over \(T\) by base change, smooth, integral, and has function field \(L=\mathbb C(x,y)\). Its algebraic Stein factor has finite algebra \(B=\Gamma(W,\mathcal O_W)\), finite over \(R\), with fraction field \(L\). Normality of W implies B is integrally closed: an element of L integral over B is integral over every local ring of W and hence regular everywhere. Thus B is the integral closure A of R in L: B⊂A by integrality over R, while every a∈A is integral over B and so lies in B. This identifies the finite Stein space with Y canonically over T, including its analytic local structure; it is more than a homeomorphism of the contracted spaces.

The quotient used by Orevkov contracts connected components of the constant finite boundary locus. Those are exactly the positive-dimensional connected fibers over T; the remaining connected fibers are points. Hence its finite affine Stein space is the same Stein factor. The noncontracted boundary curves map birationally to divisors of Y, so the chosen l and E define the same divisorial valuation. The source U lifts as the usual Zariski-main-theorem open immersion into this finite normalizer: F is quasi-finite (étale) and U is normal. This supplies the identification needed to apply Lemma 5.2 on the actual carrier, without assuming Y smooth.

## Multiplicity bridge

For each z over y, the finite local analytic algebra of Y over the smooth target germ is flat. Indeed, the semilocal finite algebra over the regular two-dimensional base is maximal Cohen–Macaulay: normal surface local rings are Cohen–Macaulay, and the two target parameters form a system of parameters and a regular sequence. Auslander–Buchsbaum over the regular base gives freeness. After splitting the finite germ into its local summands, the rank of the z-summand equals its central fiber length \(\ell_z\), and off the discriminant it counts exactly that many nearby distinct points. This is Orevkov's \(\mu_x f^*\), including at singular z.

At a generic point of E, the selected local summand has transverse degree e. The residue degree k counts distinct points of E over a generic target point; they lie in distinct local summands, so it is not multiplied into the generic local multiplicity \(\mu_l f^*\). Thus \(\mu_x f^*=\ell_z\) and \(\mu_l f^*=e\). The adapter hypothesis \(\ell_z=e\) is exactly Lemma 5.2's equality. For the reviewed E', k=1 and b_z=0 give \(\ell_z=e=2\) at every normalization point, so the lemma applies pointwise, including points where Y is singular.

## Scope controls

The normal double cover \(w^2=x^2-y^3\) is a sound hostile control: at its A2 point it has \(\ell=e=2\), k=1, and a cuspidal branch. It shows why finite normality and flatness alone cannot replace the actual plane Keller resolution and Orevkov endpoint-chain hypothesis; it is not an actual Keller carrier. The cited three-dimensional control likewise lacks the plane surface-boundary / plane-branch knot input, so this adapter makes no higher-dimensional claim.

No theorem here excludes a node or another self-intersection of D': each selected branch can be smooth while distinct normalization points share an image. No conclusion is made for \(\mu\ge12\) or unrestricted JC2.
