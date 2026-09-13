# JC2 — sole live dashboard

## Target and evidence

The target is original unrestricted plane JC2 over C: for every polynomial
Keller pair, prove all four polynomial inverse identities in `docs/target.md`,
or verify a genuine polynomial counterexample. **The terminal target is OPEN.**
New arguments in this wave are **AUTHOR PROOF, independent review pending**.
Symbolic replay is not independent review, Lean certification, or a proof of
unrestricted JC2.

The accumulated pre-wave dashboard and detailed proof graph are preserved
byte-for-byte at:

- `docs/history/PLAN-before-finite-magnus-20260912.md`
- `docs/history/proof-graph-before-finite-magnus-20260912.yaml`

Their source is main `d9af020cb90e5d57dadf3fc64753ee639c550f0d`. Historical
proofs and retractions retain their evidence scopes. The current
`docs/proof-graph.yaml` is the compact active dependency graph, not a deletion
or promotion of those historical arguments. The old execution audits remain
required reading under `AGENTS.md`; this wave refines their G0/G1 interface.

## Route-changing result: the scalar carrier has a finite algebraic packet

Read `research/general-pq-carry-20260911/finite-magnus-transverse-packet.md`.
The exact starting hypotheses are an actual signed-strip chart

    x=z^beta, y=z^(-alpha)t-kappa0*z^(-beta),
    A=P(x,y), B=Q(x,y), Delta=beta-alpha>0,
    deg_t A=beta*p, deg_t B=beta*q,

with A monic/depressed, source invariance, and the full Keller equation.
A is the pulled-back original P, **not** a source-dependent multiple of it.
The front-end reduction supplying these hypotheses is still to be audited at
its original scope before any terminal promotion.

The root-coordinate chain rule and source covariance construct complex
constants a_r and a finite packet

    Y^p=P,
    U_box=sum_(r=-p)^q a_r Y^r,
    [U_box]_+=B,
    R_1=...=R_(p-1)=0,
    R_p=(kappa/(p*Delta))*z^Delta*t+rho, rho in C.

This works for arbitrary moving D and all active-digit, zero and
discriminant strata at those chart hypotheses. It does not prove that the
digits vanish.

Terms of a previously chosen completion with r<-p have no effect on these
blocks. Keep them explicitly as G_low; do not assert that they vanish.
The replacement has its own complete, generally infinite Laurent tail, and
all its bracket equations follow exactly from J(P,U_box)=0. Later canonical
rows are not set to zero. Arbitrary old pole budgets of the discarded
completion are not transported without proof.

Now define

    V=P*U_box=sum_(r=-p)^q a_r Y^(r+p).

This is integral over C[P] and C[P,Q], with an explicit degree-at-most-p
monic annihilator. The original-source cover Y^p=P is irreducible by
Eisenstein at any component of the reduced divisor P=0. Its literal fixed
group over C(x,y) is mu_p, and its affine branch support is exactly P=0.
V is regular on that cover. Neither statement asserts V in C(x,y).

**Removed setup blockers for this chosen packet:** algebraicity,
integralization, identifying the Kummer cover, and identifying its
original-source fixed field. Algebraicity of every arbitrary formal
completion is no longer a prerequisite for the scalar-carrier attack.

## Current first hard gap: residual-specific transverse regularity

Let

    D_P=kappa^(-1)(Q_y*partial_x-Q_x*partial_y),
    K=floor(q/p)+2.

The new exact detector is

    p^K*Y^(K*p)*D_P^K(V)
      =sum_(r=-p)^q a_r*product_(j=0)^(K-1)(r+p-j*p)*Y^(r+p).

The product is zero exactly for p|r. All remaining terms of D_P^K(V) have
distinct, strictly negative Y-valuations. Consequently

    D_P^K(V) regular at one generic divisor over P=0
      iff V in C[P]
      iff V in C(x,y).

Any of these conditions kills the nonzero scalar carrier. Throughout the
whole band p<q<2p, **K=3**. The detector is proved; its required regularity
is **not** proved.

The exact live implication is therefore

    full actual residual/source/two-ended polynomial hypotheses
      => v_E(D_P^K(V))>=0 at one generic divisor over P=0,

