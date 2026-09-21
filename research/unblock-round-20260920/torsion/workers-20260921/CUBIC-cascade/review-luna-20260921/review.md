# Independent audit: CUBIC-cascade Theorems 1/1' and 2

Date: 21 September 2026.  Clean-room review frozen at the requested base
e4b3cdcdaf1229d3bd0cbc51dff78f2cf73da9c9.  The checkout advanced while this
review was being written; that later movement is not part of the reviewed
candidate.  Only this review directory was written.  No author file, PLAN,
proof graph, route ledger, commit, or promotion was changed by this review.

## Verdict

VERDICT: REPAIR (scoped).

Theorem 1 (3 not dividing N) and the all-N Theorem 1' descent pass at their
constant-leading depressed-cubic scope.  The literal source handoff to the
reviewed Theorem RL also passes.  Theorem 2's mechanism is mathematically
sound, but its arbitrary-d proof is only a one-sentence author sketch and
does not state the integer weights, coefficient induction, or edge cases.
The exact replacement is given below; this review does not promote that
replacement as an already integrated theorem.

FIRST BAD BRIDGE: 02-result.md section 2.6, specifically the sentence
"degree bound ... lcm-scaled d!·w-type integer weights, Lemma A ... and
2.4-2.5 with 3 replaced by d" implies Theorem 2 for every coprime (d,N).
This is unsupported in the packet, not refuted.  The cubic proof before it
has no unsupported load-bearing bridge.

## Freeze

The relevant-input worktree patch against the requested base has SHA-256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 (empty).

| input | Git blob | SHA-256 |
|---|---|---|
| CUBIC README.md | 93ba81ac7892d41ab5ad88e9bc2f3397fbbbb7e6 | 6fb055ae389be77ba0e0e9937851019317a378801995eafb55f89f0caf3b5e51 |
| CUBIC 01-target-and-bridge.md | 1d744e611cef96a48abefe7ddafa25e820dc4777 | 92a68ee42c4ad5f72b2ed007a6d393e9621ae0d2484fea557752171b84f773e9 |
| CUBIC 02-result.md | 25efb2ff5379d94eefa3e48c796a5313733104ae | 67c788ae576bc0504796b56d7d1819f11566bf118dbdf9b893bc240cb450fd20 |
| CUBIC receipt.txt | 45d863e7044d01ff8642985a63a9b81a3f2f0d1a | 92fa1a142bbbae9116f9b937b201d7e772ae5499667fe0851196f3e621d418c9 |
| Theorem 34 author proof | 1b78124c35ad3f9df567e3b6a451770f36c10e2a | 3e62076c4c846cb746bf2eb8b9d55d347b3d6c33eb61f506faa364721384bcc5 |
| Theorem 34 follow-up review | 3de6d99001dafd957b8781625924398154cbf6b2 | 1feeaaab0ec0ccfe28f631431fb56d90b0ba7fb46392c9b260623b520cbfa62c |
| CI/RL source | 8440220cc91ab131ff88349acad814d18cb38f63 | 486e04b83cd47c35c6952b87411b2bab36ada16822a9639a71647d2a7de78049 |
| CI/WH source | 9e8d974208fc12e9c7e97d4646c83b592f9309f2 | 2fa3fd7dc4c56900544e9587953c2812a5a829c15daf4896af9b18d54b7c5df2 |
| CI legal-descent source | c0854fe291e3710bd4e21c18f75c244a92740d30 | 9fb685a5644f8252d0624e1028182dafbd3da775304e00b5e6bb2ace5f817027 |
| reviewed CI/RL audit | a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d | 84b2e156d0dd546e9f007d8efe5d76089971a83086fa2f97a99b283a45e38e19 |

Reviewed Theorem 1 statement: for N >= 1, 3 not dividing N,
A = Z^3 + f(u)Z + g(u), B = Z^N + sum b_k(u)Z^k, and
J(A,B)=rho(u) in C[u] nonzero, u is integral over C[A,B].
Theorem 1' adds legal descent for 3 dividing N.  Theorem 2 is the claimed
coprime (d,N) extension with one monic depressed component.  RL is consumed
only at its literal retained-substitution scope.

