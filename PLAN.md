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
imply digit-defect divisibility. The missing producer must couple the two
proper-power endpoints, source-root action and original-plane descent. Replay:
`check_arbitrary_pq_tail_digit_defect_countercontrol.py`.

## Universal D-adic framework

For the monic approximate p-th root D,

    A=D^p+sum_(h=0)^(p-2) C_h D^h,  deg C_h<beta.

The canonical negative tail is

    S_-=sum_(k>=1) R_k D^-k,
    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,  rho in C,

and no later `R_k` is set to zero. Proper-power endpoints compress the digit
state to gcd-root digits. In the 2:3 branch the actual t-polynomial square-core
normal defect has strict support loss at both ends; this does not transfer to
naive canonical-digit square-convolution defects, because Euclidean carries
intervene.

**Universal digit-producer target:** force all two-ended defects to vanish, or
force strict degree loss, from the canonical pre-scalar equations for arbitrary
admissible `p,q`.

The W4 deep-tail/dual-prime search packet is a discriminator only. It may falsify
candidate mechanisms; it is never mathematical evidence by itself.

**REFUTED BRIDGE:** For every `p=2d`, the former claim that canonical
square-convolution digit defects are exactly, up to triangular change, the `d`
coefficients of the Euclidean square remainder `N` in `A=H^2+N` fails because
products of degree-`<beta` digits carry through `D`. Exact replay:
`research/general-pq-carry-20260911/check_canonical_carry_square_defect_countercontrol.py`.
The actual t-polynomial `N` route remains valid and independent; the faithful
endpoint route must use its finite carry-corrected image.

The smallest repaired endpoint image is now explicit for `p=6,q=9,d=3`:
`C4=2U`, `C3=2V+Q_D(U,U)`, `C2=R_D(U,U)+2Q_D(U,V)`,
`C1=2R_D(U,V)+Q_D(V,V)`, `C0=R_D(V,V)`, with the cubic target obtained by
one further carry circuit. Replay:
`check_p6_carry_corrected_endpoint_image.py`. This is a fixed-d endpoint
identity, not an arbitrary-p,q producer.

**REFUTED BRIDGE:** A marked factor in a reconstructed proper-power endpoint
does not imply coefficientwise marked-factor divisibility of the canonical
gcd-root digits. For every `beta>=3`, `H=w^beta+w` and
`G=H^3+w^beta=H^3+H-w` give `w^3|G` with digits `G1=1`, `G0=-w`; the
missing powers arise by exact H-adic cancellation. Replay:
`check_endpoint_marked_factor_carry_countercontrol.py`. The endpoint producer
must retain aggregate carry relations; the full endpoint/source/descent bridge
remains open.

The actual global normal defect has exact two-ended support. Writing its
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

The pure-monomial exception has a conditional attained-slope repair. Let
`sigma_c=max deg_z(u_k)/k` over the first nonzero lower coefficients of the
2:3 square-core `A=t^(2g)+sum u_k(z)t^(2g-k)`. Under the source character,
the scalar row, and the square-core leading relation, the constant/linear
coefficient bracket gives
`sigma_c>=beta/(3g)>Delta/(5g-1)`. The first attained lower face is therefore
nonmonomial, so the ordinary deck argument applies there with denominator
`h<=g`; in the prescribed pure-monomial branch `theta_c>=1/g` and
`M_k<=max(0,k-rho_0-floor(k/g))`. This restores a finite support polytope but
does not empty it or replace intermediate transport. Full scope:
`research/general-pq-carry-20260911/attained-infinity-slope-reduction.md`.

A separate moving-spectral hostile control now shows that even the nonzero-
resultant Kummer stratum is not ambient-square rigid. For
`(alpha,beta,d)=(3,4,10M)`, an explicit family has marked plane descent,
separate endpoint powers, sharp remainder degree and
`U^2=H*Qbar+x^rho*V` on every spectral component, while `V=1+w^(10M)` is
squarefree in `C[x,w]`. The pair is not Keller; the control isolates the exact
need for intermediate-bracket transport or an endpoint-supported divisor
theorem. Replay: `check_moving_kummer_nonsquare_countercontrol.py`.

The first intermediate bracket row has now been computed for every
square-compatible one-step lift of the saturated family. With correction
order `h` and `rho=2h`, its vanishing is equivalent to the exact valuation
equation

    delta*(ord_pi(L)+2ord_pi(S))
      =(4delta-7h)ord_pi(D)+(13delta-21h)ord_pi(T)

