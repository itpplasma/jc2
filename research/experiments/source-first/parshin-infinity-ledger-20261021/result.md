# Parshin residues and the two-pencil boundary ledger

Read base: 1e859988ad1ac5a1b9f508359e59d15786f1316d.
Author reconstruction; independent review not run.
**VERIFIED — Verdict: REDUCES TO KNOWN IDENTITIES (park), scoped below.**

**VERIFIED — BEFORE/AFTER: unchanged.** No surviving hypothetical plane Keller
counterexample class is removed by the calculations below. The full source,
both polynomial outputs, the same constant Jacobian, and the full normalization
remain the quantifiers of the target. The explicit non-Keller pairs are controls,
not substitutes for that source. No missing prime is assumed ramified.

**HYPOTHESIS — First implication tested.** Boundary-flag residues of polynomial
two-forms, combined with the two Hamiltonian foliation index sums, force a new
bound on Theta=2 Delta_inf-r or a lower bound on boundary self-intersections.
The nearest failure is the single-pencil upper bound in docs/obstructions.md:
its missing input is a lower bound insensitive to uncontrolled infinity data.

**VERIFIED — Immediate falsifier for the specified residue column.** For every
monomial with i,j>=0,

    x^i y^j dx wedge dy = d( x^(i+1) y^j dy/(i+1) ).       (1)

This is an identity of rational differentials on EVERY birational model of the
source plane. At a smooth flag (C,p), take t transverse and z along C. For a
rational one-form alpha=A dt+B dz, the dt wedge dz coefficient of d alpha is
partial_t B-partial_z A. Its t^-1 coefficient is -partial_z A_{-1}(z):
partial_t B has no t^-1 coefficient. The coefficient of z^-1 of a derivative
of a Laurent series is zero. Thus Res_(p,C)(d alpha)=0. The same calculation
applies branch by branch after normalization/resolution. Consequently EVERY
flag residue of (1) is zero, not merely either global sum. This uses neither
J nor P,Q nor their normalization. It is stronger than a transport-ledger
reduction and decisively refutes obtaining a nonzero balance from the forms
specified in GM-04. Polynomial linear combinations have the same property.
This does not refute residues of rational forms with fibre denominators.

## One fixed surface and actual normalizations

**VERIFIED — Construction.** In the original source frame (x,y), start at
P2_source and keep its strict infinity line L. Resolve simultaneously the
four rational maps

    [P:1], [Q:1], [P:Q:1], [P-Q:1].                       (2)

At each boundary base point blow up once, keep BOTH affine charts, and repeat.
The source affine plane is untouched. All centers and charts in this packet
are exact over Q. The resulting smooth projective V has SNC boundary D;
(2) are morphisms. It dominates the normalization of P2_target in C(x,y),
so the strict transforms of the actual full-normalization missing primes E,
primes W over generic target infinity, and all contracted boundary components
are present on this SAME V. There is no deletion of a contracted curve.

The executable certificate is the ordered `centers` list in each control JSON.
A center gives the current component C={u=0}, its optional second boundary
component {v=0}, the rational expressions for the ORIGINAL x,y, and v=r.
Its two blowup charts are

    (u_old,v_old)=(u,r+uv), (uv,r+u).                    (3)

The new component is u=0 in both charts. The first is its birth chart; the
second covers its point at infinity. Roots in the first chart are all checked;
only v=0 is new in the reciprocal chart. Common polynomial factors are
removed from each homogeneous tuple before locating common zeros on u=0.
Every such zero is resolved. This describes the model uniquely, including
all infinitely near centers. Boundary self-intersections start at L^2=1;
each blowup decreases those of the one or two incident components by one
and creates a (-1)-curve. The final `nodes` list gives actual local x,y charts
and both index contributions at every boundary intersection. It also records
the identically zero polynomial-form residue column. `extra_CS` lists all
non-node singular contributions; no singular point is silently discarded.

**VERIFIED — Negative controls, kept separate.** Set s=x-y^2. The complete
pairs are

    G0:   P=s+s^2 y, Q=y,                   mu=2;
    polar:P=s+s^2 y, Q=y-s y^2+(3/2)y^4,    mu=8.         (4)

