# Luna review: braid strand-image obstruction

20 September 2026. Independent proof-audit of C/22. The review is frozen to
the byte-level C/22 source listed below; no author or authoritative files were
changed.

## Verdict and reviewed scope

VERDICT: PASS

REVIEWED SCOPE: the group-theoretic statement (1), its application to a
transitive finite action under the explicit hypothesis H=N_ret and
N_ret <= N_half, the ordinary-strand/permutation distinction, the
quotient-to-link extensions (6)/(6a), with and without action factorization,
and the conditional B4 fold. This is a scoped PASS, not a universal
JC2 result and not a review of the separate geometric adapter C/14.

FIRST BAD BRIDGE: none in this scope.

## Frozen inputs and source pins

At the final pre-write check, research HEAD was

    2b965304b77f96f5acf0735eb88a2385a0dae2e7

The primary working-tree candidate is byte-stable at the requested SHA-256:

| input | SHA-256 |
|---|---|
| C/22-braid-strand-image-obstruction.md | 3d1bc275466f0de3d5124417cccc44c56f2ed8922e3357faa5950122f69f8674 |
| C/14-cuspidal-quartic-marked-group.md (context) | 2a0b7821343248863723f1566e5c49b1ca0e1487954a00aaceb4b380be8bf233 |
| C/20-luna-review-cuspidal-quartic-group.md (context) | 58da08c7844766845a12ff8a6481b11a05033b8bb0df9329fae4eed854135560 |
| boundary-torsion/02-meridional-link-group-exclusion.md (LF) | f9a5362a88de8cf65206f09e2527654753ee13b15a217d22744f428f277cdfde |
| boundary-torsion/03-luna-review-meridional-link-group-exclusion.md | e8136862b2e13e5003f6fb8007f8b1fc290f308431a5e4793acd4d03016363df |

C/22's prose names an older dependency base (3f93fdde), while the actual
repository HEAD advanced during the parallel review. The hash above, rather
than that prose base, freezes the reviewed C/22 bytes.

### Amendment freeze

C/22 was amended after the first review write. I preserve both source
objects rather than silently replacing the original audit:

| revision | repository HEAD observed | C/22 SHA-256 |
|---|---|---|
| original review | 2b965304b77f96f5acf0735eb88a2385a0dae2e7 | 3d1bc275466f0de3d5124417cccc44c56f2ed8922e3357faa5950122f69f8674 |
| amended review | e145c6222a27ecc428df3f59e0f3014339a0ba2d | 205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9 |

Only the link-quotient paragraph and the resulting quartic survivor
condition changed; the strand-image statement and cocycle proof were
byte-stable. The amended hash is the final source pin for this review.

## Reconstructed crossing-cocycle proof

Use the left action of S_n on unordered pairs and

    (v,p)(w,q) = (v+p w,pq)

in A semidirect S_n, where A has basis e_ij=e_ji. For
tau_i=(i,i+1), set

    Phi(sigma_i)=(e_{i,i+1},tau_i).

Far commutation is immediate. Both sides of the adjacent Artin relation have
translation

    e_{i,i+1}+e_{i,i+2}+e_{i+1,i+2},

and the same permutation, so this is a homomorphism from the presentation of
B_n. With Phi(x)=(w,p), direct semidirect multiplication gives, for
h=x sigma_i^epsilon x^{-1},

    v(h)=(1-tau)w + epsilon e_{p(i),p(i+1)},
    tau=p tau_i p^{-1}.

This formula includes negative half-twists: since e_{i,i+1} is fixed by
tau_i, Phi(sigma_i^{-1})=(-e_{i,i+1},tau_i). Thus no orientation
or inverse-conjugacy convention is being silently changed.

Let K=pi(H), and let O be a K-orbit in
M_K={{a,b}:(ab) is not in K}. This set is K-stable because K is a
subgroup. The sum lambda_O of coordinates in O is K-invariant; therefore the
cocycle law restricts to the honest homomorphism

    chi_O:H -> Z,       chi_O(h)=lambda_O(v(h)).

