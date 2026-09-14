# T7: the cubic `x=0` boundary gcd identity and the blacklisted boundary

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/t7-sonnet.md`): CONDITIONAL-PASS with the scope repairs applied at integration: the p = 2, q = 3 uniqueness statement (F = r^2 + a w, G = r^3 + (3/2) a r w from the cusp closure) holds only under the max source's positive-row degree bounds and same-chart depression, which reduce the pair to F = r^2 + A(w), G = r^3 + B(w) r + C(w) first; it is CITED from max's "Exact terminal-tail control at p=2,q=3", not re-derived here (without those hypotheses it is false: R = r + b w, F = R^2 + a w, G = R^3 + (3/2) a R w has J = -3 a^2 w/2 for every b); the fresh witness is a bare algebraic falsifier of the blacklisted inference; kappa != 0 throughout; the exact cubic source is section 5 of universal-left-face-slope-obstruction.md.
# transfer, ported to the chris lane as hostile controls

14 September 2026. **AUTHOR PROOF (complete argument, unreviewed) at the
scope stated below; no status promotion.** This note ports two results
recorded on the `max` branch as controls for the corner machine on `chris`.
It proves nothing new: every identity below is re-derived here from the
cubic-chart definitions with an independent computation
(`check_t7_cusp_boundary_controls.py`), and the evidence class attached to
each control is exactly the one `max` recorded, unchanged. Per `AGENTS.md`
section 7, both controls are retired, non-live material: the `chris` lane
must not spend further effort trying to repair or extend the boundary
transfer they close off.

Source (audit trail, `max` branch, `git show origin/max:<path>`):

- `research/general-pq-carry-20260911/cubic-x0-boundary-gcd-bridge.md`,
  built by three commits on `origin/max`:
  `0d99dabf67dc0c5a7fed3451f18b915b2953b199` (Record cubic x=0 boundary gcd
  control), `c373ed5f838f7ec1951d10e1ca12c5c4bbce5524` (Blacklist direct
  cubic boundary transfer), `b877ce51c1ac4cfe2807e501120bb9c80f5c0774`
  (Record cubic directional ideal obstruction).
- `research/general-pq-carry-20260911/check_cubic_x0_boundary_gcd_bridge.py`
  (max's checker; not reused here, see below).
- Graph node `direct-cubic-x0-boundary-gcd-bridge` on `origin/max`'s
  `docs/proof-graph.yaml`, status `PROVED-HERE-scoped`, review "exact
  symbolic replay PASS; Sol boundary audit and Astra-max directional-ideal
  audit PASS; source-cusp bridge remains unproved."

Note on the packet's second graph node, `direct-dicritical-contact-filter-hostile-control`:
checked on `origin/max` and found to be a different, unrelated construction
(`determinant-one-dicritical-contact-filter.md`, a negative-order
determinant contact model, no connection to the `x=0` boundary or the
source cusp). The "directional ideal obstruction" commit
(`b877ce5`) edits `cubic-x0-boundary-gcd-bridge.md` and the
`direct-cubic-x0-boundary-gcd-bridge` node exclusively; there is no
separate note or node for it. This note therefore ports only
`direct-cubic-x0-boundary-gcd-bridge`; nothing is taken from
`direct-dicritical-contact-filter-hostile-control`.

## Working packet

TERMINAL CLAIM: state, at max's recorded scope and evidence class, (A) the
`x=0` boundary gcd identity of the cubic chart and (B) the blacklisted
boundary-derivative transfer and its directional-ideal corollary, and say
exactly which corner-machine inference each one kills.

ESTABLISHED (cited, not re-proved here): the cubic-chart front end,
`r=x*y^3-c*y`, `w=1/y`, `c!=0`, `J_(r,w)(F,G)=-kappa*w` for original
polynomials `P=F(r,w)`, `Q=G(r,w)` (`AGENTS.md`/`PLAN.md` R1-R3; the
active-gap-two source model, `direct-active-gap-two-finite-source-model`);
the source-cusp lemma's multiplier `L` and depression `d=gcd(f',g')`,
`F_1=L*U`, `G_1=L*V` with `f=F(r,0)`, `g=G(r,0)` (`direct-local-boundary-cusp-lemma`,
independently reviewed, PLAN.md section 2; **used only for vocabulary
here, not re-derived**).

FIRST GAP: none in this note (a scoped control has no proof obligation of
its own beyond the two identities below, which are proved in full); the
general bridge from the boundary gcd to the source-cusp gcd stays OPEN,
exactly as on `max`.

FALSIFIER: an exact original-plane pair violating identity (1) below, or a
valid argument deriving `D | E_P', E_Q'` (equivalently `d=1` or `L=0`) from
the boundary identity alone without new finite-support input -- this would
un-blacklist the transfer.

FORBIDDEN INFERENCES: `gcd(P(0,y)',Q(0,y)')=1` is not `gcd(f',g')=1`; a
finite-row bound is not the all-row descent condition; the
`(D,E_P',E_Q')=(1)` unit-ideal fact does not give `D|E_P'`, `D|E_Q'`, `d=1`,
or `L=0`; directional-derivative ideals do not reach the `x=0` divisor.

CHECK: `check_t7_cusp_boundary_controls.py`, independent of max's checker
(built from the two-variable chain rule on the coordinate maps, not from
pre-declared `P1`/`Q0'` formulas), 20/20 PASS, 0.4 s.

