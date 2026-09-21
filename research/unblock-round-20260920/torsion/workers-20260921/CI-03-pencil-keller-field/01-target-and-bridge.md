# CI-03 pencil / Keller-field worker: exact target and first unsupported bridge

Fable/Claude worker (Opus 5), 21 September 2026. Queue item Q5, contract
CI-03 of `research/big-picture-20260921/BP23-2cfa527e/CI-ideas.md`.
Live SHA at start `f722792290bc7e65c05bffe755ed9c5e4664a112`; refreshed to
`5e1c0e50ea10772e41d52c1fd497a93292d93a7b` (PLAN now lists this worker; no
mathematical dependency changed). AUTHOR/EVIDENCE level only; no promotion.

## Source passport

`R=C[P,Q] subset S=C[x,y]`, `P_x Q_y - P_y Q_x = kappa in C*`,
`mu=[C(x,y):C(P,Q)]`. `F=(P,Q):A2 -> A2`. `D=A_F` is the complete
nonproper set (Jelonek), a reduced affine curve when `mu>1`
(`research/final-assembly-20260921/05-keller-to-divisor-interface.md`,
Lemmas 1--2; an elementary Hartogs argument in 02-result.md shows `D` has no
isolated points). Target coordinates `(u,v)=(P,Q)`. Horizontal line
`L_c={v=c}`, fibre `G_c=Q^{-1}(c)=F^{-1}(L_c)`. Keller field
`V=Q_y d/dx - Q_x d/dy`: `V(Q)=0`, `V(P)=kappa`, `V` has no zero on `A2`
because `dQ` has none. Pencil `Q_lambda=Q+lambda P`: `(P,Q_lambda)` is again
Keller with the same `kappa`; its nonproper set is the shear image of `D`.

Verified before use (elementary, reproduced in 02-result.md): every fibre
`G_c` is a smooth affine curve (`dQ != 0`); `P|_{G_c}` is unramified
(`dP(V)=kappa`); `F` restricted to `F^{-1}(A2 \ D)` is a finite etale
covering of degree `mu` (proper local homeomorphism); `D={y : #F^{-1}(y)<mu}`.

## EXACT TARGET

For every polynomial Keller pair `(P,Q)` with `mu>1` (the special-infinity
profile, complete irreducible `D` of type `(m'r,m's)`, `m'>=2`, is a
sub-case and is not needed for the statements below), describe exactly which
constraint the Keller field `V` on the fibres of the pencil `Q_lambda`
imposes on (i) the topology of a regular fibre (genus, places at infinity,
pole/zero orders of `V`), (ii) the atypical fibres and the monodromy of
`Q_lambda` on finite and infinity vanishing cycles, and either

* prove a universal statement that forces `mu=1`, or
* isolate the exact first obstruction with an exact control, and express
  the total information of the mechanism as a formula whose consumer is a
  named reviewed node.

Consumer if positive: CI (special infinity), AT (plane-specific coframe),
the `H_B` frontier node `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER`.
Statement that would become unnecessary if the positive version succeeded:
the entire universal source-realization residual of Lane C.

## FIRST UNSUPPORTED BRIDGE

The intuitive argument is: "the flow of `V` translates the `P`-coordinate on
each fibre, so vanishing cycles at infinity must be flow-invariant, which
forces a fibration at infinity, hence `mu=1`". Its first unsupported arrow
is

    (B0)  the flow of V on G_c is (partially) defined in a way that acts
          on H_1(G_c) or on the vanishing cycles of Q at an atypical value.

This is exactly what CI-03 warns about: algebraic existence of `V` does not
make its flow complete. Everything after (B0) depends on it.

## Falsification plan (executed; see 02-result.md and receipt.txt)

1. Prove the completeness criterion for the flow of `V` on `G_c` exactly
   (Theorem 1(d)): it is complete iff `L_c` misses `D`, which never happens
   for `mu>1`. This kills (B0): the flow is never a map of `G_c`, and the
   `P`-translation structure is the pullback of `dv` on the line, all of
   whose periods vanish.
2. Derive the exact fibrewise identity between genus, places at infinity
   and the pole/zero divisor of `V` (Theorem 1(a)--(c)), and check it
   exactly on: a Keller automorphism; the whole-plane non-Keller controls
   `W_a=(y,x^{a+1}y+x)`; the R1-embedding non-Keller control `F_2`; the
   localized etale controls `L_a=(x^a,xy)` on `C* x C`; a genus-one fibre;
   fibres with several nonproper places and with `b>=2`.
3. Integrate the fibrewise identity over the pencil by Euler additivity and
   compare with the reviewed source-Euler identity C/31 (2)
   (`C_20260920_LOCAL_RETENTION_EULER`, INDEPENDENT-PASS-WITH-SCOPE).
4. Determine whether any fibrewise/pencil invariant depends on more than the
   covering representation, the escaping-sheet sets and the braid monodromy
   of `D` (Proposition 3).

## Pinned inputs (blob ids at `5e1c0e50`)

    docs/agent/worker-preamble.md                                   7884479f
    docs/target.md                                                  de4fa08a
    PLAN.md                                                         7c8a7c27
    research/big-picture-20260921/BP23-2cfa527e/CI-ideas.md         49cfa025
    research/big-picture-20260921/BP23-2cfa527e/literature.md       e531a104
    research/frontier-global-20260920/C/31-local-retention-and-source-euler.md   63a86c53
    research/frontier-global-20260920/C/62-luna-review-local-source-euler.md     6b3b13e6
    research/frontier-global-20260920/C/67-luna-review-cusp-retention-repair.md  621bb887
    research/final-assembly-20260921/05-keller-to-divisor-interface.md           67a138f1
    research/unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md  573706a2
    research/frontier-prompts-20260921/INFINITY-CORE/hb-universal-87a96fd9-astra/{README,proof}.md  7ded4801 / 625c2d0c
    docs/literature-statements.yaml (CHAU99-THMC, CHAU99-T46, HALE84, PAR95-T14)  91c6eb73

Literature used only at the level recorded in the registry: CHAU99-THMC and
CHAU99-T46 (QUOTED-CHECKED) for consistency checks; HALE84 (secondary) only
for the "iff" direction of the atypical-value remark, flagged as such. The
finite-bifurcation-set fibration theorem for polynomial maps `A2 -> C`
(Thom/Varchenko/Verdier) is used as classical in Theorem 2's pencil
derivation and is not in the registry; the reviewed C/31 stratified proof
does not need it, and Theorem 2 is equivalent to C/31 (2).
