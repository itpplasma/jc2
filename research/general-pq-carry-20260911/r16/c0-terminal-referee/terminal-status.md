# R16-C0 hostile terminal referee

Date: 2026-09-17. Checkpoint 10: R17 all-row / repeated-root / conductor audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous checkpoint: `2d86a578f36cc56203a8fa6fe74e14ca48d5281b`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, explicit `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No audited result below meets either terminal contract.

Every result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Provenance delta

**DUPLICATE — requested R16/R15 producer refs.** The ten producer refs named by the standing prompt remain absent after consolidation. Their last audited mathematical commits remain exactly those recorded in checkpoint 9; no successor packet under those refs was observed. Supporting R15 P1/P2/X1, R14 X2 and HC2 pins are unchanged.

Current `main` is `1652dbe5a0feb653b4c9e5f14bfae667b59b0618`. Relative to checkpoint-9 main `b895864b5c5b5189b9f1c0e55a553522dedbd8c9`, it is two commits ahead and changes only `PLAN.md` status lines. That provenance change is DUPLICATE as mathematics.

Meaningful new mathematics is confined to live R17 continuations of already-open checkpoint-9 nodes: RNS solver `18f965dfb5e91c4140352bda4cb0d0b23cf378de`, repeated-root valuation `2b96bc8e4d1702896e8cd4ad278b958901792364`, conductor/gluing `69a62303497473066bd48488355fa931e1662de9`, and finite CAS campaign `1c9a5d30437332cea6e5048beefbb5b3ebbb0384`.

## New RNS all-row structure

**INDEPENDENT-PASS — exact all-row rectified recurrence, RNS solver `18f965dfb5e91c4140352bda4cb0d0b23cf378de` / repeated-root worker `2b96bc8e4d1702896e8cd4ad278b958901792364`.** Write

`P=x^(ru) p(t,y)`, `Q=x^(su) q(t,y)`, `t=x^-1`, `p_0=a^r`, `q_0=beta a^s`, and `D=t d/dt`.

Direct native differentiation gives

`Jedge=(ru p-Dp) q_y-p_y(su q-Dq)`,

and the Keller equation is `Jedge=kappa t^N`, `N=u(r+s)-1`. The formal constructions `h=p^(1/r)`, `K=h/a`, `z=t K^(-1/u)=t+O(t^2)` are bookkeeping in `C(y)[[t]]`, not polynomial source changes. Re-expanding

`q=beta h^s+K^s Theta(z,y)`, `Theta=sum_(j>=1) T_j z^j`,

gives the exact native generating identity

`Jedge=M(t,y)[u a Theta_y-a'(su-z d/dz)Theta]`,

where `M` is a unit and `M(0,y)=r a^(r-1)`. Hence, with

`L_j=u a T_j'-(su-j)a'T_j`,

one has `L_j=0` for every `1<=j<N`, and the first inhomogeneous endpoint is

`r a^(r-1)L_N=kappa`.

The independent repeated-root packet derives the same recurrence via formal rectification `xi=x H^(1/(ru))` and retains the native Cauchy-product rows before rectification. The proof never promotes `h,z,xi` to polynomial coordinates. The corrected `T_j` series can be infinite even when `P,Q` are polynomials; finite native support is not inferred from corrected-series termination.

**INDEPENDENT-PASS — literal third-row divisibility for the `(r,s)=(2,3)` x-edge, same RNS head.** The exact third corrected residual satisfies

`u a T_3'-(3u-3)a'T_3=0`.

At a root `alpha` of `a`, put `m=ord_alpha(a)` and `n=ord_alpha(p_1)`. The prior second-row theorem gives `2n>=m`. If `n<m`, the term `(beta/16)a^(-3)p_1^3` in `T_3` has valuation `3n-3m<0`; every other possible term has strictly larger valuation, including all nonzero homogeneous `R_1` and `T_2` channels. Thus `T_3` would have a pole, contradicting its forced polynomiality. Therefore

`ord_alpha(p_1)>=ord_alpha(a)` for every root, hence `a | p_1`.

This closes the repeated-root escape in the first ordinary lower x-row for `(2,3)`. It does not prove all U2 BP divisibilities or arbitrary coprime `(r,s)`.

## Constant-row and two-edge consequences

**INDEPENDENT-PASS — exact constant-row multiplicity classifier, repeated-root head `2b96bc8e4d1702896e8cd4ad278b958901792364`.** With `W=a^r T_N` and `c=kappa/r`, the endpoint is

`u a W'-a'W=c a`.

The equation itself removes every finite pole of `W`, so `W in C[y]`. If `a=z^m A` at a root and `W=z^t B`, leading-order comparison forces

`ord_alpha(W)=1`, `m != u`, `W'(alpha)=c/(u-m)`.

Every zero of `W` is simple. Globally, if the zeros of `W` are `gamma`, then

`m_gamma=u-c/W'(gamma)`

are nonnegative integers different from `u`, and monicity gives

`a(y)=prod_gamma (y-gamma)^(m_gamma)`

with zero exponents omitted. For `deg W>=2`, the interpolation moments imply `deg a=u deg W`. Repeated roots are restricted, not eliminated.

**NEGATIVE-CONTROL — constant row alone permits repeated roots.** For `u=2`,

`a=y(y-1)^3`, `W=-c y(y-1)`

satisfy `2aW'-a'W=ca` exactly. It is not a Keller pair and does not satisfy the second edge; it rejects any claim that the single endpoint ODE alone kills all repeated roots.

**INDEPENDENT-PASS — two-edge monomial-short-edge theorem, RNS solver `18f965dfb5e91c4140352bda4cb0d0b23cf378de`.** For a polynomial solution of `e f W'-f'W=c_0 f`, leading degrees give the dichotomy `deg W=1` or `deg f=e deg W`. In the linear case every root of `f` is the unique zero of `W`, and the centered edge normalization makes `f` a pure monomial. Applying the x- and y-edge endpoint equations simultaneously yields:

- if `v>u`, the short-edge root is `b(x)=x^u`;
- if `u>v`, the short-edge root is `a(y)=y^v`;
- if the longer/shorter ratio is nonintegral, both edge roots are monomial.

This genuinely couples both rectangle edges. It still controls only boundary roots, not every interior native coefficient.

## First mixed Newton face

**INDEPENDENT-PASS — simple-root exclusion at the first mixed face, RNS solver `18f965dfb5e91c4140352bda4cb0d0b23cf378de`, with the exact R15-U2 vertical-line/nonproper-set input pinned at `041f533d5d13027f2395a35e04ce250125de9e8d`.** Assume, after exchange if needed, the monomial highest-y edge `p_0=x^(ru)`. U2's original-plane vertical-line theorem says the positive-y coefficients of an actual Keller component have no common root, so some lower `p_j(0)` is nonzero before the fibre-parameter row.

Let `E` be the first lower Newton edge of `t^(rv)(P(x,t^-1)-p)` leaving `(ru,0)`. Its face polynomial `G(X)` is independent of `p`. If `G` has a simple nonzero root, the literal substitution `x=tau^A X(tau,p)`, `y=tau^(-B)` gives an actual escaping branch in the original plane. At that root,

`H(X_0)=(A/B)X_0 G'(X_0) != 0`,

so

`ord_tau(dx/P_y)=A-1+B(rv-1-lambda)>=0`.

Hence `dQ=-kappa dx/P_y` is regular. Original polynomiality of `Q` removes every negative Laurent term, and the constant coefficient is a polynomial `q_0(p)`. The entire closed graph `(p,q_0(p))` lies in the actual nonproper set, triggering the same pinned Nguyen Van Chau line-component contradiction used in U2. Therefore every nonzero root of the first mixed face has multiplicity at least two.

This is not a classification of repeated mixed faces. The surviving obstruction is now a monomial short edge plus a repeated first mixed face plus the opposite-edge tower and finite native support.

**CONDITIONAL — RNS-to-U5 terminal consumer.** The RNS packet correctly audits that no current U2 BP/source-line/RB hypothesis is yet fully met. If the remaining exact statement `RNS-0` (no full polynomial solution of RNS) is proved, the already-reviewed U5 minimal-counterexample reduction and strict ordinary-degree descent terminate at an affine map; the recorded inverse composition supplies polynomial `A,B` and all four identities. `RNS-0` itself remains OPEN.

## New conductor/gluing algebra

**INDEPENDENT-PASS — exact monogenic conductor/Jacobian identities, conductor head `69a62303497473066bd48488355fa931e1662de9`.** In a legal monic direction let `O=C[x,p]`, `p=P`, `A=O[y]`, `B=O[Q]`, with `Q` primitive and `R(x,p,V)` its monic degree-`d` equation. The exact trace-dual identities are

`A^vee=(1/P_y)A`, `B^vee=(1/R_V(x,p,Q))B`.

Double duality gives the conductor

`Cnd_(B,A)=H A`, `H=R_V(x,p,Q)/P_y`,

and `H` is an actual polynomial element of `B`. Differentiating `R(x,P,Q)=0` gives

`R_U=-Q_y H`, `R_X=J H`, `R_V=P_y H`.

Thus for Keller input `Jac(B)A=H A`; this identifies the conductor but does not make `H` a unit. If `I` is the determinant of the power-basis transition matrix, then `Fitt_0^O(A/B)=(I)` and `Norm(H)=I^2`, with residue degrees retained in the height-one valuation formula. The missing implication remains `full polynomial Keller hypotheses => H` has no irreducible factor.

**INDEPENDENT-PASS — finite collision/resultant and completed branch conductor, same conductor head.** With

`DP=(P(x,z)-P(x,y))/(z-y)`, `DQ=(Q(x,z)-Q(x,y))/(z-y)`,

`DP` is monic and

`H(x,y)=Res_z(DP,DQ)`.

At an actual Keller source point `(a,b)`, `H(a,b)=0` exactly when there is a finite `c!=b` with the same `x`, `P`, and `Q`. After completion and geometric branch splitting, inverse sheets have `x=f_i(u,v)`, `y=g_i(u,v)` and `df_i wedge dg_i=kappa^(-1)du wedge dv`; the completed monogenic order is locally `T[[X]]/(prod_i(X-f_i))`, and branch `i` has conductor `prod_(j!=i)(f_i-f_j) T`. These identities retain contact orders and do not identify conductor with finite-end ramification.

**NEGATIVE-CONTROL — local symplectic inverse sheets can glue nonnormally.** The two formal sheets

`f_1=u, g_1=v`, `f_2=u+v^n, g_2=v+a`

are individually symplectic, while their conductor is `v^n`. This is not a global polynomial Keller map; it rejects any local inference `symplectic sheets => conductor unit`.

## New finite computations

**EXACT-COMPUTATION — enlarged RNS sparse campaigns, CAS union `1c9a5d30437332cea6e5048beefbb5b3ebbb0384`.** The committed manifests record 985 four-term families and 20 five-lower-term parameter families with exact polynomial dual certificates on their stated full fixed `Q` rectangles. An explicit pilot functional excludes

`P=x^4 y^6+x+y+cxy+d x^2 y^3`

for all complex `c,d` against `deg_x Q<=6`, `deg_y Q<=9`. These are finite support/degree certificates only. Incomplete or zero-length campaign artifacts are not counted as exclusions, and no mate-degree escalation is inferred.

## Terminal compositions

| Composition | Label | Hostile result |
|---|---|---|
| U3 coverage + U4 divisibility + strict termination | OPEN | Requested R16 inputs are unchanged. The direct U5/RNS route is now much narrower, but the repeated first mixed face/interior native rows remain unresolved. Fixed-surface positive JD/static arbitrary-plane coverage also remain absent. |
| G1 finite-end + P1 componentwise data | OPEN | No universal individual finite-end unramifiedness theorem was added. Conductor collision is a different invariant. |
| D1 zero different | OPEN | Exact conductor and trace-dual identities do not prove global normalization stability or unit different. |
| P3 attachment exclusion + P2 guarded dictionary/coverage | OPEN | No universal actual-plane contracted-attachment impossibility or selected finite-image `c_E>=2` exhaustion was added. |
| HC3 residual obstruction + U4 induction | OPEN | New RNS/conductor work does not close all original two-root/composite surface regimes. JD remains an intended output, not an assumed premise. |
| X3 actual bracket-one pair + X2 decoder | OPEN | No actual polynomial bracket-one pair was published. |

The principal positive blocker is now precise: exclude a finite polynomial RNS solution with a monomial short edge and a repeated first mixed Newton face, or propagate the forced divisibilities through the native interior rows to an exact U2 consumer. The conductor lane supplies a second exact blocker: prove the polynomial `H=R_V/P_y` is a unit from the full original-plane Keller hypotheses. Neither statement is currently proved.

## Checks executed and review boundary

This checkpoint used fresh authorized GitHub refs and exact packet files. The all-row generating identity, endpoint ODE, two-edge degree dichotomy, Newton-face differential order, conductor duality, resultant collision criterion and branch conductor were independently reconstructed from the displayed equations. Two targeted exact checks were also run: the repeated-root endpoint control `u=2, a=y(y-1)^3, W=-c y(y-1)` satisfies its ODE exactly, and the `(2,3)` third-row valuation inequalities were exhaustively checked for `u=1..7`, `m=1..19` and every integer `ceil(m/2)<=n<m`, with no failure.

The full producer CAS suites, repository-wide gate, Lean build and formal proof were not run. Producer assertion counts and finite cluster certificates are retained only as EXACT-COMPUTATION. No rational/formal control is promoted to a JC2 counterexample and no family theorem is promoted to arbitrary coverage.

OPEN