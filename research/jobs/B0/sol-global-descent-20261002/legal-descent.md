# Polynomial-composition descent: exact auxiliary-elimination obstruction

Author evidence, 2 October 2026. Not promoted; fresh independent review required.
Consumer: B0 global descent. This is a scoped no-go, not a source exclusion.

## Quantified source and claimed gain

Let F=(P,Q):A2_C -> A2_C be any actual polynomial Keller pair with
J(P,Q)=kappa != 0. Set S=C[x,y], R=C[P,Q], L=C(x,y),
K=C(P,Q), and mu=[L:K]. In the assigned source class, P,Q have literal
strict rectangles with northeast corners (ru,rv),(su,sv), u,v>0,
1<r<s and gcd(r,s)=1; g=gcd(u,v)>=3. Nothing below restricts the
Hamiltonian primitive exponent N, any auxiliary q, or the lower coefficients.
Indeed the auxiliary no-go does not require the rectangles or g.

Before: seek a legal strictly decreasing transformation and terminal theorem
for every such noninverse source, retaining all four original inverse identities.
After: polynomial composition cannot decrease mu; the proposed r-th-power
cancellation multiplies mu by r and permanently leaves the Keller class.
This removes that auxiliary cancellation as a terminating plane-pair descent,
but supplies NO NEW SOURCE EXCLUSION and no decrease of g or another measure.

## 1. Generic degree cannot decrease under polynomial composition

