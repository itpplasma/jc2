# R12-10: source-class saturation, exact Hamiltonian straightening, and the remaining branch selector

Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Date: 16 September 2026.

**Truth status:** universal H9, universal H10, rational terminal-eigenfunction
globalization and unrestricted plane JC2 remain **OPEN** in this delivery.
The branch now proves a substantially stronger exact normal form and several
universal certificate consumers/negative controls, but it does not manufacture
the final nonsymmetric marked branch selector. All new theorems are **AUTHOR
PROOF, independent review pending**, unless an external reviewed input is named
explicitly.

The instruction to keep going was followed literally: results were committed
and pushed in coherent checkpoints, checkers were committed before their
recorded full runs, and false/insufficient shortcuts were recorded instead of
being promoted.

## 1. Literal source-class and saturation infrastructure

`001-split-source-and-exact-ideal-transport.md`

- proves the split exact source/defect row complex over arbitrary commutative
  Q-algebras, including zero divisors and nilpotents;
- gives a canonical source coordinate system without a coefficient fraction
  field;
- proves equality of the direct finite incidence ideal with the canonical
  pair-graph/source ideal as **literal ideals**, after adjoining every original
  mark.

`002-nilpotent-family-and-unit-descent-mark.md`

- extends the old `(lambda^2)` calibration to the exact source-free scalar
  curve

      d2=lambda, d4=-lambda^2/3, d6=lambda^3/27;

- proves exact pair-tail ideals `(lambda^e)` of unbounded nilpotent order;
- gives a genuine inverse-image unit mark under an explicit strict
  angular-growth condition.

`003-nilpotent-separator-saturation.md`

For `I=(H,T*u-b)`, if

    lambda*b=c*kappa mod H,  c in R^*,
    (lambda*T)_i^(e_i) in H

with explicit witnesses, then

    kappa^E in I,  E=1+sum_i(e_i-1).

The proof is a literal difference-of-powers certificate and keeps nonreduced
structure.

`004-fitting-certificate-without-minor-inversion.md`

- proves the aggregate Fitting/minor analogue;
- no individual generic minor is inverted;
- nilpotent orders of all original minors are retained.

These notes are certificate **consumers**. They do not themselves prove that
every actual H9/H10 record supplies their hypotheses.

## 2. The uncapped/capped gap is closed exactly

`005-capped-response-normal-form.md` inserts the universal Toeplitz response
normal form into the COMPLETE finite marked consumer.

For one corrected defect row `e`, use the all-ring coordinates

    u=rem_B(I*e),
    r=rem_B(B'*u),
    q=quo(e-r,B),
    e=B*q+r.

The current source response on the nonconstant low block is

    H_theta(u)=u'-(theta/d) quo(B'*u,B),
    theta=d(S-j)/M.

The explicit finite Toeplitz matrices `P,W` satisfy

    PW=WP=1,
    H_theta P=P diag(1-theta,...,d-1-theta).

Every nonresonant low coordinate is therefore an exact graph variable with a
fixed rational-unit pivot. Crucially, the substitution is applied to **every**
remaining equation: defect caps, pair tails, both endpoints, inverse-image
marks, deck/root/source marks and every nonlinear later row. No high-degree
section is silently assumed to stay under a support cap.

The only nonconstant low response resonances are exactly

    j=S-r*M/g,  k=r*d/g,  g=gcd(M,d),

for the admissible positive integers `r`; they all occur strictly before
`j=S`.

This gives a quotient-ring isomorphism, not merely a generic diagonalization.
Hence `kappa`-saturation is preserved exactly.

## 3. Original polynomial descent removes the missing row-S flux

`006-exact-flux-and-resonance-elimination.md` uses an additional global mark
which the local source recurrence does not see.

Modulo the complete native polynomial Jacobian equations,

    omega=P*dQ-kappa*x*dy

is a closed polynomial one-form. The ordinary polynomial Poincare homotopy over
a Q-algebra gives a polynomial primitive. Pulling this identity through an
actual routed radial chart gives

    Res_t(F*dG)=0.

For

    F=sum f_i t^(alpha-i),
    G=sum g_j t^(beta-j),
    S=alpha+beta,

put

    M_S=Res_t(F*dG)=sum_(i+j=S)(beta-j) f_i g_j.

Then

    M_S'=sigma_S.

Thus the row-S source equation only says that `M_S` is constant. In the exact
row coordinates,

    M_S=C*U_S+E_S,

