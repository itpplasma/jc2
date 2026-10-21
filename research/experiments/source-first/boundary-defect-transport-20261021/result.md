# Boundary transport with the retained critical divisor

Author reconstruction, 21 October 2026; independent review NOT RUN.
Read base: d26d5ec4cb0b194738af9b0b58b77c49ef8e3187.

**VERIFIED — Verdict: SLACK LOCATED.** For a generic target line, the exact
identity is

    chi(C) = mu - R_aff - B,
    B = sum_E e_E f_E deg Gamma_E,
    R_aff = intersection of the retained critical divisor with C.

The signed infinity excess is retained in `d=mu+eta+S`. In the pending
Keller slack inequality its exact residual is `L_local-chi(C)`, where
`L_local` is the sum of the unused local mate-bound margins. No new
restriction on surviving Keller profiles is proved.

**VERIFIED — BEFORE/AFTER: unchanged.** BEFORE is the controller's surviving
class, with the same full plane polynomial Keller source, every actual missing
prime, reviewed unequal mixed and infinity restrictions, and the recorded
conditional degree filter. AFTER is the identical class. This packet identifies
terms and tests their source adapters; it neither promotes the pending packet
nor strengthens its hypotheses or accepts a numerical profile as realizable.

## 1. First arrow and cheapest rejection

**HYPOTHESIS — The first proposed closing arrow** is that a global boundary
transport law, after `J` is specialized to a nonzero constant, forces a positive
missing-prime contribution to be paid by a retained zero of `J`.

**VERIFIED — The first calibration must retain ramification.** On the SAME
source `C[s,y]`, take `G=s+s^2 y, H=y` and the target line `g=h+2`.
Its preimage has

    y=(2-s)/(s^2-1),
    C = A1_s minus {1,-1}, chi(C)=-1,
    mu=2, B=1, R_aff=2.

The retained critical points are the two distinct roots of
`-s^2+4s-1`, neither a deleted point. Thus `-1=2-2-1`.
The formula omitting `R_aff` would give `chi=1` and is exactly false.
At the actual missing prime, `e=1` and `J` is a unit. A boundary-only test
therefore misses these two retained critical points.
The alternative line `g=h+1` is exceptional: numerator and denominator of
the parametrization have the common factor `s-1`. It is detected and rejected,
not used to infer a generic Euler characteristic (`check.py:29–44`).

**VERIFIED — Retrieval and loss audit.** The named degree/slack, nonproper
budget and target-infinity packets were read, together with the polar-unit
and weighted-descent controls. `proof_context.py job source-first` was read.
The reservoir search for the generic-line Euler identity retrieved
`research/coord-20260922/global-inequality/proof.md`; the direct nearest
reconstruction is `docs/plane-boundary-and-fibers.md`, sections 1–4.
The latter already retains all finite punctures, including index one.
Passing to a divisor or Euler characteristic loses locations and coupling
between branches; it does not retain all coefficients of the simultaneous
polynomial pair. The identities below do not repair that loss.

## 2. Arbitrary polynomial maps: carriers and curve identity

**VERIFIED — Scope.** Let `F=(P,Q)` be ANY dominant polynomial map of the
literal source `S=C[x,y]`, with `J` not identically zero, not assumed constant.
Put `R=C[P,Q]`, `L=C(x,y)`, `mu=[L:Frac R]`, and let `A` be the FULL
normalization of `R` in `L`. Normality of `S` gives `A subset S`, hence a
birational morphism `rho:Spec S -> Spec A`, followed by a finite map `pi`.
For non-Keller maps `rho` need not be an open immersion: contracted source
curves cannot be labelled missing primes. Remove the finite set of target
points with positive-dimensional source fibers. Over its complement `rho`
is an open immersion by quasi-finite Zariski main. Generic target lines
avoid this finite set, as well as normalizer singularities and exceptional
points of the finitely many divisorial maps. Missing primes below refer to
the actual generic missing divisors in this open comparison, not to a
chosen partial normalization. In the two requested controls `rho` is an
open immersion everywhere, with the explicitly known full normalizer.

