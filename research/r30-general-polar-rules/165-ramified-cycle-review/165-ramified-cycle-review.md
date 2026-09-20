# Independent review: ramified-only cycle and global monodromy

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
the ramified-only branch-cycle packet and its three explicitly linked local
dependencies. It does not edit `PLAN.md`, the proof graph, the route ledger,
or any frozen registry, and it does not promote the author packet.

## Frozen inputs

The reviewed source files are committed at

    main@8cd043d16fd36d5f44071b292bcc6deb8c36f0c9

The checkout initially had an unrelated concurrent untracked directory
`research/r30-general-polar-rules/165-contact-pivot/`. The branch-period JSON
was also replayed during this review; the current worktree copy has the hash
shown below. None of those concurrent files is a premise of this audit.

| input | SHA-256 |
|---|---|
| `ramified-only-cycle-and-global-monodromy-euler-obstruction.md` | `76c242fb084e17ab142c24023857d9091162f5b7d0eefce565ac70d536568f91` |
| `smooth-boundary-morse-cost-and-heavy-components.md` | `35dea22bf81846e8e9bdd01afcbc43b86b9d5950a5df853a21df783d24a56869` |
| `non-morse-cyclic-cusp-controls.md` | `c391772f5039e0d6bca4c8bf7728c7d908548f58c8874e2f270eaff469e0f74c` |
| `low-cost-quadratic-germs-and-smooth-index-five-seven.md` | `375a3ba19b4c214da653f22aa22564a6963864c2f9a7c3506faf3cd970aff2cc` |
| `check_all_branch_periods.py` | `26d9859a25cea9351f84574063e104bffcf19cb841de61724bde8876af2730cd` |
| `check_nonmonic_valuation_algebra.py` | `de737ca4af0b49e62e3f95379eb3929a632db56d418830d6f7e73e63034b6145` |
| replayed `all-branch-period-verification.json` | `39a4baec29bec8c1800b23e8955f2603c7e59e19f7b9e4626326f1a870c9b4be` |

Upstream review inputs were also inspected:

| upstream input | SHA-256 |
|---|---|
| note-02 algebraic-chart review | `032d2873f3bf0777aae130ff907037a4352b8e98b2d34d0a20dc3ec537c2c6c5` |
| note-06 repaired Euler review | `a80b3ede6e388d728a868f4162fa9f3c9b698b139d60d93c3b10a4dd2078baab` |
| note-04 horizontal-budget review | `fc13066647db0c5ab1af02d6f6b7c763dbcaf1349082bf7684a5ced8704f62f1` |
| SG04 finite-cycle/no-line input | `36161a93c7a2c2a691005b951cebb20596b842973dd05fd706823981c4ea591b` |

## Replayed controls

Commands, run with Python 3.14.6 and SymPy 1.14.0:

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/r30-general-polar-rules/frontier-essential-jets-20260920/check_all_branch_periods.py

returned

    PASS_SCOPED_EXACT_IDENTITIES_ONLY 60 checks

and rewrote the receipt JSON listed above. The checker verifies its displayed
finite period, Jacobian, factorization, and semigroup identities; its own
limitations correctly exclude branch coverage, the all-parameter proof, and
JC2.

    PYTHONDONTWRITEBYTECODE=1 python3 \
      research/r30-general-polar-rules/frontier-essential-jets-20260920/check_nonmonic_valuation_algebra.py

returned a JSON `status: PASS` with seven exact algebraic relations and the
six recorded parameter sanity checks. This is a supplemental control for the
nonmonic source algebra, not a test of the global branch-cycle theorem.
Neither checker supplies the geometric proof below, and no full repository
gate was run for this review.

## Reviewed statement and hypotheses

The packet distinguishes the actual nonproper-value curve `D` from the
reduced branch-value curve `B` of the actual finite normalization

    X=A2 subset Y --pi--> T=A2,

and uses only the following common-source package:

* `Y` is normal and irreducible, `pi` is finite flat of degree `N`, and the
  missing prime divisors are disjoint smooth affine lines;
* each missing line maps finitely to one normalization
  `D_i^nu=A1`, with transverse index `e_j`, curve degree `f_j`, local curve
  degree `k_q`, and nonnegative excess
  `epsilon_q=d_q-e_j*k_q`;
