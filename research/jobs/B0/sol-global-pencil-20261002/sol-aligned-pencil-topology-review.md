# Independent topology reconstruction: aligned actual Keller pencil

VERDICT: PASS for the complete group/cover constraints and precise block.
No mu<=1 theorem or mathematical-status promotion.

Frozen candidate SHA256 matches the requested exact input:
`7f88cfefb971edda74e4efccf438db65ffe9547d0dab2417a4e9e7dfbe01b8f1`.
Observed HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Current full staged+unstaged tracked `git diff HEAD --binary` SHA256:
`31a7f3ee00ca6a84949d7df5ebccca468bbf65946164c7dfa19e3de41531778e` (`13813` bytes).
Exact read-input SHA256, including untracked candidate and primitive audit:
- `research/jobs/B0/sol-global-pencil-20261002/sol-aligned-pencil-topology.md`: `7f88cfefb971edda74e4efccf438db65ffe9547d0dab2417a4e9e7dfbe01b8f1`
- `research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-continuation-primitive-audit.md`: `33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf`
- `docs/agent/mathematical-contract.md`: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`

Reviewed carrier: actual polynomial Keller map (P,Q) on A2, centered
outside its nonproper set with all mu sheets retained, B={P=Q=0} of size
mu, X=A2\B. The independently passed literal I=Q^r/P^s primitive adapter
is retained. No abstract-field or rational-control substitution is made.

## 1. Full pair bundle and actual filling kernel

Resolve only the pencil/base/boundary, so X remains an open subset of a
smooth compact surface. Enlarge finite T to contain 0,infinity, singular
fiber values and every failure of submersion on every boundary stratum.
On its complement, horizontal vector fields tangent to all boundary
strata can be chosen and integrated on the compact carrier. They give
local triviality of the PAIR and therefore the nonproper open bundle.
This argument does not supply local triviality at the removed values.

U=P1\T has pi2=0. The fiber is connected by the passed adapter, so the
homotopy sequence injects K=pi1(C) into Pi=pi1(X_U) and surjects to
pi1(U). Free base generators admit chosen lifts, yielding the stated
semidirect description. The action depends on those lifts and actual
pair transport; it is not asserted trivial.

Filling the removed affine divisor is surjective on pi1: loops can be
perturbed off a real-codimension-two divisor. A nullhomotopy can be made
transverse to its smooth generic locus, and each intersection contributes
a based meridian. Thus the kernel is EXACTLY the normal closure of all
complete affine-component meridians, not just selected multiplicities.
Each has target winding n_tj, so

    m_tj=eta_tj gamma_t^(n_tj), eta_tj in K.

Common base arcs and actual component paths fix these words. The η terms
encode genuine transport and cannot be removed. The multiplicities are
r at Q=0, s at P=0, and one elsewhere, since dP,dQ are a coframe and
rQ^(r-1)dQ-t sP^(s-1)dP is nonzero on every nonzero finite fiber.
The whole-orbifold quotient discards exactly the fiber-word information.

## 2. Local filling reconstructed with orientation and lattice signs

In each actual local chart (u,v)=(P,Q), the two-axis complement has
pi1=Z2. Let a,b have positive windings around u=0,v=0 respectively.
The pencil winding is (-s,r). The regular local cusp circle and a
base-winding-one lift have exponent vectors

    h=(r,s), gamma=(A,B), rB-sA=1.

The inverse integer matrix gives

    a=h^B gamma^(-s), b=h^(-A)gamma^r.

The determinant is one, and all words commute in this local carrier.
Filling both actual axes imposes a=b=1, so kills h and gamma separately.
This agrees with the small punctured ball retracting to simply connected
S3. Additional ordinary local fiber values removed in T are filled before
this full two-axis calculation; none adds an exceptional Seifert order.

There is one independent actual local model per base point. Its h_i is
the corresponding generic-fiber node-puncture circle. All h_i can be
killed after filling; this supplies no relation equating different nodes.
Their H1 classes are independent because the puncture relation also
contains at least one actual infinity puncture. Pair transport preserves
the single end over each fixed node and its complex orientation.

Excision gives H4(A2,X)=Z^mu. Since A2 is contractible, the pair sequence
gives H3(X)=Z^mu, represented by the actual small S3 boundaries. This
records mu without contradicting it. X is not silently treated as an
affine Stein surface of homotopy dimension two.

## 3. Actual degree-mu cover and complete retained marking at zero

Choose generic lambda and normalize its target cusp by
p=z^r,q=alpha z^s, alpha^r=lambda. Integers a,b with ra+sb=1 give the
same source function z=P^a(Q/alpha)^b on this fiber. The target cusp is
not contained in the nonproper curve for generic lambda; over a generic
point outside that curve the original Keller map has all mu points.
Thus its connected normalized source restriction has degree mu over z.

Every one of the mu actual center points has its unique local cusp
parameterization P=t^r,Q=alpha t^s. Here z=t, so each contributes local
degree one at z=0. These mu degrees exhaust the total degree. There is
NO additional infinity point over zero, and zero monodromy fixes ALL
labels coming from the actual center points.

At any other retained affine point on the cusp, P,Q are nonzero and

    dz/z=dP/(rP)

is nonzero on its tangent line: if dP vanished there, the cusp equation
would force dQ to vanish as well, contradicting the Keller coframe.
Thus every branch point is at SOURCE infinity; finite branch values lie
in C*, with both outputs finite and nonzero. Fixed missing one-cycles
are retained in the marking ledger as missing, not declared present.

For the compact cover, remove all branch preimages to form the honest
unbranched covering. Connectedness makes its branch-permutation group
transitive. Its sphere relation, with sigma_0=id on all actual labels,
expresses sigma_infinity as a product of finite nonzero branch cycles.
Hence those finite branch permutations ALONE generate a transitive
subgroup. Their cycle edges must connect the mu labels, so their total
ramification is at least mu-1. No stronger upper bound is supplied.

The monodromy action lives over the punctured target-z sphere of ONE
fiber. It is distinct from pi1(U), the base of the whole I-pencil bundle.
Removing the branch preimages removes retained unramified affine points
as well, so this covering cannot be replaced by the full simply connected
X. The rational z has zeros/poles along filled axis members; it does not
map all X into that punctured sphere. Therefore pi1(X)=1 does not kill
these branch permutations.

## Verdict boundary

FIRST BAD BRIDGE IN CANDIDATE: none in the stated necessary/narrowing scope.
Every infinity bifurcation and actual meridian term remains accounted for.

FIRST UNSUPPORTED CONTINUATION: the actual total-space filling relations
and independently killed local node circles forbid the transitive finite-
nonzero infinity branch subgroup for mu>1. No such exclusion has been
proved. The local Seifert relations do not determine the global framed
infinity η words, and the zero canonical class supplies none.

SURVIVING SUFFIX: injected fiber group with complete pair monodromy,
full meridian filling kernel, mu local fillings and H3 classes, complete
unramified zero marking, and required transitive residual infinity cover.
NON-CLAIMS: no mu upper bound, no complete-flow/rationality theorem, no
synthetic control, no replacement of normal generation by ordinary
generation, and no theorem promotion. The next producer must genuinely
constrain that SAME infinity kernel across the two different carriers.