If the displayed h lies in H, then tau is in K. Consequently
lambda_O((1-tau)w)=0, while the remaining pair is the transposition
tau itself and is outside M_K. Hence chi_O(h)=0. A homomorphism
vanishing on these generators vanishes on their H-normal closure, so it
descends in the correct direction to H/N_half.

For each pair {a,b}, choose a braid carrying one adjacent pair to it and
put A_ab=x sigma_l^2 x^{-1}. Then

    Phi(A_ab)=(2e_ab,1).

Finite index is used exactly here: the cyclic action on the finite coset set
has a positive return time d_ab with A_ab^d_ab in H; normality
of H is not required. On that element chi_O is 2d_ab for its
own orbit and zero for every other missing-pair orbit. These diagonal values
prove linear independence over Q, hence

    dim_Q H_1(H/N_half;Q) >= number of K-orbits on M_K.

If K is not S_n, it omits some transposition (otherwise the transpositions
generate S_n), so the lower bound is positive. A smaller normal closure
of retained half-twists cannot equal H, since its quotient surjects onto
this nontrivial quotient.

## Action and source-permutation audit

The proof correctly keeps two permutation maps separate:

* pi:B_n -> S_n is the ordinary permutation of the n braid strands;
  K=pi(H) is not the cover-sheet image.
* rho:B_n -> Sym(Omega) is an arbitrary transitive finite action on
  mu cover sheets, with point stabilizer H.

For the left-coset action, P_n is transitive on B_n/H exactly when
P_n H=B_n. Since P_n H=pi^{-1}(K), this is equivalent to
K=S_n. Therefore C4 (H=N_ret) plus the explicit containment
N_ret <= N_half forces K=S_n and, equivalently,
rho(P_n) transitive. It does not assert that rho factors through
pi, and it does not exclude the K=S_n sector. An action factoring
through pi has P_n trivial, so only the one-sheet case could meet this
condition.

The containment N_ret <= N_half is an input, not a consequence
of an abstract isomorphism G ~= B_n: the actual marked meridians must be
shown to be B_n-conjugate half-twists (or otherwise put in the stated normal
closure). C/14 and C/20 support the canonical marked B4 model, but an
exported curve still needs its explicit affine/fibre transport. This is the
necessary source-labelled limitation, not a flaw in the group lemma.

## Link quotient and B4 fold

For an epimorphism phi:G ->> L with rho=rho_L phi,
the stabilizers satisfy H=phi^{-1}(H_L) and phi(H)=H_L:
lift an element of H_L and its lift automatically fixes the selected point.
A fixed retained lift maps to a fixed lift because a designated meridian maps
to a conjugate of a link meridian (or its inverse). Thus
phi(N_ret) is contained in N_fix,L, giving the correctly oriented surjection

    H/N_ret ->> H_L/N_fix,L.

The reviewed LF theorem gives nonzero rational H_1 on the right for a
nonempty link and mu>1, so C4 cannot hold. This uses a quotient from the
actual group onto a link group through which the same action factors; it makes
no reverse claim that arbitrary quotients of link groups inherit LF.

For B4, a->u, b->v, c->u respects all three relators, is onto
B3=<u,v | uvu=vuv>, and its kernel is the normal closure of ac^{-1}
because imposing a=c leaves exactly that B3 presentation. Hence
rho(a)=rho(c) makes any action factor through the trefoil group, and the
preceding LF argument excludes every transitive mu>1 action satisfying C4.
No representation classification is used.

## Amendment audit: quotient without action factorization

The amended C/22 correctly removes the unnecessary assumption that the
original action factors through phi. Put H_L=phi(H). Since H has finite index
in G and phi is onto, H_L has finite index in L. Use the separate transitive
coset action L on L/H_L, of degree [L:H_L]. If a retained lift h is in H,
then phi(h) is a conjugate of a link meridian (or its inverse) lying in H_L.
It is therefore one of the fixed-meridian lifts for this coset action. Thus
the map H -> H_L induces

    H/N_ret ->> H_L/N_fix,L.

