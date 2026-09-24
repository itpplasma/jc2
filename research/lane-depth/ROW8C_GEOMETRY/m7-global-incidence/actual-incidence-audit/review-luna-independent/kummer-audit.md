# Supplemental independent review: Kummer control

**Verdict: PASS WITH SCOPE** for the formal finite-cover model. I reviewed the current `result.md`, SHA-256 `65324ee5fd32e5014bc2481264f85788e6078d603b387bba94a7a21d744ecf1b`.

## Degree-nine cover and marked divisors

The divisors `G0=0` and `G1=0` are distinct irreducible divisors. Their valuation vectors make `[G0]` and `[G1]` independent in `K*/K*^3`, where `K=C(w,z)`, so the Kummer extension has degree nine. Along `G0`, the residue of `G1` is `(3/4)w(w-1)` and has a simple zero (for example over `w=0`); hence it is not a cube in `C(G0)`. The symmetric statement holds along `G1`. At the generic point of each divisor, the corresponding root gives ramification index three and the other root gives residue degree three. Thus there is exactly one prime `M_i` over each `G_i`, with `div_Z(g_i∘π)=3M_i`.

On either `B_±`, the restricted radicands are the displayed degree-five polynomials `h_i`. Their resultant is `981/1024 != 0`, so the zero supports are disjoint; degree five ensures each class has a valuation nonzero modulo three. Thus the restricted classes are independent and each inverse image is one degree-nine prime `B'_±`. At `t=0,1`, both radicands are units, giving nine distinct points in each fiber and the table's per-point multiplicities.

## Incidence and complete cubic ledger

The four rows are consistent with `P-x_*=t(t-1)`: at every point `s_b=1`, and each prime has nine contacts on `C_λ` plus nine on `V_λ`, for total degree 18. The matching root-of-unity component and the same-point branch are unique at each lift. The separate point with the same `(u,v,P,Q)` over the other `w` value does not change that incidence.

The no-exceptional-correction argument is valid at the marked-cubic intersections. Exact checks give `disc(h0)=3265625/6561` and `disc(h1)=24747585869/26873856`, so the five roots of each are simple; the resultant keeps the two root sets disjoint. The base cubic singular points are avoided, and `h0(1/2)=509/864`, `h1(1/2)=347/864` exclude the double-cover branch there. Locally at each `B'_± ∩ M_i`, `G_i=0` is smooth, the other radicand is a unit, and the Kummer cover is smooth; simple zeros give transverse intersections with `M_i`. Thus no exceptional residual is omitted. Since the pullback divisor is `3M_i`, the degree-45 zero divisor on `B'_±` gives `I_iB'=15` and `T_iB'=0`.

For `n=1`, `δ=9`, and `d_i=5`, the ledger is `45=3·15+0` and the cap is `5δ−3I=0`. With formal `x=u,y=v`, `a_B'=0`, so `C(P)=4` meets the stated positive-sector inequality. These are internally consistent formal data, not an original-plane Keller source or counterexample.

## Provenance note

The current result digest above differs from `freeze.json`'s `result.md` digest (`e9055172…`); the recorded `candidate.patch` digest still matches. This review is pinned to the exact current result digest stated at the top. I made no changes to the result or freeze files.
