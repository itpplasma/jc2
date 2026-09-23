# Independent Luna review: short-stub coordinate theorem

VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Statements A and B, under exactly the stated full-boundary hypotheses and `ord_M(omega)=2` in B. This is an actual-source conditional admission theorem. It neither produces the stub from abstract row-8c data nor closes row 8c or JC2.

## Frozen inputs

- Base: `808de983330604939de64f046a728bc165ff8099`.
- Candidate/checker combined patch SHA-256: `a08507d654b44338c650afde126573608e218a25835a84cfb30d1c17ef7bfd13` (verified against `short-stub-frozen.patch`).
- Candidate SHA-256: `2ebc63f5c03263bb6d67061e6530a548a206321e791f99658433023cd840273f`.
- I reconstructed the proof in `short-stub-coordinate.md`; the supplied symbolic model checker is calibration only and is not used as proof evidence.

## A. Pencil and coordinate: pass

Write `Z=M+E1`. The two component degrees of `O_Z(Z)` are zero, and the two rational components meet at one node, so the restrictions can be trivialized compatibly and `O_Z(Z)` is trivial. From
`0 -> O_S -> O_S(Z) -> O_Z(Z) -> 0`, rationality (`H^1(O_S)=0`) gives `h^0(O_S(Z))=2`; the section restricting to `1` on `Z`, together with the section vanishing on `Z`, has no common zero. Thus the pencil is basepoint-free and its infinity member is precisely the reduced divisor `Z`.

The connected-fibre argument through Stein factorization is valid: connectedness of the fibre over infinity forces a single point of the finite intermediate curve above infinity, while reducedness of `Z` forces ramification index one. Hence the finite degree is one. General fibres are then connected smooth curves; adjunction (`K_S.Z=-2`, `Z^2=0`) gives genus zero. Since `Z.E2=1` and `Z.C=0` for every other boundary component, `E2` is the unique horizontal component and is a section; all other boundary curves are vertical. In particular the chosen smooth finite fibre, after avoiding the finitely many vertical boundary values, meets the full boundary only at its one transverse section point.

The restriction to the original `X=A^2` is an affine-line embedding: it is the smooth `P^1` fibre minus that one boundary point. It is scheme-theoretically the fibre of `f-c` (smoothness gives reducedness, and the fibre is irreducible), so its ideal is `(f-c)`. Abhyankar–Moh–Suzuki applies in its classical scope: a closed embedding `A^1_C -> A^2_C` is equivalent under a polynomial automorphism to a coordinate line. If that ideal is also `(g)` for a coordinate `g`, equality of principal ideals gives `f-c=tg` with `t` a unit of `C[x,y]`, hence a nonzero scalar. Therefore `f` itself is a coordinate, not merely a function whose one fibre is a line. This argument uses one general closed complex fibre and does not extend AMS over `C(f)`.

## B. E1 residue and degree transfer: pass

For the pulled-back affine volume form, its divisor is supported on the boundary. Adjunction gives `K_S.M=-2-M^2=-1`; writing the divisor coefficients at `M,E1` and using their sole incidence gives `-ord_M(omega)+ord_E1(omega)=-1`. Under the additional input `ord_M(omega)=2`, this yields `ord_E1(omega)=1`. As `Z` is the reduced infinity fibre, `z=1/f` is a uniformizer at the generic point of `E1`.

In local parameters `(z,w)`, `df wedge du0=-z^-2 (partial_w u0) dz wedge dw`. The order-one volume form therefore says that the first coefficient of the Laurent expansion of `u0` that is nonconstant in `w` occurs at `z^3`; all coefficients below it are constants and the `z^3` coefficient is nonconstant. Subtracting the finite polynomial in `f` supplied by the terms of exponent `j<=0` is a global polynomial shear, so the new `u` remains a complementary coordinate. With `a=c1`, `b=c2`, the exact expression `lambda=f^3u-af^2-bf` has valuation zero and residue `c3(w)`, transcendental over `C`. No particular value of `v_E1(u)` is assumed.

For `S0=sum_{j=0}^r b_j(f)lambda^j`, different powers of the transcendental residue are linearly independent over `C`; hence the pole bound `v_E1(S0)>=-p` forces the largest exponent of every Laurent polynomial `b_j` to be at most `p`. On substituting `lambda=f^3u-af^2-bf`, a monomial from `f^i lambda^j` has total degree at most `i+4j` (the `u^k` term has `f` exponent at most `i+3k+2(j-k)`, so its total degree is at most `i+4k+2(j-k)<=i+4j`). Thus every resulting term has degree at most `p+4r`; cancellation cannot create a higher-degree term. Since the result is the original polynomial `S0`, this is the ordinary total-degree bound in the same global coordinates.

## Controls, scope, and limits

The bb2 Morrow/Ramanujam example is consistent with the result: its listed short stub and the free blowup at `E2` satisfy the hypotheses, while its dependent outputs (`P=g^2`, `Q=g^3`) are not a Keller pair. The theorem is only a geometric/source-coordinate and valuation-transfer statement; it says nothing that excludes those outputs absent the Keller input.

The three-dimensional normalization control in `docs/control-normalization.md` is not a counterexample to either statement. It has no smooth projective surface completion of an original `A^2` with a boundary-curve chain `M-E1-E2`, no two-dimensional volume-form divisor calculation along those curves, and no embedded `A^1` fibre in `A^2` to which AMS applies. The proof therefore does not imply invertibility of that control or invoke a dimension-free argument.

No bad bridge found within the theorem's explicit hypotheses. The important limitation is upstream: actual Keller-source interface results supply a smooth completion and full boundary, but do not establish that every residual row-8c source contains this short stub with the required incidences. The theorem cannot be promoted to universal chart admission or used without its marked `ord_M(omega)=2` input for B.