* the reviewed Euler identity is

      N-1 = sum_j e_j*f_j + sum_q epsilon_q;

* every `D_i` has normalization `A1` and no `D_i` is algebraically
  isomorphic to `A1`;
* `pi` is etale on `X`, and the purity input is used to identify the
  codimension-one branch locus with the images of the ramified missing
  primes.

These are hypotheses for the packet, not consequences newly proved by it.
The note-02 and note-06 reviews pass the algebraic root/disjoint-boundary and
Euler adapters only at their recorded generic-normal-form and
finite-normalizer scopes. The source-to-that-package implication remains
upstream.

## Audit of the branch curve and purity

The equality

    B = union_{e_j>1} pi(E_j),   B subset D

is valid at the stated finite-normalizer scope. A ramification divisor cannot
lie in `X`, since `pi` restricts there to the original Keller etale map. For
the reverse direction, the purity lemma applies with normal source, regular
target, finite (hence quasi-finite) map, equal dimension, and characteristic
zero; a codimension-two non-etale point with no ramified height-one
specialization is excluded. Thus no isolated branch value has to be added to
`B`. If `B` is empty, `Y -> A2` is a connected finite etale cover, so
simple-connectedness of `A2_C` forces `N=1`.

The image of a missing prime is irreducible because the prime is irreducible;
when it is a branch component, its finite dominant image is closed of
dimension one and hence is the whole corresponding `D_i`. This supplies the
otherwise implicit fact that `B` is a union of complete irreducible
components of `D`, rather than selected subarcs of them. It also proves that
one missing prime cannot dominate two distinct branch components. The latter
point is needed below when distinct `B_i` are said to give distinct missing
primes.

## Audit of the curve classification and the no-A1 inference

Assume every connected component of `B` is topologically simply connected.
The imported Lin--Zaidenberg/Arzhantsev--Zaidenberg classification has the
following exact consequences:

1. A disconnected reduced plane curve with simply connected components is a
   union of parallel lines. Since every component of `B` is a complete `D_i`
   and the Chau/SG04 input excludes `D_i ~= A1`, the disconnected case is
   impossible.
2. In the connected case, the simply connected reduced-curve normal forms
   are a comb/line form or

       x^epsilon_x y^epsilon_y product_i (y^a-kappa_i*x^b)=0,

   with `gcd(a,b)=1`. Any nonzero `epsilon` or an exponent `a=1` or `b=1`
   produces an A1 component. The no-A1 hypothesis therefore leaves exactly

       product_i (y^a-kappa_i*x^b)=0,
       a,b>1, gcd(a,b)=1.

Every component passes through the origin, and the positive real weighted
scaling contracts the whole curve to that vertex. This is not the claim that
the local cusp alone has a global Euler vector field: the polynomial target
automorphism supplied by the classification produces the actual global
scaling action.

The no-A1 inference is therefore sound, but it is important that it uses
“no component is isomorphic to A1”, not merely “each normalization is A1”.
The latter alone would not exclude cusps. The packet uses the stronger
SG04/Chau input.

## Audit of local monodromy and transitivity

Let `p=0` be the weighted vertex. Since positive real scaling preserves
`T\B`, any compact loop can be scaled into an arbitrarily small ball `W`
around `p`; the scaled basepoint is connected to the original basepoint by
the same scaling path, which stays in `T\B`. Hence

    pi_1(W\B) -> pi_1(T\B)

is surjective. No limit path at `t=0` is used.

Over `T\B`, the finite map is etale and its source is the nonempty open
subset of irreducible `Y`, hence connected. Its monodromy action on the `N`
geometric sheets is transitive. For sufficiently small `W`, properness of
the finite map separates `pi^{-1}(W)` into disjoint local factors around the
finite points over `p`. A loop in `W\B` stays in those factors and preserves
each associated sheet block. Surjectivity of fundamental groups makes the
same blocks invariant under global monodromy. Transitivity leaves one block,
so `pi^{-1}(p)` is a singleton and its local length is `d_q=N`.

The word “block” here refers to a factor of this one finite map, not an
arbitrary permutation representation. Further splitting inside one factor is
irrelevant; only preservation of the factor blocks is used.

## Audit of Theorem 3 (ramified-only cycle)