**VERIFIED — Degenerate case.** If `J` is identically zero, the map is not
dominant in characteristic zero. The finite degree `mu`, finite normalization
cover and degree-`mu` Hurwitz identity in this task are then undefined. No
claim extending these formulas to that case is made.

**VERIFIED — Curve derivation.** Choose a generic target line `ell` and a
linear coordinate `T` on it. Its source preimage `C` is smooth; if necessary
apply the following argument to its connected components and add. `T`
extends from the smooth projective completion `Cbar` to `P1`, of total
degree `mu`. Let `g` denote the sum of genera, `k` the number of components,
`r_fin` the number of punctures over finite `T`, and `r_inf` the number
over infinity. Let `e_b` be the full mapping index at a puncture. Define

    R_aff = sum_(p in C) (e_p-1),
    B = sum_(finite punctures b) e_b,
    N = r_fin = sum_E f_E deg Gamma_E.

The map is nonconstant on every component; no contracted component meets
our generic line. Riemann–Hurwitz and the pole-degree identity give

    2k-2g = 2mu - R_aff
             - sum_fin(e_b-1) - sum_inf(e_b-1),
    sum_inf e_b=mu.

Subtracting `r_fin+r_inf` proves, without an inequality,

    chi(C)=mu-R_aff-B.                                  (1)

A transverse slice at a generic missing divisor has local equation
`u^e=z`, with tangential coordinate fixed. Each of its `f_E deg Gamma_E`
points contributes `e_E`, even when `e_E=1`. Thus the displayed expression
for `B` is the actual full boundary contribution.
At a retained critical divisor mapping to a target curve, a transverse
slice has ramification order `ord_D J`; equivalently the local Jacobian
of `(H,T)` restricted to the smooth level `H=c` is the derivative of `T`
up to a unit. Consequently

    R_aff = sum_(retained critical D)
                ord_D(J) f_D deg F(D).                  (2)

A critical component contracted to a target point is avoided by `ell`,
and contributes zero to this generic-line intersection. This is an explicit
scope condition, not deletion of a critical curve from the original map.

## 3. Discriminant and norm of the Jacobian

**VERIFIED — Discriminant divisor.** At a target divisor `Gamma`, the
normalization gives extensions of DVRs. Characteristic zero makes the
codimension-one different exponent `e-1`; residue degrees remain separate.
The discriminant divisor of the FULL finite normalization therefore has
coefficient `sum_(D over Gamma) (e_D-1) f_D`. Denote its polynomial equation,
up to a nonzero scalar, by `Delta_A`. This is a divisorial definition, not
an assertion that an arbitrarily chosen monogenic order is already normal.
Normal surface finiteness over the smooth plane also gives local freeness,
so it agrees with the trace-pairing discriminant divisor. Then

    deg Delta_A = R_aff + sum_E (e_E-1) f_E deg Gamma_E
                = R_aff+B-N,
    chi(C) = mu-deg Delta_A-N.                          (3)

A missing unramified prime occurs in `N` but not in `Delta_A`. Replacing
missing boundary by branch support loses exactly that contribution.

**VERIFIED — Signed norm identity.** Write `j_D=v_D(J)`. The rational field
norm need not be polynomial, since `J` need not be integral over `R`. On the
affine target,

    div Norm(J) = pushforward(retained div_0 J)
                   + sum_E j_E f_E Gamma_E.             (4)

At `E`, let `a_E=v_E(dx wedge dy)`. The SAME polynomial pair gives

    a_E+j_E=e_E-1,
    Div(Delta_A)-div Norm(J) = sum_E a_E f_E Gamma_E.      (5)

