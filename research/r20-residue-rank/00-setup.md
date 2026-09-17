# R20: residue-rank experiment -- setup

17 September 2026. EXACT-COMPUTATION-SCOPED. Machinery test, not an exclusion
attempt and not a proof. No JC2 claim. This note documents the construction
and states, with a short proof, the structural fact that the experiment
discovers computationally in `01-rank-tables.md`.

## 0. Why this is a machinery test, not an exclusion

The tested parameter point `(u,v;r,s)=(1,2;2,3)` is **excluded by the
classical degree-gcd bound** already recorded in `docs/literature.md`
section B item 0 (Heitmann/GGV: `gcd(deg P, deg Q) = u+v >= 16` for any
genuine counterexample; here `u+v=3`). It is used anyway, exactly as the
task instructed, purely to exercise the linear-algebra machinery on a small,
fast, hand-checkable case. Nothing here is offered as evidence about the
real frontier parameter region (`u+v>=16`); the third test point varies `r`
as well and is equally a toy.

## 1. The idea being tested

Write `A=C[x,y]`, `delta=J(P,-)`. For an actual normalized place `gamma` of a
fibre `P=c`,

    Lambda_gamma(F) = Res_gamma( (integral_0^x F(u,y) du) dy ).

The referee proved (checkpoint item 1, `01-native-moments-and-fibre-torsion.md`):
for every `h` in `C[T]` and every polynomial `Q`,

    Lambda_gamma(h(P) * J(P,Q)) = 0.                              (*)

The proposal: treat `(*)`, ranged over branches `gamma` and weights
`h=P^m`, as a linear system on the unknown coefficients of a candidate
Keller mate `Q = beta*H^s + V` restricted to the RNS rectangle, and see
whether the system's rank grows with the number of weights `m` used, to the
point of overdetermining (or even exceeding) the column count (number of
monomials available to `V`).

## 2. RNS parameter construction

Following `research/general-pq-carry-20260911/r16/u5-positive-weight-cancellation/04-universal-existence.md`
and `docs/literature.md` section B: `H=x^u y^v`, `u!=v`, `r,s>1` coprime,
`r<s`,

    P = H^r + U,   supp U subset [0,ru]x[0,rv] minus {(ru,rv)},
    Q = beta*H^s + V, supp V subset [0,su]x[0,sv] minus {(su,sv)}.

Throughout this note `U = x - y` at every tested parameter point -- the
same two-term perturbation the referee's own steep-branch calibration used
(their `P = x^4 y^6 + x - y` is exactly `(u,v,r)=(2,3,2)`, `U=x-y` in this
parametrization). Fixing `U` this way is a declared simplification for the
machinery test, not a claim that other `U` behave the same; it lets one of
the three tested points reproduce the referee's own published numbers as an
independent check on the branch solver (section 4 below), instead of
introducing an unrelated example.

