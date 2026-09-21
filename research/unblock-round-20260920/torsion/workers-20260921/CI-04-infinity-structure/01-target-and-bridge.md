# CI-04: full polynomial-at-infinity structure versus the etale polynomial mate

21 September 2026. Fable/Claude worker (Opus 5), Q5 of PLAN section 4,
contract CI-04 of `research/big-picture-20260921/BP23-2cfa527e/CI-ideas.md`.
**AUTHOR level; nothing here is promoted.** Live main at start:
`f722792290bc7e65c05bffe755ed9c5e4664a112`; refreshed during the run to
`fdf2434e82d11b8590d3d1642e4152945b0dbc01` (CI-03 retired after its own
falsification; its puncture/cycle dictionary is consumed below). Files and
blob ids consumed are listed in `README.md`.

## EXACT TARGET

Let `(P,Q)` be a polynomial Keller pair on `A^2 = Spec C[x,y]`,
`dP ^ dQ = kappa dx ^ dy`, `kappa != 0`, with `mu = [C(x,y):C(P,Q)] > 1`,
and let `D` (also `A_f`) be the complete nonproper divisor of `F = (P,Q)`.
Then `dP` and `dQ` vanish nowhere; every fibre `G_a = {P = a}` is a smooth
(possibly disconnected) affine curve and `Q|_{G_a}` is etale.

Target statement (one implication, all quantifiers):

> For EVERY `a in C`, determine from the actual resolution of `P` at infinity
> (an SNC compactification `Xbar` of `A^2` on which `P` extends to a morphism
> `phi: Xbar -> P^1`, its boundary tree `Delta`, its dicritical components
> `E` with degrees `d_E = deg(phi|_E)`) the complete list of places at
> infinity of `G_a` together with the behaviour of `Q` at each place (pole of
> order `k`, or finite limit `v` with `(a,v) in D` and local degree `e`), and
> prove that the existence of the polynomial mate `Q` forces a configuration
> that no such resolution admits when `mu > 1`; OR isolate the exact first
> obstruction.

Frame: original source ring `S = C[x,y]`, original target coordinates
`(U,V)`; the only transports used are (i) a linear source automorphism
`(x,y) -> (x + t y, y)` needed to invoke Chau's `deg = deg_y` frame (both
compositions are polynomial, `D` and all dicritical data are invariant), and
(ii) point blow-ups of `P^2` above the line at infinity. The claim concerns
the COMPLETE nonproper divisor `D`. Consumers named by PLAN: CI universal
special-infinity source forcing (H_B, `hb-universal-87a96fd9-astra`), the
OPEN node `R19_FIBRE_AT_INFINITY` (branch/pole count of `{P=0}`), CI-03's
puncture dictionary, and the end lane. The statement that would become
unnecessary if the target succeeded is the whole H_B source-realization
residual (JC2 itself); a proof of the target IS JC2.

## Dependencies consumed (established / conditional / open)

Established (independently reviewed or QUOTED-CHECKED registry entries):
`JEL93-T15` (D is empty or a curve), `CHAU04-C1/C2` (D has one point at
infinity; every branch at infinity has `U ~ c V^{d/e}`, `c != 0`, in the
`deg = deg_y` frame), `CHAU04-LEAD`, `CHAU99-THMA/THMC/T46`, `KAL93-NOMULT`,
`BCW82-T21`, `AUDIT-OREV87-T11` (`mu != 2,3`), `FRIEDLAND99-C52`,
`R30_TIME_DEGREE_MISSING_SHEET_BUDGET` (INDEPENDENT-PASS-WITH-SCOPE: time
pole divisor, `nu(P) = mu`, strict budget (4), Riemann-Hurwitz (5)),
R1-embedding `02-result.md` A.3 (`ord_M(dP^dQ) = e-1` on a missing prime,
reviewed with scope), the F_e controls (R1-embedding Part C).