so the polynomial-descent flux equation has the prescribed unit `C` on the
remaining additive constant of `U_S` and eliminates it by a literal graph
substitution. This is valid over nonreduced bases.

Geometrically this constant is the unique `dt/t` flux mode of the local
weighted-symplectic recurrence.

## 4. Zero source is an exact formal Hamiltonian orbit

`007-formal-exact-hamiltonian-orbit.md` proves that every same-contact formal
pair has one unique formal straightening

    Z=z+sum_(r>=1) a_r(z)t^-r,
    T=t*(1+sum_(r>=1) b_r(z)t^-r)

such that

    F=T^alpha h(Z),
    G=T^beta k(Z).

At each new order the coefficient matrix is

    [[h', alpha h], [k', beta k]]

with determinant the prescribed unit `C`; hence construction and uniqueness
are literal and commute with arbitrary base change.

The complete source equation is equivalent to

    T^(S-1) dZ wedge dT=t^(S-1) dz wedge dt.

After the flux mark from note 006 is imposed, the straightening factors
`t^-1`-adically into homogeneous Laurent-polynomial Hamiltonian flows.
Therefore the source-class problem is exactly a **marked Hamiltonian-orbit
intersection problem**, not an unresolved local differential recurrence.

Nontrivial finite Hamiltonian Laurent shears exist and are kept as hostile
controls. Zero source does not imply the straightening is trivial.

## 5. The straightening coordinate is exactly the terminal eigenfunction cover

`008-straightening-is-terminal-eigenfunction-cover.md` identifies the above
straightening with the independently developed R12-04 algebraic cover.
Choose `a,b` with `am+bn=1`, and put

    zeta=G^m/F^n,
    r=F^a G^b,
    psi=k^m/h^n,
    R0=h^a k^b.

Then exactly

    zeta=psi(Z),
    r=T^D R0(Z).

Writing `Theta=T^-1`,

    Theta^D=R0(Z)/r.

The target Euler derivation is

    V=(T/D) partial_T,

so the uniquely normalized terminal eigenfunction is

    Yhat=T^-H.

Thus the source-class, Hamiltonian and R12-04 globalization routes are the
same problem in different coordinates.

The exact source-deck substitution is also recorded. A high centre term whose
exponent is nontrivial modulo the source-cover degree can move the selected
terminal valuation, so local uniqueness at one completion does not imply deck
invariance there. Even on a stable completion, fixedness in a completed field
does not imply rationality in the global field.

## 6. Constant angular modes are gauge for the globalization object

`009-angular-translation-gauge.md` proves that

    (Z,T) -> (Z+c(T^-1),T)

preserves the weighted symplectic form and leaves `T^-H` **exactly unchanged**.
Every monomial `c_j T^-j` is Hamiltonian for `j!=S`; `j=S` is the unique
logarithmic flux mode already killed in note 006.

There is a unique triangular gauge in which every positive-order Z-row has
zero angular constant. This removes all remaining constant angular modes from
the **eigenfunction rationality question**.

It does NOT authorize dropping them from the literal H9 incidence ideal:
original endpoint/image marks are not gauge invariant and must be transported
through the explicit substitution if this gauge is used there.

## 7. Symmetric descent is not branch descent

`010-symmetric-traces-do-not-select-the-terminal-branch.md` removes another
possible shortcut. If

    H/D=H0/D0

in lowest terms, then

    Yhat^D0=R0(Z)^H0/r^H0.

So the minimal radial Kummer ambiguity disappears after the `D0`th power. What
remains is purely the angular extension `C(Z)/C(psi)`.

Traces, norms and elementary symmetric functions of this element all descend,
but by definition they are invariant under permutation of the angular
conjugates and therefore cannot select the normalized branch `Z=z+O(t^-1)`.

In the exact contact

    h=z^2+1,
    k=z^3+3z/2,
    psi=k^2/h^3,
    R0=k/h,

one finds in the six-dimensional angular algebra

    Tr(R0)=Tr(R0^2)=Tr(R0^3)=0,
    Tr(R0^4)=-3 psi^2/(psi-1),
    Norm(R0)=psi^3/(4(psi-1)).

Thus even several low power traces can vanish identically while the algebraic
branch is nonzero and invertible.

## 8. Exact integrating factors still do not select the branch

`011-normalized-integrating-factor-obstruction.md` uses the intrinsic
polynomial one-form

    eta=D(nQ dP-mP dQ).

In straightened coordinates

    eta=C T^S dZ,
    eta/(FG)=-D d log zeta.

The normalized factor

    mu_*=T^-S=h(Z)k(Z)/(FG)