## Control A: the `x=0` boundary gcd identity

Evidence class as recorded on `max` (unchanged): **PROVED-HERE-scoped**
(exact symbolic replay PASS).

Let `P=F(r,w)`, `Q=G(r,w)` be original polynomials in the cubic chart, with
`J_(r,w)(F,G)=-kappa*w`. At `x=0`, `r=-c*y`, `w=1/y`; write
`P_0=P(0,y)`, `Q_0=Q(0,y)`, and
`S_P=y*F_w(-c*y,1/y)`, `S_Q=y*G_w(-c*y,1/y)`. Then

    P_0'*S_Q - S_P*Q_0' = c*kappa,                                   (1)

hence `gcd(P_0',Q_0')=1`: any common polynomial factor `h` of `P_0'` and
`Q_0'` divides the right side of (1), a nonzero constant, so `deg h=0`.

Independent re-derivation (not copying max's formulas): the two-variable
chain rule on `r(x,y)=x*y^3-c*y`, `w(x,y)=1/y` gives, for every `(x,y)`,

    J_(x,y)(P,Q) = (r_x*w_y-r_y*w_x)*J_(r,w)(F,G) = (-y)*(-kappa*w) = kappa

(`check_t7_cusp_boundary_controls.py`, "Jxy = kappa under J_rw=-kappa*w").
Restricting the same chain rule to `x=0` gives, purely from
`P_x=F_r*r_x+F_w*w_x`, `P_y=F_r*r_y+F_w*w_y` (and the same for `Q`),

    P_1 = -(y^3*P_0'+S_P)/c,   Q_1 = -(y^3*Q_0'+S_Q)/c,

with `P_1=P_x(0,y)`, `Q_1=Q_x(0,y)`. Substituting into
`P_1*Q_0'-P_0'*Q_1=kappa` (the original identity restricted to `x=0`) and
expanding cancels the `y^3*P_0'*Q_0'` cross terms exactly, leaving (1). This
reproduces max's identity by a different route (automatic two-variable
chain rule on the coordinate maps, rather than asserted partial-derivative
formulas) and is checked symbolically with residual exactly 0.

What this control kills: any corner-machine argument that treats
`gcd(P(0,y)',Q(0,y)')` as free, or that needs a nontrivial common factor of
the original boundary derivatives `P_0'=(P(0,y))'`, `Q_0'=(Q(0,y))'`, to
carry a step, is refuted outright: (1) forces `gcd(P_0',Q_0')=1`
unconditionally, for every original pair in this chart.

