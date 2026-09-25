# Independent audit: simple-root source germ

**VERDICT: PASS WITH SCOPE.** The actual-source allocation is valid conditional on the stated m=7 carrier and common smooth resolution. The differential lift is valid for meromorphic surface germs. Neither establishes an actual m=7 source, a residual upper bound, or JC2.

## Simple-root allocation

At the lift of `b`, take a local equation `u=0` for `Bhat`. Since `h_i=H_i|_{Bhat}` has order one, its class modulo `u` is a parameter. Thus `u,H_i` are regular parameters: `H_i=0` is one smooth reduced component, transverse to `Bhat`, with local intersection 1. The complete divisor ledger assigns coefficient-times-intersection contributions that are positive integers; its marked component contributes `3 I_b`, so it cannot meet `b`. The sole remaining contribution gives `tau_iB,b=1`, including when that component is exceptional. Finally, `H_1-H_0=c(P-x_*)` and `Delta_B(b) != 0`, so if `h_i(b)=0`, then `h_(1-i)(b) != 0`.

These claims are at [result.md lines 23–39](/home/ert/proj/jc2/research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/simple-root-source-germ/result.md:23). The complete ledger already records all divisor components and their local intersections in the pinned source-bound result [lines 79–95](/home/ert/proj/jc2/research/coord-20260924/queue/normalizer-divisors/m7-source-bound/result.md:79). So this is a useful root-by-root allocation, but it adds no numerical capacity beyond that ledger; the packet also says so at [lines 36–44](/home/ert/proj/jc2/research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/simple-root-source-germ/result.md:36).

The order formula `1=e_b(q_B) ord_z(g_i(p,q))` is valid for the finite map of normalized curves. Both positive integer factors must be 1; this gives an immersed target branch and a smooth cubic transverse to it. It does not exclude other branches of `Gamma_3` at the same target point.

## Meromorphic lift

The wedge signs and orders are correct:

```text
dP wedge dQ = rho u^(rho-1)(Aq' - Cp') du wedge dv,
dx wedge dy = rho u^(rho-1)W'(v) du wedge dv.
```

For the second identity, `dx=-r u^(-r-1)du` and the `dv`-term of `dy` is `-(rho/r)u^(r+rho)W'(v)dv`, so their product has the displayed positive sign. The `F'(u)du` term contributes zero. Because `(p'(0),q'(0)) != (0,0)`, constants `A,C` can be chosen with `W'(0)=Aq'(0)-Cp'(0) != 0`; after shrinking, `W'` is a unit. The exact normal order is therefore `rho-1`, and the coordinate Jacobian is 1 wherever `u != 0`.

For `a<rho`, `F=u^(r+a)` is meromorphic even when `r+a<0`, and `xy=u^a-(rho/r)u^rho W(v)` has valuation `a`. For `a=rho`, `F=c0 u^(r+rho)` gives `xy=u^rho(c0-(rho/r)W(v))`; choosing `c0 != (rho/r)W(0)` makes the parenthetical factor a unit. Both cubic restrictions are preserved exactly because `P|_B=p` and `Q|_B=q`. There is no further condition on `F` or `W` beyond the stated choice and shrinking.

The finite-map assertion at [lines 91–100](/home/ert/proj/jc2/research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/simple-root-source-germ/result.md:91) is valid when read as a degree-`rho` finite map of smooth **surface** germs: the target coordinate change has determinant `W'(0) != 0`, and `(u,v) -> (u^rho,v)` is finite of degree `rho`. Its boundary maps isomorphically to the smooth curve germ `(p(v),q(v))`, with normal order `rho`. If “onto the smooth image branch” means onto that curve, the phrase should be sharpened; a surface map cannot be finite onto a curve. This wording does not affect the construction.

The rational chart control checks separately: `P=x^2 y`, `Q=1/x` has `J_(x,y)(P,Q)=1`, while `Q` is not in `C[x,y]`, so it demonstrates failure of polynomial descent only.

## Freeze check

The manifest has 23 input hashes, not 17. All 23 current worktree files match their declared digests; the result and candidate patch also match their output digests. At the pinned base commit, 21 inputs match; `poles-versus-zeros/result.md` and `retained-contribution/result.md` are absent there, though their current bytes match the manifest hashes. Thus their content is hash-pinned, but not present in the stated base.

## Next test

Derive, for the original polynomial source, a bound on the complete divisor of its first nonzero transverse source Wronskian, including singular, exceptional, and infinity contributions, and test whether that bound controls the off-line residual.