These are equalities of divisors. In particular they are not inequalities
between effective divisors: `j_E` can be negative although `J` is polynomial
on the source. Under the Keller condition all `j_D=0` and `Norm(J)` is a
constant, but (5) still permits the entire discriminant to come from the
missing source-volume orders `a_E=e_E-1`. An index-one missing divisor
contributes neither a different exponent nor a Jacobian zero.

## 4. Full infinity budget and resolved differential identity

**VERIFIED — Norm of a source line.** Let `d=max(deg P,deg Q)`. For a generic
source affine line `h=0`, its image has degree `d` and generic mapping degree
one. Indeed the locus of distinct source pairs with equal image has dimension
at most two: over the quasi-finite locus this follows by finite fibers, and
over the finitely many exceptional target values a product of two fiber
curves also has dimension at most two. Sending a pair to its unique common
source line shows that a generic line has only finitely many collision pairs.
Its polynomial parametrization of maximum degree `d` has no projective base
point, so generic injectivity gives image degree `d`.

At a missing divisor put `M_E=max(0,-v_E(x),-v_E(y))>0`; a nonnegative pair
would give a source center and therefore a retained divisor, a contradiction.
At every prime `W` over target infinity put
`m_W=max(-v_W(x),-v_W(y))>0`. Choose one generic source linear frame avoiding
leading cancellations at all these primes. Pushforward of `div(h)` gives

    d = S + sum_W m_W f_W,
    S = sum_E M_E f_E deg Gamma_E,
    mu = sum_W e_W f_W,
    d = mu+eta+S, eta=sum_W f_W(m_W-e_W).                (6)

This is valid for nonconstant `J`; the sign of `eta` is not fixed.
All finite codimension-two exceptions have zero divisorial contribution.

**VERIFIED — Infinity differential correction.** Use target coordinates
`u=1/P, z=Q/P`, so `dP wedge dQ=-u^-3 du wedge dz`. At `W`,

    a_W+j_W=-2e_W-1,
    lambda_W:=a_W+2m_W+1 >=0,
    2(m_W-e_W)=j_W+lambda_W.                            (7)

The inequality is just the pole bound on `dx wedge dy` in a generic linear
source frame. It does not constrain the sign of `j_W`. In particular
`2eta=sum_W f_W(j_W+lambda_W)`.
The Keller specialization sets `j_W=0`. The reviewed infinity packet then
uses substantially more polynomial-mate information to obtain
`m_W>=2e_W+2` in the NONINVERTIBLE plane case. Neither that estimate nor
`eta>=1` is silently imposed on a non-Keller control or an automorphism.

**VERIFIED — Resolved global form.** Resolve the actual rational plane map
by `p:W -> P2_source`, `q:W -> P2_target`, with relative Jacobian divisors
`R_p,R_q` and source/target infinity lines `H_s,H_t`. As rational two-forms,

    q*(dP wedge dQ)=(J o p) p*(dx wedge dy),
    -3q*H_t+R_q = -3p*H_s+R_p+div_W(J o p).             (8)

This retains contracted curves, source zeros of `J`, and every boundary
valuation. Equations (5) and (7) are its codimension-one finite-map slices.
The effectivity of `R_q` does not make the signed divisor of `J o p`
effective at source infinity. No positivity rule transporting a missing
component into a retained critical component follows from (8).

## 5. Exact evaluations on the requested controls

**VERIFIED — All entries below refer to one actual source per row.** A prime
entry is `(e,f,m,j,a)` at infinity and `(e,f,M,j,a)` at a missing divisor;
`a` is the source-volume order. The source shear is transported literally.
No pieces of controls are combined. `check.py` verifies the displayed
polynomials and exact counts over `Q`; the proofs explain all parameter ranges.

### 5.1 The family `G0=s^a+s^(2a)y, H0=y`

**VERIFIED — Arbitrary integers `a>=1, m>=2`.** Use the actual source frame
`X=s+y^m, Y=y`, with inverse `s=X-Y^m, y=Y`. The two-plane-chart full
normalizer in the supplied packet has missing chart

    s=1/t, y=t^(2a)g-t^a, E={t=0}.