Sharpness (also PROVED-HERE-scoped on `max`, re-derived independently
here by a different, criterion-free method): the smallest cusp closure
`f=r^2`, `g=r^3` forces [under the max source's positive-row bounds and same-chart depression, cited, see the review header] the unique finite-support chart solution
`F=r^2+a*w`, `G=r^3+(3/2)*a*r*w`, `a^2=2*kappa/3`
(`check_t7_cusp_boundary_controls.py` recomputes
`J_(r,w)(F,G)=-(3/2)*a^2*w` directly by differentiation, matching
`kappa=(3/2)*a^2`). Substituting `r=x*y^3-c*y`, `w=1/y` into `F` gives
`P=(x*y^3-c*y)^2+a/y`: a genuine pole in `y` (checked via `sp.together`,
denominator of positive `y`-degree), not a polynomial in `x,y` for `a!=0`.
This is a direct polynomiality failure, independent of the `(c+z)^ceil(n/2)`
descent criterion max's note invokes from elsewhere; it reaches the same
conclusion (this exact chart solution is excluded by original descent) by
a route this note can certify in full without importing that criterion.

## Control B: the blacklisted boundary-derivative transfer

Evidence class as recorded on `max` (unchanged): the underlying identity is
**PROVED-HERE-scoped**; the transfer itself is an explicitly rejected
inference (Sol's audit) with a second, independent closure (Astra's
directional-ideal audit), both folded into the same graph node.

Write `d=gcd(f',g')`, `f'=d*U`, `g'=d*V` with `gcd(U,V)=1`, `D(y)=d(-c*y)`,
and the boundary tails `P_0'=-c*D*U(-c*y)+E_P'`, `Q_0'=-c*D*V(-c*y)+E_Q'`.
Substituting into (1) and expanding gives the **exact** polynomial identity

    E_P'*S_Q - S_P*E_Q' = c*kappa - c*D*(V*S_P - U*S_Q),               (2)

so `E_P'*S_Q-S_P*E_Q' = c*kappa` modulo `D`, with an explicit cofactor (not
an asymptotic or truncated statement). If an irreducible `h` divided `D`,
`E_P'` and `E_Q'` simultaneously, (2) would force `h | c*kappa`, a nonzero
constant, i.e. `h` a unit -- so `(D,E_P',E_Q')=(1)` as an ideal. **This is
the full exact consequence.** It does not give `D|E_P'`, `D|E_Q'`, and in
particular does not force `d=1` or the cusp multiplier `L=0`: a common
irreducible factor of only two of the three generators is compatible with
(2), because (2) only forbids a factor common to *all three*.

Independent falsifying witness (`check_t7_cusp_boundary_controls.py`,
concrete, not present in either max note): `c=2`, `D=y` (a genuinely
nontrivial degree-1 candidate cusp factor), `U=1`, `V=y+1`
(`gcd(U,V)=1`), `E_P'=1`, `E_Q'=2` (neither divisible by `D=y`); the
resulting linear system for `S_P,S_Q` in (1) is solved exactly (`S_P=-4`,
`S_Q=-6-4y` at `kappa=1`), and (1) holds with residual exactly 0. This
explicitly realizes a nontrivial `D` consistent with every boundary
constraint, so no argument can extract `D=1` from (1)/(2) alone.

Geometric closure (max, Sol's audit): the source-cusp divisor is `w=0`; the
original `x=0` divisor is `r*w+c=0`; these are disjoint whenever `c!=0`
(setting `w=0` in `r*w+c=0` forces `c=0`, checked directly). On `r*w+c=0`,
`w` is a unit and `J_(r,w)=-kappa*w` is a unit there, so the boundary gcd
records etaleness on a divisor different from the source cusp.

Directional-ideal corollary (max, Astra's audit; re-derived here from the
chart hypothesis alone): for `A_lambda=F_r+lambda*F_w`,
`B_lambda=G_r+lambda*G_w`, the identity
`F_w*B_lambda-G_w*A_lambda=-(F_r*G_w-F_w*G_r)` holds for every `lambda`
(the `lambda` terms cancel identically); under `F_r*G_w-F_w*G_r=-kappa*w`
this gives `F_w*B_lambda-G_w*A_lambda=kappa*w`, so `w` lies in the ideal
`(A_lambda,B_lambda)` for every `lambda`. Every common zero of
`A_lambda,B_lambda` therefore lies on `w=0`, which is disjoint from the
`x=0` divisor `r*w+c=0` by the same argument as above. So no directional
derivative or flow variant of the transfer reaches the `x=0` divisor
either.

What this control kills: any argument step of the form "the boundary
identity (1)/(2), or a directional variant of it, forces the source-cusp
factor `D` (equivalently `d`, `L`) to be trivial" is refuted -- both by the
exact ideal-theoretic content of (2) (unit ideal on three generators, not
divisibility of two) and by an explicit witness with `D` nontrivial. A
future bridge from the boundary gcd to the source cusp must supply new
finite-support/original-descent data connecting the two divisors; it
cannot be extracted from the determinant rows or their directional
variants alone.

## First gap

None owed by this note: it ports two closed, non-live controls at their
recorded scope and proves both re-derivations in full. The general
boundary-gcd-to-source-cusp bridge that both controls fail to supply
remains OPEN on `max` and is not attempted here (`AGENTS.md` section 7:
cusp-only attempts, including the boundary gcd and the `x=0` boundary
transfer, are stop-listed on the corner machine; this note records them as
controls only).

## Controls

- **Completion control `f+alpha*w`**: not applicable to this note directly
  (it is not a descent-closure argument); the local-cusp-lemma's own chart
  family `F=f+lambda*w`, `G=g+lambda*(q/p)*r*w` (cited, not re-derived) is
  exactly the family whose pole in `lambda/y` is the obstruction that
  descent must remove, consistent with control A's `p=2,q=3` closure.
- **Max's finite-row family / extreme-row control**: not invoked; both
  controls A and B use only the two boundary rows (`x=0` restriction) and
  the directional-derivative ideal, never a claimed finite-row-implies-all-row
  step.
- **Abhyankar weight-(1,0) control** `C=x^2*y*(y+1)^3`, `D=x*y*(y+1)`,
  `dC^dD=C*dx^dy`: this note makes no "leading coefficient is a perfect
  power" inference anywhere; identity (1) and its mod-`D` reduction (2) are
  Bezout/degree arguments on the boundary derivatives, not perfect-power
  claims about leading coefficients, so the control does not apply and is
  not evaded by omission -- there is no step of the relevant shape here.
- **(32,48) and other tuple-specific controls**: not invoked; both
  identities are stated for the general chart `(p,q)`, with `p=2,q=3` used
  only as the sharp closed example already recorded on `max`.