Here eight is the FIELD degree; the polar pair's maximum polynomial degree
in the fixed sheared frame is five. The inverse shear is explicitly
(x,y)=(s+y^2,y). In the (s,y) frame the Jacobians are respectively

    1+2sy,
    1-3s^2 y^2+6y^3+12sy^4.                             (5)

They are nonconstant on the whole plane. Neither is a Keller source.

For completeness the full normalizer of BOTH pairs is the same smooth
surface Z with charts (s,y) and (t,g):

    s=1/t, y=t^2 g-t, g=s+s^2 y.

It is the closed surface y S^2+S V-g V^2=0 in A2_(g,y) x P1_[S:V].
Projection to (g,y) is projective with finite fibers (the SV coefficient
is one), hence finite; smoothness is explicit in the two charts. Thus it
is the full normalization for G0. For the polar pair, put
A_y=y+(3/2)y^4-h. The identity

    A_y^2+y A_y-g y^3=0

is degree eight in y with constant leading coefficient 9/4. Therefore y
is integral over C[g,h], and Z is finite over this NEW target too. The
extension of h to its second chart is

    h=-2t+3t^2 g-t^3 g^2+(3/2)t^4(1-tg)^4.

Normality and the unchanged fraction field prove this is the FULL new
normalization, not an inherited partial order. The equation is primitive
and linear in g over C(h)[y], with coprime coefficient -y^3 and constant
term having value h^2 at y=0; Gauss's lemma proves irreducibility and mu=8.
The whole missing boundary is E={t=0}, mapping to Q=0 with parameter g.
For both pairs e_E=f_E=1, (v_E x,v_E y)=(-1,1), and
v_E(dx wedge dy)=v_E(J)=0. In particular missing does NOT mean ramified.
The values of J on E are -1 and -2, respectively. Their defect is elsewhere.

**VERIFIED — Positive controls of unrestricted degree.** Use the two families

    A_(m,k): P=x+y^m, Q=y+P^k,             m,k>=2;
    T_m:     P=x+y^m, Q=y,                 m>=2.         (6)

Their inverse coordinates are, respectively,

    y=b-a^k, x=a-(b-a^k)^m;
    y=b,     x=a-b^m.

Substitution checks each of the four inverse compositions separately, and
differentiation gives J=1. Their full normalizations are the entire source
planes and there are NO missing primes. The finite exact resolution rows
are A_(2,2) and T_5. The unbounded family assertion follows from these
explicit identities, not from a finite search. These controls test universal
necessary intermediate assertions; they do not test a claim premised on an
actual missing prime.

## Both residue laws, and the distinct Euler-Jacobi column

**VERIFIED — Reciprocity as requested.** With a consistent flag orientation,
write

    for each complete C: sum_(p in C) Res_(p,C) omega=0;
    for each point p:    sum_(C through p) Res_(p,C) omega=0.   (7)

Branches are counted separately when necessary. On our SNC boundary the
flags are smooth. For omega=g dx wedge dy with polynomial g, (1) proves
EVERY summand is zero. This includes flags E--infinity configuration,
W--infinity configuration, L and every exceptional component, as well as
all other points on those curves. No premise about absent affine residues
has hidden a nonzero boundary contribution. There is no relation from (7)
independent of the canonical-divisor/transport ledger: the specified column
is identically zero even before imposing either ledger. This is a scoped
negative result for these forms, not a no-go theorem for rational residues.

**VERIFIED — Euler-Jacobi uses a different form.** At a regular target value
(a,b), the rational form is

    omega_h=h dx wedge dy / ((P-a)(Q-b)),                 (8)
    affine total = sum_(F(p)=(a,b)) h(p)/J(p).

Taking residue along P=a produces the one-form
h dy/[P_x(Q-b)] on its smooth completion (use -dx/P_y where needed).
The ordinary residue theorem on this curve gives the infinity total as
minus the displayed affine total. Thus the scalar sum is already curve
reciprocity; it has uncontrolled signed infinity terms and no positivity.
Unlike (1), (8) has affine poles. It cannot be substituted into the
boundary-only claim without changing its hypothesis.