## Reconstruction of Theorem 1

For A=Z^3+fZ+g and B=sum b_k Z^k, direct coefficient comparison gives

    [Z^m]J = 3 b_(m-2)' + f b_m' - m f' b_m - (m+1)g'b_(m+1).

Thus [Z^(N+2)]J=3b_N', so the leading coefficient of B is constant and may
be scaled to one.  If f and g were both constant, J=(3Z^2+f)B_u could be
Z-free only when J=0.  Hence
w=max(deg(f)/2,deg(g)/3)>0.

The rows N+1 and N give b_(N-1)'=0 and b_(N-2)'=(N/3)f'.  Descending,
the right side of the row for b_(m-2)' has degree at most
(N-m+2)w-1 once the two higher coefficient bounds are known.  Integration
gives deg b_k <= (N-k)w.  For N=1,2 the negative-index rows are constraints;
the bounds for existing coefficients still hold.

Set W=6w=max(3 deg f,2 deg g), wt(Z)=W, wt(u)=6.  The top forms
A0 and B0 have weights 3W and NW, are monic in Z, and A0 is not Z^3.
If J(A0,B0)=0, the weighted Euler derivation gives

    B0^3 = c A0^N.

Since 3 does not divide N, UFD factor multiplicities force A0=c'H^3.
Monicity gives H=Z+h(u) after a constant scaling, and the zero Z^2
coefficient forces h=0, contradicting A0 != Z^3.  Therefore
J(A0,B0) != 0.  The exact controls
(Z^2+u^2)^2,(Z^2+u^2)^3 and (Z+u)^3,(Z+u)^5 confirm respectively that
coprimality and depression are load-bearing.

The top component of J(A,B) is J(A0,B0), of weight (N+2)W-6.  Since
J(A,B)=rho(u), it is rho_top u^r.  A common zero of A0,B0 at u != 0
would generate a weighted orbit of common zeros; its radial tangent would
make the two gradients dependent, contradicting the nonzero top Jacobian.
Consequently Res_Z(A0,B0) is a nonzero one-variable homogeneous polynomial,
so it equals rho_res u^(NW/2), with rho_res nonzero.  If NW/2 were not an
integer, this instead proves that no pair with those proposed weights exists.

Give X,Y weights 3W,NW.  Isobaricity of the resultant shows that the only
term of u-degree NW/2 in Res_Z(A-X,B-Y) is rho_res u^(NW/2), independent of
X,Y; every other term has smaller u-degree.  Substitution X=A,Y=B gives a
common root Z, hence a monic equation for u over C[A,B].  This is a complete
proof of Theorem 1 and uses no finite cascade table.

## Theorem 1' and the all-N quantifier