Imports read at statement level in the primary text during this run (not
registered, used only for positioning, never as a proof step):
Le--Weber 1994 (local `literature/le-weber-1994.pdf`, sha256 in
`receipt.txt`): the bamboo/dicritical structure theorem (p. 377), the
Ha--Le reformulation (p. 378), the Main Theorem (p. 379), the Proposition
"div(dphi ^ dpsi) is a canonical divisor confined at infinity" (p. 380) and
its Corollary (p. 380). Not audited at proof level.

Secondary, conditional: `HALE84-FIB` (atypical iff Euler jump).

Open: everything downstream of the residual in `02-result.md`.

## FIRST UNSUPPORTED BRIDGE

The intended proof chain is

    (1) dictionary: places of G_a  <->  points of dicritical components,
        Q-behaviour  <->  sign and size of lambda_E := ord_E(dx^dy) + 1;
    (2) global ledger: fibre Riemann--Hurwitz = surface adjunction, mate
        degree mu = sum over pole-type dicriticals, strict budget e <= mu-1;
    (3) plane-specific structure: pole-type dicriticals are sections of phi,
        D-type dicriticals meet the P-polar tree only at corner components;
    (4) the resolution tree of P, carrying (lambda_E, alpha_E, beta_E,
        resonances rho_E), is incompatible with (1)-(3) for mu > 1.

(1)-(3) are proved below at AUTHOR level (Theorems A, B, E and Lemma C in
`02-result.md`); (1)-(2) coincide with reviewed nodes and Le--Weber's
proposition; (3) is new to the programme as far as this worker can tell
(novelty UNRESOLVED). The first unsupported arrow is (4). The falsification
phase shows that (4) is FALSE as a statement about the infinity structure
of `P` alone: the critical-point-free polynomials
`P_{b,m} = x + x^{1+bm} y^b` (`b, m >= 2`) satisfy every condition that
(1)-(2) impose on the resolution of `P` (no `lambda_E = 0` dicritical,
`nu = b(m-1)+1 >= 3`, every finite end of order `m <= nu-1`, exact genus
identity, abstract permutation realizability), yet none is a Jacobian
polynomial (`02-result.md`, Proposition D: the unique rational time has a
pole along the atypical fibre component `1 + x^{bm} y^b = 0`). For
`(b,m) = (3,2)` the example has `nu = 4` and a four-punctured generic fibre,
so it is not caught by `CHAU99-T46` or `AUDIT-OREV87-T11` either. Hence the
obstruction the target asks for cannot be a P-only infinity invariant; the
residual is the JOINT tree ledger with the mate's actual data, recorded
precisely in `02-result.md` RESIDUAL.

## Falsification phase (run first)

* Automorphism `(x + y^2, y)`: one pole-type dicritical, a section,
  `lambda = -1`, `mu = 1`; Theorem E holds with `b_p = 1`.
* Non-Keller whole-plane `F_2 = (g^2 + y, g^3)`, `g = x^3 y + x`:
  Jacobian `-3 x^2 (x^2 y + 1)^2 (3 x^2 y + 1)`; `P` has four critical
  points; `div(dP ^ dQ)` has interior components, so `lambda_E` is not the
  order of `dP ^ dQ` and the dictionary does not apply (Theorem A hypothesis
  "Keller" fails, nothing else).
* Localized Keller `(-x^{-a}/a, x^{a+1} y)` on `G_m x A^1`: Jacobian 1, but
  the vertical line `U = 0` lies in the nonproper set (the image misses it),
  the generic `P`-fibre has `a` components, and the pole-type boundary curve
  `{y = oo}` has `phi`-degree `a >= 2`: exactly the hypothesis "no vertical
  line component of `D`" of Theorem E fails, and its conclusion fails with it.
* `x + x^k y` (Broughton type, no critical points): ledger fails the strict
  budget by EQUALITY `e = nu`; `x(xy+1)(xy+2)`: `nu = 1`; `y + x^2 y^2`:
  D-type dicriticals with `lambda_E = 0` (simple pole of the time form).
* `P_{b,m}`: ledger passes, no mate (above). This is the decisive control.

All executed: `receipt.txt` (100 PASS, 0 FAIL, three scripts).