For (4), take a=2,b=1 for G0 and a=b=1 for polar. The whole P=a fiber has
s!=0, y=(a-s)/s^2 and original x=s+y^2. Its one-form in (8) is exactly

    -x^i ds / [s^2(Q(s)-b)].                             (9)

The two boundary points are s=0 and s=infinity. They belong to the FULL
infinity configuration; s=0 is not being relabelled a generic W. These
vertical target lines meet a special target-infinity point. Independently
computed residues and affine quotient traces are:

| Pair | h | affine total | s=0 | s=infinity |
|---|---:|---:|---:|---:|
| G0 | 1 | 0 | 0 | 0 |
| G0 | x | 1 | 0 | -1 |
| G0 | x^2 | 1 | -2 | 1 |
| polar | 1 | 0 | 0 | 0 |
| polar | x | 1 | 0 | -1 |
| polar | x^2 | -2 | 0 | 2 |

For A_(2,2) at (a,b)=(2,1), h=1,x,x^2 gives affine totals
1,-7,49 and infinity totals -1,7,-49. For T_5 they are 1,1,1 and
-1,-1,-1. These infinity residues are computed directly after t=1/s
or t=1/y, not defined to be minus the affine sum. At h=1 a general
Keller pair would give mu/kappa; the compensating infinity residue is
allowed. No assertion that Euler-Jacobi forces this residue to vanish is
made. The G0 x^2 row also rejects any unsigned interpretation of the column.

## Coupled foliation indices: exact formulas and the failed sign

**VERIFIED — Convention and complete local computation.** F_P=ker(dP),
F_Q=ker(dQ); multiplying the Hamiltonian fields by a rational unit does not
change these foliations. At C={u=0}, if P|C is nonconstant, C is dicritical:
there is NO Camacho-Sad index along C. The certificate says `dicritical`,
not zero. If P|C=c, use f=P-c, or f=1/P if c=infinity. Write

    f=u^m a(v)+higher u-order, m>=1.

After saturation the local defining form has the leading terms
m a du+u a' dv. In the convention sum_p CS(F_P,C,p)=C^2, its index is

    CS(F_P,C,p)=-(1/m) res_p dlog(a).                    (10)

This formula follows directly by solving the linearized transverse equation
du/u=-(1/m) dlog(a). It remains valid with higher tangency or singular fiber
branches. At a node one computes separately with C=u=0 and C'=v=0;
it is not legitimate to interchange their transverse multiplicities. The
same calculation is made independently for Q.

If f:V->P1 is the resolved first-integral map, its fiber containing invariant
C has divisor m C+R. Restricting its line bundle to C gives

    m C^2+R.C=0; sum_p CS(F_f,C,p)=-R.C/m=C^2.           (11)

This reconstructs the single-pencil relation using its actual fiber divisor.
It is more geometric information than a canonical-volume degree identity,
but is precisely the earlier single-pencil relation. The executable computes
each local summand from (10) and compares the sum to self-intersections
obtained independently from the blowup centers, not from the index formula.

For dicritical C, the local tangency order is the vanishing order of the
saturated covector on TC. The complete node and non-node tangencies are also
computed. Their independent degree check is

    tang(F_f,C)=2 deg(f|C)-2-sum_(D adjacent C)(m_D-1).    (12)

Here both coordinates of all four controls have no affine differential divisor, as
checked directly. Thus the only divisorial zeros of df as a map to P1 are
the invariant boundary components with multiplicity m_D-1. Formula (12)
is the degree of N_F tensor Omega_C, using
N_F=f^*T_P1 tensor O(-sum_D (m_D-1)D). It is asserted only in this scope.
For these controls every dicritical-curve tangency total is zero; the
mutual foliation tangency divisor below is generally NONzero.

**VERIFIED — The natural coupled relation is a principal divisor.** When C
is invariant for BOTH, write f=u^m a(v)+..., g=u^n b(v)+.... Subtracting
(10) gives

    CS_P-CS_Q=-(1/(mn)) res_p dlog(a^n/b^m),
    sum_p(CS_P-CS_Q)=0.                                 (13)

On overlapping charts u_i=h_ij u_j, the ratio a^n/b^m is unchanged. It is
a rational function on the SAME C. Equation (13) is its principal-divisor
identity, equivalently the difference of the two separate sums (11).
It supplies no new inequality or extra equation on C^2.