For N=3m, Fact 0 gives a constant lambda and the actual target shear
B' = B-lambda A^m.  It lowers the Z-degree, preserves J, and preserves
C[A,B].  A terminal Z-degree-zero B' would give J=A_Z(B')_u; Z-freeness
forces (B')_u=0, contradicting J nonzero.  Iteration reaches a positive
degree not divisible by 3, where Theorem 1 applies, and ring equality
transfers integrality back.  The explicit controls B=A^2+Z and B=A^3+Z
with A=Z^3+2Z+u^3+u give J=-(3u^2+1) and replay N=6,9.

## Exact repair for Theorem 2

Let A=Z^d+sum_{i<d}a_i(u)Z^i with a_(d-1)=0.  Let
w=max(deg(a_i)/(d-i)) over nonzero coefficients.  Choose an integer D
with Dw integral (D=d! suffices), put wt(u)=D and wt(Z)=W=Dw.

With b_k=0 outside 0<=k<=N, direct comparison gives

    c_m = d b_(m-d+1)'
          + sum_{i<d} i a_i b_(m-i+1)'
          - sum_{i<d}(m-i+1)a_i'b_(m-i+1).

Starting with b_N'=0 and descending, set j=m-d+1.  Each term used to solve
for b_j' has degree at most (N-j)w-1, since

    deg(a_i)+deg(b_(j+d-i))'
      <= (d-i)w+(N-j-d+i)w-1.

The terms containing a_i' satisfy the same bound.  Integration gives
deg b_j <= (N-j)w.  Thus A0,B0 are weighted homogeneous of weights dW,NW,
with A0 != Z^d.  If their Jacobian vanished, Euler plus UFD gives
B0^d=cA0^N.  Coprimality of d,N forces A0=cH^d; monicity and the zero
Z^(d-1) coefficient force H=Z, contradiction.  The radial common-zero,
one-variable resultant, and isobaric resultant arguments then repeat with
3 replaced by d and prove integrality.  The d=1 case is the direct
low-degree equation.

This is an exact replacement for the packet's compressed sentence.  It
repairs the author-level Theorem 2 mechanism, but the packet supplied only
(4,5) controls, so the general extension remains CONDITIONAL/REPAIR pending
its own review or explicit integration.

## RL handoff, residuals, and non-claims

The repaired Theorem 34 follow-up review passes the gamma-constant row and
the inverse triangular transfer.  The same transfer applies here: depression
fixes u, and applying its inverse to the monic equation returns coefficients
to the literal pullback ring.  For
theta(c,u)=(u^(-q0),u^n(c-beta(u^(-1)))), theta(C[x,y]) is normal and its
fraction field contains u^q0=theta(1/x).  Integrality of u would put u^q0
in that normal image and hence put 1/x in C[x,y], impossible.  This is a
literal source adapter, not universal chart coverage.

The audit preserves gcd(d,N)>=2 with neither degree dividing the other:
top faces can be common powers and have zero top Jacobian, so a next-face
argument is missing.  It also preserves nonconstant-leading
a=alpha h^(d/g), b=beta h^(N/g): hZ is only a rational coordinate change.
The exact control T=uZ gives leading coefficients u^3,u^4 and J=24u^6,
outside the monic theorem.  The finite cascade tables and N<=14 replays are
controls, not a universal proof.

## Prior-art boundary

The resultant-to-integrality implication is classical territory and must not
be claimed novel without exact comparison.  Abhyankar's Jacobian notes, §7,
display Res_y(f+p,g+q,y) and state that a constant leading coefficient makes
x integral over k[f,g]:
https://www.math.purdue.edu/~ttm/jacobian.pdf

Campbell--van den Essen, Jacobian pairs, D-resultants, and automorphisms of
the plane, J. Pure Appl. Algebra 104 (1995), DOI
https://doi.org/10.1016/0022-4049(95)00116-E, and Abhyankar--Assi,
Jacobian pairs, arXiv:math/0209159, are directly relevant monic/resultant
prior art.  Abhyankar--Moh/Moh approximate-root/Newton-polygon literature is
the closest comparison for the perfect-power face and gcd boundary.  The
exact weighted initial-form packaging may be a scoped synthesis, but novelty
is UNRESOLVED; no publication claim is made.

## Independent evidence

Clean-room oracle:
python3 .../CUBIC-cascade/review-luna-20260921/independent_oracle.py
PASS: clean-room CUBIC-cascade exact oracle
assertion_groups=8
SHA-256:
09ad3c93cb252aca14af561d929eb2376e9997266e43c1563d5ff1340f2505d4

It checks Fact 0 for d=3,4; two cubic Jacobian/resultant members; degree
bounds; Lemma A mutations; a (4,5) coprime member; N=6,9 descent; a
nonconstant-leading residual; and the q0=2 source-ring boundary. These are
behavioral controls, not a bounded-table promotion.

## Required summary

REVIEWED SCOPE: Theorem 1/1' PASS; RL handoff PASS at literal scope; Theorem 2
REPAIR with explicit general-d replacement.
CONDITIONAL SUFFIX: cubic all-N integrality and its literal source
contradiction survive.
REOPENING CONDITION: independently review the explicit general-d repair and
compare its weighted-resultant mechanism with the cited prior art.
