# The j=5 (4,10) cap excludes every index not divisible by four

23 September 2026. **AUTHOR-PROOF; independent review required.**
Owner: independent R6 cap/companion worker. No authoritative status changed.

## Claim and source

An actual plane Keller source with complete irreducible nonproper divisor,
birational polynomial normalization of degrees (4,10), intrinsic finite
excess I=1, a finite multibranch point, and first odd literal infinity
exponent j=5 cannot have normal index e with 4 not dividing e. In particular
the first two residual indices e=5,6 (mu=10,12) are excluded.

Carrier: R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, and
X=Spec S=Y minus the missing divisor. The reviewed I=1 entrance gives
mu=2e, smooth Y and one missing M=A1 with residue degree one. The actual
source boundary is S3. All retained and missing fillings below are in
this same source. This is not an abstract-cover realization theorem.

Exact dependencies, unchanged from their scoped reviews:

- `research/coord-20260922/bb3-r6b-lemma-w-all-types/review-opus/review.md`,
  sections 1 and 3: I=1 entrance at every (4,10) end, CAP-SI application,
  and already excluded e<=4. Lemma W itself is not used as a reviewed theorem.
- `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md` and
  `review-opus/review.md`: the literal cap and two-pair end with m=2.
- `research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/proof.md`
  and `review-luna-20260922/review.md`: signed cap and cable equations.
- `research/connector-20260923/r6-c25-a17-e5/proof.md`, sections 1--2,
  and `review-luna/review.md`: full source star and integral homology.
- The same directory's `extension.md`, sections 1--2, and
  `review-luna/extension-review.md`: companion bound D_i<=5L_i/3 and
  the ordinary one-boundary even-degree obstruction. Their derivations
  use only the companion T(2,5), not a=17; the new application is proved below.

The author-only C410 cusp ceiling is NOT an input. This proof does not
claim closure of all j=5 indices from its claimed ceiling e<=6.

## Literal j=5 values and cable equation

CAP-SI gives J=C_(2,15)(T(2,5)), since a=20-j=15. Bridge B gives

    c_inf=2(2-1)(5-1)+(15-1)=22,
    B=2*15-c_inf=8,
    pi_*(lambda)=-ell_1-22*m_1, pi_*(m_M)=e*m_1.

Set G=gcd(e,8), N=e/G, A=8/G. The distinguished cable C_* has fibre
degree N and lifted fibre h_*=A*m_M-N*lambda. Each retained boundary
on C_* has degree N. If there are k such boundaries, its degree is
D_*=N(G+k), with 0<=k<=G because total degree is 2e.

After these k retained fillings, let b be its base genus, t>=1 the
outer boundary count and v its inherited order-two cone count. The raw
cable base is an annulus with one order-two cone, of Euler characteristic
-1/2. Its base covering degree is G+k. Adding the k disks yields

    1-2b-t-v/2=-(G+k)/2+k,
    4b+2(t-1)+v=G-k.                         (1)

The missing filling adds a cone of order A. If G=1 or 2, A=8 or 4
is even and >1. The filled piece embeds in S3 with t torus boundaries,
so its first homology is Z^t. The Seifert homology presentation then
forces b=0 and v=0: a second even-order cone would give 2-torsion.
Thus (1) becomes 2(t-1)=G-k.

## All companions, including retained leaves

Cut along every lifted companion/cable torus in the actual filled S3.
The incidence graph is a tree. Each cable component other than C_* has
only retained fillings, which extend its cover to an unbranched cover
of the companion solid torus. It is therefore a solid torus with one
outer boundary, a leaf. Each companion component has exactly one edge
to C_*. Fill all of its pure retained leaves to obtain Q_i, a connected
one-torus-boundary submanifold of S3. There are exactly t such Q_i.

Write L_i for its boundary degree toward C_*, n_i for its companion
fibre degree, r_i for the number of pure retained leaves, q_i=L_i/n_i.
Every such leaf has degree n_i and fills regularly for the companion
fibration, because h_0=10*m_0+ell_0 and its meridian m_0 is trivial.
Therefore

    D_i=n_i(q_i+r_i), sum L_i=N(G+k), sum D_i=2e.       (2)

Homology in S3 forces Q_i to have genus zero and at most one cone of
each order 2 and 5. For a2,a5 in {0,1}, Euler characteristic gives

    1-a2/2-4*a5/5=-3(q_i+r_i)/10+r_i,
    7*r_i=3*q_i+E_i, E_i=10-5*a2-8*a5 in {10,5,2,-3}.

This reconstructs the reviewed companion bound independently of the
changed cable slope: D_i<=5L_i/3. Indeed for q>=6 use E<=10; for
q=1,...,5 the only nonnegative integral records are
(q,r,E)=(1,0,-3),(3,2,5),(4,2,2).

Also, an ordinary connected one-boundary degree-D cover of E(T(2,5))
embedded in S3 must have gcd(D,10)=1. Its raw base Euler characteristic
is -3d/10 for positive base degree d, while the only homology-allowed
one-boundary base values are 1,1/2,1/5,-3/10. Hence d=1 and the fibre
is a full D-cycle. In <x,y | x^2=y^5=h_0>, its square and fifth roots
commute with that full cycle and are powers of it; thus 2 and 5 must
both be invertible modulo D. In particular even D is impossible.

No j=3 peripheral slope or lattice formula is used.

## Exhaustion of G=1,2

If G=1, equation (1) permits only k=1,t=1. Then D_*=2N=2e.
All sheets lie in C_*; the sole companion has no retained leaves,
one boundary and degree 2e. The ordinary even-degree obstruction applies.

If G=2, equation (1) permits (k,t)=(2,1) or (0,2). The former again
has all 2e sheets in C_* and is excluded by the same obstruction.
For (0,2), equation (2) gives sum L_i=2N=e while sum D_i=2e.
The uniform companion bound gives 2e<=5e/3, a contradiction.

Every e not divisible by four has gcd(e,8)=1 or 2. This proves the
claim without a degree cutoff, a subgroup census or a cusp ceiling.
For e=5 specifically (G,N,A)=(1,5,8); for e=6 they are (2,3,4).

## Scope and controls

The new information beyond the closest abstract end/action controls is
the full actual S3 assembly and its integral homology after every leaf
filling; no companion sheets are discarded. The consumer is the R6(b)
j=5 residual. The first meaningful checkpoint is the above signed B=8
calculation; it makes e=5 a G=1 case rather than the j=3 G=5 case.

Indices divisible by four are not addressed here. The independently
reviewed all-level theorem already excludes e<=4, but C410 remains
AUTHOR-PROOF and cannot supply e<=6 unconditionally. The three-dimensional
control in docs/control-normalization.md has a five-dimensional source
boundary; it does not supply these embedded 3-manifolds in S3 or the
homology restrictions. No dimension-free Keller implication is asserted.
No I>=2, reducible support, other degree profile, or unrestricted JC2
conclusion follows. Fresh review must check the source application and
the transfer of companion lemmas from a=17 to a=15.