For any dominant polynomial source map sigma and dominant polynomial target
map tau, write delta=deg_generic(sigma), d=deg_generic(tau), and
F'=tau o F o sigma. Then

    deg_generic(F') = delta * mu * d >= mu.

Proof: each map induces an injective homomorphism of rational function fields.
The nested pullback fields give a tower; the intermediate degrees are delta,
mu and d, because the pullback embeddings identify the corresponding fields.
The degree formula for finite extensions multiplies these three integers.
Dominance of an equal-dimensional finite-type plane map makes its field
extension finite. If one map is nondominant, its composite is nondominant and
cannot be a terminal automorphism. Finite interleavings of source and target
composition collapse to one sigma and one tau, so the same formula applies.

Thus mu is a positive integer but has the wrong direction for the proposed
polynomial-composition descent. Automorphisms preserve it; nonbirational
polynomial maps increase it. This does not rule out descent in another rank.

## 2. Exact field and Jacobian accounting for the auxiliary cancellation

Put U=Q^r-beta^r P^s, beta != 0, and F_U=(P,U). Since P,Q are algebraically
independent, R_U=C[P,U] is a polynomial ring and K_U=C(P,U). Exactly

    [K:K_U]=r,  [L:K_U]=r*mu,
    J(P,U)=r*kappa*Q^(r-1).

The field-degree statement follows from Eisenstein for
Z^r-(U+beta^r P^s) over C(P)[U], at its prime U+beta^r P^s.
It is irreducible over C(P,U), and Q is its root. In particular a rational
function of P,U cannot recover Q. No degree cutoff or generic-branch choice
removes the factor r.

The Jacobian formula is the exact chain rule. Q is nonconstant; since r>1,
this Jacobian is nonzero and nonconstant. Even if the total degree of U drops,
F_U is outside the Keller source class and its field degree increases.

## 3. The nonconstant Jacobian factor persists

Let H be any dominant polynomial plane map whose Jacobian is nonzero and
nonconstant. For dominant polynomial sigma,tau,

    J(tau o H o sigma)
      = (Jtau)(H(sigma)) * (JH)(sigma) * Jsigma.

If either other factor vanishes identically, the new Jacobian is zero and
later polynomial compositions cannot make it nonzero. Otherwise the middle
factor is nonconstant: substitution by dominant sigma is injective, so it
cannot send a nonconstant polynomial to a constant. A product of nonzero
polynomials containing a nonunit is a nonunit. Thus the new Jacobian remains
nonconstant. Induction proves the same for every finite sequence.

Consequently no finite chain of polynomial source and target substitutions
starting at F_U reaches a Keller pair or polynomial automorphism. This
obstruction is independent of any proposed well-founded numerical measure.
Rational operations may divide the displayed factor, but then polynomial
regularity and the original inverse decoder are additional obligations.

## 4. What auxiliary generators do, and the polynomial decoder gate

Keeping the three generators (P,Q,U) does preserve R, but only by retaining Q;
the defining relation U=Q^r-beta^r P^s eliminates U trivially. Deleting Q
changes the ring and field as in section 2. A formal or algebraic r-th root
over K_U is not a polynomial decoder in the original ring.

More generally, let A,B in C[P,Q] be algebraically independent. If P,Q are
polynomials in A,B, then C[A,B]=C[P,Q]. Write A=a(P,Q), B=b(P,Q) and
P=p(A,B), Q=q(A,B). Algebraic independence first gives
(p,q) o (a,b)=id as polynomial maps in two abstract variables; dominance of
(a,b) then gives the other composition identity. Therefore (a,b) is a
polynomial target automorphism. Such a decoder returns to the existing
source/target automorphism barrier rather than providing a new auxiliary move.

There is a weaker valid terminal implication: if A,B in R themselves generate
S, then R=S. This implication needs no decoder of P,Q, since S=C[A,B] subset R
subset S. For (P,U) it cannot occur: it would force K_U=K=L, contradicting
[K:K_U]=r>1. Thus terminal invertibility of this replacement is not a hidden
way around the failed generator reconstruction.

For ordinary legal automorphism changes F'=tau o F o sigma, a proved terminal
inverse G' transfers as G=sigma o G' o tau. The two composition identities
imply all four original polynomial identities, with target variables a,b:

    G1(P,Q)=x, G2(P,Q)=y,
    P(G1(a,b),G2(a,b))=a, Q(G1(a,b),G2(a,b))=b.

No terminal inverse or decrease needed to invoke this transfer is proved here.

## 5. Precise first failed bridge and surviving suffix

The first failed bridge for (P,U) is: a leading cancellation is claimed to be
a new lower-rank Keller plane source. The exact determinant and field degree
refute that bridge. Introducing an auxiliary algebraic extension instead must
produce a polynomial source adapter/decoder, not just a chosen root.

The conditional suffix survives: legal directed strict decrease into a proved
terminal source class implies termination; an inverse in a terminal pair then
transfers under proved automorphisms as above. The producer of a lower-rank
legal source and the terminal-class theorem remain open.

The previously recorded total-degree barrier is not reproved or promoted:
research/jobs/B0/rns-new-input-comparison/source-change-compare/low-first-20260926/result.md
has an explicit positive-face dependency requiring its own audit. None of
sections 1-4 uses that dependency or the primitive-H N=1/q>=2 packet.

Residual: an actual joint-source theorem excluding the minimal residual class,
or a transformation outside the ruled-out polynomial-composition mechanism
with a proved common well-founded rank, all q,N retained, and an original-ring
polynomial decoder. A birational or finite-cover simplification without that
decoder is insufficient. This does not exhaust auxiliary elimination as a whole.

Falsifier: a claimed polynomial chain after F_U must exhibit exact maps whose
composition Jacobian is a nonzero constant; the chain rule then identifies
which dominance or polynomiality premise was dropped. A claimed rational
recovery Q=h(P,U) contradicts the Eisenstein degree r and must identify the
field enlargement. Inverse shear cycles do not refute a genuinely directed
rank; they are not used as evidence here.

## Frozen inputs

The snapshot below records the exact base, full tracked worktree patch before
this candidate, and all files read. Unrelated edits were preserved. The
primitive-H file is frozen as read context only; it supplies no hypothesis.

```json
{
  "base": "d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa",
  "captured_utc": "2026-10-02T15:38:53.239104+00:00",
  "patch_path": "/tmp/jc2-legal-descent-freeze-rk78nxo7/tracked-worktree.patch",
  "tracked_worktree_patch_sha256": "fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825",
  "input_sha256": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "e06e96f35cf299c36e953818644a4273e25923c15162a2c4f2cdc2fa9e6f253a",
    "research/coord-20260926/proof-paths/b0-path.md": "ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae",
    "research/coord-20260926/proof-paths/supporting-paths.md": "db038b6607c8a1cd797efb1f461e60e923b8cb82401318243297dd26c407f1f9",
    "research/jobs/B0/rns-new-input-comparison/source-change-compare/low-first-20260926/result.md": "89054b9aaf365eeca983195a8aafbf0466d51ec702e9a1cabc3abd944bcbbc3b",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/primitive-h-all-g-20261002/result.md": "2c84c5e115143201187d00f87aa1aa4b09e4b49802a49fc23093ff7fbdbdab61",
    "/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-sol-parallel-20261002-py_32scx/instructions.md": "7fd2ffa6b72b95c849ff87618f99bf708b1cc0c39b030e4ba625cbf54955aeb3"
  }
}
```
