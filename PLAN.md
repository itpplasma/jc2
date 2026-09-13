# JC2 — sole live dashboard

## Terminal target and evidence status

Target: prove original unrestricted plane Jacobian Conjecture over C, including
all four polynomial inverse identities, or exhibit an exact genuine Keller
counterexample.

**Original unrestricted JC2 remains OPEN.** New mathematical arguments are
AUTHOR PROOF unless explicitly independently reviewed. Exact symbolic/modular
checks are replay evidence, not independent review or proof promotion.

Permanent guardrails:

- never restore the beta=9 `R3` `s-1` degree drop;
- never set unproved post-scalar tail rows to zero;
- never restore the immediate endpoint-linear transversality detector;
- never infer Laurent order from leading D-degree;
- never discard coefficient-zero strata by saturation;
- never identify coefficient, source-root and Keller-sheet covers;
- never infer global square-convolution from endpoint square-convolution;
- never apply smooth Picard rigidity directly to a singular spectral curve;
- never promote coefficient-field descent to original-plane polynomial descent;
- never revive the falsified claim that the higher-band `j=2,j=3,...` rows
  form a uniformly integrable coefficient recursion.

## Residual two-line setting

The active reduction has primitive two-line top forms

    P_top=(x^alpha y^beta)^p,
    Q_top=(x^alpha y^beta)^q,
    0<alpha<beta, gcd(alpha,beta)=1,

with rectangle/strip, marked descent, both proper-power endpoints and the full
Jacobian equation retained. The eight minimal total-degree tuples are recorded
in `research/counterexample-target-20260910/TARGET.md`; the two cheapest are

    (alpha,beta,p,q)=(4,5,8,12),
    (alpha,beta,p,q)=(5,7,6,9).

### Literature status of the cheapest tuples — updated 12 September 2026

Both cheapest tuples have ordinary total-degree pair `(72,108)`:

    8*(4+5)=72,   12*(4+5)=108,
    6*(5+7)=72,    9*(5+7)=108.

Guccione--Guccione--Horruitiner--Valqui, arXiv:2204.14178 (2022), discard all
hypothetical plane-counterexample degree pairs with maximum degree below 125
except `(72,108)` and its transpose. The public 2026 record then contains exact
exclusions of that residual degree pair. The current scoped priority record is
B. Helali, *Exact Computer-Assisted Exclusion of the (72,108) Frontier in the
Two-Dimensional Jacobian Problem*, released 21 July 2026,
DOI `10.5281/zenodo.21479814`; later independent structural/exact treatments
include `wstrinz/plane-jacobian-72-108`, `Kakarottoooo/jacobian-2d-research`
and the 3 August 2026 SuperMind degree-125 treatment. See
`research/general-pq-carry-20260911/LITERATURE.md` and `PROVENANCE.md` for the
scoped audit and explicit source-confidence boundary.

**Therefore `(4,5,8,12)` / `(5,7,6,9)` beta5/beta7 work is regression,
mechanism testing and independent structural refinement, not the live global
JC2 degree frontier.** No fixed-tuple closure in total degree `(72,108)` may be
advertised as the first exclusion of that degree pair or as the first raising
of the lower degree frontier from 108 to 125.

The live novelty/frontier allocation is family-level: arbitrary-`p,q`
tail-to-digit production, universal endpoint/order structure, saturated balance
and factor-lattice control, two-ended transport, nonprimitive endpoint closure,
and higher-band mechanisms that apply beyond `(72,108)`. The August 2026
`(75,125)` public draft by W. Strinz is an important next-frontier stress test:
it reports exact root-jet obstructions but still has nonempty
positive-dimensional deeper-contact strata and does not close `(75,125)`.

Cost ordering remains a research heuristic only and never narrows the terminal
quantifiers.

The arbitrary-p,q producer has a permanent family-level negative control:
for every `p>=2`, the coprime line `q=2p-1` with `beta=2` has
`A=(t^2)^p+c(z)t`, zero canonical rows `R_1,...,R_(p-1)`, a nonzero
`R_p` carrier and nonzero scalar bracket locally, while `C_0=c(z)t` remains a
digit defect. Thus canonical tail equations plus the scalar carrier do not
imply digit-defect divisibility. The source chart does reject this particular
one-digit family globally: the required carrier would force
`binomial(lambda,3)c(z)^3=eta*z`, impossible in `C(z)` by the `z`-valuation.
The missing producer must still couple arbitrary digit states to both
proper-power endpoints, source-root action and original-plane descent. Replay:
`check_arbitrary_pq_tail_digit_defect_countercontrol.py`.

The one-active-digit producer mechanism is now classified for the full range
`p<q<2p` under a single retained Magnus column and `D=t^beta`. Monotonicity of
the canonical indices forces the unique pattern
`h=0, beta=2, a=1, q=2p-1`; its carrier is cubic in `c(z)` and is excluded by
`3*ord_0(c)=1`. Thus this rank-one mechanism is removed, but multiple active
digits, moving `D`, coincident-index cancellation and the digit-discriminant
branch remain the first unresolved producer cases. Replay:
`check_one_active_digit_producer.py`.

An exact multiple-digit collision control now realizes the next weaker
survivor: at `p=4,q=7,beta=2`, `D=t^2+1` and `C_0=C_1=C_2=t`, nine retained
Magnus columns can have `R_1=R_2=R_3=0` and `R_4=t`. The raw deficit weight six
already has three colliding multi-indices, so an index-by-index cancellation
argument is unavailable. This is coefficient-algebra evidence only; source
characters, both endpoints and original-plane descent remain untested. Replay:
`check_multiple_digit_collision_countercontrol.py`. An independent `p=3,q=5`
all-active calibration in the same replay has `R_1=R_2=0` and nonzero
`R_3=-136t/2187` with squarefree `A`, so the collision mechanism is not tied to
the p=4 factor pattern. The same replay now closes one source-compatible
`p=3,q=5,beta=2` six-mode deformation with `x=z^2`, `w=zt`, and
`C_0=C_1=w`: an exact six-by-six minor of the `R_1,R_2` coefficient matrix is
`20/531441`, stable through root-block cutoff 20, so those rows force every
effective mode to vanish. The same replay closes the full scalar family
`C_0=kappa_0 w`, `C_1=kappa_1 w` whenever `(kappa_0,kappa_1)!=(0,0)` using
complementary minors `20*kappa_1^10/531441` and `20*kappa_0^6/729`; the
all-zero digit stratum is retained. The full degree-one source-compatible
family `C_0=zt(u+v*x), C_1=zt(r+s*x)` is also closed by exact carried
coefficient identities, with only the all-zero digit stratum retained. The
source-compatible p=4 collision is closed by the stable exact minor
`-2835/34359738368` across the first three blocks. Arbitrary
source-compatible multiple-digit states, moving `D`, endpoints and
original-plane descent remain open. Replays:
`check_multiple_digit_collision_countercontrol.py` and
`check_p3_source_linear_digit_rank.py`.

An independently corrected moving-`D` probe samples the `q=2p-1,beta=2`
source chart for `p=3,4,5`, with quadratic, linear, constant, and zero
digit-degree strata. The exact carry uses the correct weight `p-h`; all three
nonzero sampled strata have full rank on the pre-scalar rows, while the zero
stratum retains exactly the negative-mode columns. This is rank-open finite
evidence only, not universal closure. Replay:
`check_moving_D_p345_source_strata.py`.

The transport boundary is now deeper than any fixed finite row budget. With
`H=z+gamma*x/6`, `V=gamma^2*z/6+x`, `U=H*V`, `R=H*S` and
`Q=H*V^2-x^2*S`, an exact polynomial recurrence constructs `S` with every
bracket row through `x^60` zero. The fresh-jet operator is
`2z(3z*d/dz+k-3)`, nonresonant for the checked orders. This remains a finite
formal common-factor control: it does not supply source compatibility, the
opposite endpoint, or plane descent. Replay:
`check_long_bracket_row_countercontrol.py`.

## Universal D-adic framework

For the monic approximate p-th root D,

    A=D^p+sum_(h=0)^(p-2) C_h D^h,  deg C_h<beta.

The canonical negative tail is

    S_-=sum_(k>=1) R_k D^-k,
    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,  rho in C,

and no later `R_k` is set to zero. Proper-power endpoints compress the digit
state to gcd-root digits. In the 2:3 branch the corresponding two-ended square
defects have strict support loss at both ends; global vanishing of all defects
would force `A=G^2` and contradict the nonzero scalar Jacobian.

**Universal digit-producer target:** force all two-ended defects to vanish, or
force strict degree loss, from the canonical pre-scalar equations for arbitrary
admissible `p,q`.

The W4 deep-tail/dual-prime search packet is a discriminator only. It may falsify
candidate mechanisms; it is never mathematical evidence by itself.

For every `p=2d`, the square-convolution digit defects are exactly, up to an
invertible triangular rational change, the `d` coefficients of the Euclidean
square remainder `N` in `A=H^2+N`. Thus forcing the square defects to vanish and
forcing the square-core normal defect to vanish are the same 2:3 producer, not
independent mechanisms.

The same global normal defect has exact two-ended support. Writing its
coefficient exponents as `e=alpha*k+beta*m`, zero-end order `rho_0` and
infinity slope `theta=(alpha-sigma)/beta` give

    rho_0-k <= m < -theta*k,
    M_k=max(0,k-rho_0-floor(theta*k)).

Outside the pure-monomial infinity root, `theta=a/h` has `h<=g`, so each tuple
has a finite Newton-support list. The endpoint order trichotomy also holds at
the infinity Newton valuation, with nonprimitive divisibility modulus
`kappa/gcd(kappa,e)`. These are AUTHOR PROOFS, not yet a support-emptiness
theorem.

The support count has now been compressed to one exact family criterion:
because `0<=theta<1`, `M_k` is nondecreasing in `k`; hence

    rho_0+floor(2g*theta)>=2g

deletes every normal-defect coefficient and forces `N=0`, contradicting the
nonzero scalar Jacobian on an actual square-core branch. The remaining support
problem is therefore the strict reverse inequality together with the separate
pure-monomial infinity stratum. Replay:
`check_two_ended_support_total_criterion.py`.

The endpoint trichotomy also shows this criterion cannot delete an ordinary
sub-scalar balance: `rho<5delta/3<2delta`, while `theta<alpha/beta` puts the
support-emptying threshold above `2delta`. The saturated balance core therefore
still needs two-ended transport or a non-scalar producer.

The pure-monomial infinity stratum now has an exact infinite hostile control.
For `(alpha,beta,d)=(4,5,4M)`, the saturated data and a one-step square lift
meet the marked zero endpoint, strict total-degree loss at infinity, and the
componentwise Kummer identity, including every zero-resultant component. The
first leading bracket row vanishes, but the next row is
`7M*gamma*T^3*E^2*(7E*T'+2T*E')`, nonzero before scalar order. Thus the recorded
structural outputs do not collapse the defect; the missing bridge is universal
intermediate-bracket transport on this pure-monomial/Kummer-degenerate stratum.
Replay: `check_pure_monomial_infinity_balance_countercontrol.py`.

The raw producer boundary is also explicit. An exact p=2,q=3,beta=2 block
model has `R_1=0`, `R_2=sigma*t+rho` with `sigma!=0`, and nonzero square digit
`C_0`; its source-compatible repair misses the required scalar monomial and
the opposite proper-power endpoint. Thus canonical tail shape and ladder
identities alone cannot force composition. Replay:
`check_pre_scalar_tail_defect_countercontrol.py`.

A moving-approximate-root diagnostic now sharpens the arbitrary-`p,q`
producer blocker. At `p=3,q=5,beta=2`, with all normalized indices
`{-2,-1,1,2,4,5}` and all six constants nonzero, an exact noncomposition
state has `R_1=R_2=0` and `R_3=sigma*t` with `sigma!=0`. The fixed-`D` digit
Jacobian has rank four, but the two coefficients of a varying quadratic `D`
create mixed null tangents; one preserves the scalar constant and changes
`sigma`. After restoring the complete polynomial part, the first-order
bracket is the constant `14077/14178`, and the exact invertible Jacobian
recursively integrates it to an all-order formal `C[[z]]` Keller lift. This
is a diagnostic boundary rather than a counterexample: the missing producer
step is specifically to use endpoint/source/original-plane descent to prevent
these `D`-compensated formal branches from globalizing. Replay:
`check_varying_approximate_root_digit_compensation.py`.