for every irreducible `pi`; if the remainder is fixed, it also imposes the
degree resonance in `one-step-intermediate-bracket-transport.md`. The
pure-monomial control misses that resonance and its previous nonzero row is
recovered exactly. This is a first-row transport lemma, not full higher-lift
closure. Replay: `check_one_step_intermediate_bracket_transport.py`.

The raw producer boundary is also explicit. An exact p=2,q=3,beta=2 block
model has `R_1=0`, `R_2=sigma*t+rho` with `sigma!=0`, and nonzero square digit
`C_0`; its source-compatible repair misses the required scalar monomial and
the opposite proper-power endpoint. Thus canonical tail shape and ladder
identities alone cannot force composition. Replay:
`check_pre_scalar_tail_defect_countercontrol.py`.

The global source audit now kills the sparse `q=2p-1,beta=2` local model as
an actual source-compatible polynomial branch: its nonzero scalar bracket
would force `c(z)^3` to be affine, while source invariance makes `c` odd and
polynomial. This closes only that coefficient-field control; it does not
provide the arbitrary-`p,q` endpoint-coupled producer. Replay:
`check_arbitrary_pq_beta2_global_source_obstruction.py`.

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
3. nonprimitive `G=J^e`, `e>1`: OPEN. After polynomial shears and the same
   constant target translation, exactly `3e-3` possible positive fractional
   columns remain. For beta5 `e=2` they are `A^(5/4),A^(3/4),A^(1/4)`; all
   must be retained.

Two-ended mode intersection sharpens this globally. If the endpoint maximal
power indices are `e_0,e_inf`, only the lattice with

    c_*=gcd(d,e_0,e_inf)

survives at both ends, leaving at most `3c_*-3` extra modes. Hence `c_*=1`
reduces globally to the lambda-zero square core even if one or both endpoint
roots are nonprimitive. A genuinely separate positive-mode branch requires the
same nontrivial divisor of d at both ends. Nonprimitive order-resonance lattices
are CONDITIONAL on the positive part already having square-core form; they are
not applied to retained-column `c_*>1` branches.

For `c_*>1`, the lowest retained positive column now has an exact one-end
valuation: if `m` is the smallest retained index in the `Y=A^(1/(2c_*))`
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

For the cheapest nonprimitive beta5 `e=2` endpoint, retained now only as a
regression/stress-test model, the first retained-column variation couples
directly to zero negative tail. With `A=J^4+epsilon C` and all constants
`a10,a6,a2` retained,

    J^3 | C(5a10J^4+3a6J^2+a2).

Thus `a2!=0` forces `J^3|C`, `a2=0,a6!=0` forces `J|C`, and the `a10`-only
stratum imposes no first-jet divisibility. In the `a2!=0` stratum, the
completed-local coefficient recursion has unit derivative
`P'(J)==a2 (mod J)`, so the zero pre-scalar tail forces fourth-root jets to be
regular at every root of `J` through scalar order. This is local and
pre-scalar only; it is not global fourth-power descent, and the other strata
remain open. Replay: `check_nonprimitive_beta5_e2_first_tail.py`.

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

The corrected `j=2` row contains a genuine Wronskian. In the beta5,s14 slice,
putting `U=u^3`, `A=200U-3L`, and `B=200U'+27L'` gives the exact row
`A*h2' + B*h2 = 0`. Its polynomial solutions are classified by the
squarefree/residue/logarithmic-derivative criterion, including the `A=0`
zero/fixed-column stratum. On the actual `(alpha,beta,d,g,s)=(4,5,4,20,14)`
slice, the established `H_z` degree bound and source characters force `h2=0`
whenever a fixed `c5,c10,c15` column is nonzero; with all three zero, the row
is `(u^3*h2)'=0` and the nonconstant source-character leading coefficient
again forces `h2=0`. Thus the Wronskian is not a remaining obstruction in this
slice. It still does not supply the missing `j>=3`, second-endpoint, or
original-plane bridge. Commit `250cb5a` still freezes the negative control:
**continuing the coefficient recursion does not provide a uniform higher-band
closure and returns to the hard core.** Do not restart an unbounded
`j=3,j=4,...` campaign.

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
divisor supported at the endpoint fibers.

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

## Current first unresolved dependencies

### Global-frontier allocation

