# Y2 boundary-cancellation packet: independent Luna Max review

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
the boundary-cancellation packet, not a JC2 proof, a review of the essential-
jet packet, or a promotion of the proposed graph fragment.

## Frozen inputs and review boundary

The observed repository head was

    main@3a81d972b6e01271fb997f2268491e2be082e14e.

The worktree already contained concurrent changes to `PLAN.md`,
`docs/proof-graph.yaml`, `docs/route-ledger.md`, and
`scripts/frozen-checks.yaml`; none was edited by this review. The audit
covered, at their observed bytes:

* `frontier-boundary-cancellation-20260919/README.md`;
* `boundary-cancellation-and-endpoint.md`, including Theorems 1--4 and the
  localized family;
* `check_boundary_cancellation.py`, `replay.json`, and `graph-additions.yaml`;
* the reviewed endpoint premise
  `154-y2-retained-missing-endpoint-review/154-y2-retained-missing-endpoint-review.md`;
* its retained-sheet input
  `frontier-cross-domain-20260919/05-multibranch-retained-sheet-and-inertia.md`.

The two essential-jet notes were read only to preserve the handoff boundary.
They remain separate, fresh-review obligations and are not certified here:

    156-astra-essential-jet-contraction-author.md
    frontier-essential-jets-20260920/01-exact-jet-depth-and-polynomial-shadows.md

## Exact replay and hashes

The packet's documented `python3` command selected the system/Xcode Python
from this subdirectory, which has no SymPy. I therefore reran the identical
checker with the installed exact interpreter, without installing or changing
the repository:

    PYTHONDONTWRITEBYTECODE=1 /opt/homebrew/bin/python3 \
      check_boundary_cancellation.py \
      --json /tmp/boundary-cancellation-review-replay.json

Result:

    PASS: 7 coefficient rows; 12 valuation pairs; 16 normal forms;
    15 localized node cases.
    Python 3.14.6, SymPy 1.14.0.

The replay checks the Jacobian expansion and coefficient convolution, the
normal-form volume and both local primitive identities, the resonant residue,
the full localized-node identities, the retained endpoint, the corrected
`P_c,Q_c` sign, and the polynomial divisibility identity. I also ran
independent symbolic checks (not the packet checker) for the localized family
at `e in {1,2,5,8,11}`, `k in {1,3,7}`, and independently verified the
retained-branch quotient and endpoint derivatives for `e=1,...,11`; all
passed.

The committed author receipt remains Python 3.13.5/SymPy 1.14.0 and correctly
labels itself `AUTHOR-REPLAY; independent review pending`. The exact observed
SHA-256 values are:

| input | SHA-256 |
|---|---|
| `README.md` | `3e2bb98676b265ec8177f392fadea4603ef6bc017b7c172443c1a00f86322e42` |
| `boundary-cancellation-and-endpoint.md` | `2ce5dc6d1ce3ceace3cbec4c952b3490c94738fa33aa5da2e86f81009b2b978a` |
| `check_boundary_cancellation.py` | `db2e9fd283141b6476c5ed36bcf3c95b16d8e5a8457a5a59f143b36a5bff5367` |
| `replay.json` | `492ad2812b7242941136646c81aab4aaef81fbf952a1a0fd5a74a9b1af9935f3` |
| `graph-additions.yaml` | `36e99443fc8f203320992f0ef98a2448a8ba04b3195a515c184bc36de681e249` |
| retained-sheet input | `9ee44e60905b93605bd381347fa212318830a74d723c946240e210e45543d5a3` |
| review-154 endpoint input | `4a8142e5e30f008312fd3879337371b2d2e3ee480fb00a10333e944f358ba563` |
| `156-astra-essential-jet-contraction-author.md` | `35a95cabe4a50e0829233ed0962e916c6bcd8f16544e7dcd498cdfab46c79727` |
| exact-jet-depth note | `fb660be8029047dbcbaaac607762c3e187f8784acfdf212a077fc3d4de556494` |

After the initial audit, the author note received the scoped wording repair
described below. I reran the same command after that repair; it again returned
`PASS: 7 coefficient rows; 12 valuation pairs; 16 normal forms; 15 localized
node cases`, with Python 3.14.6/SymPy 1.14.0. The post-repair JSON receipt is
`/tmp/boundary-cancellation-review-replay-after-y2-wording-repair.json` and
records the repaired note hash. The committed `replay.json` is intentionally
left as the historical author receipt for the pre-repair bytes; it is not
presented as a post-repair run. This is not a full repository gate and does
not make either receipt an independent certificate of the geometric
statements.

## Four required checks

### 1. Boundary image and retained endpoint

Theorem 1 is correct at its stated actual-nonproper-locus scope. Since
`pi:Y -> T` is finite, `pi(Delta)` is closed, and over its complement the
open immersion has no missing points, so `F` is finite there. Conversely, if
`F` were proper over an open `W` meeting `pi(Delta)`, then `X_W` would be
proper over `W`. Because `Y_W` is separated over `W`, the open immersion
`j_W:X_W -> Y_W` is proper; its image is both closed and open dense in the
integral `Y_W`, forcing it to be all of `Y_W`, contradicting a missing point.
The quasi-finite hypothesis justifies identifying the proper and finite loci.

Every curve component of `D=pi(Delta)` is the finite surjective image of a
curve component of `Delta`; no purity-of-boundary assertion is used. Together
with the separately supplied finite-multibranch and retained-sheet inputs,
the endpoint corollary follows: for `p` multibranch and every component
`D_i` through `p`, some `E subset Delta` maps finite-surjectively to `D_i`,
and a point `q over p` lies in `E intersect C_ret` outside `X`.

