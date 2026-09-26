# Independent review: exact transport to G14 and R4

25 September 2026. **VERDICT: PASS WITH SCOPE** (INDEPENDENT-PASS-WITH-SCOPE).

## Reviewed scope

I audited whether the frozen distinct-image split-chart carrier admits the
same full source, support, and actual-prime markings required by the registered
G14 singleton (4,5) sector or the R4 mu=11, r=5 carrier. The candidate is
correct that neither recipient is an exact same-source carrier for this
split-chart result. This is only a scope non-overlap result; it does not
exclude or refute G14 or R4.

The candidate and all 21 input hashes in its freeze-20260925.json match the
frozen content. The checkout HEAD is the stated base
d8e6952f4591741faedeaf6854de2a6246be9545; the candidate digest and
no-index patch digest also match. I added the underlying split-image,
third-component, and retained-prime proofs/reviews to the companion
review-freeze.json, because these are decisive for reconstructing the full
support count and m=9 marks.

## Reconstructed source contracts

### Distinct-image split-chart carrier

The carrier is one actual Keller pair in unchanged source coordinates and
ordered target frame (P,Q), with its full finite normalizer and all missing
primes retained. Its literal chart is
t=xy, x=(1+ts)t^-2, y=t^3(1+ts)^-1; the exact pole orders are (2,3),
the leading P coefficient is s^2(s-1)^2, and every active image component
has P-projection degree at least two in the same frame.

The split-face result supplies two distinct actual missing primes
M_0,M_1, each with (e,f)=(3,1) and image-normalization coordinate degrees
(n_P,n_Q)=(2,3). These are different data: (2,3) is not the prime tuple
(e,f). In the distinct-image branch, Gamma_0 and Gamma_1 are distinct
actual image components. The independently reviewed actual-adapter result
excludes complete active support consisting only of those two shared-end
cubics. Thus the full actual support contains at least one further distinct
active component Gamma_3; it has at least three components, not exactly
three, and all other components and primes remain in the carrier. The
number m=7 or m=9 is the projective contact order of Gamma_0 and Gamma_1
at their common infinity point, not a support count or a prime index.

For the m=9 marking only, each selected marked simple-root point on
Gamma_3 lies on a unique actual retained prime B_i. The reviewed local
data are generic coefficient epsilon=1, intersection with M_i equal to
one, pointwise residue-map ramification e_b=3, and global residue degree
delta_B>=3; B_0 and B_1 may coincide. The roots are points on a
normalization; B_i are the actual retained primes containing them.
Neither B_i nor the pointwise index e_b can be renamed as one of the
missing primes M_i.

### G14

The registered graph scope is the complete actual singleton (4,5) source
sector. Its full nonproper image support is one component D, with
normalization nu:C_t -> D and coordinate degrees (4,5) in the ordered
frame. The complete-boundary carrier retains all missing primes over D, and
the discriminant identity ranges over every height-one prime above D. The three
marks are simple critical parameters of p=P|D^nu: one maps to the isolated
A4 point and two are smooth projection folds whose equal-value relation is
the conditional consumer's target. These critical parameters and their
critical values are not actual normalizer primes. The source-critical-value
packet does not prove actual-source admission of this profile; its
source/Jacobian identities leave the marked-value bridge open. The separate
profile consumer also does not admit an arbitrary source to this profile.

### R4, mu=11, r=5

The source-coverage packet retains the same original pair (with the stated
output swap), the complete support D union D', and exactly two missing
normalizer primes: E over the cusp component has (e,f)=(3,2), and E' over
D' has (e,f)=(2,1). The cusp normalization has deg(u)=2, while
D'^nu has deg(u)=5. The source proof separately records finite omitted
points of degrees four and five over C(u); those are not the prime indices
e or residue degrees f.

Its k=4 rational or k=2 elliptic marks are polar sections in the
compactified mate family. They are curve-section marks, not actual finite
normalizer primes and not the retained primes B_i through the m=9 root
points. E,E', by contrast,
are the actual missing primes. The R4 review leaves both source branches
unexcluded and unrealized.

## Transport check

The support count alone blocks full-carrier transport: the split-chart
contract requires at least three distinct actual image components, while
registered G14 requires one and this R4 carrier has exactly two. Dropping a
split-chart component would discard part of the same full source and its
actual-prime data, so it would not be the claimed same-source transport.

There is a second independent obstruction to the obvious prime matching for
R4. Both split-chart marked missing primes have (e,f)=(3,1); R4's two
missing primes have (3,2) and (2,1). No bijection preserves both
invariants. The retained B_i cannot fill that role: their generic
coefficient is one and their local index three is
pointwise ramification of a retained residue map, not the generic missing
prime index. G14's critical parameters and R4's polar sections likewise do
not become source-prime labels under the frozen contracts. No
mark-preserving adapter is supplied.

The candidate's phrase “no reviewed map sends” the G14 critical marks to the
Gamma_3 roots is valid as a statement about the reviewed evidence. It does
not prove that every conceivable map between abstract point sets is
impossible. No such stronger claim is needed: the complete-support mismatch
already rules out the requested carrier transport.

## Verdict boundary

There is no unsupported bridge in the candidate's scoped non-overlap
conclusion. The first obstruction is the incompatible complete support count;
the R4 (e,f) comparison and the distinct kinds of marks confirm that the
actual labels cannot be silently reassigned. The candidate properly stops
short of treating non-overlap as an exclusion of either recipient.

This review does not cover broader selected-component applications of the
conditional G14 consumer, other R4 profiles, the full row-8c sector, any
actual-source existence question, or unrestricted JC2. A component-only
question that permits discarding other support would be a different scope
and would need its own exact adapter.

**NON-CLAIMS:** no actual Keller source or counterexample; no G14 fold
relation or profile admission; no R4 exclusion; no central-fibre closure;
no full row-8c exclusion and no unrestricted JC2 conclusion.