or an independent contradiction/strict degree loss before that step.
A diagonal detector or a full-rank matrix is not a proof that the upstream
ideal implies regularity. Do not recreate the fixed-D-invertibility error.

A decisive hostile control is the genuine automorphism

    P=x+y^n, Q=y+P^k,
    U=P^k+P^(1/n), V=P^(k+1)+P^(1+1/n).

It has a finite Magnus packet, a nonzero tail and integral V, but its
(k+2)-nd transverse derivative has a pole at P=0. A valid producer must
explicitly use the residual nondividing degree/two-ended hypotheses absent
from this control. Generic Keller identities and integrality do not suffice.

## Norm negative control: `Norm(V-PQ)` is not degree descent

Read `research/general-pq-carry-20260911/norm-v-pq-not-degree-descent.md`.
For the finite packet, `gcd(p,q)=1`, `a_q!=0`, and the selected coefficient
`sigma!=0`, the actual Kummer norm has exact leading support

    deg_t Norm(V-PQ)=(p-1)*(n+m)+1 > m > n.

The norm lies in `C[P,Q]`, but its `Q^p` coefficient is `(-P)^p`, so its
Jacobian with `P` is nonconstant; it is not a lower Keller coordinate. The
zero stratum `F(0,Q)=a_(-p)^p` also prevents universal division by `P`.
This is a reusable negative control against promoting norm support cancellation
to original-plane degree descent. Replay:
`check_norm_v_pq_not_degree_descent.py`.

## Independent live route: G0 tied-kernel elimination

The alternate producer goal remains uniform degree loss or scalar-flux
annihilation for t-dependent multiple digits with moving D. The complete
linearization has the form

    delta R_pre=projection_pre(M_A*delta A),

with root motion, all digit motion and common Magnus origin retained.
Exact linked/coupled controls still refute isolated-face and pre-scalar-only
annihilation. A new attempt must exhibit a monotone invariant or a faithful
full source/endpoint ideal, not another fixed p,q rank sample. This route is
independent of proving transverse regularity; the finite-packet theorem does
not claim to close it.

## New producer theorems: the completed scalar invariant

Read `research/general-pq-carry-20260911/balanced-scalar-invariant-factor-cut.md`
(13 September; AUTHOR PROOF, independent review pending). Starting from the
full primitive saturated square/bracket equations, put

    F=2*H*R-N*Q/3,
    Phi=F_rho+(5/72)*n^4/G^3.

An exact free-function transport identity controls F, including all lower
moving jets. At the first forced-square row it gives

    B_rho=delta*Phi'+(4*rho-5*delta)*(G'/G)*Phi.

This produces two results, rather than assuming another regularity premise:

- **Early balances, without a jet gap:** for `0<rho<=5*delta/4`, the full
  equations force `T|D` in `G=D*T^3, r=D*S^3, gcd(T,S)=1`. Primitivity gives
  `deg r>g/4` and `deg n>3*g/4`. Thus the entire early region with normal
  degree bound `s<=3*g/4` is excluded, uniformly in the endpoint parameters.
- **Half-step-gap primitive balances:** if `rho=2*h` and H,N,Q have no
  positive corrections below h, the full class is impossible for every
  scalar timing. R may move at every order, and the first/second corrections
  are arbitrary. The equations produce
  `Phi2=(D/T)*(T*J-(gamma^2/24)*S^4)` with `T^2|D`, whose prime multiplicities
  contradict primitive homogeneous transport (or the affine scalar row).

These statements retain repeated factors and zero corrections. They are not
fixed-beta experiments or a claim that the diagonal finite-Magnus detector
has become regular. They apply to the stated **primitive 2:3 square core**,
not automatically to every nonprimitive or arbitrary-p:q branch.

For the next primitive-producer attack, use the exact F transport identity on
**earlier moving H/N/Q jets** and on scalar-before-square balances; do not
reopen the proved half-step-gap class with a larger second-row matrix. An
argument absorbing those earlier jets into polynomial saturated factors must
be proved, not inferred from the first-order tangent criterion. The general
P0/P1 and unrestricted front-end obligations remain open.

Replay: `check_balanced_scalar_invariant_factor_cut.py` passes 25 symbolic /
control checks, including free-function transport, arbitrary second
corrections, the exceptional resonance and nonprimitive controls. It also
checks 164 multiplicity and 345 degree instances. The written argument, not
these finite counts, proves the two stated families.