The same checker now applies the first finite-support annihilator to that
formal component. For `alpha=1,beta=2`, the signed-strip constraint on the
`t^4` coefficient is `E(E-2)(E+2)u_2=0`, but exact third-order implicit
differentiation at the witness gives
`122237656902332364182960/44774997671276071986717 != 0`. Thus this smooth
carrier component cannot globalize with the required Laurent support. It is a
component-specific discriminator only; the uniform support/descent theorem
over all Magnus strata and both endpoints remains open.

The finite-support step itself is now recorded uniformly. If
`uhat_j=z^(Delta*j)u_j` is in `C[x]`, `x=z^beta`, with `deg_x uhat_j<=j`, then
every normalized coefficient satisfies
`prod_(r=0)^j(Delta*E+Delta*j-beta*r)u_j=0`, where
`E=(z/Delta)d/dz`. This retains every allowed source-character mode and gives
an exact component test for a nonzero residual. It does not establish the
hatted hypotheses on a carrier component, nor handle digit-discriminant,
singular/vertical, endpoint, or two-ended descent branches. Replay:
`check_source_character_finite_support_annihilator.py`.

A fully weighted endpoint replay now gives a useful mode-specific
discriminator. At the primitive cube endpoint for `p=3,q=5,beta=2`, with
arbitrary polynomial hatted `Dhat=w^2+delta(x)` and both degree-one digit
polynomials, the all-nonzero calibration
`(a_-2,a_-1,a_1,a_2,a_4,a_5)=(2,3,5,7,11,13)` has no nonzero scalar slope at
the expected `x^8` row: the pre-scalar rows and the below-boundary scalar rows
force the `x^8 w^-5` coefficient to vanish. This includes hatted arcs whose
unscaled coefficients have poles, so it is not the retracted ordinary tangent
detector. It remains a finite mode-vector regression only; other Magnus zero
strata, arbitrary `p,q`, and original-plane descent are open. An independent
exact certificate now verifies the finite implication: a branch-free power
identity and a degree-seven Macaulay/Bezout identity over `Q` put the
candidate slope in the radical of the retained finite row ideal, with no
saturation. Replay:
`check_beta2_weighted_endpoint_carrier.py` and
`check_beta2_weighted_endpoint_carrier_certificate.py`.

