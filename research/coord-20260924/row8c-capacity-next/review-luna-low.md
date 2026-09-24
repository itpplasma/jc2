# Independent review: finite-level and signed xy capacities

**VERDICT: PASS-WITH-SCOPE.** I found no invalid bridge in the frozen
mathematical claims. The finite-level identities and signed ledger hold
under the stated actual-source hypotheses. They do not close row 8c.

## Frozen input and scope

Reviewed the proof at base `b0664dfa4bbebcf6901dc052053bd4692778b660`,
patch digest `f9b00d0c1f99653e89bc512db7a3e0f1d4e04aaf15d4a2d6f7d2013568493251`.
The proof hash matches `freeze.json`. I reconstructed the divisor counts
and checked the fixed-c identity for both coordinates, including primes
where one output is constant. This review relies on the separately
reviewed CAP identity and its actual-normalizer/retained-prime dictionary;
it does not promote any unstated source-admission hypothesis.

## Fixed-c identity

For a generic fibre of `T`, the total degree of `t=xy` is `W(T)`, by the
diagonal Laurent support calculation. On `t=c`, the affine intersections
are exactly the roots in `C*` of `T(x,c/x)-lambda`; its endpoint
coefficients are nonzero over `C(lambda)`, so their count is `W_c(T)`.
If the restriction is constant, generic lambda gives no affine
intersection and `W_c(T)=0`, as defined.

At a horizontal boundary component with `v(t-c)=a>0`, the identity
`dx wedge dy=-d(t-c) wedge dB/B` gives volume order at least `a-1`.
Since `T` is nonconstant on this component, a pole of the other output
would give order `-q-1`, impossible under the full Keller identity.
Thus the component is finite in both target coordinates and maps to a
curve of the same finite normalizer `Y`. Its original-`P2` centre is at
infinity, so this is a missing prime, not a retained prime. Conversely,
each missing prime with positive `v(t-c)` and positive `delta_T` appears
on a common resolution. Its generic-fibre intersections contribute
`v(t-c) delta_T`; no axis, retained, or polar term is omitted. Subtracting
the affine count proves

`W(T)-W_c(T) = sum_{v_Z(t-c)>0} v_Z(t-c) delta_T(Z)`.

This argument applies with `T=P` and `T=Q` on the same prime set. If a
prime is P-constant, its P term is zero; if Q is nonconstant, the Q
identity counts it. A finite map `Y -> A2` cannot contract a prime to a
point, so at least one of the two identities counts every such prime.

## Valuation-zero primes and candidate levels

For `v_Z(t)=0`, put `b=v_Z(B)`. If `b=0`, both `x=B/t^2` and `y=t^3/B`
are units at `Z`, giving an affine original-plane centre, contrary to
missingness. Hence `b != 0`. If the residue `t_0` varied along `Z`, the
term `b t_0'(w) dw wedge dz/z` in `dt wedge dB/B` would force a simple
pole of the pulled-back volume form. A finite map has volume order
`e_Z-1 >= 0` at a generic divisor point (including `e_Z=1`), a
contradiction. Thus `t_0=c_Z` is a nonzero constant and the prime occurs
in the `c_Z` identity. Applying the coordinate for which `delta_T>0`
shows a strict width drop. Such a drop requires a nonzero extreme
coefficient `A_n(c_Z)` to vanish; if the extreme exponent is zero,
`-lambda` prevents its loss. The finite-root candidate-level statement
therefore follows, including the P-constant/Q-nonconstant case.

For the listed finite GI10 representative, the exact extremes
`A_10(c)=c^14` and `A_-1(c)=-c` imply no nonzero candidate level for P.
This is correctly conditional: it is not an assertion that an unknown
actual Keller completion has those extremes. The mutation by `t^K B^10`
changes an extreme coefficient to `c^14(1+c^(K+6))` while vanishing to
arbitrarily high order in the named finite charts. It establishes that
the rootless condition cannot be inferred from those finite jets; it is
explicitly not presented as a Keller pair.

## Signed pole ledger and integer control

For a component where P is nonconstant and Q has a pole, `v(t)` must be
negative. Positive valuation gives the stronger order bound above; at
valuation zero the form has order at least `-1`, whereas the Q pole gives
`-q-1`. The symmetric statement holds with P and Q exchanged. Counting
the pole divisor of `t` on generic coordinate fibres gives the two POLE
identities, with `R_P,R_Q` accounting precisely for these output-polar
components. Combining with CAP yields the stated signed vector identity
`sum a_Z(delta_P,delta_Q)=(R_P-A(P),R_Q-A(Q))`. Index-one omissions are
retained throughout because `delta=f n` need not vanish when `e=1`.

The numerical example is only an integer ledger: positive contributions
`(8,12)`, negative contributions `(2,3)`, and polar totals `(9,12)` satisfy
the displayed equations for widths `(11,15)` and axes `(3,3)`. The U and V
charts verify the asserted valuation and volume orders, but do not realize
polynomial outputs or one common normalizer. It therefore refutes only an
arithmetic squeeze from these identities. It is not a hostile actual
Keller source or counterexample to JC2. This is consistent with the
closest reviewed polynomial support control, which has capacity eight
but a critical point and no Keller mate.

All decisive steps use the original two-dimensional polynomial source,
its full Jacobian identity, and the same finite normalizer. No
dimension-free inversion claim follows. Remaining source-global gaps are
the construction or exclusion of the negative-`t` primes and compatible
polar totals, as well as other boundary sectors; row 8c remains open.
