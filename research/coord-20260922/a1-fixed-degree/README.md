# A1 oversized root: the coupled recursion has no all-order degree bound

22 September 2026. Opus frontier author (coord round 6, A1 rank 1).
Task base `aeebf746`. Main advanced to `7aa88445` during the work, but no
A1 dependency changed (the diff touches PLAN, graph, a strategy note and two
round-6 reviews). Writes are confined to this directory. Nothing is staged or
committed.

**Evidence status.** Theorems R, F and Lemma P are elementary AUTHOR-PROOFs and
need an independent review. The control data are EXACT-COMPUTATION-SCOPED author
checks (`check_exact.py`, sympy) with two independent oracles: `oracle_singular.sing`
(Singular: Jacobian identity and genera) and `oracle_branches.py` (mpmath: branch
growth exponents from root finding only). The Briancon line is NUMERIC.
No novelty is claimed. The branch formula is classical in spirit, and no literature
statement is quoted or used.

**Verdict for the first checkpoint.** An exact control shows that **no such
lower bound exists**. The coupled recursion around every root, including every
oversized root, is equivalent to one branchwise primitive of the generic-fibre
time form. Its only local obstruction is a residue, and its principal part has a
finite, explicitly computed order. The retained-pole rational control has an
oversized root. It solves the whole generic-fibre problem exactly, with a
correction of bounded source degree 9 for every fibre. Its only defect is a
pole of order 2 in the fibre parameter, at its disconnected fibre `P=0`. For an
actual Keller pair that pole alternative is vacuous. Recommendation: park the
single-output A1 recursion as a terminal formulation. The reopening trigger is in
section 6.

## 0. Slack test (T1-T5)