## Audited controls ported from `max`

These controls remain on `main` because they repair false bridges or isolate
reusable hypotheses; none advances the terminal target by itself. The
canonical-carry family and the `p=6,q=9` image replace naive D-adic
convolution by the exact carry circuit. The marked-factor family blocks
coefficientwise divisibility shortcuts. The boundary-`rho` family withdraws
unmarked scalar gluing and the overstated row bound. The complete positive
Magnus chain-rule control leaves scalar production only to projection/carry or
another sector. The moving Kummer family blocks spectral-field square descent
to an ambient polynomial square. The first-order balanced note records the
exact tangent/cokernel test. Replays are attached to each graph node.

The fixed `(8,12)` carry-mode ideal control remains a scoped secondary
countercontrol; it does not eliminate the nonprimitive branch. The E-ideal
moving-remainder result, fixed-degree one-step transport, endpoint-only
two-ended controls, and the uncorrected valuation/count claims remain off the
active frontier or in history.

## Assignments that can run without inventing missing premises

| Work package | Exact deliverable | Promotion boundary |
|---|---|---|
| M1: root extraction | Formal proof of the chain-rule coefficient window and source-character projection; audit A=P literally | No arbitrary-completion algebraicity claim |
| M2: finite projection and integralization | Preserve R_1,...,R_p; retain G_low; construct the monic annihilator and source Kummer cover | No inherited pole budget or plane-membership assumption |
| M3: local detector | Formalize the product identity and one-DVR equivalence, including zero modes and K=3 band | No claim that the actual residual ideal implies regularity |
| P1: transverse producer | A residual-specific affine/infinity comparison proving the regularity bound, or a new degree-loss invariant | Must distinguish the automorphism control explicitly |
| P0: coupled producer | A uniform theorem for the full linked source-layer kernel, including singular/discriminant strata | Finite samples and endpoint-only equations are insufficient |

`check_finite_magnus_transverse_packet.py` includes a reusable exact
`extract_root_coefficients` routine. It leaves coefficients as rational
functions and does not assume they are constants or source-compatible.
Verify those properties before using its output as a Magnus packet.

Do not assign P0 or P1 to agents as though they were routine coefficient
expansions. Give smaller workers M1-M3 or a precisely bounded discriminating
calculation; reserve P0/P1 for a genuinely new global argument.

## Hard and soft dead ends

**Hard refutations:** integrality or D_Q-stability implies transverse
regularity; first/second generator-derivative regularity replaces order
stability; Seidenberg automatically preserves normalization in a larger
algebraic field; a discriminant zero automatically gives normalized
ramification. Exact counterexamples are in the new packet or its cited
historical controls. These are marked in the active proof graph.

**Soft dead ends, bypassed for this packet:** proving algebraicity of every
formal completion; constructing an unknown auxiliary fixed group; charging
arbitrary interior different divisors of a general vertical extension. The
finite representative and literal Y^p=P cover remove these setup queues.
They can be reopened only when a different object actually requires them.

**Parked historical queues:** old endpoint positive-part mode lattices,
fixed-row recursion, conductor-only bookkeeping, and fixed beta5/beta7
case accumulation. Their recorded refutations and reopen conditions remain
in the archived graph and execution audits. No mathematical area is banned;
a new premise must address the actual failed implication.

The boundary-normalization route remains a distinct OPEN fallback, but
needs a new invariant on the fixed original map. The existing inversion
suffix and one-generator discriminant theorem remain conditional consumers,
not new producer tasks.

## Checks and integration

    uv run --with sympy python research/general-pq-carry-20260911/check_finite_magnus_transverse_packet.py

The current self-audit passes 8 canonical-window states, 162 source/chart
arithmetic cases and 13,158 exact derivative monomial checks, plus monic
resultants, literal automorphism packets and negative controls. These counts
are not the universal proof; the accompanying written arguments are.
No Lean-kernel or independent-review success is claimed.

Keep the low-churn gate in `AGENTS.md`: reconcile main, validate changed
YAML/code, inspect the coherent mathematical diff, update this dashboard and
the active proof graph once, then commit/push. Do not recreate a generic game
or parallel status system.
