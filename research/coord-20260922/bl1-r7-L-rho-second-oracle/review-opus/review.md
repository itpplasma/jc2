# Review: bb8-r7-L-rho-second-oracle (fresh independent reviewer, not the author)

| Card | |
|---|---|
| Verdict | **FAIL.** First bad bridge: step (i), the "independent ZvK presentation" G=<x0,x1,x3 \| [x0,x1],[x1,x3],x0x3x0=x3x0x3> (`zvk_L.log`). It is not pi_1(C^2-(C u D_L)). |
| Decisive evidence | Low-index subgroup counts (conjugacy classes, index 1..5) are an isomorphism invariant. Author's G: [1,3,5,**9**,7]. True group, by three routes: bb6 `L_c1.g` [1,3,5,**11**,7]; my own numeric braid monodromy (no Sage) at a=1 and at the author's polynomial [1,3,5,11,7]; Sage on the author's polynomial after a generic shear [1,3,5,11,7]. |
| Consequence | Neither the mu=9 "exhaustive exclusion" nor the mu=10 partial run tells us anything about (L). bb7's (L) mu=9,10 GAP exclusions stay **single-oracle ECS**. mu>=11 stays OPEN. |
| Internal falsifier | In the author's G the D-meridian x1 is central, so K1 kills every rho with a,b nontrivial at every mu. That contradicts bb6 VL8, where two mu=6 (L) classes pass K1 with noncommuting a,b. The author's own gap (a) was this contradiction, left unreconciled. |
| Likely cause | The author used Sage's default vertical projection. That projection is non-generic here: f is even in y, and both mutual nodes lie on one vertical line. The same Sage run on a generic shear gives the correct group (`sage_shear.log`). The mechanism inside sirocco/Sage was not diagnosed. |
| Enumerator | `enum.py` is logically sound for the group it was given: the K3 prefilter supp(a)+supp(b)<=mu-1 is valid, and conjugating a to a normal form is legitimate. It reads K1 off the Tietze output as if those relators were local node pairs, and it omits the D-node pair. That is not legitimate for a general presentation. It is moot here because the group itself is wrong. |
| Dependencies | K0-K3, Lemma G, Theorem A, (B) and S6 come unchanged from VL8 and are unreviewed there. This review does not rely on them. |
| Controls | Vacuous, as the author says. The failure is computational, before any Keller input. |
| Status to record | REFUTED as a second oracle. (L) at mu=9,10 stays single-oracle ECS (bb7). |

## 1. What I reconstructed

The curve is correct. D_L = {y^2=x^3-3a^2x/4-a^3/4} is the implicit form of bb6's (t^2+a, t^3+3at/2).
The author's script uses f2 = y^2-x^3+3x/4-1/4. That is D at a=-1, a sign slip. It is harmless over C: the map
(x,y)->(l^2x,l^3y) fixes C and sends D_a to D_{a/l^2}, and l=i reaches a=-1. The author writes the
scaling as a->l*a, which is a typo. My oracle computed both a=1 and a=-1 and got identical invariants.

## 2. Independent oracle (different code path: numpy root tracking plus my own Artin action; no Sage, no sirocco)

`bm.py`/`drive.py` work in the vertical projection. f is monic in y, so plain affine Zariski-van Kampen
applies (no genericity is needed beyond having no vertical asymptotes). The script finds the discriminant points
exactly with sympy: {-1/2, -1/3, 0, 1} at a=1. It tracks the 4 roots numerically around a loop for each of these points, starting from the
base point 0.137-1.03i. Crossings in a rotated real order give the braid words, and the right Artin action
gives the relators g_i = g_i.beta. Loops are straight segments from below the real axis plus small circles, so
together they generate pi_1(C - Delta). Braid conventions (mirror, reversal) change the group at most by
complex conjugation, and the curve is real, so the isomorphism class is unaffected.
Control: the cuspidal cubic alone gives <g1,g2 | g2g1g2=g1g2g1> = B_3, with counts [1,1,2,3,2], the same as B_3 (`own_cmp.log`).

Results (`drive.log`, `own_cmp.log`, `cmp1.log`, `sage_shear.log`):

| presentation | H_1 | classes of index 1..5 | D-meridian noncentral in |
|---|---|---|---|
| author G (Sage, vertical) | Z^2 | 1,3,5,9,7 | 0 (x1 central by the relators) |
| own BM, a=1 | Z^2 | 1,3,5,11,7 | 2 of 27 classes |
| own BM, author's poly (a=-1) | Z^2 | 1,3,5,11,7 | 2 of 27 classes |
| bb6 L_c1.g (Sage, shear c1) | Z^2 | 1,3,5,11,7 | -- |
| Sage, author's poly after shear c1 | -- | 1,3,5,11,7 | -- |

At index 4 the counts are 9 and 11, so G is not isomorphic to the true group. The abelianization check in the
author's card (Z^2) cannot detect this.

## 3. Why the mu=9 "confirmation" is empty

In G, x1 (the D-meridian) is central. For transitive rho with b=rho(x1)!=1, b is semiregular and has no fixed
points. On every <a,b>-orbit, b is then nontrivial, so K1 forces a to be trivial there. Hence a=1, which violates K0.
So K1=0 holds on G for every mu. That is a two-line structural fact about the wrong group, and it is what `run6.log`,
`run9.log` and `run10.log` reproduce. It says nothing about the true group, where bb6 already has K1 passers at mu=6.
The "agreement with bb7 at mu=9" is a coincidence of verdicts, not an independent confirmation.

## 4. Repair (not done here)

Rerun the enumerator on the correct group: bb6 `L_c1.g` with its LOC local-meridian words, or my `own.g`.
Its K1/K2 must be evaluated on the actual local meridian pairs, including the D-node pair,
not on Tietze-simplified relators. Before any mu=9 run, the rerun must reproduce bb6's 2 K1-passers at mu=6.
Keep the author's structural remark only as a warning: on the true group, the D-meridian is not central.

## 5. Files (this directory)

`bm.py`, `drive.py` -> `own.g`, `drive.log`; `own_cmp.g` -> `own_cmp.log`; `cmp1.g` -> `cmp1.log`;
`sage_shear.sage` -> `sage_shear.log`. Each run takes under 120 s.