- **T1 Equivalence.** The producer is "continuing the recursion around the
  oversized root forces an out-of-support correction or a retained pole". In
  its generic-fibre form it is equivalent to *P has no rational mate*
  (Theorem R with ST#). In its pole form it is equivalent to *the class of kappa
  in S/Jac(P,S) is nonzero C[P]-torsion* (Theorem F). The second is the reviewed
  fibre-torsion dictionary (`research/autonomous-20260922/fibre-torsion-dictionary-low/review-astra/review.md`).
  Both are FALSE for the first output of any actual Keller pair, a counterexample
  included, because Q exists. So the producer cannot contradict a
  counterexample unless it consumes the missing-prime (noninvertibility) data.
  **Terminal formulation.**
- **T2 Hypothesis audit.** The recursion uses: P is monic in an original plane
  coordinate (so every finite place is regular), the generic fibre is smooth,
  kappa is constant, and the chart shift and weight are fixed. The rational
  control meets all of these on the generic fibre, and a counterexample would
  meet all of them everywhere. The (8,12) control fails at the generic-fibre
  level. Its time form is holomorphic on a genus-2 curve (section 5).
- **T3 Failure object.** The oversized root occurs in actual controls. First,
  the automorphism `P=x+(x+y)^3`, `Q=x+y` in ST's single-output scope
  (q=eta=1, `f=(Z+1)^3`, `3>3/2`) is outside the chart class, because h has no
  root at 0. Second, the rational control (multiplicities 5,2 in degree 7) has
  one place of ramification 5 over the oversized root, with `ord omega=-4`.
- **T4 Growth.** Branch expansions are infinite even for `x+y^3` with mate `y`
  (checked). The principal part of the local mate has the exact order
  `-ord_p(omega)-1`. The tail is always solvable. Swapping the quantifiers (fix
  the place, then the precision) removes the growth: beyond order `-ord_p omega`
  nothing is constrained.
- **T5 Exactness.** The recursion is exactly `Q_p = -kappa d/dT int y_p(x,T) dx`
  (implicit differentiation). The congruence (15) of W16 Theorem 3 follows from
  the full identity (the cross terms `J(F,B_+)`, `J(A_+,G)` are divisible by
  `H^(min(a,b)-1)`), so it adds nothing beyond it.

## 1. Setting

Keep the W16 conventions (`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`)
and the ST notation (`research/route-A-20260922/A1-face-time-source-dd6f65e5/proof-1.md`):

    P,Q in C[x,y] monic in y, deg_y P=d, deg_y Q=N, Jac_xy(P,Q)=kappa in C*,
    x=u^(-q), y=z-L(u), Abar(z,u)=P(u^-q,z-L), Bbar(z,u)=Q(u^-q,z-L),
    J_(z,u)(Abar,Bbar)=q*kappa*u^(-q-1).                          (W16-6)

Let k be an algebraic closure of C(T) and C_T the generic fibre `P=T`. It is
smooth (ST 2.1). Work on one geometric component of it; all statements below
are per component. The time form

    omega = dx/P_y = -dy/P_x                                        (1)

is regular and nowhere zero on the affine curve C_T, since it is the Poincare
residue of `dx^dy/(P-T)`. Because P is monic in y, every place at infinity
lies over `x=infinity`. Write `e_p=-ord_p(x)`, so that `sum_p e_p=d`, and let
`y_p(x,T)` be the conjugate Puiseux roots in `k((x^(-1/e_p)))`. Define
`alpha_p` by `|P_y(x,y_p)| ~ |x|^alpha_p`. Then

    ord_p(omega) = e_p*(alpha_p-1) - 1.                              (2)

## 2. Theorem R: the complete coupled recursion

**Theorem R.** With the notation of section 1:

1. *(chart = fibre)* The coupled chart equation (W16-6) with polynomial Abar,
   Bbar is equivalent to `dQ|_{C_T} = -kappa*omega` on the generic fibre. In
   chart variables, `omega = -q*u^(-q-1) du / Abar_z`, which is ST's time
   form (ST-6) verbatim. The W16 congruence (15) is a consequence of
   (W16-6), so it adds no condition to it.
2. *(branch primitive)* Along every branch, `omega = (d y_p/dT) dx`, hence

       Q_p(x,T) = -kappa * d/dT  int y_p(x,T) dx  + c_p(T).             (3)

   In a uniformizer tau at p, write `omega = sum_n w_n tau^n dtau`. A local
   primitive exists iff `w_(-1)=0`, that is, iff `res_p omega = 0`. It is then
   unique up to a constant, with coefficient `-kappa*w_n/(n+1)` at
   `tau^(n+1)`. So the recursion is triangular with nonzero pivots `n+1`.
   Beyond the residue it has no obstruction at any order.
3. *(exact size)* Q has a pole at p iff `ord_p(omega) <= -2`, that is, iff
   `alpha_p < 1`. The pole order is then exactly `-ord_p(omega)-1 = e_p*(1-alpha_p)`.
   In ST's notation, `ord_tau(omega) = b*(lambda_p - v - r) - 1`, with
   `lambda_p` the exact T-onset exponent of (ST-7). The first face gives only
   `lambda_p >= m/s`, which is ST's inequality (9). The exact `lambda_p` is a
   finite Puiseux datum of the refinement around the root.
4. *(uniqueness = coupling)* On a smooth irreducible curve, `dF=0` forces F to
   be constant. So Q_T is determined by P up to one constant per component.
   The second output carries no information beyond "P has a mate", together with
   the degree N of the chosen mate.

*Proof.* (1) On C_T, `P_x dx + P_y dy = 0`, so
`dQ = (Q_x P_y - Q_y P_x)/P_y dx = -Jac(P,Q) omega`. A polynomial identity
that holds on the generic fibre holds identically. In the chart,
`dx=-q u^(-q-1)du`, and `P_y = d Abar/dz` at fixed u, because `y=z-L(u)`.
(2) Differentiating `P(x,y_p(x,T))=T` in T gives `P_y * dy_p/dT = 1`. The
statement about the recursion is termwise integration in `k((tau))`.
(3) In characteristic zero, a pole of order j in Q gives a pole of order j+1 in
dQ. Equation (2) converts orders to growth exponents, and the ST relation is
(ST-6), (ST-8) with `E = m - lambda` computed exactly. (4) is immediate. QED.

**Corollary ST# (sharp place criterion).** A monic P has a rational (or
algebraic) mate only if some place at infinity of C_T has `alpha_p < 1`, all
residues of omega vanish, and all 2g periods of omega vanish. CF is the
first-face sufficient test for "no place has `alpha_p < 1`". ST#'s exact
`alpha_p` needs the refinement at each root. ST# strictly extends the
exclusions of CF: see (8,12) and Briancon in section 5. It never excludes the
first output of an actual Keller pair.

## 3. Theorem F: the only non-local defect is a T-pole on a special fibre

**Theorem F.** Let P be monic in y with irreducible generic fibre.

1. A generic-fibre mate `Q_T in O(C_T)` with `dQ_T=-kappa*omega` exists iff there
   are `G in C[x,y]` and nonzero `D in C[T]` with `Jac(P,G) = kappa*D(P)`.
2. P has a polynomial mate iff, in addition, D can be chosen constant.
   Equivalently, the class of kappa in `S/Jac(P,S)`, with `S=C[x,y]`, is
   C[P]-torsion in case 1 and zero in case 2.

