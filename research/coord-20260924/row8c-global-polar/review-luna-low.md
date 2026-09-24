# Independent review: original-plane polar floor and negative split-prime exclusion

**Verdict: PASS-WITH-SCOPE.** I found no invalid bridge in the frozen claim. It gives a conditional exclusion for actual polynomial sources satisfying the stated width and active-projection hypotheses; it does not close row 8c.

## Frozen input

Reviewed `proof.md` and `freeze.json` at base `c06ec320ddceb6a1fda3d56d0889cf1467cd7fab`, with the requested patch digest `5940393edf33647edd11911296031ac9b7f0ffcaa1fbcc019f1a0c732f308a43`. The proof and freeze hashes match their entries: proof SHA256 `2ee548021d714f326f828a88a391e680373a3b9dcdb0478cc8604ed984ca02d2`, freeze SHA256 `85140829d62eb3ed98cba8dd35ed8ff2c67551d9451ee9b9b643ea61be6a095b`. The checkout is at the frozen base; unrelated untracked research files were left untouched.

## Polar identity and fibre bookkeeping

At a generic point of a component `C in H_P`, write `P=p_0(w)+O(z)` with `p_0` nonconstant and `Q=z^{-q}H`. Then `p_0'` is nonzero in the function field of `C`; the tangential-normal wedge term has order exactly `-q-1`, while the other wedge term has order at least `-q`. Thus no cancellation can change

\[
\operatorname{ord}_C(dP\wedge dQ)=-q-1.
\]

For `t=xy=z^a U`, `B=x^3y^2=z^b V`, the original identity `dx wedge dy=-dt wedge dB/B` gives order at least `a-1`: differentiating the unit factors only adds terms of that order or higher, and cancellation can raise it. Equating the two forms under the full Jacobian identity forces `-a >= q`. This includes `a<0, a=0, a>0`, without a hidden leading-term assumption. The same source-coordinate calculation applies to `H_Q`.

For generic `P=lambda`, the completed fibre can be disconnected; summing over its components is legitimate. For generic `(lambda,eta)`, the finite etale map has exactly `mu` points, so the total degree of `Q` on all completed `P`-fibre components is `mu`, with residue and component multiplicities included. Since `Q` is finite at every affine point, its poles are exactly the intersections with `H_P`. A component `C` contributes `q_C d_P(C)`; hence `sum_C q_C d_P(C)=mu`. Components with `P` constant or infinite miss a generic finite `P`-fibre; finite-`Q` horizontal components contribute missing finite-target points, not poles. The same argument with `P,Q` exchanged gives the other coordinate identity. Together with `-a_C-q_C>=0`, this proves

`R_P=mu+sum_{C in H_P}(-v_C(t)-q_C)d_P(C)>=mu`,

and symmetrically for `R_Q`. The reviewed signed pole ledger uses the same generic-fibre pole divisor and the actual missing-prime dictionary, so `W(P)=N_P+R_P` (and likewise for `Q`); consequently `W(P)>=mu+N_P`. I found no omitted output-polar component or lost residue degree in these counts.

## e-only source Euler budget

The proof correctly invokes Theorem A and Theorem B of `genus-drop-attack`, not the separate unreviewed `ef` proposal. The dedicated Theorem A review is `review-theoremA-sonnet/review.md`, verdict INDEPENDENT-PASS-WITH-SCOPE; its only stated generality caveat is that `C^2` must be dense/irreducible in `X`. Here `X` is the spectrum of the integral closure of a domain in the single field `C(x,y)`, so it is a domain and the caveat is satisfied. The separate review of the genus-drop packet is conditional on A for B; with the dedicated A review, the dependency needed here is covered.

For a point `p in Z_i`, the finite map's local degree is at least the generic divisor index `e_i`, with equality off a finite subset. It is not `e_i f_i`: `f_i` counts points over the generic image point, while `e_i` is the local degree at each such point. Euler integration of the local-degree fibre count gives

\[
\mu=\chi(Y)+\int_Y(d_p-1)d\chi
=1+s+\sum_i(e_i-1)+\sum_i\sum_{p\in Z_i}(d_p-e_i)
=1+\sum_i e_i+\sum_i\sum_{p\in Z_i}(d_p-e_i).
\]

Here Theorem A supplies disjoint `A^1` missing curves and \(\chi(Y)=1+s\); each excess term is nonnegative. Thus \(\mu\ge1+\sum_i e_i\), including index-one omissions. No residue factor is inserted into this Euler budget, and residue degrees remain correctly present in `N_P=sum_{a_i<0}(-a_i)f_i n_P(Z_i)`. This distinction is essential and the proof preserves it.

## Split consequence and controls

Under the stated complete same-coordinate active hypothesis, the two split primes contribute `2+2=4` to `C(P)`. If `C(P)>4`, CAP gives a further positive-`a` prime `U`, distinct from a hypothetical negative-`a` prime `V`. For ramified `V`, `e_V>=2`, and activity gives `(-a_V)f_V n_P(Z_V)>=2`. Retaining only these distinct primes in the e-only budget and retaining `V` in `N_P` yields

`W(P)>=1+3+3+e_U+e_V+(-a_V)f_V n_P(Z_V)>=12`.

This contradicts `W(P)<=11`. The sharpened bound `W(P)>=8+e_V+(-a_V)f_V n_P(Z_V)` follows by taking only `e_U>=1` from the remaining terms. No distinctness of the two target images is used. The assertion is conditional on the actual whole polynomial's width and capacity; finite GI agreement alone does not establish either condition.

The prior integer-ledger falsification is disposed of at exactly the claimed scope: its indices (3,3,2,3) force `mu>=12`, inconsistent with its assigned `R_P=9` and `R_P>=mu`; equivalently the `W(P)=11` assignment falls below the required floor 14 when `N_P=2`. This does not refute the earlier ledger as a control for capacity equations alone. The checker's automorphism examples `P=x+y^d, Q=y` independently realize `R_P=d+1, R_Q=1, mu=1`, confirming the inequality can be strict and there is no unsupported upper bound `R_P<=mu`. The examples are automorphisms, so they calibrate the polar identity rather than the split-source consumer.

## Scope

The conclusion is not an unrestricted row-8c exclusion. It requires an actual whole-plane polynomial Keller pair with the literal reviewed split-source data, the complete active projection bound, `W(P)<=11`, and `C(P)>4`. The proof explicitly leaves open whether an unknown completion retains those global width/capacity conditions; positive-`t` sectors and other original-boundary centres also survive. The dimension-two input is the original volume-form identity and original-plane Euler characteristic; no dimension-free inversion statement follows.