Projection is finite because the homogeneous defining polynomial has the
nonzero middle coefficient one; both charts are smooth planes, so this
is the FULL normalization. Its only missing prime has image `h=0` and

    (e,f,M,j,a_E)=(a,1,1,1-a,2a-2), deg Gamma=1.
    J=a s^(a-1)(1+2s^a y), mu=2a, d=2am+1, S=1.

The pole of `s` ensures `M=1` after this shear. `j_E+a_E=a-1=e-1`.
At target infinity the valuation `v(y)=-1, v(s)=0` has residue extension
`C(s)/C(s^(-2a))` of degree `2a`. Thus it has `(e,f)=(1,2a)` and exhausts
all infinity primes by the degree sum. In the sheared frame,

    W: (e,f,m,j,a_W)=(1,2a,m,-1,-2),
    lambda_W=2m-1, eta=2a(m-1),
    d=S+mf=1+2am=mu+eta+S.

For the exact transverse target line `g=3h+2`,

    y=(2-s^a)/(s^(2a)-3).

The numerator and denominator are coprime: a common root would have
`s^a=2` and `s^(2a)=3`. The denominator has `2a` simple roots. The
projective completion is `P1_s`; it has `2a` poles over target infinity
and the one finite puncture `s=infinity`, of mapping index `a`.

    genus=0, punctures=2a+1, chi=1-2a,
    R_aff=(a-1)+2a=3a-1, B=a,
    1-2a=2a-(3a-1)-a.

Here `s=0` contributes `a-1`; the off-line critical curve contributes the
`2a` simple roots of `-s^(2a)+4s^a-3`. They are disjoint from the deleted
poles. The two roots in `s^a` are `1,3`, distinct and nonzero. This proves
the ramification count in all degrees, not only the tested `a=1,...,4`.

The finite discriminant and the exact field norm are

    Delta_A ~ g^(a-1) h^(a-1) (1+4gh)^a, deg Delta_A=4a-2,
    Norm(J)=-a^(2a) g^(a-1)(1+4gh)^a / h^(a-1).

The critical divisors `s=0` and `1+2s^a y=0` push forward with weights
`a-1` and `a`, respectively; the latter image is `1+4gh=0`, of degree two.
The missing divisor adds discriminant weight `a-1` on `h=0`.
Consequently `deg Delta_A=R_aff+(a-1)`, and (5) adds exactly `2a-2`
to the `h`-valuation of `Norm(J)`. The net finite degree of `Norm(J)` is
`2a`, equal to `-f_W j_W`. Negative missing valuations are essential.
For the source line `X+Y+1=0`, put `B0=h^m+h+1`. Its exact norm is

    Norm(X+Y+1) = [h B0^(2a)+(-1)^a B0^a-g]/h.

Its numerator has degree `2am+1` and denominator degree one. This directly
checks the infinity norm budget without substituting another source map.

### 5.2 The degree-eight polar-unit pair

**VERIFIED — One source and its full normalization.** In `s=X-Y^2,y=Y`,

    G=s+s^2 y,
    H=y-s y^2+(3/2)y^4,
    J=1+6y^3+12s y^4-3s^2 y^2,
    mu=8, d=5.

The supplied full-normalization proof makes the SAME two-chart surface
finite over `C[g,h]` using the integral polynomial

    A0=y+(3/2)y^4-h,
    Phi=A0^2+y A0-g y^3=0,

of degree eight and constant leading coefficient `9/4`. Gauss irreducibility
follows since the coefficients of this polynomial, linear in `g`, are coprime
in `C(h)[y]`: its constant term at `y=0` is `h^2`.
Its sole missing divisor has chart `s=1/t,y=t^2g-t` and

    E: (e,f,M,j,a_E)=(1,1,1,0,0), Gamma={h=0}, S=1.