There is not even a universal pointwise sign to retain. On A_(2,2), the
strict generic target-infinity curve W has two flags with index pairs

    (CS_P,CS_Q)=(-1,-2), (-1,0).                         (14)

Further resolving P-Q adds a flag with equal indices, leaving (14) intact.
The differences +1,-1 cancel. Hence pointwise equality, CS_P<=CS_Q, and
CS_P>=CS_Q are ALL refuted by a genuine polynomial Keller automorphism.
This is an exact scoped falsifier, not an extrapolation from a non-Keller host.
It does not rule out every possible nonlinear two-foliation theorem.

**VERIFIED — The other immediate coupling is the SAME determinant.** Let
k_C=v_C(dx wedge dy), j_C=v_C(J), and rho_P=v_C(dP), rho_Q=v_C(dQ), where
orders are the minima of the two local coefficients before saturation.
The order of the mutual tangency divisor is exactly

    t_C=k_C+j_C-rho_P-rho_Q >=0.                         (15)

The checker compares the right side to the directly differentiated rational
wedge on the same chart. It does not replace J by a unit on the non-Keller
rows. For invariant finite fibers rho=m-1; for poles rho=-m-1; for
dicritical curves rho=0. These statements follow by differentiating the
leading term, in characteristic zero. Equation (15) and its line-bundle
version are the saturated chain rule for dP wedge dQ=J dx wedge dy.
They do not give the missing lower self-intersection bound. The t_C>0
components in genuine automorphisms reject the stronger proposed shortcut
that affine transversality makes the foliations transverse at infinity.

For an actual general missing E, both P|E and Q|E can be nonconstant.
Then E is dicritical for BOTH foliations and neither CS index along E is defined.
Replacing its target image by a formal coordinate axis is not a polynomial
target change and cannot justify applying (11) to P or Q there. In that
case (15) simply records the normal ramification/different already carried
by the same pair. The line images in (4) do not eliminate this general case.

**VERIFIED — Why refinements cannot supply the missing lower bound.** Blow up
a smooth point of a common invariant boundary curve. Its self-intersection
decreases by one and each separate index sum decreases by one; their
difference (13) stays zero. The determinant ledger transforms compatibly
with the canonical blowup term. Iteration preserves the pair and all affine
normalizer data while making these self-intersections arbitrarily negative.
Thus the displayed identities cannot impose a model-independent lower
bound. A theorem for a specially fixed minimal resolution could use extra
minimality information; no such theorem is claimed to be refuted here.

## What the identities do not provide

**VERIFIED — Independence and scope.** Polynomial-form flag vanishing is a
complete de Rham calculation, not a canonical-divisor count, but produces
no nonzero data. The separate fiber/index relations require the resolved
fiber configuration and are not supplied by the old volume count. The
weighted Euler-Jacobi residues retain coefficient information beyond plain
Riemann-Hurwitz degrees, but contain uncontrolled signed infinity residues.
The proposed coupled index difference is already a consequence of the two
separate sums, and the mutual tangency relation is the saturated determinant
identity. No new upper bound on Theta or lower bound on C^2 follows here.
No formal claim of independence from every conceivable known identity is made.

**VERIFIED — Source-coordinate minimization.** The inverse shear in (4)
lowers the G0 generic-line degree from five to three and polar from five to
four, without changing the affine curve, its genus or punctures. The earlier
packet's corresponding (Delta_inf,Theta) become (1,-1) and (1,0), respectively.
These are separately transported pairs, not replacements for entries on
our fixed V. The automorphisms in (6) change to source coordinates (P,Q)
with the explicit inverses, reducing their line curves to degree one.
High delta in a nonminimal polynomial embedding is not a missing-prime
obstruction. For arbitrary m,k the line Q=P+2 in (6) is A1, has one place
at infinity, and degree d=mk or m. Hence

    Delta_inf=(d-1)(d-2)/2, Theta=(d-1)(d-2)-1,

which grows without bound in these genuine Keller families. This rejects
an absolute embedding-independent upper bound on Theta for all Keller maps;
it does not reject a bound with an actual noninvertibility premise.