This does not prove smoothness/transversality at `q`, a ramification index,
or any source contradiction. The endpoint corollary remains conditional on
the exact hypotheses of SG04 and packet 05.

The author note was repaired in place after the initial audit. It now defines
an irreducible closure `C_i`, its punctured retained curve
`C_i^o=C_i intersect X`, and states the finiteness exclusion only for
`C_i^o -> D_i`; the proof uses that `C_i^o -> D_i` would be proper and that
`C_i -> D_i` is finite/separated, so `C_i^o -> C_i` would have open dense and
closed image. A closure `C_i` itself may be finite over `D_i` while containing
a boundary point, so this distinction is necessary. The repair changes no
theorem scope and the graph fragment remains handoff-only.

### 2. Completed-DVR cancellation identity

At a generic smooth point of a missing divisor, the note correctly separates
the divisorial ramification index `e` from source pole orders `m,k`. For
`x=u^a f`, `y=u^b g`, direct differentiation gives

    dx wedge dy = u^(a+b-1) C du wedge dv,
    C = a f g_v - b f_v g + u(f_u g_v - f_v g_u).

The Keller identity and the target local form give `ord(C)=e-a-b`.
Expanding in `u` gives the displayed complete coefficient convolution
`C_n`; the checker and the independent replay cover this identity. In the
two-polar case `a=-m`, `b=-k`, the first equation is
`k g_0 f'_0 - m f_0 g'_0=0`, hence `f_0^k/g_0^m` is constant. The note
correctly warns that this is not the fixed-coordinate monomial valuation.

The argument is only at a generic smooth point of the strict transform. It
does not silently cover nodes, cusps, zeros of the target tangential
derivative, or singular normalizer points.

### 3. Normal form and the resonant coefficient

Theorem 2 is valid as an analytic/formal generic chart. At least one source
coordinate has a pole; after a local `m`th root of its unit,

    x=z^(-m),
    y=phi(z)+z^(m+e) w,

with `phi` a finite Laurent jet of exponents below `m+e`, and
`dx wedge dy=-m z^(e-1) dz wedge dw`. The derivative calculation
`ord_z(y_v)=m+e` forces all lower coefficients of `y` to be constant along
the divisor, while the first varying coefficient supplies the coordinate
`w`. This is a local root choice; no global root descent or endpoint
extension is claimed.

For an actual polynomial Keller pair, `Q dP+x dy` is a closed polynomial
one-form and hence has a polynomial primitive on `A^2`. Pulling it back to a
transversal, the derivative of its meromorphic primitive has zero residue.
`Q dP` is regular at a finite target end, while `x dy` has residue
`m c_m`; therefore `c_m=0`. The second primitive is dependent through
`Theta_1+Theta_2=PQ+xy+constant`. The local formulas in the note pass the
exact checker; higher cancellation does not itself create a contradiction.

### 4. Polynomial-shear class and the all-order control

Theorem 4 is correct for the explicitly stated class
`phi(z)=H(z^(-m))`, `H in C[X]`. The legal source shear
`y_0=y-H(x)` turns the chart into `x=z^(-m)`, `y_0=z^(m+e)w`.
Distinct `w`-powers prevent cancellation of an offending negative-order
monomial in a global polynomial. Thus both regular source polynomials have
the form `constant + y_0*(polynomial)`, so their Jacobian is divisible by
`y_0`, contradicting `J=1`. The `e=m=1` corollary follows because the only
remaining exponents are nonpositive integral powers of `z`, hence a
polynomial in `x`.

The all-order family is an exact counter-control to any local “large
cancellation implies contradiction” inference. For every `e,k>=1`, its
finite map `pi_*=(u^e(u-1),v)` has degree `e+1`; the localized source has
`J=1`, the missing/retained endpoint, cancellation order `e+k+1`, and the
two displayed primitive identities. The independent symbolic checks above
reproduced these identities beyond the packet's finite grid. The source is a
localization with nonconstant units and rational target functions, not the
polynomial source `C[x,y]`; it is therefore neither a JC2 counterexample nor
a refutation of a theorem retaining the full source hypotheses.

## First unsupported bridge and surviving conditional suffix

The packet closes the generic local calculation and the polynomial-shear
subclass only. The first live bridge is

    full polynomial Keller source + endpoint record
      -> every essential Laurent/Puiseux jet is shear-removable or otherwise
         incompatible with J(P,Q)=1.

No proof is supplied that forces `phi=H(x)` (or eliminates all positive
essential coefficients), nor that the generic chart extends through the
forced special endpoint with the required gluing data. The essential-jet
notes explicitly retain this as open and are not independently certified by
this Y2 review. Consequently the proposed nodes remain `AUTHOR-PROOF` and
the boundary packet cannot be promoted to a source-uniform contradiction.

## Verdict

**PASS WITH SCOPE.** Theorem 1, the generic cancellation identity, the
formal normal form, `c_m=0`, and the polynomial-shear exclusion are sound at
their stated hypotheses; the exact packet replay and independent localized
controls pass. The endpoint corollary remains conditional on SG04/packet-05,
the retained-curve wording needs clarification before promotion, and the
essential-jet/global-source bridge is open. The scoped retained-curve wording
repair is applied and independently replayed. This review makes no PLAN,
proof-graph, route-ledger, or frozen-registry edits.
