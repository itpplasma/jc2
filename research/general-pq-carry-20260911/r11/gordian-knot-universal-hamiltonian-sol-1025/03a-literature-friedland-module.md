# Literature checkpoint: Friedland's Hamiltonian cokernel module

2026-09-16. Status: LITERATURE RESULT / ROUTE CALIBRATION. No novelty or closure claim.

## Sources checked

1. Shmuel Friedland, *Some finitely generated modules and cohomologies and the Jacobian conjecture*, Annales Polonici Mathematici 76 (2001), 101--112, DOI 10.4064/ap76-1-10. The IMPAN page states the paper is downloadable under CC-BY; the full text was inspected.
2. Shmuel Friedland, *Monodromy, differential equations and the Jacobian conjecture*, Annales Polonici Mathematici 72 (1999), 219--249, DOI 10.4064/ap-72-3-219-249.
3. J. Berson, A. van den Essen, S. Maubach, *Derivations having divergence zero on R[X,Y]*, Israel J. Math. 124 (2001), 115--124; author preprint inspected.
4. R.V. Gurjar, K. Masuda, M. Miyanishi, *Surjective derivations in small dimensions*, J. Ramanujan Math. Soc. 28A (2013), 221--246; arXiv:1211.0744/preprint inspected.

## Exact match with the present module

Friedland associates to a primitive polynomial `f` the Hamiltonian operator

    L(u)=-f_y u_x+f_x u_y

and defines

    M=C[x,y]/L(C[x,y]).

For a Keller pair `(f,g)` with `L(g)=const !=0`, after scaling to Jacobian one this is exactly the present

    H_Q=A/D_Q(A)

with `f=P`, `g=Q`, up to the harmless scalar convention for `D_Q`.

Friedland explicitly states that the plane Jacobian conjecture is equivalent to finite generation of this module over `C[f]`, using Kaliman's reduction; he also proves that if `f` has no critical points and M is finitely generated, the monodromy on generic-fibre H1 is trivial. His earlier paper identifies the localized cokernel with generic-fibre H1 and develops the Gauss--Manin differential equation.

Thus **finite generation of H_Q is already a classical JC-equivalent target**, not a weaker theorem we may silently assume.

## Transverse derivation in Friedland's notation

For a Jacobian pair, Friedland's Gauss--Manin operator on M is

    g_y d/dx - g_x d/dy,

which is the present transverse Keller derivation `D_P` up to the Jacobian normalization. He records that it commutes with L and hence acts on M.

The elementary theorem in `03-relative-derham-cokernel.md` goes one step further at the algebraic level: polynomial de Rham exactness proves that this induced transverse operator is bijective on M. I did not find that bijectivity stated in the inspected Friedland passages; no priority/novelty claim is made.

## Surjective-derivation calibration

Berson--van den Essen--Maubach prove that a surjective divergence-zero derivation on `R[X,Y]` over a noetherian Q-algebra is locally nilpotent. They emphasize the gap to JC: a Keller mate only gives a slice (`1` in the image), not surjectivity, and ask whether finitely many image tests can force surjectivity; in particular they ask whether `{1,X,Y}` in the image is enough.

Gurjar--Masuda--Miyanishi restate for a complex Jacobian pair that JC holds iff the associated Hamiltonian derivation is surjective.

Therefore any attempt to conclude `D_Q(A)=A` merely from `D_Q(Q)=1`, divergence zero, or a finite list of unproved image claims would repackage the open problem.

## Consequence for the present route

The multi-chart strategy has one exact classical target:

    prove H_Q is finitely generated over C[P]

from the COMPLETE H6/U1/H9/H10 marked system, or prove an equivalent finite algebraic patching statement for local primitives. Once finite generation is established, the literature already has a route to JC2. The new transverse-bijection theorem supplies a potentially sharper consumer: a finite connection lattice is forced to have no torsion, while regularity/monodromy at infinity can then be confronted directly with injectivity.

The missing step remains finite algebraic patching; it must not be hidden under the phrase 'Gauss--Manin module'.

## Bibliographic URLs used during audit

- https://www.impan.pl/shop/en/publication/transaction/download/product/85208
- https://doi.org/10.4064/ap76-1-10
- https://doi.org/10.4064/ap-72-3-219-249
- https://www.math.ru.nl/~maubach/Papers/DerivHavingDivZero.pdf
- https://arxiv.org/abs/1211.0744
