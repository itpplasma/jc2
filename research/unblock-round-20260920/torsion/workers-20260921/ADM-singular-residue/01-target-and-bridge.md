# ADM-singular-residue: target and first unsupported bridge

22 September 2026. Fable/Claude worker (Opus 5). Live `main` at start:
`712cac157cef9397eb4439c141eb3b1bd7db293c`. PLAN item P2-SQ, Fable half:
exact admission statements for the singular-normalizer and higher-residue
complements. No EN/T123 end computation is attempted here. AUTHOR level
throughout; no authoritative status is changed.

## EXACT TARGET

Let `F=(P,Q):X=A^2_C -> T=A^2_C` be a polynomial Keller map with field degree
`mu>1`, `pi:Y->T` its finite normalization, `X=Y\M`, `M=M_1 u ... u M_k` the
missing primes, `D=pi(M)=C_1 u ... u C_l` the COMPLETE reduced nonproper
divisor (all components, not one of them), `i(j)` the component with
`pi(M_j)=C_{i(j)}`. For each `j`: `alpha_j>=1` is the ramification index of
`v_{M_j}` over the DVR `O_{T,C_{i(j)}}`; `f_j=[C(M_j):C(C_{i(j)})]>=1` is the
residue degree; `Y_j:=X u M_j`. Original coordinates and rings throughout;
no genericity, no cap, no filling slope.

Target (an admission theorem, i.e. a list of necessary conditions with
proofs, plus the exact sectors they leave open):

(T1) Residue degree. Characterize, for every `j`, when `f_j>=2` can occur:
     which branches of `C_{i(j)}` carry the finite ramification of the
     polynomial map `h_j:M_j=A^1 -> C_{i(j)}^nu=A^1` of degree `f_j`, what
     the local index data force at those points, and which `(alpha_j,
     branch type, f)` are admissible at a smooth point of `Y`.
(T2) Singular `Y_j`. Characterize exactly, in the chart data `(q,n,beta)`
     of BGV Theorem 11.2 / R1 Part A, when `Y_j` is singular, the order,
     type and position of the (unique) cyclic quotient point, and the
     arithmetic it forces on `alpha_j`, on the pole orders of all
     polynomial coordinates, and on the branch of `C_{i(j)}` under it.
(T3) Several primes. State the per-prime admission and the global ledger for
     reducible `D`, and identify the sectors in which the reviewed H_B gate
     already forces `f_j=1` or `k=1`.
(T4) Falsification. Exhibit explicit non-Keller finite maps (only Jacobian
     constancy violated) on which each necessary condition fails, so that
     the Keller input of every condition is located.
(T5) Output the exact RED admission list with the smallest numerical
     instances not excluded by the reviewed closures plus (T1)--(T3).