**VERIFIED — Three-variable test.** On the ORIGINAL full polynomial map in
docs/control-normalization.md (all three outputs retained), the checker
reconstructs J=-2 and its polynomial inverse Jacobian. Each pair of its
three dual derivations commutes, checked component by component. In any
dimension this also follows abstractly: the field derivations lifting the
target coordinate partials commute by uniqueness on the separable algebraic
function-field extension, and inverse Jacobian entries are polynomial for
a Keller map. Polynomial top forms have rational primitives in dimension
three too, so their iterated residues vanish. The determinant/transport
identities and exact-form zero column cannot exclude that control, which
has missing boundary and mu=3. The two SURFACE foliations/curve indices
(10)-(13) have no unchanged three-dimensional analogue: two invariant
surfaces do not carry a surface Camacho-Sad sum on a boundary curve. No
surface index claim is transferred to that map. Its known generic-line
identity chi=-5=3-8 is compatible with everything dimension-uniform here.

**HYPOTHESIS — First unproved implication left.** For the SAME global
polynomial Keller pair with an actual missing prime, force a sign/size
constraint on the resolved infinity fiber configuration or on the rational
Euler-Jacobi infinity residues that goes beyond (11), (13) and (15).
Nothing here proves such a constraint. In particular (13) cannot produce
it by discarding one of the signed terms in (14). Park the specified raw
Parshin column and the two displayed automatic couplings. Reopen only with
a precise additional source-forced inequality or a different rational form
whose infinity residues can actually be controlled.

## Frozen exact model results and execution record

**VERIFIED — Final common-model table.** Each row resolves ALL FOUR maps (2).
For W, (e,f) means normal index and residue degree over target infinity.
All non-E/W exceptional components are explicitly retained in the control
JSONs, as is L. The independently computed boundary degree is sum_W e f=mu.

| Pair | blowups | boundary curves | E; E^2 | W; W^2; (e,f) | d | Delta_inf | r | Theta |
|---|---:|---:|---|---|---:|---:|---:|---:|
| G0 | 10 | 11 | B3; -1 | B6; -5; (1,2) | 5 | 6 | 3 | 9 |
| polar | 22 | 23 | B3; -1 | B10; -2; (8,1) | 5 | 4 | 2 | 6 |
| A_(2,2) | 8 | 9 | none | B6; -3; (1,1) | 4 | 3 | 1 | 5 |
| T_5 | 11 | 12 | none | B9; -3; (1,1) | 5 | 6 | 1 | 11 |

The fixed comparison fibers are P-Q=2,1,-2,-2, respectively. Their strict
transforms are followed through EVERY center. A center of multiplicity m
contributes m(m-1)/2 to delta; extraneous map-resolution centers have m=0.
The arithmetic-genus loss under a point blowup gives this contribution
(the strict transform class is pi^*C-m B, with B^2=-1 and
K_new=pi^*K_old+B). The final fibers are smooth and transverse to the
boundary: all boundary-intersecting H-dicritical maps have degree one,
the selected values avoid boundary nodes, and in a birth chart the fiber
has derivative along the boundary equal to the nonzero derivative of its
linear restriction. There are no affine singularities: G0 has its explicit
rational graph; for polar the quadratic discriminant is the squarefree
polynomial 6y^5+y^4+6y^2+4y+1 (also recomputed exactly in check.py);
the automorphism fibers are A1 by their explicit inverses. Thus the sum of
these blowup contributions really is Delta_inf, not a definition using
Hurwitz. The independently counted punctures are the total degrees of the
H-dicritical boundary restrictions. On polar the last comparison-dicritical
curve is B18 with H=4543/864-(729/64)v; the eight extra simple centers
needed to resolve this comparison pencil are fully recorded.

**VERIFIED — Checks and controls.** The final check.py passes 1055 exact
checks over Q, with rational polynomial fractions throughout. It includes
both non-Keller full-normalization hosts, two genuine automorphisms,
independent local wedge and fiber-intersection/index oracles, the original
three-variable determinant and commuting dual frame, and deliberately
mutated controls. Mutations include a shifted index sum, a wrong volume
order, a falsely vanishing logarithmic form dt wedge dz/(tz), and the
pointwise index comparison (14). The logarithmic form has residues +1 and
-1 with opposite flag orientations, so the raw zero-column test is not an
implementation that returns zero for every rational form. Euler-Jacobi
infinity residues are compared with independent affine multiplication traces;
G0 also has a direct exact-root oracle. These finite regressions do not
universalize any Keller exclusion. Universal statements in this packet
have the explicit proofs above. No independent reviewer or formal kernel
has run, and no theorem is promoted by this worker.