If [L:H_L]>1, LF applies to this coset action and makes the right side have
nonzero rational H_1, contradicting C4. Therefore C4 forces phi(H)=L. On
the original coset space G/H,

    H ker(phi) = phi^{-1}(phi(H)),

so phi(H)=L is equivalent to transitivity of ker(phi) on the original
cover sheets. This is the correct quotient direction and does not identify
the LF degree [L:H_L] with the original degree mu. When the original action
does factor through phi, ker(phi) <= H and [L:H_L]=mu; hence every
nontrivial such action is excluded, as C/22 states.

The phrase “for any finite-index H” in the amended paragraph must be read
with the standing action context retained when (6a) mentions rho: for a bare
finite-index subgroup H, the quotient argument proves phi(H)=L, while
“ker(phi) transitive on the original sheets” additionally presupposes that
H is the point stabilizer of the displayed transitive action. This is a
quantifier clarification, not a mathematical gap in the intended application.

For the B4 fold, rho(a)=rho(c) still implies factorization and excludes all
mu>1 actions satisfying C4. The amended exact obligation is stronger and
correct: a surviving C4 action must have rho(ker(B4 -> B3, a=c))
transitive, in addition to rho(P4) transitive. The condition rho(a)!=rho(c)
is only a consequence, not the full replacement.

## Independent replay and limitations

I ran a transient Python semidirect-product replay (not an added repository
oracle). Exact results:

* all far and adjacent Artin relations passed for n=2,3,4,5,6;
* with n=4, K=S_3 fixing strand 4, the missing pairs were
  {1,4}, {2,4}, {3,4}; 12,310 short conjugates whose permutation lay
  in K had zero missing-pair character;
* a conjugated pure pair braid had translation 2e_{1,4} and identity
  permutation, as required.

The independent bounded oracle
check_braid_strand_obstruction.py has SHA-256
1bf82c83cfa9101f19ed0152753453d2178d5889352c46fee5c9a830537c0cf3.
Running

    python3 research/frontier-global-20260920/C/check_braid_strand_obstruction.py

returned exit 0 and

    PASS: strand-following Artin relations and semidirect consistency;
    conjugation formula, K-orbit characters, pure powers, and controls;
    S3/S4/V4/A4/C4/C2 bounded subgroup cases; non-invariant mutation fails.
    controls (|K|, q_K, outside-conjugator):
    S3_point_stabilizer=(6,1,True), V4=(4,3,False),
    A4=(12,1,False), C4=(4,2,False), C2=(2,3,True),
    S4=(24,0,False).

The oracle follows strand labels independently before checking semidirect
composition. Its finite controls do not prove the universal theorem, LF, or
the source-labelled geometric adapter.

These are behavioral checks of the algebra, not a formal proof of topology.
The note does not prove that every Keller nonproper divisor has this marked
B_n adapter, does not handle K=S_n, and does not establish C2/C3/Euler/PB,
peripheral completeness, positive intersection rank, or JC2. The geometric
B4 adapter is intentionally outside this review.

## Proof-audit disposition

REPLACEMENT ARGUMENT: none; the stated argument is complete at its explicit
group-theoretic and factorization scopes.

CONDITIONAL SUFFIX THAT SURVIVES: the C4 consequences, LF descent, and B4 fold
all survive exactly under their written hypotheses.

UNNECESSARY DEPENDENCIES: none for (1); C/14, C/20 and LF are needed only for
the separately stated geometric/link applications.

REOPENING CONDITION: supply a marked source-to-B_n map proving the retained
meridian lifts lie in N_half, or separately analyze the K=S_n sector. No
global gate or JC2 promotion follows from this review.
