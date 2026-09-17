# R16-C0 contradiction and falsifier registry

2026-09-17. Checkpoint 7.

Records F01-F36 from checkpoint 6 `ac3fb702850ee72de56b0bdd9f344ddfc7868883` remain operative exactly as published there. They are incorporated by reference and are not relabeled. New records below are additive. A rational/formal control is never a JC2 counterexample.

| ID | Label | Exact control or rejected inference |
|---|---|---|
| F37 | INVALID | Rejected inference: choosing a different strictly positive weight can bypass ordinary degree nondivisibility. U5 plus passed U3 PW proves that any successful positive-weight target power cancellation already occurs at ordinary total weight with the same exponent and coefficient. |
| F38 | NEGATIVE-CONTROL | U5's `H=x^2 y^3`, `P=H^2+x`, `Q=H^3+(3/2)Hx` has coherent nondivisible common powers on the entire positive fan but nonconstant Jacobian `(9/2)x^3y^2`. Positive-fan common-root data alone are not a Keller proof or counterexample. |
| F39 | NEGATIVE-CONTROL | `C=x(1+xy)`, `Z=y/(1+xy)` has exact rational bracket one and yields full formal/rational nondivisible completions, but `Z` has a genuine finite pole. All-order algebraic primitives do not imply membership in `C[x,y]`. |
| F40 | INVALID | Rejected inference: the polynomial boundary root `H_+` glued from all positive faces is a polynomial coordinate. U5 uses it only as a boundary root in the exact defect identity; no root extraction or source-coordinate replacement is licensed. |
| F41 | INVALID | Rejected inference: the guarded `(1,b)` shear provides a source-changing invariant for arbitrary nonlinear source moves. Its ordinary-degree decrease is proved only for the classified unequal nonmonomial positive face. |
| F42 | OPEN | The rectangular no-solution equation RNS retains every mixed bracket and literal rectangular coefficient. Neither fan geometry, first radial exactness, U2 one-unsaturated-row results, nor finite coefficient checks currently exclude all its solutions. |
| F43 | NEGATIVE-CONTROL | In the marked `(2,3)` analysis, the rational Poisson gamma-zero control admits a repeated leading root but fails the surface divisibility lattice. Square-freeness uses the actual polynomial surface hypotheses and `gamma!=0`, not the local symplectic equation alone. |
| F44 | INVALID | Rejected inference: the new square-free `deg T>=3` maximal-(2,3) exclusion closes the original `B_2` producer. The two-root Chebyshev stratum remains, as do other maximal weights and composite residual regimes. |
| F45 | DUPLICATE | Main `1e72d05626576b0cdf9a91815dee31803e9c803c` changes only controller ownership/status text for a bounded cubic audit. It is a material provenance update, not new JC2 mathematics or an evidence promotion. |

## New decisive equations retained in checkpoint 7

### Positive move equivalence

For a non-affine plane Keller pair, if

`in_omega(Q)=c in_omega(P)^m`, `omega>0`,

then passed U3 PW gives `deg(Q-cP^m)<deg Q`. Therefore ordinary leading degrees must satisfy `deg Q=m deg P` and

`in_total(Q)=c in_total(P)^m`.

Conversely, if `deg Q=m deg P`, vanishing of the top homogeneous Jacobian plus Euler gives the same ordinary power relation. Thus positive-weight navigation cannot evade ordinary degree divisibility.

### Rectangular full equation

After the independently checked guarded reductions, a minimal hypothetical nonautomorphism has

`P=H^r+U`, `Q=beta H^s+V`, `H=x^u y^v`,

with literal rectangular lower supports and

`H^(r-1) J(H,rV-beta s H^(s-r)U)+J(U,V)=kappa`.

The `J(U,V)` term is essential and cannot be dropped or replaced by a linear bracket equation.

### Marked square-free `(2,3)` equation

The exact coefficient comparison gives

`R c1=3(b^2-gamma)/8`,
`g3=(b^3-3 gamma b)/16+R^2 K`,
`g3'=kappa R/2`.

A repeated root of `R` of multiplicity `m>=2` would force `ord g3'>=2m-1`, contradicting `ord g3'=m`. Hence `R` is square-free. Counting the zeros of `D^2-1`, `D=-8g3`, leaves only two simple marked preimages, so square-free `T` must have degree at most two.

## Execution scope

Checkpoint 7 independently executed 41 exact SymPy assertions: 30 U5 unequal-root certificate identities, five concrete RNS bilinear identities, the marked polynomial syzygy, and five repeated-root valuation calibrations. All passed. The producer-reported U5 636-assertion and marked-ramification 601-assertion suites were read as evidence but not replayed wholesale. No repository-wide gate or formal build was run.

OPEN