# CR1 creative round: synthesis of five new mechanisms

Coordinator synthesis, 23 September 2026. Packets `cr1-*/` were written on base `beb26c00` and
committed in `c886abb1`. Every claim below is AUTHOR-PROOF and has not been reviewed. The
controls are EXACT-COMPUTATION-SCOPED where stated. This file promotes nothing. It records
verdicts, route-ledger entries and follow-ups.

## Verdicts, one line each

| Mechanism | Verdict | Exact reason | Blocker bitten |
|---|---|---|---|
| Hodge/IH purity | NO-GO (proved) | Every MHS and IH invariant of (U,V_0) depends only on (S,rho), never on the retained set R. The fold W=(z^3+wz,w) realises the same Hodge data as a would-be Keller datum. The only content that is not a count is q=p_g=0 of the compactified cover, and Q-acyclicity of the retained filling already implies it (RT1). | none |
| Valuative-tree Jacobian | TRACTION (conditional, partial) | (V) a(D)=o_D a(D') is QUOTED-CHECKED (Favre-Jonsson 2011, (5.2)). (T) twig a=(3,2,-1,-4,-15) gives e_M=3. New fact (O): in the smallest AM-stuck slice, o_N=1 and a(N')=-15 for every z, so N lies over no a=-5 divisor. The node-wise (V) alone is a proved NO-GO (NG): it restates JF=const, the graded C x C^* control satisfies it, and it is dimension-free. | row 8c (b) AM-stuck (deg_u P>=3, p_N=38), only through a missing global forcing statement |
| Pushforward-connection Fuchs | NO-GO (proved) | Ebar=pibar_*O_Ybar is the Deligne canonical extension and depends only on (branch curve, rho) (N1). The Fuchs relation (F1) is (RH_w) symbol for symbol. (F2) is chi(O_Ytilde)=1, which reduces to (B) through global-inequality Thm 3.1. Z-twisted lattices collapse to Thm 3.1(e) (N4). The pi_m and fold C x C^* controls pass. | none |
| Frobenius point counts | NO-GO (proved) | The family (*) of counts over all q is equivalent to the virtual class [H_c(Y\Z)]=[Q_l(-2)[-4]]. That class holds for every rational-homology-plane source. It never involves Z, rho or the dimension (the 3D control passes). The only residue, the weight-1 identity (W1), belongs to the Hodge route, which is also a NO-GO. | none |
| Symplectic SH of covering | NO-GO (proved) for the SH channel; Prop D UNDECIDED | SC(U~)=SC(U;L_rho) holds for every finite etale cover (N1). SH(X)=0 reduces all source Floer data to H^*(X) (N2). The 3D control satisfies every dimension-free hypothesis (N3). The RK G1 curve-complement control passes (N4). Prop D (lifted-deformation acyclicity) is CONDITIONAL on a BSV-type partial-compactification theorem and on plane counts tangent to cuspidal S. Neither exists, and the question cannot be posed on any RED leaf. | none |

Round result: four proved no-gos and one partial lead. No RED cell is excluded.

## Common lesson (admission rule for the next creative round)

Four of the five mechanisms are functions of (S_F, rho), or of (S_F, rho, Z-selection) through
numerical invariants alone. Each is therefore blind to the retained/missing selection R (F4/F5).
The fold W and the C x C^* maps (pi_m, (x^2,y/x), (y^2-x^3,x)) realise the same data as a
would-be Keller datum. Before an Astra agent is launched on a new mechanism, the proposal must
name its input that sees R or the global source X=A^2. Candidates are F5 filling, (B), Stein or
L-space filling rigidity (the R5(ii) channel), Lemma P (u^-1 not regular) and UFD/units of
O(Y\Z). The proposal must also say at which line the fold and C x C^* controls fail. If it cannot
name that line, the mechanism is inadmissible. The dimension test of
`docs/control-normalization.md` is necessary but not sufficient: Hodge, Fuchs, Frobenius and SH
all fail it and are also R-blind.

## Per-mechanism follow-ups

1. Hodge/IH purity: retired, with no follow-up on this route. The Hodge objects that see R are
   the MHS of the retained filling Xo. For a Keller datum these equal H^*(A^2), so they amount
   to F5 itself. Reuse fold control (C1) (`cr1-hodge-ih-purity/fold_check.py`) as the standard
   hostile control for any R-blind proposal.
2. Valuative-tree Jacobian: this is the single live follow-up of the round. Task (Astra Low,
   author): decide whether Lemma P, the (N)-leaf twig of bb4 AM1 and the bb2 structure lemma
   force F_* v_N to be the target central (2,3)-node valuation (a=-5, o_N=3). If they do, (O)
   gives a contradiction: 3 | p_N fails for p_N=38 and for every p_N=6+7z1+4z2+z3 not divisible
   by 3, so the smallest AM-stuck slice is excluded. If they do not, return the realising
   placement of N. Hostile control: the graded pair P0=u^2, Q0=u^3+lam f/u on C x C^*
   (`cr1-valuative-tree-jacobian/check_node.log`) has every N-datum of s.3. Any forcing argument
   must therefore use Lemma P at an explicit line, because this control fails only there. First
   checkpoint: find the line where the (N)-leaf structure lemma places N relative to
   F^-1(central node), or show that no such line exists. In parallel, a fresh Astra Low
   reviewer should review s.3 (O) (steps 1-3, v(R)=23, norm value -34, gcd=1), since the
   consumer depends on it.
3. Pushforward-connection Fuchs: retired. The only X-sensitive object is C[x,y] as a
   D-module over C[u,v], which is the connection lane retired on 22 September. No task. If a
   proposal ever uses the input "O(Y\Z) is a UFD with units C^*", its cheapest falsifier is the
   N5 controls pi_m and fold, which differ from a Keller datum exactly there.
4. Frobenius point counts: retired, with no follow-up. The (W1) residue is transferred to item 1
   and closed there.
5. Symplectic SH: the channel is retired. Prop D stays OPEN, has no computable target and gets
   no task. The live Floer-side remnant is 4D filling rigidity of the contact boundary at
   infinity. That is the existing R5(ii) channel (C_20260923_R5_TWO_SINGULAR_LSPACE_EXCLUSION),
   not a new mechanism.

## Route-ledger entries added

`docs/route-ledger.md` gains five entries before the rule from 23 September:
Hodge/IH purity, pushforward-connection Fuchs/Chern, Frobenius point counts, SH of the covering
(beyond Prop D), and the node-wise valuative Jacobian identity alone. Each is recorded as
AUTHOR-PROOF and not reviewed. The (O) statement and its conditional exclusion are not ledger
items. They stay in the PLAN queue through follow-up 2.