Consumers: P0-CV coverage (final assembly), P2-SQ itself, and the H_A/H_B
frontier nodes (`C_20260921_HB_RESIDUE_BRANCH_GATE`,
`C_20260921_SOURCE_MERIDIONAL_INDEX_IDENTITY`). The statement that would
become unnecessary if (T1)--(T3) close a sector: the corresponding line of
the residual list in PLAN section 2 ("residue degree >1, singular Y,
multiple primes").

## FIRST UNSUPPORTED BRIDGE

Everything reviewed so far about these complements is one of:

* `f_j=1` and `Y` smooth along `M_j` when `C_{i(j)}` is immersed
  (C/291--292, C/299: local model (K));
* the local identity `r_z=(m-1)j_z-(f_z-1)-B_z`, `B_z>=0`, and the global
  `mu-1=(I+1)J+k-B` for IRREDUCIBLE `D` (H_B gate, reviewed);
* BGV 11.2(6),(7), 11.4, 11.8 quoted at theorem level (dossier), i.e.
  `|Sing(Y_j)|<=1`, cyclic quotient of order dividing `q(Sigma)`;
* the chart normal form A.1--A.5 for SMOOTH `Y_j` (reviewed PASS-WITH-SCOPE).

The first bridge not covered by any of these is:

    (B1) the chart normal form of `Y_j` WITHOUT smoothness, i.e. the exact
         translation of BGV's `s<q` lines and stabiliser `G_i` into the
         data `(q,n,beta)`, and the Keller arithmetic it forces on the
         quotient order.

The second, independent, bridge is:

    (B2) what the constant Jacobian forces LOCALLY at a point `z in M_j`
         where `h_j` ramifies (`f_z>=2`) or where `Y` is singular, beyond
         the finite-action inequality `B_z>=0`.

Both are attacked directly below (02-result.md, Sections 3 and 4). No
universal statement ("`f_j=1` always", "`Y` always smooth") is proposed:
the falsification phase (Section 5) shows non-Keller finite maps with
`f=2` over a smooth curve and with an `A_1` point of `Y` over a smooth
curve, so any such universal statement must use the Keller hypothesis in an
essential, non-local way, and the reviewed local inputs alone cannot give it.

## Falsification plan (executed; results in 02-result.md Section 5)

1. Build explicit non-Keller `F` with one missing prime and residue degree
   two over a smooth curve (control A); with singular `Y` over a smooth
   curve (B); with singular `Y` satisfying every Keller-derived arithmetic
   condition (C); with `g=alpha` (D). Verify each from scratch: nonproper
   set, chart pullback, index, residue degree, `mu`, Jacobian.
2. Test the smooth-point local recursion (B2) on the smallest branch types
   and indices, both by hand (`alpha=2,3`) and by an exact Groebner oracle
   (`alpha<=5`), and exhibit explicit realizing germs for every positive
   case used later.
3. Check that the chart arithmetic (`g`, primitivity, faithfulness, the
   invariant-monomial bound) is consistent on a table including
   non-primitive data.

## Imports (evidence level as recorded in the repository)

| Import | Where | Level |
|---|---|---|
| Lemma 11.1, Thm 11.2 (1)--(3),(5)--(7),(9), Cor 11.4, Cor 11.8, Crit 10.7, Thm 7.3, Thm 2.4(2),(3) | `research/literature/bgv-2026-endomorphisms-dossier.md`; Thm 11.2 and its proof pp. 52--54 re-read in the PDF by this worker | QUOTED (dossier), unregistered |
| Local model (K), residue degree one over immersed components, all-immersed smoothness | C/291, C/292, C/299 | INDEPENDENT-PASS (scoped) |
| Local orbit identity (L)/(D), global `mu-1=sum_i(e_i+I_iJ_i)-sum L` for reducible `D` | `review-source-index-663c97d4` | INDEPENDENT-PASS-WITH-SCOPE |
| `mu-1=(I+1)J+k-B`, pointwise gate (P), boundary `k=1,f=1` | `hb-universal-87a96fd9-astra/proof.md`, `review-hb-residue-c4eafdcd` | INDEPENDENT-PASS-WITH-SCOPE (irreducible `D`) |
| Chart normal form A.1--A.5 (smooth `Y_j`) | `R1-embedding-E-in-Y/02-result.md`, its review | PASS-WITH-SCOPE |
| `e>=2` for irreducible complete `D` (BP21-01) | PLAN.md / `BP21-ea118a91` | reviewed, irreducible only |
| Theorem QS (`1<n<e`, `gcd(n,e)=1`, `q=-e mod n`) | `docs/ramification-controls-normalization-singularities.md` | AUTHOR (not in graph) |
| Orevkov 1987 (`mu` not 2,3), Domrina 2000 (`mu` not 4), Chau 1999 Thm 1.1 / Chau 2003 Cor 3 (nonproper set not simply connected) | `docs/literature-statements.yaml` AUDIT-OREV87-T11, AUDIT-DOM00-T1, AUDIT-CHAU99-VIT-T11; route ledger | QUOTED-CHECKED |