Indeed `H=-2t+O(t^2)` and `J=-2+O(t)`. The weighted monomial valuation
`v(s)=-3,v(y)=-2` is normalized, since `gcd(3,2)=1`. Its target poles have
order eight and the target residue `h/g=(3/2)y^3/s^2` generates the full
residue field. Thus `(e,f)=(8,1)` exhausts the infinity sum. Since
`X=s+y^2`, its source pole is four:

    W: (e,f,m,j,a_W)=(8,1,4,-11,-6), lambda_W=3,
    eta=-4, d=1+4=8-4+1.

The `J` top `12s y^4` has pole eleven, and the volume form has order `-6`.
In particular (7) reads `-8=-11+3`, rather than a positive-excess bound.

On the exact target line `g=h+1`, the source equation is quadratic in `s`:

    y s^2+(1+y^2)s-y-(3/2)y^4-1=0,
    D(y)=6y^5+y^4+6y^2+4y+1.

`D` is squarefree, of degree five, so the smooth completion is a genus-two
hyperelliptic curve. At `y=0` one of its two points is retained (`s=1`),
while the other is the index-one missing point. The degree-five model has
one point at infinity. Thus the original affine curve has two punctures,
not all points of the hyperelliptic model's affine chart.

    genus=2, punctures=2, chi=-4, B=1,
    R_aff=11, -4=8-11-1.

This `R_aff` is computed independently of Hurwitz by elimination. The exact
resultant of the source line equation and `J` in `s` is `-y^2 T(y)/4`, where

    T=864y^11+135y^10+1296y^8+684y^7+180y^6+516y^5
        +264y^4+12y^2+24y+8.

`T` is squarefree; its roots avoid `y=0` and the hyperelliptic branch roots.
The Euclidean common-root remainder is linear with nonvanishing coefficient
at these roots. Hence each gives exactly one retained simple critical point.
The factor `y^2` is a resultant leading-coefficient artifact: `J(s,0)=1`.
It is not an additional critical contribution (`check.py:103–114`).

The monogenic order `C[g,h,y]` is NOT the full normalization. Its polynomial
discriminant contains `h^2`; the normalized discriminant is

    Delta_A ~ disc_y(Phi)/h^2, deg Delta_A=11,
    Norm(J)=(2/3)^10 disc_y(Phi)/h^2.                    (9)

The conductor factor is verified geometrically: away from `y=0`,
`s=A0/y^2`, so the order and the normalization agree. Over the generic point
of `h=0`, the retained branch has `y=h+O(h^2)` and the missing branch has
`y=h/2+O(h^2)`. They are unramified but their `y` values coincide to order
one, giving the exact squared factor `h^2`. All other branches are separated.
Thus the discriminant zero along `h=0` in this ORDER is spurious. The exact
resultant norm in (9) independently checks removal of this factor.
Here `a_E=0`, so the full discriminant and `Norm(J)` have the same divisor.
For `X+Y+1`, the exact norm computed from `Phi` is `N5/(162h)` with `N5`
a nonzero degree-five polynomial (stored in `identities.json`). This checks
`S=1` and the infinity pole four directly.

**VERIFIED — Meaning of “paid”.** These controls have positive retained
critical contributions `3a-1` and `11` in the SAME-source Hurwitz identity.
For the polar control every discriminant contribution is retained; for
`G0` the missing ramification contributes an additional `a-1`. The boundary
cost and critical cost add to `mu-chi`, rather than being equal to each other.
These examples do not prove a universal inequality paying each missing prime
with a specific Jacobian zero. Establishing such a plane-global relation is
precisely the missing producer.

### 5.3 Positive controls and deliberate mutations

**VERIFIED — Genuine automorphisms of unbounded degree.** For any `m,k>=2`,

    P=x+y^m, Q=y+(x+y^m)^k,
    y=Q-P^k, x=P-(Q-P^k)^m.

