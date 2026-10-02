# Independent review: full algebra interface (U3)

Status: **INDEPENDENT-PASS-WITH-SCOPE**, with one proof repair in §2 below.

## Frozen inputs and provenance

- Assigned job: `W16_GLOBAL/algebra/full-algebra-interface-review`.
- Consumer/target: `W16_SCOPE_ASSEMBLY/U3`.
- Exact base and HEAD: `fbdf5ceb1eb433c25ffc07ddd5ba2d556bee3154`.
- Worktree patch digest relative to that base for both listed source inputs: SHA-256 of the empty binary diff, `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (no changes to either input).
- `multiplicative-factor-obstruction-20260926.md`: `8821c89f923483a58ef50f9142b04f2b9f5253a179f40861363d9343713357e2`.
- `w16-assembly.md`: `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
- Other untracked worktree paths were present; they were not inputs and were left untouched.

## Reviewed claim and exact scope

Let `R=C[P,Q] subset S=C[x,y]`, with `J(P,Q)` a nonzero constant, `K=Frac(R)`, `L=Frac(S)`, `A` the integral closure of `R` in `L`, and `X=Spec(S)` the actual source open in `Y=Spec(A)`. For the finite normalization and source-open hypotheses stated in the packet, `C=A tensor_R S` splits as `S x C_off` **as S-algebras**. The correspondence

`Hom_{S-alg}(C,S) <-> Aut_K(L)`

is valid. Consequently the nonidentity characters of `C` are exactly nonidentity field symmetries; the identity character is the distinguished projection in the displayed split. This statement does not say that any such symmetry preserves `X` when the complete boundary has several components.

The no-second-character conclusion is valid under the strictly stronger singleton hypothesis `Y\X=M` set-theoretically for one prime divisor `M`, together with the stated hypothetical noninverse. It is not licensed by the count `r=1` of codimension-one components alone if additional omitted boundary points are allowed.

## Audit and proof repair

1. Since `S/R` is etale by the nonzero constant Jacobian, `C` is etale over normal `A`, hence normal. It is finite locally free over `S` by the finite local freeness of `A/R`. The counit section `X -> Y x_(Spec R) X` is closed (finite/separated) and open on the open subscheme `X x_(Spec R) X` (the diagonal of the etale source map). This gives `C=S x C_off` as algebras. Extending an ideal `b` with `bS=S` then gives `b tensor_R S=S x J_off`; the module block alone would not establish either product.

2. A homomorphism `C -> S` is equivalent to an `R`-map `A -> S`. Localizing at `R\{0}` gives a unital map of the field `L` into `L`; finite dimension makes it an automorphism over `K`. Conversely a `K`-automorphism preserves the integral closure `A`, so gives `A -> A -> S`. This proves the character/field map, without a source-preservation assumption.

   The packet's sentence that the section associated with `sigma` is open because the finite map is etale on `sigma(X)` is not justified in the general-boundary case: `sigma(X) subset X` has not been established there. The factor conclusion is nevertheless valid by normality. The generic algebra `C tensor_S Frac(S) ~= L tensor_K L` is a product of finite fields; the character selects one rank-one generic factor. Since `C` is normal, its generic idempotents are integral and lie in `C`, so this is an actual direct algebra factor. The selected factor is finite birational over normal `S`, hence is `S`. Thus the second rank-one factor claim follows, but the cited etale-on-`sigma(X)` route should be replaced by this argument (or an explicit source-preservation hypothesis).

3. For the singleton conclusion, if the sole complete boundary divisor has ramification index one, the finite normal map is unramified in codimension one (it is etale on `X`); purity over regular `A2` gives etaleness everywhere and degree one, contrary to the noninverse hypothesis. Thus its ramification index is at least two and `M` is the unique ramified divisor. Every `K`-automorphism preserves ramification support, hence preserves `M`. Because the hypothesis is the full equality `Y\\X=M`, it also preserves `X` and restricts to an automorphism of the polynomial source over `R`.

   A nonidentity such automorphism cannot fix a point of `X`: the source map is etale there, so its local inverse forces the automorphism to be identity near that point and then on `L`. Hence the finite group acts freely on `X ~= C^2`. Its quotient is a finite topological covering, and Euler characteristic gives `1=|G| chi(X/G)`, so `|G|=1`. This proves `Aut_K(L)=1`, hence `C_off` has no `S`-algebra character. The argument does not infer `r=1` from general source data and does not establish source preservation for multiple-boundary symmetries.

4. The differentiated matrix equations are formal derivatives of `MN=NM=hI`; they add no constraints on entries. The supplied rank-five normal countercontrol preserves the multiplication distinction. A valid multiplicative character must solve the unit and every quadratic multiplication-tensor equation (5). No producer for those equations is claimed or found here.

## Quantified before/after, residual, first falsifier

Before this review, the packet proposed the character consumer and singleton no-character consequence, but justified factor openness in §2 by etaleness on `sigma(X)`. After review, the same algebraic conclusions pass: the character/field correspondence holds for every actual finite normalization, and the no-character theorem holds for every hypothetical noninverse source whose **complete** boundary is exactly one ramified prime. The proof of factor openness is replaced by normality of `C`; this adds no global producer and no progress toward existence or source-global multiplicativity.

Residual: no second character is produced. The full multiplication tensor remains necessary, and for a general complete boundary the proof does not show that a field symmetry preserves `X`. First falsifier for an overbroad singleton application: a boundary description with one divisor but an omitted codimension-two point not included in that divisor; preservation of the divisor alone does not show preservation of that point or of `X`. First falsifier for the multiplicative consumer is any proposed solution using only module unit blocks or differentiated identities without satisfying all equations (5).

No graph status, queue, shared state, commit, or promotion was changed.