1. **arbitrary-p,q digit producer:** prove tail-to-digit-defect
   divisibility/degree loss using the endpoint/source/descent coupling, not the
   canonical pre-scalar equations alone, without specializing to the externally
   closed `(72,108)` degree pair. The `q=2p-1`, `beta=2` family remains the
   coefficient-field hostile countercontrol, although its sparse model is
   killed by the global source audit above. Any endpoint implementation must
   use the carry-corrected image; the naive square-convolution equations are
   refuted.
   A second tempting bridge is also refuted: a marked factor in the
   reconstructed endpoint `G` need not divide the gcd-root digits
   coefficientwise. The exact family `G=H^3+H-w` with `H=w^beta+w` is a
   carry/cancellation control; replay
   `check_endpoint_marked_factor_carry_countercontrol.py`. The unresolved
   producer must use aggregate endpoint image equations together with source
   action and original-plane descent. Even genuine marked divisibility would
   not force a digit to vanish: the primitive family `G=w^(beta*d)+w^d` has
   nonzero marked digit `G0=w^d` with `deg(G0)=d<beta`; the same replay records
   this degree control.
   Endpoint pullback is now sharply delimited: under the normalized positive
   column hypotheses, every carry-normalized tail row satisfies `R_k(0,w)=0`.
   The marked factor contributes only the aggregate jet system of rank
   `min(beta(d-1),Delta*d)` in the `d-1` gcd-root digits. Thus the first
   faithful target is the first nonzero transverse `x`-jet, not endpoint
   values; its generalized mode equation and finite rows
   `r_(1,s)=...=r_(p-1,s)=0` are recorded in
   `endpoint-gcd-root-compression.md`. Required column-range and no-pole
   hypotheses remain explicit, and normal rank is open.
   A stronger partial theorem now uses the radical degree: for an isolated
   first active column `ell` with no earlier nonlinear forcing, the first
   `p-1` rows force `G=J^(d/gcd(d,ell))` whenever
   `(p-1)*beta+1 >= deg(rad(G))`, via the exact logarithmic-derivative
   polynomial `W=d(G/U)K'-ell(G'/U)K`. Hence every such case with `p>d`
   closes; at `p=d`, one marked root of one common `G` closes it at
   multiplicity `>=beta`, and two distinct marked roots close it when their
   multiplicities sum to at least `beta+1`. Separate source endpoint
   polynomials cannot yet be combined, and earlier nonlinear forcing remains
   the live arbitrary-p,q blocker.
   Thus an unforced first-column survivor is reduced to the exact residual
   `p=d` and `deg(rad(G))>(d-1)*beta+1`; with one marked root this requires
   `Delta*d<beta`, and with two marks of one common `G` their total
   multiplicity must be `<beta+1`. These arithmetic residuals do not cover
   nonlinear forcing or identify the two source endpoint polynomials.
   More exactly, at first unaccounted order `s=k*Delta`, the new endpoint tail
   is `a_(q-k)*(G^((q-k)/d))_-^H` before nonlinear forcing (zero when that
   Magnus constant is zero); top-column deformation and divisor variation are
   polynomial at that order. This is the next exact test target, still coupled
   to the aggregate marked jets, source character, and opposite endpoint.
   A scoped hostile replay now tests cancellation directly for every
   `beta>=3`: with `(p,q,Delta)=(6,9,1)` and
   `Ahat=G^2+x^(beta+1)w^(beta-1)E`, the first row at order
   `x^(3(beta+1))` is `R1=-(1/16)w^(beta-3)`, independently of all constants
   reaching that order. The exact family and dependency-free replay are in
   `first-transverse-endpoint-tail-control.md`; this is one-end/order-specific
   evidence, not a universal rank theorem.
    The actual scalar carrier upgrades isolated first columns: exact hatted
    scaling gives `Rhat_p=x^((q+p)*Delta)*(eta*w+rho)`, so a column at
    `x^(k*Delta)`, `k<=q`, has its p-th row zero as well. The tail gap becomes
    `O(w^(-(p*beta+1)))`; the radical criterion then forces
    `G=J^(d/gcd(d,ell))` for every isolated positive-index column, and kills
    primitive coprime endpoint digits. The live arbitrary-p,q cases are now
    non-coprime modes, collisions/earlier nonlinear forcing, and separate
    endpoint/source/descent identification.
    The c_*>1 delayed strip has a concrete row-collision control: for an
    active retained mode m and L=d*Delta/c, choose the first normal slice at
    `s=(3c-m)*L`. At row `2s`, the m-column linear term meets the top-column
    quadratic term `(3/8)*K^(-c)*C_s^2`; for `K=w^B` this is a nonzero
    negative Laurent contribution. Exact c=2 controls further show a negative
    Magnus column can cancel the first detector, and a nonlinear top term can
    cancel a simple pole while leaving a double pole. In the first control,
    finite cancellation stops at the explicit pre-scalar row
    `[x^8]=(3/128)K^(-2)` before scalar `x^10`; arbitrary added columns/tails
    remain live. Thus unqualified triangular isolation is refuted. Replay:
    `check_nonprimitive_hatted_delay_collision.py`.
    This collision is not c=2-specific: for every `c>=2`, the formal slice
    `Ahat=K^(2c)+x^2K^(2c-2)` with the retained `m=1` column and one delayed
    negative column cancels the complete first `K^(-1)` detector at
    `x^(3c+1)`, while all earlier top rows remain polynomial. Replay:
    `check_nonprimitive_all_c_first_detector_cancellation.py`. Hence any
    triangular isolation proof must control all same-row negative columns and
    nonlinear forcing uniformly in `c`.
    A stronger c>=3 family cancels every negative-tail row through scalar depth:
    with `c|d`, `c<m<3c/2`, `s=(3c-m)L`, and the negative index
    `ell_2=2m-3c`, the exact factor `F_theta` has zero z^2 and z^3
    coefficients, while its first possible pole is z^4 beyond depth `5cL`.
    Replay: `check_nonprimitive_all_c_delayed_jet_cancellation.py`. This is
    still a zero-scalar formal endpoint control; the full bracket system must
    exclude a required nonzero scalar carrier.
    The same displayed one-slice ansatz now has an exact stronger obstruction:
    for arbitrary formal `F(z)`, its weighted hatted Jacobian bracket is
    identically zero when `s=(3c-m)L`. The identity extends to any finite
    collection of pure-`K` fixed modes and arbitrary formal `F(z_1,...,z_r)`.
    Thus the pure fixed-mode lattice cannot supply the scalar carrier even
    before plane descent. A stronger chain-rule control now shows that the
    entire raw positive Magnus expression has zero weighted bracket for an
    arbitrary hatted A, including an off-lattice normal slice. The remaining
    producer must therefore enter through polynomial-part projection/carry,
    other inverse sectors, nonlinear completion outside that raw expression,
    or opposite-end coupling.
    More exactly, if `That=Shat-Bhat` is the full negative projection, then
    `E(Ahat,Bhat)=-E(Ahat,That)` and
    `[x^n]E=sum_(i+j=n)((j-v)A_i'T_j-(i-u)A_iT_j')`.
    Every tail block at the required total x-order remains; D-adic carry
    coordinates only rewrite `That`. No `R_p`-only scalar reduction follows
    without a new support/order theorem.
    Replay: `check_nonprimitive_all_c_delayed_jet_cancellation.py`.
    A new original-plane composition control realizes the residual `p=d`
    non-coprime mode with source invariance, aggregate marked jets, exact
    marked-descent saturation and genuine plane polynomial descent. In the
    smallest instance the retained fractional power also has zero negative
    `H`-tail, but the plane pair is a polynomial composition with zero
    Jacobian. Thus these local/global descent data still do not force the mode
    to vanish; the nonzero scalar Jacobian and endpoint coupling remain live.
    Replay: `check_nonprimitive_original_plane_composition_control.py`.
    A sharper carry-corrected endpoint-image obstruction now isolates the
    non-coprime polynomial-mode stratum. For
    `(alpha,beta,Delta,p,q,d)=(1,3,2,8,12,4)`, take
    `J=w^4(w-1)(w-2)`, `G=J^2`, and activate `a_10`. The three lower
    `H`-adic carry digits of `G` are all nonzero, but
    `G^(10/4)=J^5` is polynomial and the exact hatted bracket of
    `Ahat=G^2`, `Bhat=G^3+a_10*x^4*J^5` vanishes through every order below
    scalar order; marked descent is saturated. The same mode can be placed at
    both ends with one global coefficient, so the finite endpoint image gives
    no affine relation on the digits. Replay:
    `check_carry_corrected_mode_ideal_countercontrol.py`. The producer must
    exclude `d|e*r`, control nonlinear same-row forcing, or identify the two
    endpoint jets through original-plane descent. A conditional scalar-order
    cohomology check also shows that a lone polynomial `x^40` correction gives
    `E_40=24*(J^6 U)'-16*(J^4 V)'`, vanishing to order at least fifteen at the
    marked root, so it cannot be the unit scalar row; lower-row cross terms,
    a non-common slice, or the canonical negative projection are essential.
    The forced tail `T_40=x^40(eta*w+rho)` still has image in `(J^3)`, so
    the unit class is absent in `C[w]/(J^3)` for the isolated sector. This
    remains conditional on excluding added intermediate rows and nonlinear
    same-row forcing.
    A distinct quotient-Hankel producer is also falsified: for
    `rem_D(LJ+F)=mu*W`, solvability is exactly `gcd(D,L)|(mu*W-F)`; when
    `gcd(D,L)=1`, maximal-degree `W` is unrestricted. The exact nonprimitive
    control `D=(t+1)^3`, `L=t^2+t-2` attains the sharp Euclidean Hankel drop
    and realizes `rem_D(LJ)=t^2`. Thus another quotient identity cannot supply
     the needed degree loss; the missing input is source-character or explicit
     original-plane/descent restriction on the residue space. Replay:
     `check_quotient_hankel_remainder_control.py`.
    The endpoint route has a separate exact discriminator: the carry-corrected
    map `G -> (G^a,G^b)` has injective lower-root differential, but the first
    tail kernel `Phi=aV-bG^(b-a)U=0` is strictly larger than its tangent image.
    At `beta=2,d=2,a=2,b=3`, `H=w^2`, `g=-4w+3`,
    `U=(w-1)^3`, `V=(3/2)G*U` satisfies source/marked descent and polynomial
    top-column fractional variation while its normal digit defects are
    `(w-3,3w-1)`. The two-end extension `K=G+x^2,
    A=K^2+xU,B=K^3+xV` retains nonconstant proper-power symbols
    `(t^4+1)^2,(t^4+1)^3` under `x=z^2,w=zt`, with the tail at lower weights.
    Thus even nonmonomial endpoint symbols do not imply tangency; information
    beyond associated-graded endpoint data remains required. Replay:
    `check_endpoint_transverse_normal_discriminator.py`.
    The natural marked-chart descent of that control is now excluded: it gives
    `P=T^2+Y^3`, `Q=T^3+(3/2)(T-1)Y^3` with Jacobian
    `-9Y^5(XY+2)(2T+Y^3)` and a collapsed critical line; its hatted `x^2` row
    is nonzero, so corrections from `x^3` cannot repair it. Other completions
    with the same first endpoint jet remain open. Replay:
    `check_endpoint_normal_original_plane_obstruction.py`.
    A full-Keller polynomial-chart theorem now forces
    `G^(a-i)|A_i` and `G^(b-j)|B_j` for all `i<a,j<b` whenever
    `A=x^(ad)P(x,w/x), B=x^(bd)Q(x,w/x)` are polynomial, have endpoint values
    `G^a,G^b`, and `J(P,Q)=1`. It therefore excludes the two-ended hostile
    family’s `A_1=w^(ad-1)` at every simple root of `w^d+1`, including changes
    to its free `Y`-linear plane jet. This closes the first-order tangency
    bridge only under the explicit chart hypotheses; applying it to the full
    arbitrary source/descent branch and controlling later defects remain open.
    Replay: `check_polynomial_chart_keller_endpoint_divisibility.py`.
    The chart-construction gap is now removed conditionally for every actual
    zero-end signed-strip branch satisfying the full canonical tail boundary:
    the strip inequality makes `Ahat,Bhat` polynomial, the x=0 Keller row
    forces `Ahat_0=G^a,Bhat_0=G^b`, and the scalar tail gives
    `J(P,Q)=p*Delta*eta`. Thus the chart divisibilities apply with
    `d_chart=d*Delta`. The actual
    Keller bracket now forces the finite Magnus coefficients to be constant and
    supplies the scalar carrier on every reached normalized branch; source and
    descent alone do not. The remaining producer gap is reaching the
    signed-strip polynomial branch for unrestricted arbitrary `p,q`,
    opposite-end coupling, and later normal defects. Replay:
    `check_keller_forces_constant_magnus_tail.py` and
    `check_signed_strip_keller_chart_bridge.py`. Centered source descent
    further forces the boundary face parameter `lambda_0` to vanish at the
    marked root. The former claim that the source rectangle then glues every
    unmarked `lambda_xi` to one scalar `rho*xi^(d-1)` is withdrawn: the upper
    coefficient bound was overstated. The exact descended composition control
    in `chart-boundary-rho-countercontrol.md` has nonzero `rho`, two
    nonconstant proper-power endpoints, and opposite-end data that does not
    force `rho=0`; its row `A_2=rho^2 W^4` also exceeds the false
    `p*Delta-2` degree bound. Later normal defects remain open.
    A signed-strip hostile family retains endpoint powers, chart divisibility
    and the raw scalar row but has a nonzero post-scalar residue when its
    parameter `lambda` is nonzero, so a finite constant ladder is not by itself
    rational scalar-tail compatibility. Replay:
    `check_signed_strip_post_scalar_residue_obstruction.py`.
    Its `lambda=0` limit is not rescued by the lower scalar moments: all
    moments below `k=beta-1` vanish, but the first mixed residue is
    `c*u^(alpha-1)*v^(beta-1)`. The raw scalar condition `uv=1` and the full
    Keller residue condition contradict a division-free unit identity. This
    excludes that displayed family, while additional coefficients can still
    change the mixed residue. Replay:
    `check_signed_strip_mixed_residue_obstruction.py`.
    The signed-weight normalization theorem supplies the missing composition in
    the aligned two-line sector: after the boundary translation, its rectangle
    and strip theorem gives the polynomial signed-strip chart for arbitrary
    `p,q`, and the Keller x=0 row gives the common endpoint powers. Thus the
    remaining family-level work is opposite-end coupling and later
    normal-defect collapse. Centered descent forces `lambda_0=0`, but the
    unmarked `lambda_xi` are not globally glued by the stated rectangle: the
    exact `rho` countercontrol above retains arbitrary nonzero `rho` and no
    degree drop. The pure-monomial `G=W^d` stratum and later defects remain
    separate.
    The alignment/top-form reductions remain explicit hypotheses.
    Replay/evidence is kept with the
    signed-weight packet and is not promoted by finite checking.