**VERIFIED — Traced anomalies and repairs.** The first failed CS assertion
was check.py's then-line 175 (G0, B2, Q). Its cause was then-line 30:
leading() substituted u=0 before cancelling the removable power of u,
producing 0/0 in a regular leading coefficient. Cancellation now precedes
specialization; the independently fixed self-intersection oracle remains.
An exploratory A_(2,3) run was interrupted during expression expansion in
then-line 77, pair(), and was replaced by the distinct T_m positive family
with the same unrestricted-degree inverse proof. A later full-pencil run
was interrupted at then-line 160, raw differential-order computation in
foliation(), again during expansion. Raw orders are now calculated from
the proved leading-term formula, with independent polynomial-numerator
wedge verification; caching and exact polynomial fraction differentiation
avoid that expansion. Neither interruption was interpreted as emptiness
or a mathematical obstruction. Initial directory lookup reported the owned
directory absent; it was then created. An initial literal reservoir query
with vertical bars returned no matches (it was not a regex search); a
single-term Parshin lookup and direct B0-I079 retrieval supplied the records.
Large combined read outputs were truncated; the relevant reciprocity and
normalizer sections were subsequently read in bounded excerpts.

The first model resolved only P,Q and the projective map. This was explicitly
identified at the homogeneous-tuple list in tuples() before freezing:
P-Q could still have boundary base points. The FINAL tuples() also resolves
P-Q, and all final tables and certificates use that corrected common surface.
The earlier 8/14/7/10-blowup provisional models are superseded, not combined
with the final self-intersections or Theta data.

**VERIFIED — Ownership and provenance.** All writes are inside the owned
directory. Base revision is recorded at the top; freeze.json records source
snapshot hashes and SHA-256 hashes for scripts and deliverables. Git status also
showed another worker's untracked residue-curve-function-field directory;
it was neither read nor modified. No shared state, commits, pushes, cluster
jobs, other models or agents were used. The read math-frontier and writing
skills supplied process/prose guidance; the user's single-run/no-delegation
and ownership rules were kept. This packet is for controller review only.

**VERIFIED — Verdict: REDUCES TO KNOWN IDENTITIES (park), at the stated scope.**
The exact-form raw Parshin bridge is decisively vacuous; the tested coupled
CS identity is the difference of separate sums, and the tangency coupling
is the saturated determinant ledger. No new restriction or bound on Theta
was proved. BEFORE/AFTER remains unchanged. The first missing implication
is stated above; this verdict does not assert that all rational-residue or
all coupled surface-index arguments are impossible.

## Concurrent controller update: the marked logarithmic column

**VERIFIED — Changed input located before final handoff.** The first freeze
found final main at 51bda350e19a8278446303b522003f79eaf6aed2, advanced from
the read base. The diff was read at PLAN.md:45,74-78,210;
docs/discovery-queue.json:77-78,87; and
docs/global-mechanism-ideas-20261021.md:53. The controller had independently
integrated the polynomial-form no-go from
research/experiments/cross-library/parshin-polynomial-residue-no-go-20261021/
result.md (that result was then read). The raw-form proof above overlaps
that now-existing result and is NOT claimed as a new repository discovery.
The mathematical control inputs, target and contract were unchanged. The
queue now asks for logarithmic forms with the x,y marks and principal-divisor
equations. The following bounded addendum tests precisely that changed premise
on the ALREADY fixed surfaces; it launches no new model or resolution.

**VERIFIED — Complete formula retaining the affine zero support.** For each
f in {x,y,P,Q}, let m_C(f)=v_C(f) and Z_f be the closure of its affine zero
divisor, with multiplicities. Since f is polynomial on the same source,
all its poles are on the boundary, and the exact equation is

    div(f)=Z_f+sum_(C in D) m_C(f) C,
    0=Z_f.C+m_C(f) C^2+sum_(D adjacent C) m_D(f).        (16)

