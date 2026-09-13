# JC2 — sole live dashboard

## Target and evidence

The target is original unrestricted plane JC2 over C: for every polynomial
Keller pair, prove all four polynomial inverse identities in `docs/target.md`,
or verify a genuine polynomial counterexample. **The terminal target is OPEN.**
New mathematical results are **AUTHOR PROOF, independent review pending**.
Symbolic replay is not independent review, Lean certification, or a proof of
unrestricted JC2.

The pre-finite-Magnus dashboard and graph remain preserved byte-for-byte in
`docs/history/PLAN-before-finite-magnus-20260912.md` and
`docs/history/proof-graph-before-finite-magnus-20260912.yaml`, from main
`d9af020cb90e5d57dadf3fc64753ee639c550f0d`. Historical evidence scopes and
retractions remain unchanged. The execution audits required by `AGENTS.md`
remain applicable; this dashboard and `docs/proof-graph.yaml` select the live
frontier rather than creating another status system.

## New producer: no-gap primitive residue timing exclusion

Read `research/general-pq-carry-20260911/primitive-residue-timing-cut.md`
(13 September), together with its upstream
`balanced-scalar-invariant-factor-cut.md`. Under the full primitive saturated
2:3 square/bracket equations and the recorded polynomial coefficient bounds,
every solution must satisfy

    4*rho < 5*delta,
    T^2 | D,
    5*deg(r)>2*g,  5*deg(n)>4*g,  5*deg(q)>3*g.

There is **no jet-gap assumption on H,N,Q,R**. The argument retains moving
and repeated roots and all zero corrections. It uses the exact identity

    F*H_w/H - (N*C_w-2*C*N_w)/(3H)
      = 2R*H_w + (N*Q_w-2Q*N_w)/3,
    C=N^2-HQ,  F=2HR-NQ/3,

whose right side has polynomial w-coefficients. At scalar-before-square
order, residues force the affine scalar invariant to vanish at every root of
G. At coincidence the same restriction applies to
`Phi=F_rho+(5/72)*n^4/G^3`. Primitivity supplies at least two distinct roots,
so both timings are impossible. In the strict surviving region, the retained
minor `W=Q^2-6NR` and `H*W+3NF+CQ=0` force `T^2|D`.

**Removed primitive queues:** all scalar-before-square and scalar-coincidence
balances, all squarefree-D balances, and every normal-degree bound
`deg N_i<=s<=4*g/5`. This replaces the former early-only `3*g/4` cut by a
stronger all-timing exclusion. The theorem is not a claim of unrestricted
p:q coverage or automatic regularity of the finite Magnus packet.

The old half-step-gap theorem remains valid: for `rho=2h`, a primitive tuple
with no positive H,N,Q corrections below h is impossible even with arbitrary
moving R and arbitrary first/second corrections. Do not reopen that class.

**Next primitive target:** only strict-early, high-normal-degree,
repeated-factor states remain: `4rho<5delta`, `T^2|D`, `deg(n)>4g/5`, with
genuinely earlier moving H,N,Q jets. Extend the residue identity to the first
later scalar coefficient with every lower C/F convolution retained, or prove
an actual saturated-factor absorption theorem for this surviving class.
Do not reuse a first-coefficient residue formula after lower coefficients
have become nonzero.

Replay: `check_primitive_residue_timing_cut.py` passes 17 symbolic/control
checks, 1,376 primitive-exponent cases, and 360 degree cases, including an
independent replay of the upstream full moving-jet transport identity. The
written argument, not these finite counts, proves the stated theorem.

## Finite Magnus packet: banked universal construction at chart hypotheses

Read `research/general-pq-carry-20260911/finite-magnus-transverse-packet.md`.
The starting hypotheses are an actual signed-strip chart

    x=z^beta, y=z^(-alpha)t-kappa0*z^(-beta),
    A=P(x,y), B=Q(x,y), Delta=beta-alpha>0,
    deg_t A=beta*p, deg_t B=beta*q,

with A monic/depressed, actual source invariance and the full Keller equation.
A is the literal pulled-back original P, not a source-dependent multiple.
The unrestricted front-end coverage of these hypotheses remains to be audited.

Root-coordinate differentiation and source covariance construct constants
and a finite scalar-window representative

    Y^p=P,
    U_box=sum_(r=-p)^q a_r Y^r,
    [U_box]_+=B,
    R_1=...=R_(p-1)=0,
    R_p=(kappa/(p*Delta))*z^Delta*t+rho, rho in C.

All moving-D, active-digit, zero and discriminant strata are retained at these
hypotheses. The discarded r<-p completion is retained as G_low, not set to
zero. The new representative has its own generally infinite tail; old pole
budgets and later prescribed completion data are not inherited without proof.
Its complete bracket comes from J(P,U_box)=0, not from deleting later rows.

The integral packet is

    V=P*U_box=sum_(r=-p)^q a_r Y^(r+p).

It has an explicit monic annihilator of degree at most p. The literal cover
Y^p=P is Eisenstein at a reduced P=0 component, smooth and normal, with group
mu_p over the original source field and affine branch support P=0. Thus
algebraicity, integralization, and identifying this cover/fixed field are
banked setup results; V's membership in the fixed field is not proved.

## Primary global gap P1: residual-specific transverse regularity

Put `D_P=kappa^(-1)(Q_y*partial_x-Q_x*partial_y)` and
`K=floor(q/p)+2`. The exact detector is

    p^K*Y^(K*p)*D_P^K(V)
      =sum_(r=-p)^q a_r*product_(j=0)^(K-1)(r+p-j*p)*Y^(r+p).