Both inverse compositions hold and `J=1`. The generic line preimage is an
affine line. The unique infinity prime has `(e,f,m,j,a_W)=(1,1,mk,0,-3)`;
`d=mk`, `eta=mk-1`, `S=B=R_aff=deg Delta_A=0`, `chi=1`.
Thus `d=1+(mk-1)` and `1=1-0-0`, with no missing divisor inserted.
The symbolic formulas prove the arbitrary-degree statements; the script
regresses four two-shear examples and all four inverse identities.

**VERIFIED — Proper non-Keller mutation.** Remove `s^(2a)y` from `G0` to
obtain `(s^a,y)`, `a>=2`. This finite map has no missing prime, degree `mu=a`,
`R_aff=a-1`, `chi=1`, and `Delta_A~g^(a-1)`. Its infinity prime has
`(e,f,m,j,a_W)=(a,1,a,1-a,-a-2)`, so `eta=S=0` and `d=a`.
Retained critical points therefore occur even without a missing prime.

**VERIFIED — Mutated polar mate.** Replacing `H` by `H+Y` adds `G_X` to
`J` and fails the old full polar quotient identity. `check.py:147–151`
checks its nonzero exact remainder modulo the SAME `G_Y`. The mutation is
deliberately rejected, not silently substituted for the degree-eight source.

## 6. Locate every loss in the pending Keller inequality

**VERIFIED — Exact algebra, conditional only on the stated local bound.**
Use the pending packet's notation `c_E=min{M_E,(r_E-1)delta_E}` and set

    C_local=sum_E c_E f_E deg Gamma_E,
    L_local=sum_E [(d-2)M_E-c_E-e_E] f_E deg Gamma_E.

Here `r_E` is the top multiplicity from that packet, not a number of punctures.
Assuming its SAME-source local mate inequality, each bracket is nonnegative.
Substituting (1) and (6), with no estimate, gives

    (d-1)(d-2-mu)-(d-2)(eta-1)-C_local
       = L_local-R_aff-chi(C).                          (10)

For Keller maps `R_aff=0`, and the exact residual in the published inequality
is therefore

    L_local-chi(C) = L_local+2g+r-2,                     (11)

where the Keller generic curve is connected and `r` is its total puncture
count. `C_local` is the prior packet's correction, not our source curve.
The derivation of (10) is algebraic even on controls where the Keller mate
inequality is unavailable; in that use `L_local` is a signed definition.

**VERIFIED — The actual discarded information is as follows.**

1. The nonconstant-J curve formula loses `R_aff` if used as though the map
   were Keller. Specializing to an ACTUAL Keller pair does make it zero;
   it does not force `B=0`.
2. The local inequality discards `L_local`, whose nonnegativity uses the
   polynomial-mate input. Its derivation already loses coefficient
   cancellations and replaces actual derivative pole orders by upper bounds.
   Quantifying those cancellations independently would be additional input.
3. The pending packet uses `chi<=0`, discarding exactly `-chi`. Its stronger
   generic `chi<=1` is sharpened only by the plane-embedding argument:
   `chi=1` gives an embedded affine line, Abhyankar–Moh–Suzuki makes its
   defining polynomial a coordinate, and its polynomial Keller mate then
   makes the pair an automorphism. This justifies excluding that case, not
   assigning a larger universal negative value to `chi`.
4. Passing from `c_E` to `ceil(M_E/2)`, or from the actual `eta` to a lower
   bound such as `1`, discards further nonnegative quantities. They are
   numerical weakenings of the same inequality, not missing transport terms.
5. Passing from the full finite normalization to a monogenic order can
   instead ADD false positive discriminant terms. The polar example's
   `h^2` shows why that is not a legitimate sharpening.

**VERIFIED — Exact numerical residuals on all controls.** The varying output
of each sheared non-Keller example has pure `Y^d` top, and the adapted missing
frame has `M=1`, so the displayed formula gives `c_E=1` there. This is a
numerical evaluation, not an assertion that they possess Keller mates.