Tested points: `(u,v;r,s) = (1,2;2,3)`, `(2,3;2,3)` [= referee's example],
`(1,2;3,4)`.

## 3. Branches at infinity, generalized

The referee's worked branch for `(u,v,r)=(2,3,2)`,

    x = tau^5 X(tau^9),  y = tau^-4,  X^4 + z X - 1 = 0 (z=tau^9), X(0)=1,

is one of two axis places at infinity of the fibre `P=0` for
`P = x^{ru} y^{rv} + x - y`. Balancing the tau-order of `H^r` against
whichever term of `U=x-y` dominates gives, in general:

**y-steep** (`y -> infinity`, `x -> 0`, competes against `-y`):
`x=tau^A X(tau^N)`, `y=tau^-B`, with `d=gcd(ru,rv-1)`, `A=(rv-1)/d`,
`B=ru/d`, `N=A+B`, and

    X^{ru} + z X - 1 = 0,   z = tau^N,   X(0) = 1.

**x-steep** (`x -> infinity`, `y -> 0`, competes against `+x`):
`x=tau^-Q2 X2(tau^N2)`, `y=tau^P2`, with `d2=gcd(rv,ru-1)`, `P2=rv/d2`,
`Q2=(ru-1)/d2`, `N2=P2+Q2`, and

    X2^{ru} + X2 - z2 = 0,  z2 = tau^N2,  X2(0) = 0.

Both cases reduce to the referee's `(A,B,N)=(5,4,9)` when `(ru,rv)=(4,6)`.
Substituting `ru=4` into the y-steep implicit equation reproduces their
`X^4+zX-1=0` literally.

For a monomial `x^i y^j`, `A_{x^i y^j} = x^{i+1}y^j/(i+1)`, and residue
extraction along either branch gives, in closed Lagrange-inversion form,

    Lambda_gamma(x^i y^j) = (sign) * (coeff)/(i+1) * [z^k] X(z)^{i+1},

with `k` a linear function of `(i,j,A,B,N)` (nonneg integer, else the
residue is 0). `check_residue_rank.py` computes `[z^k]X(z)^{i+1}` by
solving the implicit equation as an exact truncated power series (plain
`fractions.Fraction`, no floats, no symbolic root extraction) rather than
by hand-deriving the referee's specific quartic binomial formula -- this is
the "reuse the formula, do not copy it wholesale" generalization the task
asked for: same recipe, implemented so it also works for `ru != 4`.

## 4. The structural fact this experiment finds (proved, then confirmed)

`(*)` is proved in the source note by an unconditional identity: for ANY
polynomial `Q''`, the native primitive `R = int_0^x Q''P_x du + int_0^y
Q''(0,v)P_y(0,v) dv` is an honest polynomial, `dR = Q'' dP + A_{J(P,Q'')}
dy`, and `Res_gamma(dR)=0` at every place because `R` is single-valued
there (residues of an exact/single-valued differential vanish everywhere,
pole or not). Restricting to the fibre `P=c` kills the `Q'' dP` term
identically (`dP` vanishes along its own level set as a 1-form), leaving
`Res_gamma(A_{J(P,Q'')} dy) = Lambda_gamma(J(P,Q'')) = 0`.

Take `Q'' = h(P)*x^a y^b` for a candidate mate monomial `x^a y^b`. Since
`delta(h(P))=0`, `J(P,Q'') = h(P)*J(P,x^a y^b)`, so

    Lambda_gamma( h(P) * J(P, x^a y^b) ) = 0                       (**)

**identically, for every `(a,b)`, every `h`, every place `gamma`, every
polynomial `P`.** This is not a numerical coincidence at the tested
parameters: it is the same identity that proves `(*)` itself, merely
re-applied with `Q''` chosen to be `h(P)` times a *specific* basis monomial
instead of an arbitrary `Q`. Consequently the "homogeneous matrix" the task
asks to build -- rows `(gamma,h)`, columns = mate monomials `(a,b)`, entries
`Lambda_gamma(h(P)*J(P,x^a y^b))` -- is **the zero matrix**, at every `M`,
at every RNS parameter point, as a theorem. It carries zero information
about which mate coefficients could work: every `Q` is trivially in every
one of these "kernels" (the family doesn't distinguish candidate mates at
all).

The only place the family carries content is the scalar, **mate-independent**
sequence `Lambda_gamma(P^m)`, `m=0,1,2,...` -- exactly what the referee's own
discriminating check computes. If a genuine Keller mate `Q` existed anywhere
(any degree, not just the RNS rectangle) with `J(P,Q)=kappa` (`kappa` a
nonzero constant), then applying `(*)` to that actual `Q` forces
`kappa*Lambda_gamma(h(P))=0` for every `h`; a nonzero `Lambda_gamma(P^m)`
for some `m` is therefore a genuine, `Q`-independent exclusion witness (this
is precisely how the referee used `Lambda(P^7)=-7` to rule out `delta Q=1`
on the steep branch). `01-rank-tables.md` reports these numbers and the
resulting Rouche-Capelli consistency table (homogeneous rank vs. augmented
rank as `Lambda_gamma(P^m)` is added row by row). `02-verdict.md` states the
conclusion.

## 5. Mandatory controls implemented

- **Identity map**: `P=x,Q=y` gives `J(x,y)=1` exactly (direct algebra).
  The fibre `x=c` is a line; its only place at infinity is `y=1/t`, and
  `Lambda_gamma(P^m)=Res_{t=0}(c^{m+1} * d(1/t))=0` for every `m` (a
  constant times `d(1/t)=-dt/t^2` has no residue). Every necessary
  condition from `(*)` is trivially satisfied, consistent with the actual
  solution `Q=y` -- the construction does not spuriously report
  "unsolvable" on a genuinely solvable pair.
- **Steep-branch reproduction**: the general branch solver, specialized to
  `(u,v,r)=(2,3,2)`, reproduces `Lambda(1)=0` and `Lambda(P^7)=-7` exactly,
  matching the referee's published closed-form numbers.

Both controls, plus the full-rectangle zero-matrix check at each of the
three RNS points, are asserted in `check_residue_rank.py` and recorded in
`verification.json`.