2. **two-ended transport of the saturated balance family:** combine the UFD
   parametrization/factor lattice, the new universal Sigma-transport bridge,
   infinity Newton data and spectral Kummer class to force the bounded defect
   to disappear or force degree descent. The pure-monomial control shows that
   intermediate bracket rows must be handled explicitly, including zero-
   resultant components; the new one-step lemma gives the first exact
   valuation/degree test and leaves the resonant higher-row strata.
   On its coprime pure-monomial subfamily, the lemma now excludes the first
   row for every positive one-step order, leaving only simultaneous
   leading-pair corrections and genuinely higher transport as unresolved. The
   first-order cokernel calculation makes the remaining leading-pair test
   explicit: `T^2|a`, `S^2|b`, and
   `D|(S(a/T^2)-T(b/S^2))` are necessary and sufficient for tangent removal.
   More generally, every order-`x^h` square-row solution has the exact
   syzygy form `a=T A`, `u=(3/gamma)S A+T L`,
   `v=(gamma^2/3)S L`, with free `A,L,b`; the bracket row is the remaining
   first-order equation. Its reduced 11-term polynomial form is replayed by
   `check_balanced_syzygy_bracket_reduction.py`.
   At the next square row every such lift must also satisfy
   `D*T | D*S^3-(gamma/4)S^2A^2+(gamma^2/6)TSA L-T^2L^2`; this retains the
   simultaneous-correction strata without claiming closure.
    A retained common-factor family `D=T^2*S*E^2`,
    `A=(gamma/2)T*S*E`, `L=S^2E/2`, `b=0` makes the square identity exact and
    kills the first bracket row via `Xi=0`, yet is outside tangent removal.
    With `R=r` and no higher corrections, the exact remaining bracket term is
    `z^2 K`; its valuation equation classifies all zero rows: either
    `3delta=5h` with `S,E` constant, or `5h/3<delta<2h` with `S` constant and
    `T,E` shared powers of one polynomial. These models have zero normalized
    bracket/scalar; the monomial replay and a strict shared-power instance are
    in `check_second_bracket_resonance_control.py`. The exact families collapse
    to one variable after undoing weights. A nonzero `w`-scalar in this exact
    `z^2` row occurs only for constant `S,E` and linear `T` off the resonance;
    matching the scalar convolution forces `2h=5delta-6h`, hence
    `(h,delta)=(5m,8m)`, while this slice has `deg(G)=5` and the endpoint
    inequality `delta<deg(G)` fails. Thus the fixed-`R`, affine first-correction
    ansatz cannot supply the nonzero scalar producer in the endpoint
    normalization. The scalar slice now also has a necessary next-row formula
    with arbitrary `A_2,L_2` square corrections and truncated moving `R_2`:
    every correction term is `w^2`-divisible, so a nonzero constant row still
    cannot be cancelled by a moving remainder. `R_2` first enters full square
    compatibility at `x^(4h)`, so this is not a completed moving-remainder
    lift. More generally, for the retained `D=T^2*S*E^2` family, the exact
    `x^(2h)` bracket row with arbitrary homogeneous `A_2,L_2` and moving
    `R_2` lies in the ideal `(E)`, so nonconstant `E` cannot produce a unit
    scalar at that row. Higher corrections, later scalar order, the unit-`E`
    slice and global endpoint/descent conditions still carry the unresolved
    burden.
   The resonant first-row control `7h=4delta`, `a=u=v=0,b=1` satisfies both
   displayed first rows but fails this test for nonconstant `S`; the next
    square row kills that survivor when `T` is nonconstant and `gcd(T,S)=1`.
   A distinct constant-`D` resonance also survives every normalized square and
   bracket row: for even `h`, `delta=3h/2`, arbitrary nonconstant `T`,
   `H=T^3+(gamma/3)T*x^h`, `N=(gamma^2/6)T^2+x^h`, `Q=gamma*T`, `R=1`.
   It has zero scalar and degenerates after weight undoing, so it is a control
   for the zero stratum, not a Keller branch. Replay:
   `check_second_bracket_resonance_control.py`. Other first-order classes and
   simultaneous corrections remain.
   A squarefree/coprime degree exclusion is now exact: if `D,T,S` are
   pairwise coprime and squarefree, `DS` is nonconstant, and
   `deg(T)>max(deg(DS),2deg(A))`, then `D*T|D*S^3-M^2` is impossible.
   Without that degree bound an infinite non-tangent survivor remains:
   `D=1,T=w,S=w^2+c^2,A=1,L=0`, with explicit `b` and next-square lift on
   `2delta=3h`; it is outside `D=T^2*S*E^2` and has no scalar completion yet.
   Replay: `check_balanced_square_congruence_survivor.py`.
