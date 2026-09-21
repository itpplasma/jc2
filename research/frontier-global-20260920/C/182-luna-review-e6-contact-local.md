# Independent proof audit: E6 arbitrary-contact local adapter

VERDICT: PASS (scoped and conditional on the explicitly imported marked
branch-action, C31/C126 source, and generic-core interfaces).

## REVIEWED SCOPE

Frozen candidate: `/tmp/astra-e6-arbitrary-contact-union-extension.md`,
SHA-256 `8cb33c3e0c2a4bd4df96098cfe433005e84a17b9f7e1be3254b4232149c3e663`.
I reviewed only §§3--5: equality of the original and generic individual
analytic-knot actions before any root-kernel step, the actual E6 triple
retained test at isolated and mutual contacts, the orbit correction
`C_p=-sum a_y`, and the first-E6 identity `E_i=W_i-C_E=|T_i|`. Geometry in
§2/§6 and global perturbation/composition are imported, not re-audited.

Relevant frozen interfaces checked at their stated scopes include C106
`21c554eb30fcbb02274f373b2791a8536522d3a7db2d2ba694c3f583407390b3`, C107
`f0f9f75c40102f483db067214666923e9e5bdc03a9e5a696173be75c78c5d372`, C160
`ba11b760ba12b200651530ff9793262bfe37211548b529ecc1d859bfb8be9f3b`, C161
`e253559a4d5049c05fa030d9ec27a78c42922e18955fd802b961eb13f7754472`, C168
`36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f`, C169
`0dfcaff456748fb88667b0c7808bb983f82b553bbb0e3cc1f42630e5dcdf4585`, and
C170 `b5c63a51379828cd3623c87731dbe9cfa8029ba51bfb9422bb56bbb432887374`.

## FIRST BAD BRIDGE

None in the reviewed scope, after reading the imported C168--170 repair as
an exact marked action/retention interface. In particular, no step identifies
the E6 knot group with `B_4`, and no generic source Euler equation is used.

## EVIDENCE: INDIVIDUAL KNOT ACTIONS BEFORE THE ROOT KERNEL

At a contact p, let `K_j` be the complement group of each individual
analytic branch knot. C168--169 give marked deletion maps

    q_0:L_0 -> product_j K_j,     q_e:L_e -> product_j K_j

and one common factor action `bar_rho`, so the original and generic local
actions are respectively `bar_rho q_0` and `bar_rho q_e`. Hence the action
of every individual `K_j` agrees before any simplification of its image.
This remains valid for an E6 branch, whose knot group is not `B_4`.

For a generic first-E6 component, the genuine marked `B_(n_i)` core supplied
by the imported geometry contains the entire local E6 root image. C106--107
prove only the needed local statement: the root map

    nu_E: K_E -> B_4

is onto on the four colliding roots; they do not assert `K_E ~= B_4`.
Therefore the generic core representation restricted to `K_E` factors
through `nu_E`. Equality of the individual knot-group actions transfers
this factorization to the original E6 factor, so its root kernel is killed.
This is not a global tuple-root factorization and is not circular with the
source Euler calculation.

## EVIDENCE: ACTUAL E6 TRIPLE RETENTION

Choose an actual retained set `S_E` for the one analytic E6 branch in the
original common local frame. Lift the three standard adjacent half twists of
the local `B_4` root image to actual elements of the E6 branch knot/local
group and call their transported tests `R_(E,1),R_(E,2),R_(E,3)`. C31/C67
single-branch compatibility, applied on the fixed set of the local `B_4`
image, identifies each test with `S_E`; this is the same repaired
one-analytic-branch argument used by C106--107. Since an intersection of the
three tests is fixed by all three standard generators, it lies in that local
fixed set. Thus at an isolated E6 point

    n_p = |R_(E,1) intersect R_(E,2) intersect R_(E,3)|.

At a mutual contact this is deliberately only the component test
`t_(i,p)`, not the full source fibre count. The common-frame paths and
C168 retention ensure that this test is the actual original-source test.
Other branch factors preserve `S_E`; each actual conjugator lift preserves
every local orbit. Consequently, if the E6 component is not the owner of a
missing orbit `O_y`, all three E6 tests contain the whole `O_y`. No three
analytic E6 branches are being counted.