On the diversified saturated-balance route, the coprime nonconstant `S=1`
square-lift class is now closed at its first intermediate bracket row. For
`D=T^2 E^2`, the exact one-step square lift with correction `T*E` at the
half-remainder timing `rho=2m` has row

    7*gamma*T^3*E^2*((3delta-5m)*E*T'
      +(delta-2m)*T*E').

The coefficients cannot both vanish (`2A-5B0=7delta`), and coprimality of
nonconstant `T,E` makes the logarithmic derivative impossible to integrate to
a constant. Thus every such lift with `m<5delta-6m` is rejected before the
scalar row. The pure-monomial family is recovered at `delta=4M,rho=2M,m=M`.
This is a conditional one-step theorem: extra `H`/`R` jets, `S!=1`, other
remainder timings and multiple corrections remain the actual transport gap.
Replay:
`check_one_step_saturated_square_lift_bracket.py`.

The same half-remainder computation now extends to arbitrary saturated `S`.
If `D*S^3=T^2*E^2`, `gcd(T,S)=1`, and `G=D*T^3` is primitive, the first row
reduces primewise to

    (3delta-5m)t +(delta-2m)e +(3m-2delta)s=0,
    7m<5delta.

The complete sign partition in `one-step-saturated-square-lift-ufd-transport.md`
forces every such solution either to make `G` a proper power or to make it
constant. Hence all frozen-`H/R` half-remainder one-step square lifts are
rejected before scalar order, including nonconstant `S`. The remaining
transport gap is extra `H/R` jets, simultaneous corrections, nonsquare first
remainders and the opposite endpoint. Replay:
`check_one_step_saturated_square_lift_ufd_transport.py`.

The proper-power zero-resultant boundary has an exact hostile control as well.
For arbitrary nonconstant `W`, `m>=1`, and `R=W^4`, the square equation admits
the first correction `s=W^2+cW`, so square-only transport cannot force the
half-remainder (`TE`) alignment. With the exact normalized bracket at
`delta=rho=2m`, however, the first intermediate row is
`-gamma*m*W^3*(5c+7W)*W'`, nonzero for every constant `c`; this displayed
proper-power family is rejected before scalar order. The remaining gap is the
universal bracket classification with extra `H/R` jets, nonsquare remainders,
other timings and the opposite endpoint. Replay:
`check_proper_power_square_syzygy_countercontrol.py`.

The frozen-jet bracket route also has a precise negative control. With
`T=w`, `W=w^6+4`, an extra `H`-jet and a nonsquare remainder, the exact square
lift has zero first bracket row for every `m` and `delta`; at `m=1,delta=2`
the next row is
`(gamma^2/6)(w^6+4)(3w^12+2w^6+2)`, nonzero before scalar order. Hence the
universal transport target must classify the first nonzero defect row after
quotienting by `H`-jet tangents; raw first-row nonvanishing is false. Replay:
`check_extra_h_jet_bracket_countercontrol.py`.

A distinct delayed-`R` control sharpens the same transport boundary. With
fixed `H=W`, `r=W^7`, and a variable first remainder jet, the exact square
system has `B_m=0` at `delta=rho=2m`, while
`B_(2m)=-(gamma^2*m/3)(3c^2+8cW-6W^5+5W^2)W^3W'`, nonzero for nonconstant
squarefree `W`. Thus the first-row/first-square data do not force alignment;
the missing theorem must transport delayed `R` jets at the first nonzero defect
order, retaining zero-resultant components. Replay:
`check_delayed_r_jet_bracket_countercontrol.py`.

The nonprimitive zero-resultant boundary has an exact all-order kernel. With
`delta=3,rho=2`, `H=w^3`, `V=gamma^2*w/6`, and
`S=w^3+c*x^3`, the square lift is source-invariant in `x=z^2,w=zt`, has no
marked Rees pole, and its entire normalized bracket vanishes because the
remaining factor is the total-degree Euler operator applied to a cubic `S`.
This is a reusable hostile control for any extension of primitive Sigma
transport to nonprimitive carriers; replay:
`check_delayed_fresh_jet_rees_countercontrol.py`.

The deeper common-factor replay pushes this boundary past nine intermediate
rows. With `H=w+gamma*x/6`, `U=H*V`, `R=H*S`, and
`Q=H*V^2-x^2*S`, explicit polynomial `S`-jets give
`[x^j]B=0` for `0<=j<=9`, but `[x^10 w^0]B=gamma/72`, independently of fresh
polynomial order-ten `V,S` jets. This is a reusable exact hostile control, not
a Keller branch; universal transport must still use all rows, both endpoints,
source characters and plane descent. Replay:
`check_deep_common_factor_bracket_countercontrol.py`.

A second higher-band control retains a nonconstant factor-lattice term. For
`T=w^(2M)-1`, `E=w^(2M)(w^(3M)-2)`, `F=w^f+3`, the saturated data
`G=T^5E^2`, `r=T^2E^2F^6`, `q=gamma*T^3E^2F^4`, and
`n=(gamma^2/6)T^4E^2F^2` have zero leading scalar row at
`delta=4M,rho=2M`, but their first intermediate row is the exact nonzero
logarithmic expression in the attached note. The same family has an exact
`x^(-6M)` Rees pole at the marked endpoint. Replay over `M<=8, f<M`:
`check_higher_band_factor_tail_countercontrol.py`.

## Primitive 2:3 square core

For `p=2d,q=3d`:

The `d=1,2` sectors, hence `(p,q)=(2,3)` and `(4,6)`, are already closed in
this aligned chart by the QUOTED/CHECKED arithmetic intake: their source
invariants are respectively `(A_inv,C_inv)=(2,3)` and `(4,6)`, so Moskowicz
Theorem 2.7 applies. This is external prior art, not a new internal producer
and not a terminal unrestricted-JC2 result. The live internal square-core
work therefore concerns `d>=3` (and the arbitrary-`p,q` producer), while
retaining `d=1,2` as regression checks.

1. primitive `lambda!=0`: CLOSED AS A SEPARATE BRANCH by the constant target
   translation `A'=A+2lambda/3`, which sends `lambda` to zero while retaining
   every later column and preserving all residual hypotheses;
2. primitive `lambda=0`: globally `B=(A^(3/2))_+` after the endpoint gap;
3. nonprimitive `G=J^e`, `e>1`: OPEN. The earlier inference that complete
fractional endpoint powers restrict the surviving polynomial columns to a
`d/gcd(d,e)` lattice is retracted: a fractional power can have a nonzero
polynomial part. Therefore the advertised `3e-3` count, the two-ended
`c_*=gcd(d,e_0,e_inf)` intersection, and the `c_*=1` square-core reduction
are not currently established. Exact control:
`check_nonprimitive_positive_part_countercontrol.py`.

The conditional common-power descent remains available only after identifying
the COMPLETE retained `B+S_-` as a rational Kummer element and proving its
original-plane field membership. The exact stabilizer consumer is recorded in
`full-kummer-stabilizer-descent.md`; no endpoint-support lattice is promoted
in the meantime. Its source-equivariant hostile example shows that source
invariance and endpoint regularity still leave a nonzero Kummer projection.

Conditionally, within a separately specified nonprimitive 2:3 stratum with a
common endpoint exponent `c_*>1`, the lowest retained positive column has an
exact one-end valuation: if `m` is the smallest retained index in the
`Y=A^(1/(2c_*))`
polynomial with nonzero Magnus coefficient, then at an endpoint
`G=J^e`, `c_*|e`, the first local deformation `C` obeys

    J^((e/c_*)*max(0,2c_*-m)) | C,

provided no canonical negative-tail pole can cancel that row. For `c_*=2`
this is the `J^3/J/no-divisibility` table already seen at beta5 `e=2`.
Under the canonical fourth-root normal degree bound, the `m=1` case further
kills that first local normal coefficient; the `m=3` case leaves a factor-one
normal jet and the `m=5` case is unrestricted at this order.
Equivalently, retaining the complete active positive polynomial gives the
one-end coefficient-field UFD relation

    J^((e/c_*)*(2c_*-1)) | C P'(J^(e/c_*)).

After factoring `P'` at its lowest active mode, its residual factor is coprime
to `J`, so this is exactly the displayed `m`-valuation, with no saturation of
zero coefficient strata. This relation is unscaled. In the hatted strip, put
`L=d*Delta/c_*`: a normal slice `C_s` contributes the `ell`-mode in row
`s+(3c_*-ell)L`, so all retained modes form a delayed convolution rather than
one `C_s P'(J^(e/c_*))` row. At the marked factor every such mode exactly
saturates the source-descent bound. The next unsupported bridge is therefore
triangular isolation from later slices, nonlinear terms and canonical tails,
followed by a valid comparison of the zero and infinity local jets. Replay:
`check_nonprimitive_first_retained_mode_valuation.py`.
The zero and infinity deformation coefficients are different local jets, so
this does not yield a product divisibility or global power descent.

A conditional repair isolates the exact nonprimitive missing premise. If the
finite Kummer polynomial `P_c(Y)` is first identified exactly with the full
retained element `B+S_-` and then shown to lie in the original-plane fraction
field, the gcd of the common-power exponents descends `Y^g` by field equality
and normality. In particular, a `c_*=2` branch with any odd retained mode
descends the fourth root; larger gcd reduces to a smaller stratum. This cannot
yet be applied because the identity, rationality and pole cancellation of the
negative tail are unproved. The exact survivor `A=J^4+epsilon J^3`, `P=Y^6+Y^5` develops
the first pole only at order six, with coefficient
`7(64J+55)/(65536J)`. Replay: `check_common_power_field_descent.py`.

The repaired theorem now states the weakest exact `c_*>1` endpoint consumer in
`cstar-kummer-endpoint-theorem.md`. Set `N=2c_*`, keep the complete retained
`T=B+S_-` in the exact Kummer field, and form every projection

    Pi_j(T)=(1/N) sum_k zeta^(-jk) sigma^k(T).

With a commuting finite source action, use the joint projectors and require
vanishing of every character nontrivial on the explicitly identified original
plane fixed subgroup. This is the exact field-membership condition; source
invariance alone only commutes with the Kummer projections. For finite `T`,
the active support is formed after deleting zero coefficients, and

    g=gcd(2c_*, 3c_*, {ell:a_ell!=0}).

No lattice is inferred from a fractional positive part. If `A` is polynomial
and the exact field containment `K(A,T) subset Frac(C[x,y])` holds, then `Y^g`
is in that field and the monic equation `(Y^g)^(2c_*/g)=A` plus normality gives
`Y^g in C[x,y]`. The all-zero lower stratum and every zero coefficient remain
valid cases. A pole-budget eigenspace vanishing statement is recorded only as
a sufficient certificate for the full projector condition. Replay:
`check_cstar_kummer_endpoint_theorem.py`.

This repair does not construct the exact `T`, identify the global
source/Kummer fixed subgroup, or prove its two-ended projector vanishing; the
nonprimitive lane remains OPEN.

A conditional two-ended character-gap criterion now sharpens the required
projector step. On each normalized Kummer component, if every nontrivial
projector has finite form `Y^j sum(c_k z^k)`, endpoint pole budgets give the
interval `-b0-j*s0 <= k <= binf+j*sinf`, while source invariance gives
`k+kappa*j=0 mod beta`. An empty residue-class interval annihilates that
projector, and empty intervals for all nontrivial characters imply Kummer
invariance. This is exact lattice counting, but the finite-support, global
pole-budget and simultaneous fixed-field premises remain unproved for the
actual complete tail. Replay:
`check_two_ended_source_kummer_character_gap.py`.

For the cheapest nonprimitive beta5 `e=2` endpoint, retained now only as a
regression/stress-test model, the first retained-column variation couples
directly to zero negative tail. With `A=J^4+epsilon C` and all constants
`a10,a6,a2` retained,

    J^3 | C(5a10J^4+3a6J^2+a2).

Thus `a2!=0` forces `J^3|C`, `a2=0,a6!=0` forces `J|C`, and the `a10`-only
stratum imposes no first-jet divisibility. In the `a2!=0` stratum, the
completed-local coefficient recursion has unit derivative
`P'(J)==a2 (mod J)`, so the zero pre-scalar tail forces fourth-root jets to be
regular at every root of `J` through scalar order. If the same local row remains
pre-scalar at second deformation order, the remaining strata sharpen to
`J^3|(C/J)^2` in the `a6`-first case and `J^3|C^2` in the `a10`-only case; the
next a10 jet gives `J|L(8C_2-L^2)` after `C=J^2L`. These are conditional local
UFD constraints, not global fourth-power descent: the hatted rows are delayed,
canonical-tail cancellation is not yet excluded, and the zero/infinity jets
remain distinct. Replays: `check_nonprimitive_beta5_e2_first_tail.py` and
`check_nonprimitive_beta5_e2_second_tail.py`.

In the primitive lambda=0 branch write

    A=H^2+N,
    N^2=H Q+R,

then exactly

    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                         (SQ)

### Scalar remainders — CLOSED

`scalar-remainder-complete-descent.md` combines quartic integrality and the lift
PDE. For `R=c in C`,

    H^4-6AH^2+8BH-3A^2+3c=0

makes `H` integral over `C[A,B] subset C[x,y]`; normality of `C[x,y]` yields
`H,N,Q in C[x,y]`. Strict degree descent makes `(N,Q)` an automorphism in the
standing minimal-counterexample ordering. Then `H=h(N,Q)` satisfies

    h h_N+2N h_Q=0,

whose polynomial solutions are constant. Thus every scalar-R branch, including
`R=0`, is impossible.

### First intermediate band — CLOSED universally

`primitive-zero-lambda-first-intermediate-band-closure.md` proves

    g/2 < s < 2g/3

empty for arbitrary admissible `alpha,beta,d`, without squarefreeness, Cantor
classification or a fixed tuple. Earlier beta5/beta7 spectral closures remain
independent regression controls.

## Higher lambda=0 bands: retained universal structure

The live degree regime is

    2g/3 <= s < g.

`primitive-zero-lambda-higher-band-variable-tail.md` gives

    R=P(t^beta)+R_var(z,t),
    deg_t R_var <= h:=3s-2g.

If the top t-degree of R is above h, the z-dependent part of H is likewise
confined to the corresponding low-degree tail.

`primitive-zero-lambda-higher-band-top-two-integrals.md` integrates only the
first two rows. Source character kills their integration constants except in the
single congruence class. In particular:

- beta5,d=4,g=20,s=14 (`h=2`): `r2,r1` are forced, while invariant `r0`
  remains;
- beta7,d=3,g=21,s=15 (`h=3`): `r3,r2` are forced.

The corrected `j=2` row contains a genuine Wronskian. Commit `250cb5a` freezes
the resulting negative control: **continuing the coefficient recursion does not
provide a uniform higher-band closure and returns to the hard core.** Do not
restart an unbounded `j=3,j=4,...` campaign.

An infinite higher-band hostile family makes the plane-descent boundary exact.
For `M>=1` and `0<=k<=4M`, the leading data have
`(deg G,deg n,deg q,deg r)=(21M,15M+k,9M+2k,3M+3k)`, satisfy the complete
leading balanced scalar row and marked order `ord_0(G)=6M`, but
`x^(-24M)Rhat|_(w=xy)=x^(3k)y^(3M+3k)+2x^(-3M)`. Thus leading saturation,
factor lattice and marked multiplicity do not imply original-plane descent,
even beyond the excluded `(72,108)` pair. The missing repair is higher-row
`T`-adic stability or a different global descent mechanism. Replay:
`check_higher_band_rees_descent_countercontrol.py`.

A sharper exact discriminator now defeats even an all-row extension of that
shortcut at the auxiliary square-lift level. For every `m>=1`, with
`delta=3,rho=2`, take `H=w^(3m)`, `V=gamma^2*w^m/6`, and
`S=w^(3m)+c*x^3`. The square identity, source chart `x=z^2,w=z*t`, and
scalar-order marked Rees transform all remain polynomial; the normalized bracket
is exactly `(2/3)w^(4m-1)(gamma^2*x^2+9w^(2m))`
`(w*S_w+m*x*S_x-3m*S)`, hence vanishes identically. The delayed `c*x^3`
coefficient is a genuine all-order fresh-jet kernel. This is not a Keller
branch, but it proves that source covariance, marked Rees polynomiality and all
rows of this bracket do not provide transversality.
Replay: `check_delayed_fresh_jet_rees_countercontrol.py`.

## NEW: universal endpoint-order trichotomy

`primitive-zero-lambda-universal-endpoint-order-trichotomy.md` replaces the
tuple-specific beta5 order list by a family theorem.

Put

    delta=d*(beta-alpha),
    a=ord_x Rhat,
    rho=ord_x Nhat.

At a primitive endpoint, for every nonzero hatted remainder:

### Sub-scalar orders

If

    a < 5delta,

then every survivor is one of exactly two endpoint types:

1. **balance**

       a=3rho,

   with

       n^2=Gq,
       (rho-2delta)nq' +(3delta-2rho)n'q
         +2delta G r' -2(4delta-3rho)G'r=0;

2. **constant-tail resonance**

       a=4delta,
       r(w) in C*.

A uniquely leading N,Q bracket is impossible universally: its logarithmic
relation gives

    n^delta=c G^(2delta-rho),

and UFD plus primitivity forces `delta|rho`, then `rho=delta` and `n~G`,
contradicting `deg n<deg G`. A uniquely leading H,R bracket has no other
solution because it would make G a proper power or force `deg r>=deg G`.

### Delayed orders

If

    a >= 5delta,

then necessarily

    3rho=5delta.

Therefore a delayed branch exists only if

    **3 divides delta**,                                  (DELAY)

and then it has the single possible normal order `rho=5delta/3`.

Consequences for the eight recorded minimal-degree tuples:

- delayed branches are impossible outright at `(1,8,8,12)`, `(2,7,8,12)` and
  `(4,5,8,12)`;
- each of the other five tuples has at most one delayed normal order.

For the beta5,s14 regression model, `delta=4`. Hence the formerly open
`a>=20` branch is completely deleted. The only endpoint types produced by the
trichotomy are balance orders `a=3,6,9,12,15,18`; later jet arguments close
`a=3,6,9,18`, while the constant-tail `a=16` and the scalar equality/delayed
branches are removed by the absorption and scalar-equality theorems below.

Exact arithmetic replay:
`check_universal_endpoint_order_trichotomy.py`.

## NEW: bounded cube-defect theorem for balance orders

`primitive-zero-lambda-balance-cube-defect.md` attacks the balance equation as
a family, rather than checking the remaining orders separately.

At a root of G put

    A=ord G,  B=ord q,  C=ord r.

The N,Q and H,R local orders are respectively

    (A+3B)/2-1,
    A+C-1.

If one term is earlier its coefficient gives an exact multiplicity ratio; if
the orders tie, `3B=A+2C`.

In particular, away from `r=0`, whenever

    rho < 4delta/3  or  rho > 3delta/2,                  (NONRES)

every root of G has

    **A=3B.**

Therefore all failure of cubicity is supported on the zero set of r:

    **G=T^3 D,
      D | r^2,
      deg D <= 2 deg r.**                                (CUBE-DEFECT)

The complete leading balance is now known to be saturated. For arbitrary
polynomial data with the displayed quotients polynomial,

    n=q^2/(6r),  G=q^3/(36r^2)

satisfy both `n^2=Gq` and the full balanced bracket identically for every
`delta,rho`. The beta5 degree-sharp primitive example

    r=w^2,  q=c*w^3*(w^5+1),  G=w^5*(w^5+1)^3,  c^3=36

also satisfies the marked factor. Thus the leading balance plus one-end marked
descent cannot kill `D`; this route is a permanent negative control. A next
jet, genuine opposite-end transport, or a different global producer is needed.

`balanced-leading-first-integral.md` proves this saturation is forced, not just
available. With

    y=nq/(Gr),

the balanced bracket reduces exactly to

    y'=(y-6)[(4-3rho/delta)G'/G-r'/r].

Integration gives `nq-6Gr=C G^mu`, where `mu=5-3rho/delta`. Primitivity kills
nonintegral powers of `G`, and the degree bounds kill every integer `mu>=2`.
Thus `C=0` for every balance except the single order `rho=4delta/3`; at that
order the only freedom is the constant shift `r -> r+C/6`. In all cases an
effective remainder `r_eff` satisfies

    **nq=6G r_eff,
    q^3=36G r_eff^2,
    n=q^2/(6r_eff).**

The leading balanced equation therefore has no unresolved classification
problem. The shift is only an endpoint coefficient statement, not a full-branch
coordinate transformation.

`saturated-balance-ufd-parametrization.md` gives the complete polynomial
factorization of this forced leading family. There are coprime polynomials
`D,T,S` and a fixed `gamma^3=36` with

    **G=D T^3,
    r=D S^3,
    q=gamma D T S^2,
    n=(gamma^2/6)D T^2 S.**

The common factor `D` is the exact primewise minimum of `G` and `r`; `T` and
`S` carry the two cubic excesses. If `deg r<3`, then `S` is constant, so the
beta5 low-balance data sharpen to `G=r T^3`, `q=gamma r T`,
`n=(gamma^2/6)r T^2` with `deg r=2,deg T=6`.

`balanced-twisted-cubic-cone.md` packages the same equations as the three
rank-one minors for `(G,n,q,6r_eff)`. This is a structural target for the
next-jet deformation and two-ended support problem, not a closure: the cone is
singular and a lifted polynomial path may leave it.

`balance-degree-quantization.md` turns the saturated equations into a finite
degree ladder. If `h=3s-2g` and `k` is a nonnegative integer, every primitive
pre-scalar balance has

    **deg r=h-3k,
    deg n=s-k,
    deg q=2s-g-2k,**

with `0<=k<=floor(h/3)`. In particular a fixed high-degree beta-step mode
cannot lead a balance when it lies above `h`.

The stronger `primitive-balance-factor-degree-lattice.md` combines this with
the UFD factors. Writing `ell=deg S` and `m=k+ell`, the primitive types are the
finite triangular set `0<=k<=m<=floor((h-1)/3)`, with
`deg D=h-3m>0` and `deg T=g-s+m`. The positivity of `deg D` removes the
apparent `deg r=0` row, since otherwise `G` would be a proper cube.

Consequences: beta5,s14 (`g=20,s=14,h=2`) has only
`deg(r,D,T,S)=(2,2,6,0)`, so `a=15` cannot be led by its fixed `t^5` mode;
beta7,s15 (`g=21,s=15,h=3`) likewise has only `(3,3,6,0)` after the
degree-zero row is removed. The exact replay is
`check_balance_factor_degree_lattice.py`.

The degree-lattice statements are now the universal balance cutoff: a higher
band with `h=3s-2g` has only `floor((h-1)/3)+1` primitive factor types, and
the `deg D=0` row is never primitive. This finite lattice is the input for the
next-jet/opposite-end attack below.

At beta5,s14 the four low balances `a=3,6,9,12` are forced, not merely allowed,
onto this exact saturation locus: degree and divisor comparison give
`deg(r,q,n)=(2,8,14)`, `q^3=36Gr^2`, and `n=q^2/(6r)`. They are one next-jet
problem and must not be reopened as four leading coefficient systems.

The first square-equation jet now closes the lowest member: at `a=3,rho=1`,
the saturation divisor identity gives `q|G,n`, while the `x^3` equation
`2nm=Gk+hq+r` forces `q|r`, contradicting `deg q=8>deg r=2`. Hence `a=3` is
empty. The remaining saturated balances at that checkpoint were
`a=6,9,12,15,18`; later arguments close `a=6,9,18`.

At `a=6,rho=2`, the next square and bracket jets prove `rad(T)|r` in
`G=T^3D`. The local coefficient at any root of T away from r is exactly
`-(35/3)M*s0*q0`, hence nonzero. Thus `T` has at most two distinct roots.
General marked/depressed two-root configurations remain and must not be
silently normalized to `kappa=0`.

Combining `rad(T)|r` with `q^3=36Gr^2`, markedness, primitivity and
depressedness leaves exactly three `a=6` two-root multiplicity types:

    (7,13), (13,7), (19,1),

with the second root `lambda` equal to `-7kappa/13`, `-13kappa/7`, or
`-19kappa`. In all cases `D` and `r` are supported squarefreely on the two
roots and `kappa!=0`. These three next-jet/opposite-end cases remain OPEN.

The corrected first-jet audit at a root of `D` with `M=2,4,6` has three
strict valuation alternatives and one triple tie. The strict cases require
`S=2M+W` or `V=M+W`. In the omitted triple tie
`V=S-M,H=M+S`, the order-seven bracket has the genuine continuum cancellation
`y=1/2`; the earlier claim that every non-aligned valuation is excluded was
false. Replay: `check_beta5_a6_first_jet_alignment.py`.

The aligned `a=6` cases now close. At the marked root, the relative order-two
square equation is

    **s^2+2ns2=Gv2+hv+h2q+r.**

The strict alignment list gives the old lower bounds. In the restored triple
tie, polynomiality gives `S>=M` and `ord(hv)=H+V=2S>=2M`; this is still enough
to make every term except `r` have order at least two, while `r` has order one.
If the first relative jet vanishes identically, the same comparison is
immediate. Thus the audit correction does not reopen the result: all three
marked/depressed two-root configurations
`(7,13),(13,7),(19,1)` are impossible: **beta5 `a=6,rho=2` is closed**.
Replay: `check_beta5_a6_closure.py`.

For the odd `a=9,rho=3` core, the first two square jets have the exact form

    s1=(6/gamma^2)U^2 q1+D U l,
    h1=(1/gamma)U^4 q1+(gamma/3)D U^3 l.

At a root of `U` outside `D`, the remainder-bearing third square jet makes
`l,q1` units, while the first bracket has the unique nonzero lowest coefficient
`-16M gamma`. Hence `rad(U)|D`. At a shared root, the same third square jet
forces `ord(l)=ord(q1)=0`; for multiplicity `M>=2`, the first bracket then has
the unique nonzero lowest coefficient `(-48M-2)/3`. Thus every shared root
would have `M=1`, impossible for a cubic `U` supported on the two roots of
squarefree quadratic `D`. Therefore **beta5 `a=9,rho=3` is closed**. Replays:
`check_beta5_a9_root_support.py`, `check_beta5_a9_closure.py`.

At `a=15,rho=5`, the remainder-bearing square row and scalar bracket row both
arrive at relative jet five. The scalar row integrates exactly to

    F15=sum_(i+j=5)(i-3)n_iq_j
       -2 sum_(i+j=5)(i-4)h_ir_j=cw+c0, c!=0.

But the fresh `h5` appears in the square row as `gamma D U^2 h5` and in `F15`
as `-2D h5`. At roots of `U` outside `D`, the square row cannot see `h5 mod U`
while the scalar carrier can. This is an exact negative control: quotient-only
and raw jet expansion do not constrain the residue. Leading two-ended support
is also exhausted: every monomial of `n=DU^4` has infinity threshold at least
`21/26>4/5`, so every admissible beta5 slope retains it. Replay:
`check_beta5_a15_scalar_jet.py`.

The missing degree constraint is supplied by an exact scalar-depth transport
identity. With `Sigma=N^2-HQ=x^5R` and `Z=NQ-6HR`, expansion gives

    3HB=L_H(Z)+K,

where the `x^5` coefficient of `K` is
`5(r n'+n r'-n r G'/G)`. The pre-scalar tangent normal form is
`Z=lambda*x*H+x^5 z5+O(x^6)`, and `L_H(lambda*x*H)=0`; hence the nonzero scalar
row forces

    5*kappa*(D'U-2DU')=4U^3*(2J+z5').

Thus `U^3 | D'U-2DU'`. Since `deg(D)=2` and `deg(U)=3`, the left side has
degree exactly four while `U^3` has degree nine, a contradiction. Therefore
**primitive beta5 `a=15,rho=5` is closed**. This is an AUTHOR PROOF pending
independent review; exact replay: `check_beta5_a15_full_closure.py`.

For the ordinary even `a=12,rho=4` branch, an exact pre-remainder discriminator
shows why the `a=6` proof does not immediately repeat. Outside the usual
`S=2M+W` or `V=M+W` alignments, there are five strict arithmetic resonances:

    ell=2: (M,S)=(2,7),(4,14), (M,V)=(2,5);
    ell=3: (M,S)=(4,11),       (M,V)=(4,7),

and a genuine triple-tie continuum `y=1/2`. These are the exact strata to
propagate through relative square jet four. The minimal nonlinear triple
cascade dies there with residual `-r=-1/6`, but square-only invariance is
false: an exact all-orders local square lift exists. Its bracket has the
nonzero unit normal term `E2=-8b^2r^2`; replay:
`check_beta5_a12_jet_discriminator.py`.

An independently audited local factorization now excludes every `T`-root off
the quadratic defect `D`: the first two pre-scalar bracket rows force
`delta in (u^(2M))` and `epsilon in (u^M)`, and evaluating the square factor at
a Weierstrass root gives an `x^6`/`x^4` valuation contradiction. Thus
`rad(T)|D`. Replay: `check_beta5_a12_off_defect_closure.py`.

The remaining shared-root types are now closed as well.  A regular determinant
congruence preserves the zero strata even when `D` and `T` share a root.  The
first bracket row and square rows 1–4 show that a simple `D`-root with
`M=4` or `M=6` in `T` would force the fourth square-row left side into
`(u^2)`, while its remainder side has exact order one.  The only possible
shared multiplicity pairs `(1,19),(7,13),(13,7),(19,1)` all contain such a
root.  Therefore **beta5 `a=12,rho=4` is closed**.  This is AUTHOR PROOF,
independently audited by Sol; replay: `check_beta5_a12_shared_root_closure.py`.

At `a=18,rho=6`, the first non-scalar bracket row closes the narrow resonance.
With the same saturated family `G=DT^3,r=D,q=gamma DT,n=(gamma^2/6)DT^2`, the
first square row gives

    h1=(gamma/3)T n1-(1/gamma)T^2 q1.

At every factor `pi|T`, valuation of the relative bracket row `k=1` shows that
`ord_pi(n1)<ord_pi(T)` would leave the unique nonzero lowest coefficient
`-3 gamma(4S+M+3C)`, where `M=ord_pi(T)`, `S=ord_pi(n1)` and
`C=ord_pi(D)`. Hence `T|n1`, so `T^2|h1`. The second square row then gives
`T|D h2`. Therefore every term of the scalar affine primitive

    -2nq2-n1q1+8Gr2+6h1r1+4h2r=cw+c0,  c!=0,

is divisible by `T`. Since `deg T=6`, this is impossible. Thus
**beta5 `a=18,rho=6` is closed**, including roots shared by `D,T`. The older
six-square-row countercontrol remains valid as a warning that the non-scalar
bracket is essential. Replays: `check_beta5_a18_scalar_bezout.py`,
`check_beta5_a18_closure.py`.

These affine formulas are instances of a universal scalar-row integral. At
every balance put `k=5delta-3rho`. Then exactly

    F_(delta,rho)
      =sum_(i+j=k)(rho+i-2delta)n_iq_j
       -2sum_(i+j=k)(i-delta)h_ir_j,
    F_(delta,rho)'=(8/3)J.

Thus every balance must realize a nonconstant affine polynomial by one finite
convolution. At `k=0` this recovers the closed scalar equality. This is not a
claim that later rows integrate. Replay:
`check_universal_balance_scalar_integral.py`.

The same affine convolution forces universal two-sided defect escape. If
`deg D>=2`, it is impossible that `D` divide every `(n_i,h_i)` through depth
`k`, and independently impossible that it divide every `(q_j,r_j)` through
depth `k`, since either condition gives `D|F` for nonzero affine `F`. Thus
every survivor escapes `D` on both convolution sides by scalar depth. Any
independent one-sided stability theorem would force `deg D<=1`, deleting all
factor-lattice rows with `h-3m>=2`. Replay:
`check_universal_scalar_defect_escape.py`.

The scalar-depth bridge is now exact at every ordinary balance, not only at
the beta5 `a=15` specialization. With `Sigma=N^2-HQ`, `Z=NQ-6HR`, and
`k=5delta-3rho`, direct expansion gives

    3H B_(delta,rho)=L_H(Z)+K_(delta,rho),

where `K` is the explicit eight-term fraction-field correction in
`universal-balance-sigma-transport.md`. If `Sigma=x^rho R`, its first term is

    [x^rho]K=(3rho-2k)r n'+k n r'-rho*n*r*G'/G.

On `G=DT^3`, `r=DS^3`, `n=(gamma^2/6)DT^2S`, this becomes the polynomial
expression (9) of that note. The identity is a reusable bridge only: it does
not assert `K` is divisible by `G` or close the bounded defect. Replay:
`check_universal_balance_sigma_transport.py`.

At the scalar-depth coincidence `k=rho`, the bridge gives a conditional
factor-degree criterion. If the pre-scalar transport term is `G`-divisible,
then `G|[x^rho]K`; on the saturated factor form this implies
`T^2 | (D'TS-DT'S+4DTS')`. If `deg(T)>=deg(D)+deg(S)`, degree comparison forces
that polynomial to vanish, and its rational first integral makes `S` constant,
`T` proportional to `D`, and `G` a fourth power. The primitive non-fourth-power
branch is therefore excluded under this explicit transport hypothesis. This
contains the beta5 `a=15` mechanism, where the tangent normal form puts the
transport term in the kernel, but it is not yet a universal `G`-divisibility
theorem.

The scalar coincidence can now be repaired uniformly. If `k=rho` and the
pre-scalar rows satisfy `B in x^rho`, then the indicial equation for
`Z=NQ-6HR` is

    -delta*G*z_m' +(rho-m)*G'*z_m=0.

Primitivity of `G` eliminates every fractional power, leaving only the exact
tangent mode `Z=lambda*x^(rho-delta)H (mod x^rho)`. Therefore
`G|[x^rho]L_H(Z)` and the transport identity forces
`G|[x^rho]K` without using the opposite endpoint. This is recorded and
replayed in `scalar-coincidence-sigma-divisibility.md` and
`check_scalar_coincidence_sigma_divisibility.py`. It retains repeated and
zero-resultant factors. The non-scalar nonresonant and resonant leading
controls in that replay show why this implication cannot be extended by
continuity to `k!=rho`.

There is nevertheless a conditional two-row repair. For fixed saturated data,
the primewise resonance coefficient
`c_rho=(rho-delta)d+(3rho-4delta)t` has nonzero slope `d+3t` in `rho` at
every prime of `T`. Thus two distinct Sigma orders for which `G|K_rho` holds
cannot both be resonant at a given `T`-prime; the nonresonant valuation then
forces `ord_pi(D)>=ord_pi(T)+1`, hence `T*rad(T)|D`. This is a genuine
family-level factor cut, but its missing premise is now sharply isolated:
produce two independent `G`-divisible Sigma rows for the same factor data.
The resonant one-row family remains a hostile control. Replay:
`check_non_scalar_sigma_gcd_invariant.py`.

A stratum-preserving CAS campaign emits the complete beta5 square and bracket
ideals through scalar depth at a marked `T`-root. SymPy constructs exact rows
under `uv`; Singular performs modular reconnaissance. Every nonzero assumption
is an explicit inverse equation, precision is increased before inference, and
shared-root/complementary strata remain separate. Its early `a=18`
precision-one probe was nonempty because it omitted the decisive global
valuation propagation through the first non-scalar bracket; it remains a
negative discriminator, not proof evidence. See `cas/README.md`.

The square resultant supplies a genuine higher-jet invariant without any
fixed-remainder hypothesis. For every balance

    Nhat=x^rho U,  Rhat=x^(3rho)V,

one has exactly

    x^(rho*g) Res(Hhat,V)=Res(Hhat,U)^2.

All zero-resultant strata are retained. At beta5 (`g=20`), every nonzero
resultant survivor has even positive `ord_x Res(Hhat,V)`; computing this contact
order on the saturated family remains a useful regression discriminator.

## NEW: global spectral Kummer class

`balanced-spectral-kummer-class.md` upgrades the resultant identity from a norm
statement to a componentwise function-field condition. On every irreducible
component of the moving spectral curve `Hhat=0`, a balance

    Nhat=x^rho U,  Rhat=x^(3rho)V

gives

    **U^2=x^rho V** in `C(x)(Hhat=0)`,

so `v(V) == rho*v(x) (mod 2)` at every valuation of the normalized spectral
curve. For even `rho`, `V` is a square in the spectral function field; for odd
`rho`, `xV` is a square. This retains components where the resultant vanishes
and simultaneously constrains finite points, zero-end branches and infinity.

The branchwise parity specializes to the sixth-power endpoint theorem at roots
of `G` away from `r`. It is not an ambient polynomial-square claim: the moving
spectral divisor/Picard class is the remaining obstruction. The next global
spectral target is to combine this Kummer class with marked two-ended descent
and the degree bounds on `V`, reducing any surviving square class to a bounded
divisor supported at the endpoint fibers. A conductor-headroom repair is now
explicit: if `W=U/x^floor(rho/2)` is regular away from the conductor and
`epsilon*v_i(x)+v_i(V)>=2c_i` on every branch, then the normalized Kummer root
lies in the singular spectral coordinate ring. The missing input is a uniform
conductor bound and branch-gluing control; cusp, node and zero-resultant
components show why valuation parity alone is insufficient.

The singular gluing obstruction is now exact. On
`v^2=x(x-a^2)^2`, normalization `x=s^2`, `v=s(s^2-a^2)`, the root `W=s`
has divisor `[0]-[infinity]`, supported only at the endpoint fibers, but fails
the node conductor condition because its values at `s=+a` and `s=-a` differ.
The cusp limit `v^2=x^3` retains the same failure. Thus any spectral descent
theorem must control conductor gluing characters in addition to endpoint
valuations; replay:
`check_singular_spectral_conductor_gluing.py`.

A stronger singular control survives that repair. On the cusp normalization
`x=s^2,v=s^3`, every odd `W_m=s^m` with `m>=3` already lies in the conductor
`s^2*C[s]` and in the singular ring `C[s^2,s^3]`, has endpoint-supported divisor
and satisfies `W_m^2=x^m`, yet its Kummer projector is nonzero. A separate odd
source chart fixes `W_m` while the Kummer involution changes its sign. Therefore
conductor membership plus endpoint support plus source invariance still do not
give base-field descent; a pole budget, degree inequality, or plane-membership
condition must enter explicitly. Replay:
`check_singular_spectral_kummer_character_countercontrol.py`.

The moving-square countercontrol sharpens this boundary. For an exact
nonzero-resultant family, `U^2-H*Qbar=x^rho V` makes `V` a square on every
spectral component while `V` remains squarefree in `C[x,w]`; the associated
plane polynomials retain separate endpoint powers but are not Keller. Thus
Kummer parity and endpoint data do not supply ambient square or plane descent.
Replay: `check_moving_kummer_nonsquare_countercontrol.py`.

The only normal-order interval where this conclusion need not hold is

    4delta/3 <= rho <= 3delta/2.

For beta5,s14 (`delta=4`), balance orders `rho=1,2,3,4,5` are nonresonant and
`rho=6` is the sole resonance endpoint. For `a=3,6,9,12` the leading remainder
has degree at most two, so

    **G=T^3 D2, deg T=6, deg D2=2, D2|r^2.**

Thus four formerly distinct beta5 endpoint cases have collapsed to one
low-degree cubic-core/quadratic-defect model. The degree ladder adds `a=15` to
the same `deg r=2` model (its fixed `t^5` mode cannot lead); the narrow
`a=18` resonance is now closed by its first non-scalar bracket row. The
exceptional `a=16` constant-tail branch is absorbed or empty by the next-order
theorem below.

**Current universal target:** start from the forced saturation family and prove
that its bounded defect is incompatible with the marked factor and opposite
proper-power endpoint, or that it must be a cube. Success would kill all
remaining nonresonant balance orders at once. The second target is the general
scalar equality `3rho=5delta`; constant-tail branches away from that equality
are absorbed or excluded by the next-order theorem below.

## NEW: odd-balance sixth-power defect

`odd-balance-sixth-power-defect.md` adds a branchwise parity obstruction to the
nonresonant balance theorem. In the local algebra at a root of `G` which is not
a root of the leading remainder, the square equation is

    U^2=x^rho V,

with `V` a unit. On every normalized branch of ramification index `e_i`,
`2 v_i(U)=rho e_i`; therefore odd `rho` forces every `e_i` even. Summing
ramification indices gives even multiplicity for that root, and the cubic
defect relation upgrades it to multiplicity divisible by six.

Consequently every odd nonresonant balance has the global form

    **G=S^6 E,
    E | rad(r)^5 | r^5,
    deg E <= 5 deg r.**

This retains roots common with `r` as the bounded defect support; it is not a
claim that `E` vanishes. For beta5,s14, `a=9,rho=3` has `deg r<=2`, so `deg E`
is forced to `{2,8}` (and `a=15,rho=5` receives the same sixth-power
factorization with its actual remainder degree). The exact replay is
`check_odd_balance_sixth_power_defect.py`.

The odd balances are now a sixth-power/opposite-end problem: combine the marked
factor and the infinity Newton trichotomy with the bounded `E`; do not reopen
them as coefficient-row recursions. Even balances and the quantized
constant-tail pairs remain separate; the beta5 narrow `rho=6` resonance itself
is closed.

For beta5 `s=14`, the UFD factorization sharpens this further. At the odd
orders `rho=3,5`, a double quadratic defect root would make every multiplicity
of `G` even. With squarefree `D`, the two defect-root residues in `E` are 1
or 4 according to the parity of the corresponding `T` multiplicity. The only
degree possibilities are 2 or 8; the degree-8 parity pattern again makes `G`
a square. Hence `D` is squarefree, `T=U^2` with `deg U=3`, and

    **G=D U^6,  r=D,  q=gamma D U^2,  n=(gamma^2/6)D U^4.**

The marked root must lie in `U`. This is one bounded odd-balance family for
both `a=9` and `a=15`; `a=9` is closed, and the scalar-depth transport closure
below removes `a=15`. Replay: `check_beta5_odd_balance_core.py`.

The constant-tail resonance has been sharpened universally: if
`a=4delta` and its leading remainder is a nonzero scalar, every survivor has

    rho > 4delta/3.

Thus beta5 `a=16` initially has `rho>=6` and meets the narrow normal-order
frontier; the absorption and scalar-equality theorems below remove it entirely.
The same theorem repairs the beta7,s14 constant-term step: a hypothetical
`T(0)!=0` would give `a=24,rho<=8`, contradicting the strict bound `rho>8`;
hence `T(0)=0`. This repair remains an AUTHOR PROOF pending independent review.

`constant-tail-next-order-quantization.md` further quantizes the first
nonconstant remainder order. If `b` is the first order after `4delta` with a
nonzero nonconstant coefficient, then exactly one of

    4delta/3 < rho < 5delta/3  and  b=3rho,
    3rho=5delta                 and  b>=5delta,
    5delta/3 < rho <= 2delta    and  b=5delta

occurs. The square equation first gives `rho<=2delta`; a uniquely leading
later H,R jet and a uniquely leading N,Q jet are both excluded by the existing
primitive UFD arguments. For beta5,s14 the constant-tail list is therefore

    **(rho,b)=(6,18),(7,20),(8,20).**

`constant-tail-absorption.md` resolves this list. When `rho<5delta/3`, the
coefficient at `b=3rho` is exactly the ordinary balance equation; when
`rho>5delta/3`, the scalar-order equation would be `(G r_b)'=C` with `C!=0`,
impossible for nonconstant polynomial `G r_b`. Only the equality
`3rho=5delta` can remain. Thus beta5 `a=16` is not an independent branch:
`rho=6` is absorbed into the balance `a=18` (now itself closed), while
`rho=7,8` are empty. The replay is `check_constant_tail_absorption.py`.

`scalar-equality-impossible.md` closes the remaining equality itself. When
`3rho=5delta`, the scalar bracket integrates to

    2Gr-(1/3)nq=L(w),

with `L` affine of nonzero slope. Using `n^2=Gq` gives
`G q^3=9(2Gr-L)^2`; reducing modulo the nonconstant `G` forces `G|L^2`,
impossible because `deg G>2`. Hence no primitive square-core endpoint has
`3rho=5delta`, and all delayed branches are removed as well. The constant-tail
mechanism now contributes no independent endpoint type. Its exact replay is
`check_scalar_equality_impossible.py`.

## Closed/regression packets

The following remain valid checkpoints but are not the live global allocation:

- **all fixed beta5/beta7 work at `(4,5,8,12)` and `(5,7,6,9)` is now explicitly
  regression/mechanism-testing work because both tuples lie in the externally
  excluded `(72,108)` degree pair;**
- beta5,s12 degree-five torsion and complete degree-ten branch at
  `(4,5,8,12)`;
- beta7,s13 degree-seven and degree-fourteen spectral branches at
  `(5,7,6,9)`;
- beta5,s13,r15 singular normalization to four divisor classes;
- beta5,s14 balance branches `a=3,6,9,18`;
- the perfect-square valuation window at the two cheapest tuples;
- the scalar quartic degree-four intermediate field diagnostic.

## Beta7 threshold checkpoint — regression only

At `(alpha,beta,p,q)=(5,7,6,9)`, the AUTHOR-PROOF packet
`primitive-zero-lambda-beta7-s14-plane-descent.md` and
`primitive-zero-lambda-beta7-s14-closure.md` claims the complete `s=14` branch
empty using plane descent, odd resultant parity, Mason--Stothers and endpoint
UFD factorization. Independent review is pending. This packet is retained only
as a regression/checkpoint and test of the universal machinery; pursuing
`beta7 s>=15` has no global-frontier priority unless it yields a family theorem
that applies outside the externally excluded `(72,108)` degree pair.

## Boundary-route contact compatibility

If the completed boundary line `Ehat_j` meets the infinity divisor `Z`, then

    k_Z+(D-3)a_Z-b_Z=N_j-2.

Components meeting the same `Z` have equal conductor lengths. This balances
under blowup and gives no exclusion; even infinity regularity leaves `N_j=2`
(`f_j=1,c_i=2`). The missing input is an inequality forbidding these contacts
on the fixed resolved Keller map, not another canonical-degree calculation.

The boundary semigroup audit now makes this limitation exact. The irreducible
nodal cubic `s^2-r^2-4r^3=0` and the cusp `(r,s)=(t^2,t^3)` both have affine
conductor degree `c=2`, `delta=1`, projective degree three, one smooth place at
infinity, and `N=2`. Higher `<a,b>` cusp semigroups give
`c=(a-1)(b-1)` and finite controls with arbitrary generic transverse
ramification. Independently, the two-ended contact rings realize every
positive split `r+s=D` at fixed transition degree. Thus semigroup, conductor,
ramification and blowup bookkeeping alone cannot supply the missing strict
inequality; a determinant-one/fixed-original-plane input is necessary. The
exact replay is `research/check_boundary_semigroup_contact.py`, with scope and
non-claims in `research/boundary-semigroup-contact-obstruction-20260912.md`.

## Current first unresolved dependencies

The selective `max` port preserves three durable controls. The canonical-carry
family is an exact refutation of naive D-adic square-defect identification,
and the `p=6,q=9` carry circuit is the faithful fixed-degree repair; neither
is an arbitrary-`p,q` producer. The complete formal positive Magnus sum has
zero weighted bracket term-by-term, so any scalar carrier must enter through
negative projection/carry or another sector. The moving Kummer control likewise
shows that spectral-field squareness does not imply an ambient polynomial
square, even with plane polynomiality and separate endpoint powers. These are
scoped controls only; unrestricted JC2 remains OPEN.

### Global-frontier allocation

The moving-`D` diagnostic was corrected on 12 September: depressedness removes
the formerly advertised `h1` direction, and the admissible `h2` direction has
the complete first-order bracket `14077/14178`, not the previously reported
degree-seven bracket. The local calculation therefore does not supply a
nonconstant-bracket obstruction; the missing producer is the global
source-equivariant carrier-curve/endpoint/descent theorem, including its
digit-discriminant components.

The long-row control now has an exact fresh-jet refinement: on the common-factor
square chart the frozen-`(H,V)` operator is invertible for `k>=4`, but an exact
constant-`S` resonance occurs at `(delta,rho,k)=(3,2,3)`. Thus bracket-depth
recursion has a named kernel that must be removed by source/two-ended descent;
finite row cancellation remains nonterminal.

An exact family theorem closes the all-`beta>=2` coefficient-field slice with
all digits `C_h(x)` independent of `t`. Every effective Magnus mode has
`R_k=F_k` because there is no `D=t^beta+d(x)` Euclidean carry, and the full
boundary syzygy gives `F_p=-(1/p) sum(h*C_h*F_h)`. Hence the pre-scalar rows
force `R_p=0` (unconditionally for `p=2`), so this entire slice cannot carry
the required nonzero scalar slope. This is a family theorem, not merely the
bounded replay `check_beta2_t_independent_digit_closure.py`; t-dependent
digits, source/endpoints and original-plane descent remain open.

The beta=2 source chart is now closed one step further, uniformly in arbitrary
`p,q`. With `x=z^2`, `w=zt`, `D=t^2+d(x)` and every source-compatible digit
`C_h=b_h(x)+w*a_h(x)`, the order-zero raw blocks are t-independent and the
order-one blocks are at most linear in t, so neither jet has a quadratic
Euclidean carry. Differentiating the full boundary syzygy and imposing all
pre-scalar rows therefore forces the `z*t` coefficient of `R_p` to vanish;
source parity would require that coefficient to be the first term of an odd
`sigma(z)`. Thus the required `sigma=eta*z` is impossible. This removes beta=2
from the source-compatible producer problem entirely; beta>=3, endpoint
coupling and original-plane descent remain open. Replay:
`check_beta2_source_linear_digit_closure.py`.

The same first-source-jet argument now closes the entire unscaled nonnegative
source chart for arbitrary `beta,alpha,p,q`: with `x=z^beta`,
`w=z^(beta-alpha)t`, lower `D` and all digits in `C[x,w]`, the first possible
t-dependent jet is linear in `t` and has no Euclidean carry. The full boundary
syzygy and the zero pre-scalar rows therefore kill the required first
`z^(beta-alpha)*t` carrier, including all moving-`D`, multi-digit and zero
strata. This is a genuine family theorem but its chart is not yet known to
contain every actual signed-strip branch; Laurent/hatted coefficients,
discriminant components and G1 attachment remain. Replay:
`check_unscaled_source_polynomial_chart_closure.py`.

Sol escalation supplied the exact family-level hostile control for the missing
chart bridge. For every `beta>=3`, the source-invariant Laurent digit
`U=z*t^(beta-1)` with `alpha=1,p=4` gives colliding multi-digit terms in the
effective column `r=2*beta-5`; their canonical wrap reaches `R_4` and carries a
nonzero `z^(beta-1)*t` contribution while remaining invisible to `R_1,R_2,R_3`.
Its hatted digits are polynomial, zero-end vanishing and strictly below the
`D^4` infinity degree. This is not a complete pre-scalar solution, but it
falsifies extending the unscaled closure from hatted polynomiality/source
invariance alone. The remaining G0 task is simultaneous cancellation in the
Laurent/hatted discriminant and singular strata. Replay:
`check_laurent_hatted_collision_countercontrol.py`.

The first L1 Fitting/discriminant proposal is now falsified at the collision
block level. For every `beta>=3`, the exact coefficient `H_beta` of the wrapped
multi-digit carrier has a non-coordinate component meeting the digit torus
`(C*)^3`; after square-free reduction its generic point is smooth. Hence the
reduced Jacobian/Fitting support of the natural complete `p=4` pre-scalar carry
map does not contain the generic `H_beta=0` cancellation divisor, and the
digit-zero boundary cannot absorb it. A useful eliminant must impose `H_beta=0` together
with the full linked pre-scalar equations, retaining its torus and singular
components; no carry-map discriminant relation supplies that elimination.
This is a universal obstruction, not a complete pre-scalar survivor or Keller
pair. Replay: `check_fitting_discriminant_collision_obstruction.py`; details:
`fitting-discriminant-collision-obstruction.md`.

The all-column source-layer calculation now sharpens this obstruction. For the
same Laurent digit family, every Magnus column at source degree `z^(beta-1)`
combines into one Laurent polynomial `K_beta(D)`, and the source components of
`R_1,R_2,R_3,R_4` are four consecutive coefficients of it. The recorded
`r=2*beta-5` carrier is only one summand. Whenever `beta` is not divisible by
four, the effective column `r=beta-4` has maximum `D`-degree exactly at the
carrier coefficient and therefore cancels that summand without changing the
three preceding source-layer rows. This is an exact non-saturation control,
not a complete pre-scalar survivor: lower source layers, the normalized top
mode, post-scalar rows, endpoints and plane attachment remain. The first
missing theorem is consequently cross-source-layer forcing of this fourth
coefficient, not noncancellation of `H_beta`. Replay:
`check_laurent_hatted_all_column_source_jet_normal_form.py`; details:
`laurent-hatted-all-column-source-jet-normal-form.md`.

The same all-column normal form supplies that cross-layer forcing for the exact
constant-`d`, common-`U` family whenever its highest active digit has positive
`D`-degree. If `s=max{h:lambda_h!=0}>=1` and the effective top Magnus index is
`q>=5`, the map `m -> (3-s)m+ceil(m/beta)` has gaps at most three and therefore
provides a source degree `m` and pre-scalar row `j<=3` whose highest `D`-degree
coefficient is uniquely `binom(q/4,m)*lambda_s^m`. It cannot vanish, so
`R_1=R_2=R_3=0` is impossible. This closes the complete two- and
three-active-digit family that generated the recorded `H_beta` carrier, while
retaining the one-active `C_0` stratum, source-dependent moving-`D`, and
non-common-`U` Laurent strata. It is a family-level G0 checkpoint, not
unrestricted JC2 progress; the exact replay is the same all-column checker.

The remaining one-active common-`U` monomial stratum is also closed at
`D=t^beta`. With `C_0=lambda_0 U` only, the exact source-row formula selects
the single Magnus index `phi(m)-j`, where `phi(m)=3m+ceil(m/beta)`. The
`z^(beta-1)*t` coefficient in `R_4` would use `a_(3(beta-1)-3)`, but `R_1`
at source degree `beta-2` selects the same coefficient. If its generalized
binomial factor is polynomial-zero, the carrier is absent instead. Thus the
full pre-scalar system rejects this family for arbitrary Magnus constants,
without saturation. The residual producer frontier is now source-dependent
moving `D` or independent Laurent source monomials. Replay:
`check_laurent_hatted_c0_monomial_source_closure.py`;
details: `laurent-hatted-c0-monomial-source-closure.md`.

An independent universal classification now closes the full one-active reduced
monomial mechanism at `D=t^beta`, including arbitrary finite Magnus-column
cancellation. For `C_0=c(z)t^a`, `0<=a<beta`, a carrier residue one with `a>1`
has a same-column predecessor in `R_1`; separating powers of nonconstant `c`
forces that effective column to vanish. Thus `a=1`. The remaining carrier is
`G(c(z))`, where every nonzero exponent in `G` is `beta*H+1>=beta+1`; rational
map degree multiplicativity rules out `G(c(z))=eta*z`. Low-`q` effective
columns and polynomial/no-carrier strata are retained. Moving `D`, several
active digits and independent Laurent monomials remain separate. Replay:
`check_one_active_c0_all_q_classification.py`; details:
`one-active-c0-all-q-classification.md`.

The constant deformation is closed for the same one-active monomial family.
For `D=t^beta+d` with `d in C`, Euclidean reduction gives an exact carrier
polynomial `G(c(z))` after writing `t^(a*m)=t^r(D-d)^n`. The only possible
degree-one term has `m=1,a=1,q=0`, but its coefficient is `binom(0,1)=0`.
Every nonzero carrier polynomial therefore has degree at least two, and
rational-map degree again rules out `G(c(z))=eta*z`, even with arbitrary
finite column cancellation. Replay: `check_one_active_c0_constant_d_closure.py`;
details: `one-active-c0-constant-d-closure.md`.

That one-variable degree argument fails for Laurent source-dependent `d(z)`.
An exact discriminator with `p=2,beta=3,C_0=zt^2,D=t^3+z^(-2)` and one column
`q=7` has carrier `-21 c^5 d^2/256`; choosing `c=z,d=z^(-2)` and scaling the
column gives exactly `sigma=z`. This is not a full survivor, but it falsifies
degree-only extension of the constant-`d` closure and isolates the required
pre-row plus affine-pole/source-descent coupling. Replay:
`check_source_dependent_d_carrier_degree_countercontrol.py`; details:
`source-dependent-d-carrier-degree-countercontrol.md`.

A valuation-cone theorem now deletes that one-active moving-`D` stratum before
the scalar row. For `p=2,beta=3,C_0=c(z)t^2,D=t^3+d(z)`, if
`3*ord(c)+2*ord(d)<0` and `3*ord(c)-4*ord(d)>0`, the lowest `R_1` coefficient
of each positive odd Magnus column is triangular in the column index. Thus
`R_1=0` kills all positive odd columns, while even and negative columns cannot
contribute the relevant `t` terms; consequently `[t]R_2=0`. The source
countercontrol lies inside this strict cone and is rejected once the full
`R_1` equations are imposed. This is a family-level valuation deletion, not a
general moving-`D` theorem. Replay:
`check_source_dependent_d_p2_beta3_valuation_closure.py`; details:
`source-dependent-d-p2-beta3-valuation-closure.md`.

The canonical carry recursion also has a universal scalar-flux form. On the
complete pre-scalar locus, `R_p` is the monic remainder of
`Q_(p+1)+(1/p)sum_h h*C_h*Q_(h+1)`, with the quotient classes coming from the
single full Magnus generating series. This works for arbitrary `p,q,beta`,
moving `D`, independent digits and all zero/discriminant strata. An explicit
source-invariant moving/non-squarefree raw-block control shows that carry
recursion plus the boundary syzygy alone is split-surjective onto the scalar
carrier. The exact missing producer is therefore the carrier projection of
this flux, using common-Magnus origin plus endpoint/plane constraints. Details:
`research/general-pq-carry-20260911/scalar-carry-flux-invariant.md`.

The full common-Magnus series admits a faithful Newton--Magnus bifiltration.
With `E=sum_h C_h*D^(-(p-h))`, write
`S=sum_m Theta_m(D)E^m`; the coefficient functions obey
`D*partial_D Theta_m=p*(m*Theta_m+(m+1)*Theta_(m+1))`. A simultaneous hatted
Newton initial form therefore gives a family-level elimination criterion on
unique extremal faces, while retaining tied digit/carry paths, zero and
discriminant strata, and later tails. The exact linked and coupled controls
show that the tied-face moment kernel is real. The missing bridge is its
elimination by the full pre-scalar ideal plus endpoint and plane-descent data.
Replay: `check_g0_newton_magnus_bifiltration.py`; details:
`g0-newton-magnus-bifiltration.md`.

The G0/G1 synthesis now identifies the smallest global object that could
carry the tied flux. For an actual Keller pair, write `U` for the complete
zero-derivation Magnus expression and set `D_Q=kappa^(-1)J(P,-)`; the shifted
consumer is `T~=Q+U`. If `U` is in the original plane fraction field and
`T~` is regular at every affine codimension-one place, then
`D_Q(T~-Q)=D_Q(U)=0`; the Keller-kernel and vertical-pole consumers force
`U=h(P)` with `h in C[P]`, so its negative D-adic remainder, including the
scalar carrier, vanishes. This is a conditional radical-membership statement
for the unsaturated upstream ideal plus an explicit attachment ideal. The
invariant retains all source/Kummer projectors, ramification over every
`P`-value, and affine vertical valuations---information lost by a selected
Newton face. A vertical Kummer cover unramified at both selected endpoints
but ramified over interior `P`-fibres shows that source character, endpoint
powers, determinant one and auxiliary regularity do not imply attachment.
The exact first gap is therefore the original-plane fixed-field/all-affine
DVR bridge, not another local carry identity. Details:
`g0-g1-vertical-kernel-invariant.md`.

The G1 audit sharpens that blocker. Even for the actual plane pair
`P=x,Q=y`, the normal extension `u^2=P^2-1`, `T=Q+u` has
`J(P,T)=J(P,Q)`, is integral and regular, and its fibre-direction derivation
`D_Q` preserves every affine height-one localization, while the vertical cover
ramifies at `P=+-1` and is etale at `P=0,infinity`. The trivial
source-character sector survives. Thus `D_Q`-stability plus endpoint/contact
data cannot exclude interior vertical ramification; the complete Magnus
equations must supply a genuinely global fixed-field or dicritical
divisor-budget input.
This is an auxiliary obstruction only, not a Magnus realization or JC2
counterexample.

The changed global divisor/action mechanism now gives an exact boundary. If
the complete vertical extension over the `P`-line were unramified away from
the two endpoint fibres and also unramified at both endpoints, Riemann--Hurwitz
would force degree one. But for `P=x,Q=y`, the family
`u^m=f(P)=product_i(P-a_i)` with `f(0)=1`, squarefree interior roots and
`deg(f)=mn` is unramified at `P=0,infinity` while its different is supported
on the arbitrary interior fibres `P=a_i`; `Tr(u)`, `N(u)` and the discriminant
make that support explicit. An independent source lift and Kummer cover also
show that source and Keller-sheet actions need not identify. These controls
retain the full branch divisor and commuting character projectors, but do not
satisfy the complete Magnus ideal. The exact remaining theorem is to charge
every interior different divisor to the actual plane or prove full
Keller-sheet fixed-field invariance. Replay:
`check_g1_global_different_action_obstruction.py`; details:
`g0-g1-vertical-kernel-invariant.md`.

The minimal-polynomial lane adds one exact conditional separation. If a
finite retained value lies in the exact Kummer field `C(P^(1/p))`, its deck
stabilizer gives the full generated field and the normalized different is
supported only at `P=0,infinity`; interior zeros of its minimal-polynomial
discriminant are even index/collision factors. The control
`U=Y(P-a)^M`, `Y^2=P`, has discriminant `4P(P-a)^(2M)` with arbitrary
interior multiplicity but no interior branch. Therefore the missing premise
is global identification of the actual complete Magnus object with the exact
Kummer field across moving-`D`, singular and discriminant strata. This
preserves the full conjugate field, inertia/different, and order-index data
that local Newton/carry forms lose; it does not provide that identification.
Replay: `check_full_kummer_stabilizer_descent.py`; details:
`g0-g1-vertical-kernel-invariant.md`.

The same Kummer subcase has a sharper transverse test. With
`D_P=kappa^(-1)(Q_y*partial_x-Q_x*partial_y)`, one has `D_P(P)=1`; for the
normalization `V^d=P`, `D_P(V)=1/(d*V^(d-1))`. Since `P=0` is reduced for a
Keller coordinate, transverse stability at one divisor above `P=0` forces
`d=1`. The actual missing premise is therefore transverse stability of the
identified complete residual object at the affine source centre; fibre-
direction `D_Q`-stability and endpoint regularity do not supply it. This is a
conditional inertia-to-descent bridge, not a proof of its hypothesis.

The common-Magnus flux bridge is now falsified by an exact coupled two-digit
control. At `p=3,q=5,beta=2`, with `D=t^2+d`, `C_1=t`, and
`C_0=lambda*t+mu`, a finite common support can be chosen so the complete
pre-scalar rows satisfy `R_1=R_2=0` while `R_3=sigma*t` is generically
nonzero. The quotient classes reproduce the same flux, so this is beyond the
independently prescribed raw-block control. It deliberately lacks source
character, endpoint, Keller and plane-descent hypotheses; the remaining G0
bridge must use those constraints to eliminate coupled sums. Replay:
`check_g0_coupled_two_digit_flux_countercontrol.py`; details:
`g0-coupled-two-digit-flux-countercontrol.md`.

The hatted Newton-width attack supplies a second symbolic filter. For every
active digit `C_h=z^a t^b` with `h>=1`, the width
`(p-h)n-floor(b*n/beta)` crosses any top index `q` in a row `1,...,p-1`; an
isolated source/residue fibre then has a nonzero top-column coefficient and
cannot satisfy the pre-scalar rows. An exact `p=4,beta=3` independent-Laurent
state also exhibits the required linked collision and a retained quartic
discriminant stratum, so fibre isolation cannot be assumed globally. The
remaining theorem is linked-cancellation control on those fibres. Replay:
`check_source_width_isolated_carrier_obstruction.py`; details:
`source-width-isolated-carrier-obstruction.md`.

The linked-cancellation escalation now refutes promotion of an individual
source/Newton face to a universal producer. For every `p>=3,beta>=3`, the
genuinely moving-D Laurent family `D=t^beta+z^(-beta)`,
`C_0=lambda*z*t^(beta-1)` has a two-path
`z^(beta-1)*t*D^(-j)` face; choosing one common Magnus coefficient cancels it
identically, retaining both the `lambda=0` discriminant stratum and the
`lambda!=0` generic part. For suitable congruence cases the cancellation is
directly in `R_p`; otherwise it lies in an earlier row. Thus the remaining
G0 bridge must use lower source layers and the full linked pre-scalar ideal,
not isolated width or face nonvanishing. Replay:
`check_g0_linked_cancellation_moving_d_countercontrol.py`; details:
`g0-linked-cancellation-moving-d-countercontrol.md`.

More strongly, common Magnus origin itself does not kill the carrier. At
`p=2,beta=3,q=3`, an algebraic source-root branch with moving Laurent `D` and
one digit has the exact complete-series rows `R_1=0` and
`R_2=(z^2/16)t`, while `R_3` is retained and nonzero. The carrier has the
permitted source character, so the first pre-scalar row plus common origin
cannot be the producer theorem. Later rows, endpoint coupling and
original-plane descent are the required exclusions. Replay:
`check_g0_common_magnus_moving_d_carrier_countercontrol.py`; details:
`g0-common-magnus-moving-d-carrier-countercontrol.md`.

The concrete common-Magnus control is nevertheless closed in its full
two-column family. For `D=t^3+d*t`, `C_0=c*t^2+f` and
`S=a*A^(1/2)+b*A^(3/2)` with `b*c*d!=0`, the equations `R_1=0` give
`a/b=(3*c*d-6*f)/4` and `c^3=6*c*d*f-6*f^2`, while
`R_2=(b*c^3*d/32)t` remains nonzero. The constant part of `R_3` then forces
either `f=0` (contradicting `c!=0`) or `3*c*d=4*f`; in the latter case its
`t^2` coefficient is `46*b*c*f^2/1152`, again nonzero. Thus `R_1=R_3=0`
cannot coexist with the carrier in this entire two-column family. The live
G0 gap is broader higher-column, multi-digit and general moving-D elimination.
Replay: `check_g0_p2_beta3_two_column_closure.py`; details:
`g0-p2-beta3-two-column-closure.md`.

The universal first-variation calculation now compresses every moving-`D`
and multi-digit source-layer direction into one operator. At a base state with
`R_1=...=R_(p-1)=0`, the first-layer rows are the `D`-adic blocks of
`M_A*delta A`, where `M_A=sum_r a_r(r/p)A^(r/p-1)` and `delta A` contains all
root and digit motion. The producer problem at this layer is exactly whether
the scalar-carrier functional vanishes on the kernel of those first blocks;
moving `D` supplies no second operator. Source characters impose only a
congruence and do not control the remaining `x`-adic order, as the infinite
beta-two hostile family shows. Details:
`research/general-pq-carry-20260911/top-layer-linearized-carry-kernel.md`.

The post-scalar differential recursion has a separate hard boundary. Together
with source covariance it allows new constants precisely at
`T_n,T_(n+beta),T_(n+2beta),...`; an exact depressed control `A=t^(beta*p)`
realizes infinitely many such constants while every negative bracket row
vanishes and the scalar bracket remains nonzero. Therefore recursion plus
source character cannot imply finite tail support or rationality. Any such
claim needs a finite Magnus-algebraicity/recurrence argument coupled to the
full polynomial equations, or a direct plane divisor budget. Replay:
`check_formal_tail_periodic_constant_countercontrol.py`.

The meromorphic contact-factorization escalation does not provide the missing
second Sigma order. In the repository variables, the order-`rho` transport
equation reduces for `k != rho` to
`gcd(G_0,G_0') | K_rho`; factorization only refines the repeated-branch
multiplicity recorded by this one row. At `k=rho` it gives the existing
resonant condition `G_0 | K_rho`, not a second order. Thus the conditional
two-row repair still needs two independently produced orders, and contact
factorization is now a closed side route unless a new bridge identifies a
contact factor with another x-order. Details:
`research/general-pq-carry-20260911/contact-factorization-not-second-sigma-order.md`.

The Laurent-invariant literature transfer has the same sharp boundary. Under
the actual source normalization it recovers only the trivial source-character
sector; the Kummer deck action acts on a separate coordinate and commutes with
the source action. The exact `T=w+Y`, `Y^2=x^2+1` control is source-invariant,
finite-support and affine-regular while retaining a nonzero Kummer projector.
Therefore this transfer supplies no projector annihilation or plane-field
membership without a new identification of actions and all-divisor pole
control. Details:
`research/general-pq-carry-20260911/chang-wang-source-kummer-mismatch.md`.

Complete-tail algebraicity does give a finite Laurent-index differential
recurrence for every finite Magnus expression, but it still does not annihilate
the allowed trivial source-character constants. The exact control
`algebraic-tail-recurrence-countercontrol.md` has `A=t^(beta*p)+c` and infinitely
many nonzero regular tail coefficients satisfying a first-order recurrence.
Thus the next G0 bridge must use the full plane identities, both endpoint
conditions and original-plane support to kill the finite initial data or force
composition; recurrence, character and endpoint regularity alone are
insufficient. Replay:
`check_algebraic_tail_recurrence_countercontrol.py`.

1. **arbitrary-p,q digit producer:** prove tail-to-digit-defect
   divisibility/degree loss using the endpoint/source/descent coupling, not the
   canonical pre-scalar equations alone, without specializing to the externally
   closed `(72,108)` degree pair. The `q=2p-1`, `beta=2` family is the hostile
   countercontrol above.
2. **two-ended transport of the saturated balance family:** combine the UFD
   parametrization/factor lattice, the new universal Sigma-transport bridge,
   infinity Newton data and spectral Kummer class to force the bounded defect
   to disappear or force degree descent. The pure-monomial control shows that
   intermediate bracket rows must be handled explicitly, including zero-
   resultant components, while the long common-factor control through row 60
   rules out treating row-only transport as the complete producer. The Sigma
   correction now has a conditional repeated-factor valuation: away from
   resonant T-primes, `T*rad(T)` must divide `D` if `G|K`; at scalar
   coincidence this sharpens to `G|K iff T|D`, while non-scalar resonances
   defeat that extension; replay:
   `check_universal_balance_sigma_valuation.py`;
   the exact non-scalar order-`rho` congruence weakens to
   `gcd(G,G')|K_rho`, and a source-compatible resonant family defeats every
   fixed-power derivative-gcd repair. Thus any non-scalar rescue must use
   opposite-end, higher-jet, character, or plane-regularity data; replay:
   `check_non_scalar_sigma_gcd_invariant.py`.
3. **nonprimitive perfect-power endpoints:** close the retained positive
   fractional columns when `c_*>1`; the primitive `lambda!=0` split is already
   removable by constant target translation;
   the exact Kummer endpoint control shows that two proper-power endpoint
   symbols plus finite Laurent regularity do not supply the missing
   `B+S_- in Frac(C[x,y])` premise. A separate Keller-kernel reduction
   sharpens the target: once a complete retained `T=B+S_-` is in the original
   plane fraction field and has the same Jacobian as a polynomial Keller
   coordinate, generic-fiber kernel plus affine pole regularity forces
   `T-Q=h(P)` with `h in C[P]`; constructing that complete plane element is
   still open. The sharper vertical-pole repair identifies the exact remaining
   test: once `T in Frac(C[x,y])`, every affine pole is over a denominator root
   of `h(P)`, and componentwise regularity on those fibres forces polynomiality.
   Replay:
   `check_keller_kernel_complete_tail_obstruction.py` and
   `check_keller_kernel_vertical_pole_criterion.py`.
   Two exact controls show why the missing implication cannot be supplied by
   endpoint data alone: affine-regular `T` can retain a nontrivial Kummer
   projector, while endpoint-regular projectors can have hidden affine poles.
   Replays:
`check_two_ended_source_kummer_projector_countercontrol.py` and
`check_two_ended_endpoint_regularity_countercontrol.py`.

The G1 escalation gives a finite-ramification interface: for an algebraic
attached `T` with `D_Q(T)=c`, minimal-polynomial differentiation reduces its
residual extension to a finite cover of the `P`-line; any finite ramification
produces a pole of `D_P` on the normalized pullback. The apparent normalization
issue for the Magnus object is harmless when its polynomial part is the Keller
coordinate `Q`: if `S=Q+S_-`, use `T~=Q+S`, so `D_Q(T~)=1` and plane-field
membership/affine poles are unchanged. The true missing premise is exact
complete-tail identification in the original plane field plus affine pole
control; auxiliary Kummer ramification still lies over an affine source
divisor rather than an original dicritical valuation. Replay:
check_auxiliary_ramification_fixed_field_obstruction.py.

The one-generator transverse-discriminant consumer sharpens this interface.
For `R=C[P,Q]`, if the complete zero-derivation object `U` is algebraic and
integral over `R`, satisfies `D_Q(U)=0`, and has `D_P(U) in R[U]`, then the
monogenic order `R[U]` is stable under both coordinate derivations. Its trace
discriminant ideal is stable under both partial derivatives, hence is the unit
ideal; connected finite-etale descent over `A^2_C` gives `U in C[P]` and kills
the negative D-adic carrier. This is a narrower, one-generator theorem than
the existing full-normalization consumer, and preserves the exact
algebraicity/integrality/transverse-closure interface. The residual programme
does not yet prove any of these three hypotheses: the complete moving-D tail
may be formal, and endpoint/source data do not exclude interior inertia. The
new first gap is therefore the faithful residual implication
`I_up + source/endpoints/full Keller => U algebraic and integral, D_P(U) in
R[U]` (or an equivalent normalized inertia exclusion). Details:
`g0-g1-vertical-kernel-invariant.md`.

The characteristic/Puiseux lane gives a second exact G1 boundary: the selected
D-adic place has v_infty(A)=-beta*p and v_infty(B)=-beta*q, so it is a
target-infinity place, not an original dicritical divisor (which must have
v(P),v(Q)>=0 and a nonconstant boundary residue map). The missing construction
must choose a different simultaneous expansion of the original coordinates
with a pole in x or y, nonnegative orders for both targets and varying
residues. Auxiliary Kummer/target-infinity data do not supply that place, even
for an automorphism base. Replay:
check_dadic_infinity_not_dicritical.py.

The hatted moving-`D` dictionary now makes the characteristic lane faithful to
the retained equations. With `x=z^beta`, `w=z^(beta-alpha)t`, the hatted
system is the coupled pair `U-Dhat(x,w)=0` and
`U^p+sum Chat_h(x,w)U^h=0`; a univariate digit Newton polygon loses
characteristic pairs introduced by moving `D`. The exact source lift, Puiseux
pairs, tail valuations and a two-pair moving-`D` example are recorded with all
zero/discriminant strata retained. No monotone characteristic invariant is
forced by the pre-scalar rows, so this is a representation repair and a
precise G0/G1 boundary, not an attachment theorem. Replay:
`check_hatted_moving_D_characteristic_dictionary.py`.

For G1, the polynomial-chart Keller identity supplies a conditional endpoint
bridge. If an actual signed-strip branch has the rectangle bounds and genuine
zero-end powers `Ahat(0,w)=G^a`, `Bhat(0,w)=G^b`, the hatted coordinates lie in
`C[x,w]`; weighted lowest-form analysis of the full Keller equation forces
`G^(a-i)|[x^i]Ahat` and `G^(b-j)|[x^j]Bhat` below the first endpoint powers.
The signed-strip change of variables and its Jacobian identity are checked
uniformly over coprime chart weights. This removes chart construction only
under those actual endpoint hypotheses; it does not attach the opposite end,
control later normal defects, or prove unrestricted plane descent. Replays:
`check_polynomial_chart_keller_endpoint_divisibility.py` and
`check_signed_strip_keller_chart_bridge.py`; details:
`polynomial-chart-keller-endpoint-divisibility.md` and
`signed-strip-keller-chart-application.md`.

The derivation-normalization shift has an additional exact boundary. In the
automorphism family `P=x+y^n,Q=y+P^k`, an actual `P`-root expression `S` has
polynomial part `Q` and a complete retained tail. For the `P`-pole tail
`S=P^k+Y+P^(-m)`, the shifted element `Q+S` is bounded with nonconstant
residue at a genuine valuation where the actual `Q` has a pole. Thus contact
and determinant-one data for `(P,Q+S)` do not transfer to the original pair
`(P,Q)`; the first missing implication is control of the actual `Q` and all
affine poles before shifting. Replay:
`check_derivation_shift_boundary_cancellation.py`; details:
`derivation-shift-boundary-cancellation.md`.

The G1 pole/valuation escalation supplies a parameterized hostile control to
the attachment bridge. For the automorphism family
`P=x+y^(beta*p), Q=y+P^k`, adjoining `Y^beta=P` and taking
`R=Y/(P-a)^M` gives a source-invariant, endpoint-compatible, affine-regular
target-infinity expansion with nonzero Kummer projector `Pi_1(Q+R)=R`.
The projector pole lies on the ordinary affine fibre `P=a`, where both target
coordinates have order zero, while the selected target-infinity place has
negative orders for both `P` and `Q`. Hence cover pole/projector data do not
produce an original-plane dicritical valuation. The missing G1 input is
actual unshifted-Q control plus all-affine-pole control and a valuation with
nonnegative target orders and nonconstant residue. Replay:
`check_g1_affine_kummer_pole_countercontrol.py`; details:
`g1-affine-kummer-pole-countercontrol.md`.

The smallest determinant-one test for a future original-plane attachment is
also exact: if a boundary expansion has `x=sum X_i(xi)u^i` and
`y=sum Y_j(xi)u^j`, then `C_k=sum_(i+j=k)(i X_i Y_j'-j X_i'Y_j)=0` for every
`k<=0` whenever both target coordinates have nonnegative valuation. The
leading pole relation and the full Laurent wedge recursion are checked, but no
map from the coupled hatted system to such a dicritical expansion is known.
Replay: `check_determinant_one_dicritical_contact_filter.py`.
4. **universal higher-band closure:** extend integral/plane descent or another
   genuinely family-level mechanism without reviving the falsified unbounded
   row-recursion route. A stronger source-compatible/Rees-success one-step
   family still has a nonzero earlier bracket row; replay:
   `check_higher_band_source_rees_countercontrol.py`;
   the exact all-row square-lift control now adds a delayed Euler-kernel jet
   despite successful marked Rees descent and source covariance; replay:
   `check_delayed_fresh_jet_rees_countercontrol.py`.
5. **external stress test beyond 72/108:** whenever a proposed family theorem
   is concrete enough, test its hypotheses/conclusion against the published
   standard-pair machinery and the public `(75,125)` carrier/deeper-contact
   model. Failure there is a mechanism discriminator, not a reason to weaken
   the terminal quantifiers.

### Regression discriminators

The beta5 `a=15` fresh `h5 mod U` calculation remains a useful exact negative
control for quotient-only transport; beta7 higher-band continuation and
cheapest-tuple nonprimitive jets remain exact laboratories as well. They are
not terminal dependencies by themselves. Work on them only when they test or
supply one of the family-level producers above.

### Terminal leverage

A. transport factorization to the opposite endpoint or control later normal
   support strongly enough to force bounded-defect collapse in arbitrary
   admissible families;
B. prove an independent one-sided stability theorem that, combined with the
   universal scalar defect escape, forces `deg D<=1`;
C. convert the spectral Kummer class/Picard obstruction into an actual
   two-ended divisor theorem on the normalized moving spectral curve;
D. close nonprimitive positive-mode lattices for `c_*>1`;
E. prove arbitrary-p,q tail-to-digit-defect divisibility/degree loss;
F. extend plane/integral descent mechanisms to higher bands without reviving
   the falsified row-recursion hypothesis.

## Integration rules

Use the repository's direct exact replay/checker scripts; there is no generic
executable game layer. After every durable theorem or obstruction: refresh
main, integrate, run the applicable replay/check, commit/push, recompute the
first gap, and continue.

Mandatory diversification: after two serious cycles on the same mechanism that
return to the same hard core, stop and select a genuinely different mechanism.
Local closure is a checkpoint, never the terminal mission.