3. **nonprimitive perfect-power endpoints:** close the retained positive
   fractional columns when `c_*>1`; the primitive `lambda!=0` split is already
   removable by constant target translation;
   An AUTHOR-PROOF saturation audit shows the source-root action fixes
   `x=z^beta,w=z^Delta*t` and adds no condition to the common retained lattice.
   Every retained endpoint mode exactly saturates marked descent at both ends,
   and an explicit endpoint family realizes these local conditions for arbitrary
   retained constants. The remaining implication is global c-power/composition
   or strict plane degree descent, after delayed rows and endpoint-jet comparison.
   Note/check: `two-ended-nonprimitive-equivariant-saturation.md` and
   `check_two_ended_nonprimitive_equivariant_saturation.py`.
   A stronger original-plane hostile family now realizes this boundary for
   every coprime `a<b` and even d with `p=a*d,q=b*d`: take
   `T=X^alpha(Y^beta+Y^(beta-2))+Y^Delta`, `P=T^p+X`, `Q=T^q+Y`.
   Its Jacobian is nonconstant but the exact scalar diagonal is still `F=w`;
   in the 2:3 case its square defect is `N=X`. The first nonscalar bracket
   row precedes that scalar row, so endpoint/source/scalar data do not suffice.
   Replay: `check_original_plane_nonprimitive_scalar_hostile_family.py`.
   The exact hatted row is now isolated in the pure-even-core stratum:
   if `A_0=K_0^p`, `B_0=K_0^q` and the first odd coefficients are
   `A_(p*Delta+1)=a`, `B_(p*Delta+1)=b`, Keller constancy forces
   `b=(q/p)K_0^(q-p)a` unless `K_0` is a retained `Delta`-th-power stratum;
   the hostile family has `(a,b)=(1,0)` and fails this row. This is a
   restricted first-row syzygy, not the general simultaneous-transport lemma.
   Replay: `check_first_nonscalar_hatted_row.py` and
   `check_first_nonscalar_hatted_row_controls.py`.
   The exact zero/infinity transform is now known: if the infinity pole orders
   are `ubar,vbar`, then
   `Einf(tau,zeta)=-tau^(u+v+ubar+vbar-1)E(tau^-1,zeta/tau)`.
   Thus `X^r*w^j` lands in infinity row
   `u+v+ubar+vbar-1-r-j`; a first zero row is not an infinity row invariant.
   The polynomial Keller automorphism `P=X+Y^2,Q=P^2+Y` has zero-chart
   resonant class `Phi=2w!=0` but a constant infinity endpoint, proving that
   unrestricted two-ended polynomial descent does not force a common-root
   tangent. The remaining nonprimitive target must require and transport two
   nonconstant proper-power endpoint jets on isolated total-degree diagonals,
   with zero/constant and singular strata separate. Note/check:
     `two-ended-first-defect-transform.md` and
     `check_two_ended_first_defect_transform.py`.
     A distinct infinite hostile control now keeps both endpoint models
     nonmonomial and primitive, has explicit original-plane descent and
     `[P,Q](X,0)=1`, but has nonconstant `[P,Q](0,Y)`. Its first endpoint
     normal satisfies `aV-bG^(b-a)U=0` while `G^(a-1)` does not divide `U`.
     Thus endpoint normal data, source/plane descent, the scalar row and one
     affine-line Keller identity still do not force a global Keller mate.
     Replay: `check_two_ended_endpoint_normal_plane_jet_control.py`.
    The transform has an exact diagonal refinement: with
    `D_N F(z)=sum_(i+j=N)[X^i*w^j]F z^j` and
    `K=u+v+ubar+vbar-1`, `[tau^(K-N)]Einf=-D_N E`.
    If one zero row `X^r*C_r(w)` is isolated, this gives its exact coefficient
    in the infinity chart. But for a Keller pair every pre-scalar `C_r` is
    zero, so bracket transport alone gives only `0=0`; it does not isolate the
    residual `A` and `B` diagonals separately. Their candidate indices
    `N_A=u+ubar-rbar` and `N_B=v+vbar-rbar` need not agree. All zero,
    negative, repeated, and singular strata remain in scope.
    A second exact blocker is the rank-zero first-order stratum: for
    `A_0=G^a`, `B_0=G^b`, `b>a>1`, every `U` has the kernel choice
    `V=(b/a)*G^(b-a)*U`, so `Phi=0`; tangent removal additionally needs
    `G^(a-1)|U`. This divisibility must come from aggregate carry and
    two-ended plane descent, not first-order bracket transport.
    The isolated quadratic row sharpens this only to
    `(b/a)(b-a)G^(b-a-1)*(Delta*G*U*U' +
    (r-a*Delta)*G'*U^2)`. Nonzero `U` therefore has the formal shape
    `U=c*G^(a-r/Delta)` when the row is isolated, but tangent divisibility
    still needs the extra exponent/order inequality. The exact formal control
    `r=a*Delta,U=1,V=(b/a)*G^(b-a)` has identically zero hatted bracket and
    violates `G^(a-1)|U`; it has scalar bracket zero, so it is a hostile
    bracket-only control, not a Keller pair. Replay is included in
    `check_first_nonscalar_hatted_row_controls.py`.
    A stronger genuine Keller control is `P=X+Y^2,Q=P^4+Y`: at `(u,v)=(2,8)`
    it has `A=w^2+X^3`, `B=A^4+X^7*w`, `E=X^10`, with the same
    `U=1,V=4*w^6,Phi=0` and `w`-nondivisibility. Its infinity chart is
    polynomial with constant endpoint, so it kills unrestricted two-chart
    root extraction but leaves the two-nonconstant-endpoint theorem open.
   An exact c_*=2 hostile deformation is now excluded: for
   `T=X^a(Y^b+Y^(b-2))+Y^(b-a)`, `P=T^4+lambda*X`, lambda=0 is singular at
   the origin, while lambda!=0 gives an explicit nonconstant univariate `W`
   whose complex root produces a finite critical point of `P`; hence no
   polynomial Keller mate exists. This kills the first-coordinate ansatz,
   not the general second-coordinate or full c_*=2 branch. Replay:
   `check_original_plane_first_coordinate_criticality.py`.
4. **universal higher-band closure:** extend integral/plane descent or another
   genuinely family-level mechanism without reviving the falsified unbounded
   row-recursion route;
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