| Source | `C_local` | `L_local` | `R_aff` | `chi` | Residual (10) |
|---|---:|---:|---:|---:|---:|
| `G0`, `a>=1,m>=2` | 1 | `2am-a-2` | `3a-1` | `1-2a` | `2a(m-1)-2` |
| polar-unit | 1 | 1 | 11 | -4 | -6 |
| two-shear automorphism, `d=mk` | 0 | 0 | 0 | 1 | -1 |
| proper mutation `(s^a,y)` | 0 | 0 | `a-1` | 1 | `-a` |

**VERIFIED — Non-quasi-finite calibration.** The actual map `(s,sy)` has
`A=C[g,h]`, `mu=1`, and a contracted critical curve `{s=0}` over `(0,0)`.
Its generic missing divisor is `{g=0}` with
`(e,f,M,j,a_E)=(1,1,1,1,-1)`. The target line `g=h+2` has source
`y=1-2/s`, hence `C=C*`, `chi=0`, `B=1`, `R_aff=0`.
The zero of `J=s` is contracted and does not meet this generic curve.
Thus even on a plane source the overly strong arbitrary-map arrow
`B>0 => R_aff>0` is false; its Keller-only version remains the unproved
arrow, not a consequence of a generic-line conservation law. The unique
infinity prime has `(e,f,m,j,a_W)=(1,1,1,-1,-2)`, `S=1, eta=0, d=2`.
Here `Norm(J)=g` while `Delta_A=1`; the negative correction `a_E=-1`
in (5) is indispensable. Its top has no proper-power factor, so the local
mate inequality is inapplicable (`C_local=0,L_local=-1`).

The script checks (10), (1), (3), (5)'s degree consequence and (6)–(7)
for every row; `checks.json` records the full exact valuations. Automorphisms
are outside the nonautomorphism `chi<=0` step. The polar row explicitly
violates the unsigned Keller slack if its nonconstant Jacobian is ignored.

**VERIFIED — What sharpening did not produce.** Keeping `L_local` and
`-chi` yields an exact remainder, but supplies neither quantity independently.
The discriminant equation is the same Hurwitz count with the unramified
missing points restored, and the norm equation has the source-volume
correction (5). None of these reconstructions excludes a previously
surviving hypothetical Keller profile. No claim is made that every numerical
solution of these identities has an actual polynomial realization.

**HYPOTHESIS — First unproved implication left.** Under the full Keller hypotheses on the SAME global plane
polynomial pair, a nonempty missing boundary forces `R_aff>0`, or forces a
strict source restriction on `L_local`, genus or punctures beyond those
already recorded. The first formulation is exactly the desired transport
producer and would settle the missing-boundary case; it is not proved by
an equality whose other side contains uncontrolled topology. The required
new input must use simultaneous plane polynomial membership of both outputs
and constant Jacobian, beyond the volume identity and generic-line counts.

## 7. Dimension test on the supplied original three-variable map

**VERIFIED — Original polynomial source retained.** Use precisely the map
of `docs/control-normalization.md:7–25`, on `C[x,y,z]`, with `h0=1+xy`:

    a=h0^3 z+y^2 h0(4+3xy),
    b=y+3x h0^2 z+3xy^2(4+3xy),
    c=2x-3x^2 y-x^3 z.

Exact expansion gives determinant `-2` and the supplied three-point collision.
The finite normalization and its field generator satisfy

    c t^3-2t^2+b t-2a=0,
    x=2/(3ct^2-4t+b), y=t-1/x,
    z=(2-3xy-c/x)/x^2.

These rational formulas are used to parametrize a curve, never asserted to
be polynomial inverse coordinates on the whole source.

**VERIFIED — An actual generic-line test.** Take the target line
`(a,b,c)=(w,w,1+w)`. Its complete curve is rational, with

    D=t^3+t-2, K=t(t^3+t^2-4t+4),
    w=(-t^3+2t^2)/D,
    3ct^2-4t+b=2K/D,
    x=D/K, y=-t(t-3)(t-2)/D.

