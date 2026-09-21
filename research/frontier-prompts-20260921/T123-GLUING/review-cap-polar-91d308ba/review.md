# Independent review: arbitrary cap-polar germs and growing-loss control

21 September 2026. Fresh review of the author packet in
T123-GLUING/polar-tail-ea118a91-astra/.

## Frozen inputs

The review was performed against the packet as present below author commits
9edaecca1ebd81f2e84ca39807488a2fba70a0d4,
2c67a47793e7fdb6d84ce6dbcccbc35775ae2bf8, and
bb92575bb99f28bd45af759a68d869af0a3f6207. The containing checkout was
ce9897847107f106a155358b7e18e7495ad80ebd, whose only concurrent edits are
outside this packet. The packet file hashes used for the mathematical audit
are:

| file | SHA-256 |
| --- | --- |
| cap-polar-coercivity.md | 6ac5c942295c33fb9beb108447fc506ff1d0fa60bfb31a22200190f84d7188d9 |
| growing-loss-control.md | ab7ffe9a0fc4d24e139a7a703b87a877bf69f31ef1352e6a64a7a1cd300f214c |
| proof.md | bcdc9f6de6270504a08658e8b121feee2a6dc521df1d8f90f2e314a14bb3c7f2 |
| check_cap_polar.py | dba7085f8b3bc30b724dabcfaefd043b7704ee38276cccc0a535f3981f1fd20c |
| check_growing_loss.py | 7debec2f29dc2f4bf226e64ab77b73aff5801fd925de6a37554cb151a2ef299c |
| check_polar_tail.py | 9abd55f643478d96f1f2804751a42bd7bb6e6039b3052619d0ad5c60e9d42fdd |
| check_node_reconstruction.py | cccad35b3ea13b3a16cda0ca83fcb360a0c8ceebdaccc471134c8e487afa75b3 |

The actual-gluing source interfaces consumed only conditionally were inspected
at their current file tips: 02
4c4a229e94365df17a5810fc6cc68db30ef7fcd9, 04
2c02129045228da8f7b2a84693bae7ca37d806f7, 05
a5b500d9bc86d1a69174c4321acfba77604ed2ac, and 07
87cac18a724d11665a8ace381c0d72adcd2f058d. Those interfaces explicitly label
their source/collar/cap steps AUTHOR-PROOF; this review does not promote them.

## Independent executions

The four author programs were replayed from the frozen paths under Python
3.14.6 and SymPy 1.14.0:

* check_cap_polar.py: 367 checks, 52 invariant-function controls, 1101
  quadratic-character rows, and 4625 cap rows; exit 0.
* check_growing_loss.py: 424 exact checks, 80 ribbon passports, and one
  algebraic seed; exit 0.
* check_polar_tail.py: 476 named checks and 5370 cap rows; exit 0.
* check_node_reconstruction.py: 192 comparisons from the separate
  node-coordinate derivation; exit 0.

I also ran the independently written independent_oracle.py in this review
directory. It reconstructs 240 invariant-germ rows by direct resultants,
checks the rank-A pullback length on the partials, verifies the symbolic
coercivity identities, and checks an independent p=z^2-1,
q=z^3-3z/2 finite-map seed. It passed. Neither set of executions is a proof
of source applicability or universal coverage. The independent oracle SHA-256
is cf69049da63da22a610b8e236c9ff9e4e48878321177c71804b62090d0677150.

## A. Arbitrary finite cyclic-quotient germ

**VERDICT: PASS, at the stated local contract.**

### Reviewed scope

Let the actual smooth uniformizing cover have action
(s,t) -> (zeta s,zeta^q t), with faithful order H, and let
F=pi rho have critical divisor exactly (e-1){s=0}. Let a generic linear
target coordinate give h=ell composed with F, let
nu=dim C[[s,t]]/(h_s,h_t), and assume the same actual cap gives
eA=HL-1, with A,L>0. Under precisely these hypotheses the packet's

    H <= A*kappa+1,
    e <= L*kappa+(L-1)/A <= L*(kappa+1)-1,
    kappa=(nu+H-1)/H

is correct. The contract, not a model family, is doing the work.

### Reconstruction of the first nontrivial implications

1. The polar identity I(h,J_F)=nu+I(h,g)-1, with (h,g) target
   coordinates, is the usual parametrized-curve derivative identity.
   Finite flatness of the finite map F gives I(h,g)=Hn. Since
   I(h,s)=H*f0*m and J_F=s^(e-1)U, one gets nu=1 modulo H and hence
   integral kappa. This uses the actual map and does not replace the source
   degree by a coordinate degree.
2. The Jacobian character gives e+q=0 modulo H. Combining this with
   eA=-1 modulo H gives qA=1 modulo H. The A-th group generator therefore
   has weights (A,1), so every nonconstant monomial of h has weight at least
   H.
3. For H>A, the two partials have orders at least H-A and H-1. The map
   s=x^A,t=y is finite free of rank A, and pulling back the partials (not
   differentiating h(x^A,y)) multiplies the gradient colength by A. Local
   Bezout then gives

      A*nu >= (H-A)*(H-1).

   Substitution of nu=H*(kappa-1)+1 gives exactly

      A*nu-(H-A)*(H-1)=H*(A*kappa+1-H).

   If H<=A, the first bound follows immediately from kappa>=1. Finally
   e>=H+1 follows from the nonzero s^(e-1)t^0 Jacobian coefficient and
   character congruences; together with eA=HL-1 this gives A<=L-1,
   yielding the displayed e bounds.