## EVIDENCE: THE MUTUAL CORRECTION

At p let `k_p` be the number of distinct global components, and for each
incident component let `A_(i,p)` be its actual smooth, cusp-pair, node-pair,
or E6-triple test. Put `t_(i,p)=|A_(i,p)|`. The correction is

    C_p = mu*(k_p-1) + n_p - sum_i t_(i,p).

Decompose the actual local sheet set into C126 orbits `O_y`. A retained
source point is a singleton retained by every incident test, contributing
`(k_p-1)+1-k_p=0`. For a missing orbit, C126 supplies one owning analytic
source branch, belonging to one component `o(y)`, and every other analytic
branch test retains all of `O_y`. For an E6 or cusp test, this remains true
after its actual local conjugators because they preserve `O_y`. If

    a_y = |A_(o(y),p) intersect O_y|,

then the missing orbit contributes

    (k_p-1)|O_y| - ((k_p-1)|O_y|+a_y) = -a_y.

Summing gives the exact, contact-multiplicity-free identity

    C_p = -sum_(missing y over p) a_y <= 0.

The proof uses distinct global components for `k_p`, analytic branches only
for the actual local tests, and makes no independence or product assumption.

## EVIDENCE: `E_i=W_i-C_E=|T_i|`

For a first-E6 component write `r=n_i-1`,
`nu=binom(r-1,2)`, and
`beta=(r-1)^2-3`. Its actual component ledger is

    E_i=mu*(nu-1)+(1-beta)*d_i+(r-3)*A+(nu-1)*B+C,

where `A,B,C` are the actual adjacent-pair, disjoint-pair, and E6-triple
retained cardinalities. For the standard chain tests, let `s_i(x)` count
failed tests and set `Q(s)=(s-1)(s-2)/2`. The reviewed C160--161 identity
gives, without transitivity of the individual core and including `s=0`,

    W_i=sum_x Q(s_i(x))
       =mu*nu-r*(r-2)*d_i+(r-1)*A+nu*B.

For any consecutive triple, inclusion-exclusion gives

    C_E=mu-3*d_i+2*A+B-C,

the cardinality of the intersection of the three missing tests. Direct
coefficient subtraction yields exactly `E_i=W_i-C_E`.

Since `n_i>=5`, `r>=4` and the component has `nu-1>=2` ordinary intrinsic
nodes. At one such node C126 gives the union of its two actual branch
retained sets as all of `Omega`, even if additional components pass through.
Full own-centralizer/core equivariance transports this to every nonadjacent
standard pair, so their missing sets are disjoint. Failed test indices form
a clique in a path and therefore `s_i(x)<=2`. Hence `C_E=0`, and because
`Q(0)=1` while `Q(1)=Q(2)=0`,

    E_i=|T_i|,    T_i=intersection_a R_(i,a).

Every point of `T_i` is fixed by the corresponding standard chain and hence
lies in `Fix(alpha_i(B_(n_i)))`; equality with the full fixed set is neither
claimed nor needed. This is valid for intransitive individual core actions.

## NO CIRCULAR GENERIC SOURCE OR GLOBAL ROOT STEP

The generic core inclusions compose with the transported representation to
`alpha_i:B_(n_i)->Sym(Omega)`. Generic joint generation plus C170's image
equality makes their images jointly generate the original transitive source
image. This is used only at the final common-fixed-sheet inequality; no
polynomial source is assigned to the generic target, and no E6 local group
is replaced by `B_4`.

## CONDITIONAL SUFFIX / NON-CLAIMS

Under the imported actual C31/C126 branch labels, C168--170 marked action
transport, C106--107 E6 root-image surjection, and C160--161 ledger, §§3--5
are valid. Combining `C_p<=0`, `E_i=|T_i|`, and joint generation gives the
stated original-source Euler contradiction. Geometry of the perturbation,
collars/infinity, generic-core construction, nonmonic normalization, and
the global composition are not certified here.

Reopen if the individual E6 knot actions are not equal before root reduction,
if the three tests cannot be realized by actual local lifts/common-frame
paths, if C126's one-owning-branch orbit statement fails at a mutual E6, or
if the generic core images do not jointly generate the original transitive
image. No repository files were edited.
