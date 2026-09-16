# R11 Gordian-knot continuation — working packet

Date: 2026-09-16
Branch: `worker/r11-gordian-knot-universal-20260916-sol-1052`
Current main SHA at chunk start: `4e547206fa4cb54efb3dbe521851959da1bd8575`

**FOLLOW THROUGH**

## TERMINAL CLAIM

For every `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, prove unrestricted JC2 with four polynomial inverse identities. In the canonical corner assembly it is enough to close universal H9 positive-contact full-source exclusion and universal H10 all-strata source nonmembership without weakening literal/nonreduced/source-mark data.

## ESTABLISHED INPUTS AT THIS CHUNK

1. `main` still classifies H9/H10 as the two open paper arrows. It records the R11 Lie/key package and explicitly kills fixed-`V` degree descent and the naive leading-key inequality.
2. The R12-01 worker supplies an AUTHOR proof of an integral stable-order theorem: a finite algebra/order carrying a full `d/dq` connection cannot retain monic-supported ramification; Fitting ideals remain stable over nonreduced coefficient rings. It does **not** construct the missing stable lattice/order from H9/H10.
3. The R12-05 hostile review gives an independent-review PASS (freeze pending) for the Sol theorem excluding any **global rational** terminal negative Euler eigenfunction. Its clean proof is the same-fibre pole/unit mismatch for `R0^q` over `psi`, after generic target translation and closedness of `C(Q0^m/P0^n)` in `C(x,y)`.
4. R12-04 has identified the sharp globalization boundary: the unique formal terminal eigenfunction is expected/algebraically forced to be finite algebraic over `L=C(x,y)`, but algebraic need not mean rational. Its rational-mate controls show that polynomial Euler field/key data alone do not force rational descent.

## NEW SYNTHESIS

Let `dP,dQ` be the polynomial Keller frame and `V=m P0 dP+n Q0 dQ`. If a terminal H9 contact produces the unique normalized formal eigenfunction `Yhat` with `V(Yhat)=-(H/D)Yhat`, the Sol theorem kills it as soon as `Yhat in L`.

A stronger possible bridge is to work in the finite algebraic field `E=L(Yhat)`. Every base derivation extends uniquely to `E` in characteristic zero, and

`[V,dP]=-m dP`, `[V,dQ]=-n dQ`

forces all mixed derivatives `dP^a dQ^b(Yhat)` to be Euler eigenvectors of weights `-H/D-am-bn`. If one can construct **one finite full-rank `C[x,y]` order/lattice in `E` stable under both extended `dP,dQ`**, then its Fitting/discriminant ideals are stable under the full polynomial frame. Because `dP,dQ` span `Der_C C[x,y]`, any nonzero branch ideal stable under both is stable under `partial_x,partial_y` and hence is the unit ideal. The normalization would then be finite etale over `A^2`; connected finite etale covers of `A^2_C` are trivial, forcing `E=L`, hence the forbidden rational eigenfunction.

This is a potential one-theorem explanation of the Euler/key, stable-lattice/different and H10 source phenomena: H10 may be precisely the obstruction to constructing the bi-derivation-stable order.

## FIRST GAP

Prove, from the **complete** H9/H10 marked source equations or from terminal formal uniqueness plus polynomial descent, that the algebraic eigenfunction extension admits a finite full-rank order/lattice stable under both `dP` and `dQ` (or a faithful equivalent). Mere algebraicity and `V`-stability are insufficient: ramified algebraic extensions such as `C(t)(sqrt(t))` show that a derivation may acquire poles on normalization.

## FALSIFIERS

- R12-04 rational-mate controls: polynomial `V`, polynomial key and algebraic normalized eigenfunction can coexist without rational descent when full polynomial Keller hypotheses fail.
- Ramified differential extension `C(t) subset C(s), s^2=t`: `d/dt` extends but does not preserve `C[s]`.
- Any construction using only `V` rather than the full frame must survive these controls.
- Nonreduced source fibres and the `(lambda^2)` calibration must remain literal.

## FORBIDDEN INFERENCES

No formal-series => rational step; no integrality => derivation-stability step; no generic-rank => all-strata step; no projection before incidence; no fixed-`V` iteration descent; no use of a finite/contact algebra as if it were the generic-P normalization.

## PRIMARY ROUTE

**Bi-derivation algebraization / branch-ideal rigidity.** Derive the algebraic equation and the differential system for `Yhat`; determine the exact pole divisors of `dP(Yhat),dQ(Yhat)` in the finite extension. Try to show the full marked source/H10 moment conditions cancel those poles, producing a finite order stable under both frame derivations. Then apply differential Fitting rigidity and triviality of finite etale covers of `A^2`.

## FALLBACK A

Identify the final H10 `I_1` source moment with the trace/residue of the pole part of the extended `dP,dQ` connection on `E/L`. Prove compatibility iff the branch/different divisor vanishes; combine with the Sol rational-eigenfunction exclusion.

## FALLBACK B

If the bi-derivation order cannot be forced, derive the strongest possible one-derivation theorem on the generic `P` fibre and attempt a place-preserving different/local-length identification. If a proposed bridge is false, preserve the counterexample and pivot immediately.

## NEXT EXECUTABLE MATHEMATICAL TARGET

Derive, without computation, the exact finite algebraic model of the normalized terminal eigenfunction and the formulas for the logarithmic derivatives `dP(Y)/Y`, `dQ(Y)/Y`. Express their polar divisors through the constant-field minimal polynomial `M(zeta,F)` and Kummer equation `Y^D0=F r^-H0`. Determine whether the trace of these pole parts is exactly a logarithmic discriminant derivative and whether the H10 final moment can be identified with it. Commit either the theorem or the first precise obstruction before proceeding.