The notation that “rho:(s,t) -> (zeta s,zeta^q t)” mixes the quotient map
with the group action is editorial only; the proof uses the standard quotient
map and action separately.

## B. Nodal inverse-line corollary

**VERDICT: PASS, conditional only on A's actual local contract.**

For kappa=1, nu=1. Since h has no linear term and its gradient ideal has
colength one, its quadratic part is nondegenerate. For H>2, the invariant
quadratic form must contain st, forcing q=-1 modulo H; for H=2 this is
automatic. Hence H divides e-1, while the cap equation gives H divides
A+1. Writing e=Hk+1, A=Hu-1 with k,u>=1 yields

    L=kA+u,   H<=A+1<=L,   e<=2L-1.

No one-Puiseux-pair or constructed-family membership has entered this
argument. The conclusion is not a statement that every actual tail is nodal.

## C. Fixed-(p,q) bounded-loss source consumer

**VERDICT: PASS WITH SCOPE (conditional composition).**

Assume the exact whole-Seifert/actual-source interfaces stated in the packet:
coprime normalization degrees p<q, L=p+q, actual same-prime cap equations for
every nonempty finite tail, H=1 empty-tail convention, missing normalized
degrees one, c<=C=floor((L+2)/2), and the orbifold/source relation

    mu*L/(p*q)=sum_j e_j-c+2-t+sum_i 1/B_i,  B_i>=2.

If every nonempty tail has actual kappa_j<=K, A gives
e_j<=E=L*(K+1)-1; empty tails have e_j<=L-1. Since
-t+sum_i 1/B_i<=0, the claimed bound follows:

    mu <= (p*q/L) * [ C*(L*(K+1)-2)+2 ].

The algebra and quantifiers are sound. The source formula, the six-pattern
bound on c, the actual quotient/collar identification, and the same-prime
cap equation are not independently proved here; they remain the first
external applicability boundary. This is a bounded-loss termination result,
not a proof that a uniform K exists, not an exclusion of bounded records, and
not a universal T123 or JC2 conclusion.

## D. Fixed-branch growing-loss control

**VERDICT: PASS WITH SCOPE.**

The local countercontrol is valid for every H>=2, subject only to the stated
classical polynomial-existence input. For odd b>=3, the weighted bicolored
tree with 2k black vertices of degree b, bk white vertices of degree 2, and
k*(b-2)+1 weight-one faces has total weight 2bk; the standard tree-to-Belyi
correspondence gives squarefree coprime p,q of degrees 2k,bk with
deg(p^b-q^2)=k*(b-2)+1. The cited PZ theorem was independently checked at
theorem level: its tree criterion is p+q<=n+1, which holds here.

The Wronskian identity

    b*p'*(p^b-q^2)-p*(p^b-q^2)'=q*(2*p*q'-b*p'*q)

forces W=2*p*q'-b*p'*q to be a nonzero constant. Homogenization gives a
finite map with Jacobian k*W*s^(M+N-2). The polynomial-part lift is valid:
the formal identity for p^(D/M) makes J(P,E_D) have degree at most M-2 in
the Laurent variable, so its homogenization is divisible by s^D; along each
P=0 line the old Q0 term has order N<D. Thus the perturbation preserves
local degree and the critical-axis index.

For b=7,k=2H,D=19H, the quotient by scalar mu_H is the actual
1/H(1,1) quotient, the descended local degree is 56H, the normal index is
18H-1, and the branch is exactly (z^4,z^14+lambda*z^19) with normalized
degree one. The generic inverse-line length is (4H-1)^2, so kappa=16H-7,
the retained defect is 38H+1, and A=1,L=18 satisfies eA=HL-1. The
one-curve resolution of 1/H(1,1) has determinant H and complementary minor
one. The specialization lambda=0 correctly changes the normalized degree to
two; no stale degree is used.

The numerical (7,11) delta comparison and the explicit number-field seed are
consistent controls, not global curve/source constructions. The fixed branch
family does not provide a complete target divisor, its exterior action, a
Keller plane source, or a source-end gluing. It therefore refutes only the
proposed local-plus-scalar uniform-loss shortcut and leaves the growing-loss
source regime open.

## Final audit disposition

**FIRST BAD BRIDGE:** none in the local CP/BT algebra or in the finite-germ
growing-loss construction. The first unsupported bridge is external source
applicability: producing the actual same-normalization cyclic pair, collar and
cap equation and the whole-Seifert source relation for every global Keller
source, followed by controlling the genuinely growing-kappa regime.

**CONDITIONAL SUFFIX THAT SURVIVES:** CP, the nodal corollary, and BT survive
exactly at the stated hypotheses; the fixed-branch construction survives as a
local/non-Keller countercontrol.

**UNNECESSARY DEPENDENCIES:** no one-Puiseux-pair, Puiseux-depth, or special
polynomial-family membership assumption is needed by CP or B. The PZ import is
needed only for the all-index D construction, not for CP/BT.

**NON-CLAIMS:** no uniform polar-loss bound, no bounded-record exclusion, no
source/cap applicability promotion, no universal T123 contradiction, and no
JC2/inverse-identity proof.

**REOPENING CONDITION:** review the actual quotient/collar/cap adapter and
source Euler relation at a fixed source scope; then attack the growing-kappa
regime using the complete source action/gluing data rather than target branch
complexity alone.
