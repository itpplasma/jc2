# All-center critical-family coherence: exact scoped no-gain

Task 6 worker packet, 2 October 2026. No promotion; controller owns
integration. Result: the complete finite-critical family, its permutation
monodromy of sheets, and simultaneous rectangular nilpotent thickenings for every
coprime `1<r<s` encode the existing finite-etale cover. They do not alone
force properness or the B0 marked infinity sign.

## Freeze and literal family

Controller base `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`;
controller patch SHA-256
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
Contract and B0 path C were read in the task 5 packet; their read-time
hashes and the source-cross control hash are recorded there. No changed
freeze, extra hypotheses, literature, hosts, or cluster computation.

Fix the actual Keller map `F=(P,Q):X=A2 -> A2_target`, with Jacobian
`kappa!=0`. Choose one finite-etale open `V` in the target, so
`F:X_V -> V` is finite etale of degree `mu`. Write the varying center as
`(a,b) in V`, and retain the original source variables. For fixed
`r,s,beta` define

    U_(a,b)=(Q-b)^r-beta^r(P-a)^s,
    E_(r,s)=V(U_x,U_y) inside X x V.

The invertible gradient transport proves that its defining ideal is
`((P-a)^(s-1),(Q-b)^(r-1))`. In particular its reduction is the graph
of `F:X_V -> V`, not an anonymously relabelled cover.

## Exact relative algebra, including gluing and monodromy

Let

    T_(r,s)=Spec C[epsilon,delta]/(epsilon^(s-1),delta^(r-1)).

The map `V x T_(r,s) -> V` taking
`(a,b,epsilon,delta)` to `(a+epsilon,b+delta)` is defined: any function
invertible on V remains invertible after a nilpotent perturbation.
The critical incidence is its pullback of `X_V -> V`, where
`epsilon=P-a` and `delta=Q-b`. This is an identity of schemes retaining
the source map, not merely equality of ranks.

Finite-etale covers have unique lifts across a nilpotent thickening.
Here this can be checked directly on each sheet: an invertible Jacobian
solves the coefficients of the formal inverse recursively, and uniqueness
makes the solutions agree on overlapping charts. Applying this to the
two maps `(a,b)` and `(a+epsilon,b+delta)` gives a canonical isomorphism
of covers over `V x T_(r,s)`, extending the identity on the reduction.
Consequently, as schemes over V,

    E_(r,s) = X_V x T_(r,s),                               (1)

with the above formal-inverse identification, not the assertion that
source coordinates `x,y` are constant in the nilpotent directions.
It follows that the relative critical algebra is finite locally free of
rank `mu M`, and decomposes as the sheet algebra tensored with the fixed
rectangular cusp algebra. The factors retain all actual sheet labels.

Continuation around a loop in V permutes the mu sheets by the original
cover monodromy. The variables `epsilon,delta`, their rectangular basis,
and the Hessian socle section have no independent permutation. In
particular the permutation monodromy of the critical-family sheets is
exactly the existing finite-cover monodromy. A loop can have nontrivial
permutation; there is no canonical global ordering of its sheets.
No full configuration-space braid invariant or global-fiber Gauss-Manin
system is identified here.

For different r,s, all these families come from the same formal graph
with fiber `C[[epsilon,delta]]` by taking rectangular quotients. Their
natural quotient maps commute whenever the exponents permit them.
Thus demanding simultaneous coherence over all such rectangles does not
produce a new independent extension condition. It supplies formal inverse
branches along the cover, not a polynomial inverse on the whole target.

These statements concern the finite critical schemes. Monodromy of the
entire affine U-fibers or their homology, with boundary and infinity
vanishing cycles, is a different carrier and is not replaced by (1).

## One source realizing all-center coherence and every boundary stratum

Fix `m>=2,c!=0` and use

    X_m=Spec C[x,x^-1,y],
    P=x^m-c, Q=y/(m x^(m-1)), J(P,Q)=1,
    V={a!=-c}.

This is a finite-etale degree-m cover over V. Its sheet monodromy is the
cyclic permutation of the roots of `x^m=a+c` around `a=-c`. The complete
family (1), for all centers in V and all r,s,beta, exists on this SAME
source. No different controls or source components are combined.

For each center in V, the complete cusp normalization is

    x^m=a+c+z^r,
    P=a+z^r, Q=b+beta z^s,
    y=m x^(m-1)(b+beta z^s).

All m cusp points `z=0,x^m=a+c` are retained. There are r missing finite
nonzero places `x=0,z^r=-(a+c)`, each with z-map ramification degree m.
There are `gcd(m,r)` infinity places with z pole degree
`m/gcd(m,r)` each. These are every boundary place. Moving the center may
braid both the retained cusp sheets and the missing finite places;
the latter never become retained on V. No proper/tame hypothesis enters.

The exact residue form is `beta^(1-r) z^(-M) dz`. Consequently the
source-cross finite marked quantity is `r(m-1)>0` for each such center,
while all finite-critical family identities hold. The fixed excluded
target line is `P=-c`; it has not disappeared under generic recentering.

The missing polynomial-extension row is independent of the choice of
center: `Q=y/(m x^(m-1))` has a genuine affine pole at x=0. For the
centered U, the y-leading coefficient is
`m^(-r) x^(-r(m-1))`; shifts by b and a cannot cancel it. Thus neither
all-center compatibility nor arbitrarily many rectangular truncations
repair polynomial extension through x=0.

## Terminal scope and first missing bridge

This is an exact no-gain for finite-critical-family coherence, including
its actual sheet permutation monodromy and all r,s rectangular quotients. It is not a
no-go for a theorem using global affine-fiber topology or an actual-source
extension constraint. Such a theorem must retain the infinity vanishing
cycles and explicitly use the fact that the original source is all A2.

No identity `chi(M)=number of components` is used. Deriving such an
identity from rationality or class-group freeness without the singular
topology and omitted-boundary corrections would add an unproved adapter.
The present formal/etale family does not supply that adapter.