The displayed inverse formula gives `z` with denominator only `D^4`; the
script verifies its substitution into ALL THREE original outputs. `D` and
`K` are coprime and squarefree, of degrees three and four. Also

    dw/dt=-2K/D^2.

Thus the four roots of `K` are four simple ramification points with finite
image. They are missing from the actual source because `x` has a pole.
The roots of `D` are its three target-infinity points. The point `t=infinity`
is RETAINED, with source coordinates `(0,-1,-5)` and `w=-1`; discarding it
would give the wrong Euler characteristic. At `x=0`, the line equations
force exactly this source point, so no additional source component is hidden
by the field parametrization on `x!=0`.
The discriminant restricted to the line has degree four and is squarefree,
so the four branch images are distinct; this is a transverse generic-line
configuration, not the special parallel line at constant `b,c`.

    mu=3, genus=0, finite missing count=4,
    B=4*2=8, R_aff=0, infinity punctures=3,
    chi=2-(4+3)=-5=3-0-8.

**VERIFIED — Dimension conclusion.** Equations (1) and (3) are identities
of curves and hold verbatim after cutting a generic line in ANY target
dimension. In dimension three this requires TWO target linear equations.
A target plane instead gives an affine surface; its Euler characteristic
has no curve genus formula. The norm/different identities also persist in
codimension one in every dimension. The top-form infinity relation becomes
`a_W+j_W=-n e_W-1` and `n(m_W-e_W)=j_W+lambda_W` in dimension `n`.
They are compatible with this original Keller source having missing boundary.

The plane-specific ingredients used in the pending inequality are the
embedding `C subset A2` (needed for Abhyankar–Moh–Suzuki in the `chi=1`
case), the degree-`d` image of a GENERIC SOURCE LINE in the norm budget,
and the two-variable polynomial-mate derivative bounds. In dimension three
a source hyperplane is a surface, and its image hypersurface degree in
`Norm(h)` is not identified with `max(deg a,deg b,deg c)` by the plane-line
parametrization argument. Generic-line Riemann–Hurwitz itself is NOT the
missing plane-only ingredient. Its genus-zero occurrence on this control
does not produce an embedded affine line in `A2`.

## 8. Verification limits, anomalies and handoff

**VERIFIED — Exact evidence.** Run the single owned `check.py` with the repo
venv Python. It writes `checks.json` and `identities.json`. Polynomial
identities, resultants, squarefreeness, rational inverses, pole orders and
finite discriminant degrees are computed over `Q`. The proofs above cover
the stated unbounded control families; the finite regression range alone
is not their proof. `freeze.json` records every executable/output hash and
the read-source hashes. It does not hash itself or recursively hash the
handoff containing its companion file hashes.

**VERIFIED — Traced anomalies.** The first script run failed in the original
`check.py:174`, called from the original `squarefree` helper at line 27:
the gcd was the constant `2`, not `1`. This was a content-normalization
error in the test, not repeated roots. The corrected helper tests gcd degree
zero. The complete corrected run passed. The potentially misleading
exceptional line, polar resultant factor `y^2`, and monogenic conductor
factor `h^2` were each traced to their exact defining equations above before
being interpreted. The initial directory listing reported that the owned
directory did not yet exist; it was created, with no external file changes.

**VERIFIED — Limits.** These are author-checked reconstructions and controls,
not independent review or a formal proof of JC2. No Keller counterexample
profile was removed, no conditional finite search was universalized, and
no shared state, repository history, cluster or other worker's files were
changed by this worker. The pending degree/slack packet retains its prior
review status.

**HYPOTHESIS — Recommended next step.** Return the exact residual (11) and
the source-volume correction (5) to the controller as the stopping point.
Reopen only for a concrete plane-specific relation bounding one of these
terms using the SAME actual pair; do not start another unsigned
ramification/discriminant-count continuation from the identities alone.
