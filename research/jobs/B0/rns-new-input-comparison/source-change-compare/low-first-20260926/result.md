# Source changes versus complete RNS sign marking

## Claim and scope

For the literal mixed RNS rectangles

`P=x^(ru)y^(rv)+U`, `Q=beta*x^(su)y^(sv)+V`, with `u,v>0`, `1<r<s`,
`gcd(r,s)=1`, and every lower-support term strictly inside its stated
rectangle, no polynomial source automorphism followed by a polynomial target
Keller automorphism lowers `deg P + deg Q`. This remains true when the moves
are interleaved: their compositions combine into one source and one target
automorphism. Thus this proposed degree-reduction route supplies no new
instance on which to test the complete RNS sign consumer.

The degree barrier does not show that the sign consumer is invariant under
arbitrary changes of source coordinates. A source automorphism transports the
actual source divisors and local orders under its isomorphism, but the transformed
pair need not retain the literal RNS rectangles, the named factor/contact
coordinates, or the clean-point hypotheses in the form used by the sign packet.
A lawful transfer must explicitly transport every prime, branch, boundary
stratum, and the functions defining `eta_i` and `H_i` on the same source.

## Evidence and derivation

The archived degree-barrier note 06 states the all-automorphism theorem. Its
source step is elementary: for `Theta=(a,b)` with nonconstant components, put
`h=u deg(a)+v deg(b)`. Every monomial of `U` has substituted degree strictly
below `r h`, and every monomial of `V` strictly below `s h`; the unique top
terms therefore give `deg(P o Theta)=r h`, `deg(Q o Theta)=s h`. For target
Keller `Psi=(A,B)`, the reviewed target positive-face input makes each
`(r,s)`-initial a monomial, so substitution has no cancellation and
`deg(A(P o Theta))=h deg_(r,s)(A)` (likewise for `B`). Since both components
are nonconstant and at least one depends on `T`, their weighted-degree sum is
at least `r+s`. Hence the final degree sum is at least
`(u deg(a)+v deg(b))(r+s) >= (u+v)(r+s)=deg(P)+deg(Q)`.
Any finite interleaving compresses to this form. The proof does not use the
Keller identity for the source pair, so it is a method barrier, not a JC2
obstruction. It depends on the reviewed positive-face theorem for the target
Keller pair.

The complete sign evidence (archived Luna packet 52) gives, at generic-centred
clean points, `Delta_p=ord_p(eta_i)-ord_p(H_i)=e_p/gcd(e_p,I_y)-1`; with
`I_y=1`, this is `e_p-1 >= 0`, and its full generation bound forces some
positive finite ramification contribution. Its boundary-stratum expression
is `ord(R_z)-M ord(Z_0)+(M-2)ord(Z_infty)`, with signs
`-(M-1)e-1`, `e-1`, and `(M-1)e-1` on the three respective strata. Therefore
a transformed-coordinate calculation cannot discard inactive or retained
primes or replace this complete marking by a selected subunion. But packet 52
does not state a source-change invariance theorem for its chart fields, and
the degree-barrier note explicitly says source changes can alter the exposed
rectangles and faces. The degree result and sign result consequently do not
combine into a new sign inequality.

## First gap and nonclaims

First gap: construct an explicit source-coordinate transport for the complete
RNS normalization/contact setup, with every actual prime, branch, infinity
point, and retained/missing label carried, and prove that the `eta_i`, `H_i`,
clean-point condition, and boundary-stratum formula are the pullbacks of the
same objects. Then test the complete finite ramification sum after transport.
No lower-degree representative in the polynomial source/target automorphism
orbit exists under the stated RNS hypotheses, so this adapter cannot be
motivated by the proposed degree descent.

This is not a proof that the full source has no additional relation, not a
proof that the sign consumer is invariant under all coordinate operations,
not an exclusion of positive finite ramification, and not a B0 or JC2 closure.
The result also does not cover rational/finite-cover operations, one-axis leading
forms, or source maps that are not polynomial automorphisms.

**Next distinct falsifier:** exhibit a specific polynomial source automorphism
and an unchanged literal Keller pair for which the complete normalization and
marking are explicitly transported; verify every clean-point and boundary
hypothesis and compute the full `Delta` contributions, including all inactive
and retained primes. A claimed strict degree reduction would directly falsify
the degree formula and must identify which stated rectangle or target-Keller
hypothesis fails.

## Sources

- `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md`, read with `git show f619fb01:...`; reviewed sign packet.
- `research/frontier-parallel-20260920/B0/06-complete-source-target-degree-barrier.md`, read with `git show f619fb01:...`; marked author-proof pending fresh review, with its exact reviewed target positive-face dependency.
- `research/frontier-parallel-20260920/B0/03-transverse-fibers-and-target-descent-barrier.md`, read with `git show f619fb01:...`; notes explicitly distinguish fixed-pair target operations from source changes.