Its zero modes are exactly p|r; all other derivative terms have distinct
negative Y-valuations. Thus regularity at one generic divisor over P=0 is
equivalent to V in C[P], and to V in C(x,y). It kills the nonzero scalar
carrier. In the band p<q<2p, K=3. The detector is proved; the **regularity
producer is OPEN**:

    full actual residual/source/two-ended polynomial hypotheses
      => v_E(D_P^K(V))>=0,

or an independent contradiction/strict degree drop before that conclusion.
The primitive residue theorem above does not automatically prove this bound.

The genuine automorphism P=x+y^n, Q=y+P^k has an integral finite packet but
its (k+2)-nd transverse derivative has a pole. Any producer must visibly use
residual nondividing-degree/two-ended hypotheses absent from that control.
Generic Keller identities, integrality, D_Q stability, or a diagonal full-rank
detector alone are insufficient.

`norm-v-pq-not-degree-descent.md` retains a second warning: for coprime p,q,
Norm(V-PQ) has degree `(p-1)*(n+m)+1>m>n`, Q^p coefficient `(-P)^p`, and zero
stratum `F(0,Q)=a_(-p)^p`. It is not a lower Keller coordinate and does not
admit universal division by P.

## Independent route P0: coupled source-digit producer

Uniform scalar-flux annihilation or degree loss for tied, t-dependent,
moving-D digits remains OPEN outside the stated closures. The faithful
linearization is `delta R_pre=projection_pre(M_A*delta A)` with all root and
digit motion and common Magnus origin. Isolated-face, fixed-D and
pre-scalar-only rank arguments remain refuted. New work needs a monotone
invariant or a faithful full source/endpoint ideal, not another finite sample.
The primitive residue theorem closes genuine subfamilies of this route;
nonprimitive and arbitrary-p:q production remain separate obligations.

## Primitive order-one scalar-before-square obstruction

Read `research/general-pq-carry-20260911/scalar-before-square-repeated-D-control.md`.
For the primitive degree-bounded 2:3 square core at
`(delta,rho,N0)=(2,3,1)`, the exact order-one square syzygy gives
`F1=DT*Xi`, with arbitrary earlier moving `H/N/Q` jets and arbitrary `R1`.
The actual series-order bracket coefficient is `J1=2*F1'`. Since primitive
leading data and `deg(r)<deg(G)` force `deg(DT)>=2`, the scalar row
`J1=kappa`, `kappa!=0`, is impossible. The UFD/degree argument retains
repeated `D` factors, common roots and zero corrections. The same calculation
extends to integer pairs `5*delta-3*rho=1`, namely
`(delta,rho)=(3m+2,5m+3)`, with `J1=delta*F1'`.

This closes only the scoped order-one timing. It does not remove earlier jets
in other timings, prove higher-row compatibility, establish unrestricted
front-end coverage, descend to a plane map, or refute JC2.

Replay: `check_balanced_scalar_invariant_factor_cut.py`.

## Retained controls and allocation

Audited controls ported from max stay live at their printed scopes: canonical
Euclidean carry and the p=6,q=9 endpoint image; marked-factor divisibility;
boundary-rho gluing; full-Magnus chain rule before positive-part projection;
moving spectral Kummer nonsquares; first-order balanced tangent/cokernel;
and the fixed (8,12) isolated carry-mode ideal control. These are not universal
producer theorems. Endpoint-only E-ideal, one-step, valuation/count and
unreviewed extra max claims are not promoted by this update.

| Work package | Deliverable | Scope guard |
|---|---|---|
| M1: root extraction | Formalize the coefficient window and source projection; audit literal A=P | No arbitrary-completion algebraicity claim |
| M2: finite projection | Preserve the scalar window/G_low and integral cover | No inherited pole budget or plane membership |
| M3: local detector | Formalize the product identity and one-divisor test, including K=3 | No automatic regularity producer |
| P1: global producer | Residual-specific affine/infinity comparison or actual degree loss | Must distinguish the automorphism control |
| P0: primitive producer | Later-scalar residue transport or factor absorption in the surviving strict-early T^2|D range | Keep all lower moving convolutions |
| P0: general producer | Uniform tied-kernel theorem with nonprimitive/arbitrary-p:q scope | Preserve source, endpoints and singular/zero strata |

`check_finite_magnus_transverse_packet.py` supplies reusable
`extract_root_coefficients`; its output is initially rational-function data.
Verify constantness and source compatibility rather than assuming them.
Reserve P0/P1 for a new proof mechanism, not routine coefficient expansion.

## Dead ends, checks, and integration

Hard refutations remain: integrality implies transverse regularity;
first/second derivative regularity implies order stability; automatic use of
Seidenberg across a larger algebraic field; order discriminant equals
normalized branch support. The literal finite packet bypasses the old
arbitrary-completion and unknown-cover setup queues without retracting their
hostile controls. Fixed-row recursion, endpoint positive-part mode lattices,
conductor-only bookkeeping and fixed (72,108) case accumulation remain parked.

The boundary-normalization route remains an independent OPEN fallback needing
a new invariant on the fixed original map. The inversion suffix and
one-generator discriminant theorem remain consumers, not supplied producers.

Run the directly relevant checkers, including the new residue checker and
`check_balanced_scalar_invariant_factor_cut.py` when changing their shared
transport. The finite-packet self-audit has its recorded 8 canonical-window,
162 source/chart and 13,158 derivative checks; none is independent review.

Follow the low-churn gate in AGENTS.md: reconcile current main, inspect the
whole mathematical diff, validate changed YAML/code, update authoritative
state once, and commit/push the coherent wave. Merge updated main into max
without force-pushing or discarding max-only research. Do not recreate a
generic executable game or parallel status dashboard.