*Proof.* C_T is smooth and affine, so `O(C_T)=k[x,y]/(P-T)`. The equation is
defined over C(T), and solutions are unique up to constants. Averaging over the
Galois group of a finite extension that contains a solution gives a solution in
`C(T)[x,y]/(P-T)`. Division by the monic `P-T` writes it as
`sum_(j<d) q_j(x,T) y^j` with `q_j in C(T)[x]`. Let D be a common denominator
and `G = sum_j (D q_j)(x,P) y^j`. The operator `Jac(P,.)` kills P, so its
restriction to C_T is the fibre derivation. Hence `Jac(P,G)-kappa D(P)`
vanishes on the generic fibre, and therefore identically. Conversely, take
`Q_T = G/D(T)`. For part 2, reduce a polynomial mate modulo the monic `P-T`; the
constant `c(T)` is the only freedom. QED.

**Lemma P (where the T-pole can sit).** Suppose `Jac(P,G)=kappa*D(P)` and
`D(c)=0`, and the fibre `Z={P=c}` is smooth and connected. Then
`G = gamma + (P-c)*G_1` with `gamma in C` and `G_1 in C[x,y]`, and
`Jac(P,G_1) = kappa*D(P)/(P-c)`. Consequently, for a submersion P with
connected fibres, the conditions of Theorem R (with its periods) imply a polynomial mate.

*Proof.* On Z we have `dP != 0` and `dP ^ dG = 0`, so dG vanishes on `TZ`. G is
therefore locally constant on Z, and constant `= gamma` because Z is connected.
Smoothness makes `P-c` squarefree. Each irreducible factor of `P-c` divides
`G-gamma`, so `(P-c) | (G-gamma)`. Finally,
`Jac(P,(P-c)G_1) = (P-c) Jac(P,G_1)`. QED.

This is the pole-order form of the reviewed fibre-torsion dictionary
(component constants modulo diagonal constants). For an ACTUAL Keller pair,
`D=1`, so the "pole on a retained source curve" alternative of the task can
never be forced while the actual Q is present. It separates only non-Keller
controls.

## 4. No all-order lower bound: statement and reason

**Proposition N.** Let P be the first output of an actual plane Keller pair
(in particular, of a hypothetical counterexample) in any W16 or ST chart,
oversized roots included. Then:

- (a) every coefficient of the recursion (3) at every order is solvable;
- (b) the corrections are finite: Q_T is the polynomial Q reduced modulo `P-T`;
- (c) all correction sizes obey only the Euler identity below.

Let Pi be the set of places where Q has a pole, `rho_p = -ord_p(omega)-1` for
`p in Pi`, and let `mu = deg(Q|C_T)` be the geometric degree of `(P,Q)`. Since
omega has no zeros or poles on the affine curve,

    mu + |Pi| + 2g - 2 = sum_(p not in Pi) ord_p(omega)   (all terms >= 0).   (4)

The places outside Pi are exactly the non-proper places, where `(P,Q)` stays
finite as `(x,y)` tends to infinity. In the A1 chart, the places of the
selected missing prime M are among them and lie over the root `Z=0`, since
`z=u^n c`. Other missing curves may contribute further places. So a lower bound on the correction degree is a lower
bound on `mu` or on some `rho_p`. By (4), that is a lower bound on the zero
orders of omega at the non-proper places. This is a Riemann-Hurwitz count of the
kind that round 5 showed admits no squeeze. The per-place allowed-degree
inequality `rho_p <= N*e_p` holds automatically for an actual Q.

*Proof.* Parts (a) and (b) follow from Theorem R and the existence of Q. For (4),
`sum_p ord_p(omega) = 2g-2` on the complete curve, and
`mu = sum_(p in Pi) rho_p`. QED.

**Exact control that no generic-fibre bound exists.** The retained-pole rational
control `K=1+s^2 t`, `P=s K(3K-2)`, `Q=t/(3K-2)^2` has
`Jac(P,Q)=1`. In `x=s+t, y=t`, P has top form `3(x-y)^5 y^2`, so after scaling
it is monic of degree 7 with an oversized root of multiplicity `5 > 7/2`. Its
generic fibre is `P^1_k` minus three points, parametrized by
`k=K|C_T`, `s=T/(k(3k-2))`, `t=(k-1)k^2(3k-2)^2/T^2`, and

    omega = -k(3k-2) dk / T^2,   Q_T = (k^3-k^2)/T^2 = G/T^2,   G = K^2(K-1),
    Jac(P,G) = P^2   (exact polynomial identity, deg G = 9).