At a boundary node p=C intersection D, once the other zero branches have
been accounted for, the log-residue is

    Res_(p,C)(dlog f wedge dlog g)
      =m_C(f)m_D(g)-m_C(g)m_D(f).                        (17)

The reverse flag has the opposite sign. In a general unresolved marked
divisor one must also include strict affine zero branches through p; a
boundary-only determinant would omit them. In THESE controls, local CS
contact orders and degree-one dicritical restrictions verify that P=0,Q=0
have no strict affine zero branch through a boundary node. The same fact
for x=0,y=0 follows from their explicit transverse contacts below. Thus
(17) is the actual residue at every boundary node in these certificates.

At the other boundary flags, the aggregate contribution is

    m_C(f) (Z_g.C)-m_C(g) (Z_f.C).

Adding it to the sum of (17) gives zero, by subtracting m_C(g) times (16)
for f from m_C(f) times (16) for g. The curve law is exactly this
principal-divisor identity. The point law at a boundary node is the
opposite-sign equality in (17); at an affine-zero intersection all the
corresponding zero-divisor branches must also be included. No claim that
these rational log forms have only boundary poles is made. Their total
principal support, rather than just D, carries the reciprocity law.

**VERIFIED — Independent geometric contacts and exact falsifiers.** In all
four original source frames, Z_x meets L at [0:1:0] with multiplicity one.
No center in (2) lies there. The strict y=0 line, followed by (3), meets
B2 at v=0 in the two negative controls, and B1 at v=0 in the two positive
controls, transversely and away from nodes; all other Z_x.C,Z_y.C are zero.
These source-line contacts are independent of the boundary intersection
matrix. For P,Q the zero-fiber contacts come from the already computed
local indices (finite zero fibers), disjoint fibers (pole/nonzero finite
fibers), or the rational degree of the dicritical restriction. The new
logarithmic.py reads the frozen control JSONs, checks (16) for all four
functions on EVERY component, and checks all SIX pairwise log-form curve
laws with the affine-zero contribution. It passes 797 exact checks.
logarithmic.json lists every signed boundary-node residue and zero-divisor
contact. Deliberately omitting Z_x fails (16) on L; omitting Z_y fails it
on B2 or B1. Thus a boundary-only principal-divisor ledger is explicitly
rejected even by genuine polynomial automorphisms.

**VERIFIED — The mixed E equation locates, but does not bound, the balance.**
At ANY actual mixed E with v_E(x)=-M<0<v_E(y), its source-plane image is
[1:0:0], while the strict x=0 line has infinity point [0:1:0]. Therefore
Z_x.E=0 on a common model obtained only by infinity blowups, and (16) gives

    M E^2=sum_(D adjacent E) v_D(x).                     (18)

The y equation is

    a E^2+sum_(D adjacent E) v_D(y)+Z_y.E=0,

and eliminating E^2 is exactly the source-marked log curve law. Equation
(18) determines E^2 FROM its neighboring pole data, which remain unknown.
It gives no independent numerical lower bound without a bound on those
neighbors. In the two controls E=B3, E^2=-1, its only neighbor is B2 with
v(x)=-1,v(y)=1, and both coordinate-zero contacts with E are zero. Both
coordinate equations are satisfied exactly despite the non-Keller defect
away from E. This calculation retains the full source and is not a synthetic
combination of hosts. It consumes no additional constant-Jacobian input;
none of the mixed hypothetical Keller profiles is removed.

**VERIFIED — Updated scoped verdict unchanged.** The x,y marks add explicit
source-zero contacts to the numerical configuration; these are real data
absent from the old single-pencil sum. Their log laws are precisely (16),
not a new sign producer. The first unsupported arrow is now particularly
concrete: the SAME polynomial Keller pair must bound the adjacent x-pole
sum in (18), or some other infinity contact cost, independently of these
principal-divisor and volume equations. No such bound is proved. Higher
tame symbols and other nonlinear couplings are not ruled out by this test.
Park the tested additive/logarithmic residue and coupled-index producers;
BEFORE/AFTER of surviving hypothetical Keller sources is still unchanged.