Under the preceding hypotheses, suppose all connected components of `B` are
simply connected. The classification and monodromy lemmas give a unique
point `q` over the common vertex with `d_q=N`.

For every irreducible `B_i`, purity supplies a ramified missing `E_j` with
`pi(E_j)=B_i`; the finite map `E_j -> B_i^nu` has a point over the vertex.
If two `B_i` existed, the preceding irreducibility observation makes the
chosen `E_j` distinct, and both would contain the sole point `q`, contrary to
the disjoint missing-boundary theorem. Therefore `B` is irreducible. The
same argument excludes a second missing prime, including an unramified one,
over this `B`.

The normalization of the remaining monomial cusp has one point over the
vertex. Since `E=A1 -> B^nu=A1` has only one point above that normalization
point, the sum of its local curve degrees there is the global degree `f`, so
`k_q=f`. Thus

    e*f + epsilon_q
      = e*f + (d_q-e*k_q)
      = d_q
      = N.

All other terms in the reviewed Euler identity are nonnegative, whereas its
left side is `N-1`; contradiction. This proves that some connected component
of `B` is not simply connected.

The final graph reformulation is also scoped correctly: each `D_i` has
normalization A1, and the normalization-identification graph records finite
identifications between its normalization points. Unibranch cusp points are
not edges. The standard graph/Euler formula then turns a nonsimply-connected
component into a positive cycle. This does not assert that the cycle alone
contradicts Keller.

## Audit of Corollary 4 and the index-six suffix

For a heavy `E` with `e>N/2`, the global budget gives `f=1`. Two distinct
points of `E` over one target value would contribute at least `2e>N` to one
finite fiber, so the normalization map is injective on points. Its image is
homeomorphic to A1 but need not be algebraically A1 (a cusp is the relevant
example); because `e>1`, this image is in `B`. Theorem 3 then forces another
ramified branch component. This part does not accidentally treat a cusp as a
normalization collision.

The stronger `e<=N-4` conclusion is conditional on the separately imported
Orevkov Lemma 5.2 adapter: `d_q=e` implies a locally embedded smooth image.
It is not certified here as a new reading of Orevkov. Likewise, the
index-six conclusion in Section 6 is conditional on Theorem 6 of the
low-cost quadratic note and its smooth-component hypotheses. The explicit
cyclic-cusp family is a valid non-Keller local control and correctly shows
why a local inequality `d>=2e-2` cannot replace the global cycle argument.
No local control is silently promoted to a Keller source.

## Verdict and exact boundary

**VERDICT: PASS WITH SCOPE.** The ramified-only cycle theorem and its local
monodromy/classification/Euler deduction are correct under the displayed
actual-source package. The irreducibility of a missing prime and the
complete-component image argument above close the only implicit branch-label
step; no fatal gap remains inside the packet.

**FIRST UNSUPPORTED BRIDGE FOR UNRESTRICTED USE:**

    every hypothetical polynomial Keller source
      -> the full reviewed package (generic finite Laurent normal form with
         actual divisorial index, d=1 algebraic chart, disjoint smooth A1
         missing lines, no isolated boundary, and all D_i no-A1).

The reviewed note-02 adapter is conditional on the generic boundary normal
form and finite-normalizer identification, and note 06 is conditional on
note 02/note 04. This packet does not close that source-coverage bridge.

**CONDITIONAL SUFFIX THAT SURVIVES:** Theorem 3 gives a genuine necessary
condition `beta_1(G_B)>=1` for the actual ramified branch curve. Corollary 4
and the index-six application survive with their explicitly stated Orevkov,
low-cost, smooth-boundary, and Euler dependencies.

**NON-CLAIMS:** No universal same-source contradiction, no exclusion of
nodal/multibranch cycles, no exclusion of the `g=n=1` positive-jet class,
no uniform `I_P` nonvanishing, and no unrestricted JC2 proof follows. The
finite branch cycle is a constrained survivor, not a terminal obstruction.

**REOPENING CONDITION:** To promote this packet, prove the generic
normal-form/source adapter and its all-boundary coverage for every actual
minimal Keller source, or supply an independent argument that the packet's
actual-source hypotheses hold without that adapter. Any use of the stronger
heavy/index-six suffix must separately review the Orevkov interface and the
low-cost Theorem 6.