The single place over the oversized root is `k=infinity`, with `e=5`,
`ord omega=-4` and a pole of order 3 in Q (so `alpha=2/5`). The two places over
the root of multiplicity 2 are `k=0` and `k=2/3`, with `e=1`, `ord omega=+1`,
and Q finite with values `0` and `-4/(27T^2)`. These are non-proper places.
Identity (4) reads `3+1-2 = 1+1`. Every residue and period vanishes, since the
fibre has genus 0 and the primitive is explicit. On every fibre the correction
is the fixed degree-9 polynomial G, divided by `T^2`. The only defect is `D=T^2`.
P is a submersion, and its fibre `P=0 = {s=0} u {K=0} u {3K=2}` is disconnected.
G takes the constants `0, 0, -4/27` on these components, so `D` cannot be
lowered (Lemma P). Thus the complete oversized-root recursion is satisfied to
all orders with bounded degree. **No all-order lower bound on the correction
degree follows from the recursion.**

## 5. Controls: where each general step stands

| Control | Generic-fibre data | Theorem R / ST# | Theorem F / Lemma P | Evidence |
|---|---|---|---|---|
| rational control | genus 0, places e=5,1,1; alpha=2/5,3,3 | passes: generic mate exists | fails only by `D=T^2` at the disconnected `P=0` | exact + both oracles |
| (8,12), `P=g0^2+t` | genus 2; `omega=ds/w` on `w^2=1+4s^4+4Ts^6` is holomorphic; alpha=7/6 (x6), 3 (x2) | **excluded**: no place with `alpha<1`, so no rational or algebraic mate; CF misses it | not reached | exact (sympy, Singular genus 2) + numeric oracle |
| Briancon (degree 10, submersion) | alpha=7/6 (x6), 3/2 (x4) | **excluded** by ST#: all alpha>1 | not reached | NUMERIC exponents only |
| automorphism `x+(x+y)^3`, `Q=x+y` | oversized root in ST scope (`f=(Z+1)^3`) | passes (it has a mate) | `D=1` | exact |
| punctured plane `C* x C`, `u=z^m+w^2+w^3` | not a plane source | R(1)-(3) are local and hold; F uses `O(C_T)=k[x,y]/(P-T)` on the plane and fails there | the mate v exists; nothing to exclude | by inspection |
| C3 map | fibres are surfaces | the one-variable primitive (3) does not apply | none | by inspection |

Side datum (exact, Singular): the (8,12) fibre `P=0` has genus 1, which is a
genus drop at `T=0`. The discriminant factor there is
`-65536 T (27T^2+16)^2`.

The two named controls are therefore separated by different layers.
(8,12) fails at the generic-fibre layer: constancy of the Jacobian is used
through ST#. The rational control fails only at the special-fibre layer: it
lacks polynomiality through D. A universal obstruction must use both, and a
counterexample passes both by definition.

## 6. Consequence for A1 and reopening trigger

- Single-output A1 mechanisms (CF, ST and the sharper ST#) are exactly tests
  of "P has a mate". They can remove further non-Keller survivors, for example
  (8,12)- and Briancon-type faces that CF leaves, by computing the exact
  `lambda_p` at each root. They cannot remove the first output of a
  counterexample. Continuing the oversized-root recursion is therefore
  **parked as a terminal formulation**, not refuted.
- The retained-pole alternative is vacuous against an actual pair (`D=1`).
- **Reopening trigger.** A proposal must name a term that depends on the
  missing prime and enters a relation among the pole data `{rho_p}` and the
  zero orders of omega at non-proper places, beyond identity (4). It must also
  exhibit a control, either the rational control or the punctured-plane
  controls, that violates that relation. The only non-count data in Theorem R
  are the 2g periods of omega. These integral-lattice data vanish for any
  actual pair, and they were what excluded (8,12).

## 7. Files and replay

    python3 check_exact.py        > check_exact.log      # 28 PASS (author, sympy)
    Singular -q oracle_singular.sing > oracle_singular.log # Jac(P,G)=P^2; genera 0,0,2,2,1
    python3 oracle_branches.py    > oracle_branches.log  # alpha/beta, rational + (8,12)
    python3 oracle_briancon.py    > oracle_briancon.log  # alpha, Briancon (numeric)

The mpmath oracle uses only root finding on the original polynomials at
`|x|=10^12, 10^18` with 900 digits. It shares no parametrization or genus
computation with `check_exact.py`. Its exponents agree with the exact values
to at least 3 decimals (Briancon: within 6e-4 of 7/6).