makes `mu_* eta=C dZ` exact and has leading terminal coefficient one.
However exactness is not special: for every nonzero integer `q`,

    mu_q=zeta^q/(FG)

is a rational exact integrating factor with

    mu_q eta=-(D/q) d(zeta^q).

Under the reviewed closed-invariant-field input, every rational eigenfunction
of weight `-(m+n)` is `f(zeta)/(PQ)`. Matching the normalized leading row of
`T^-S` would force

    f(psi(z))=h(z)k(z),

which the mixed terminal fibre forbids. This is an equivalent Sol consumer,
not the missing producer.

So the unresolved datum is the **normalized nonsymmetric angular branch**, not
closedness, exactness, a Kummer root, or a symmetric invariant.

## 9. Exact remaining theorem

The strongest remaining producer in this lane is now:

> Starting from the COMPLETE finite original-image equations, both endpoint
> graphs, deck/root/source marks, pair-tail equations and H6/U1 incidence,
> prove that the normalized nonsymmetric angular branch descends to the
> original field; equivalently force one of
>
>     T^-H,
>     T^-S,
>     W(T^-H)/T^-H = g0(Z)
>
> into `C(x,y)`, or produce the equivalent literal `kappa`-saturation
> certificate on the transformed marked Hamiltonian orbit.

The logarithmic scalar is the weakest known sufficient version. R12-04 proves

    W(Yhat)/Yhat=g0(Z)

for an explicit polynomial `g0`; the independently reviewed R12-05 Sol scope
then excludes the terminal state if this one scalar descends.

No argument presently written in this branch proves that descent. Symmetric
traces/norms cannot; local deck fixedness cannot; exactness of the weighted
one-form cannot. A valid terminal proof has to visibly consume the nonsymmetric
endpoint/image information or an equivalent stable-lattice/different theorem.

On the H9 side the equivalent obligation is to prove that the transformed
complete marked Hamiltonian-orbit ideal is `kappa`-saturated unit, retaining
the response resonances, high quotient/escape modes and all transported marks.
The nilpotent/Fitting theorems in 003-004 then turn explicit witness data into
literal certificates.

## 10. Executed verification

Recorded full runs in this packet:

| checkpoint | assertions |
|---|---:|
| initial source-class suite | 246 |
| aggregate Fitting suite | 22 |
| capped response normal form | 238 |
| polynomial-descent flux | 47 |
| formal Hamiltonian orbit | 56 |
| straightening/eigenfunction bridge | 12 |
| angular translation gauge | 37 |
| symmetric trace selector | 13 |
| normalized integrating factor | 29 |
| **TOTAL** | **700** |

All 700 recorded assertions passed. The prior R10 packet's 539 assertions were
read as prior-run evidence and were not reexecuted here.

One initially committed angular-gauge regression fixture exceeded the local
symbolic-expansion budget before completing; it produced no assertion failure.
The fixture was simplified without changing the theorem, recommitted, and only
then was the recorded 37-assertion full run made. This is preserved in
`angular-gauge-results.json` rather than hidden.

The whole-repository promotion/freeze gate and Lean verification were not run
for these author proofs. Independent review is still required. The shared root
`PLAN.md`, root proof graph, main, max and sibling branches were not modified by
this lane.

## 11. Publication checkpoints in this continuation

Important continuation commits include:

- `5297d4d3b9c1cb19ec4ceb007f5d818e6a4d0881` — capped-response predictions.
- `a4f9646bf4c5dd5699d6d929153158381a62a16c` — cap-preserving response normal form.
- `cbaa6117a5e575ed12b0aa4d814184331313e94c` — flux predictions.
- `d047a73743b17e1b18df1e985245261c99e4b977` — exact polynomial-descent flux theorem.
- `dffc5acfc09287a5c84f69f92094a33701d6a9e4` — formal exact Hamiltonian orbit.
- `360ac5ce1a071a859f8470c62015d33273e1866f` — corrected straightening/eigenfunction bridge.
- `da960887856e47aa428d9b3dff1b1e9df455ac15` — angular translation gauge.
- `77ce881184b77915a02aa694de81dedc6513b335` — trace/norm branch-selection obstruction.
- `90fd7e4ea503444f4ced44a62006b8d2feaa1e2d` — normalized integrating-factor obstruction.

Every checkpoint was pushed to the assigned worker branch. `proof-graph.yaml`
contains the current exact dependency graph and keeps all three terminal
producers OPEN rather than hiding the remaining branch-selection theorem.
