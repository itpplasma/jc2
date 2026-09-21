# Independent Luna proof audit: E6 B5 peripheral generation

VERDICT: PASS (scoped to exact B5 word algebra and the stated centralizer
import; the geometric peripheral identification remains conditional).

REVIEWED SCOPE:

I audited the seven displayed words in B5, the extraction of a conjugated
standard centralizer generating set, and the use of the Fenn--Rolfsen--Zhu
(FRZ) centralizer theorem recorded in C/71.  I did not audit the radial
homotopy, source path framing, or identification of these words with actual
smooth-curve peripheral loops.

FROZEN INPUTS:

* Astra packet /tmp/astra-e6-peripheral-generation.md:
  SHA-256 b26ee84ffe11f03af763ba524104d0b2aa7867c215e3c4534d89595459c7170f.
* Sol word list /tmp/sol-e6-peripheral.md:
  SHA-256 2ac84ce586995f5fdd799c734569ec59f0338abdefd05f74208de3cc080084d3.
* Exact Sage checker:
  SHA-256 d4109b13fdcba721bcc8c0bb2d79dace1d29843d0fdb3225d34a803b32c1bbb6.
* Eight-step free-word checker:
  SHA-256 a5817baf6e25c447e2ee04a0809350af1f2d84e83de6c222d69aa4c1c1b0f18c.
* C/71 source commit 62594dfb6e8c3c1d925d6261cf2c13f0112dc7c8;
  C/71 blob SHA-256 8d4bf1e59e43139ba049ead6fff974c8e84245817b0b510565cf33d199c5520c.
* FRZ Section 4 scan supplied with the packet:
  SHA-256 8c6d3d45c7edb1afde3ae0b2272afe95efa19eee8e7eb67946a0566e01af4334.
The separate geometric certificate is deliberately not an input to this
verdict (its hash is 6e37ea5c942c29a72c54a095156479508d10dd2a0594a69a6a04155841da3534).

FIRST BAD BRIDGE: none in the reviewed algebra.

EVIDENCE — WORD EXTRACTION:

Put a=sigma_1, b=sigma_2, c=sigma_3, d=sigma_4.  The six words, transcribed
from the frozen Sol list, are

  L0 = a b c b^-1 a b c b a b^-1 c b
  L1 = d c a d^-1 c d a^-1
  L2 = b^-1 c^-1 b d b^-1 c b
  L3 = a b c b^-1 d b c^-1 b^-1 a^-1
  L4 = a d c a^-1 b a c^-1 d^-1 a^-1
  L5 = a d c b a b a^-1 b^-1 c^-1 d^-1 a^-1.

Define E=b^-1 c^-1 d c b, V=d c^2 d, U=b a^2 b, and
beta=b a c b, K=beta^-1.  Direct Artin reductions give

  L5=a,       L2=E,       L4=E,       c L1=V.

For example b a b a^-1 b^-1=a, [a,c]=[a,d]=1, and [b,d]=1 give
the first two reductions; c d c=d c d then gives c L1=V.

The two relations beta a=c beta and beta c=a beta follow directly:
use a c=c a, then a b a=b a b and b c b=c b c.  Hence

  K a K^-1=c,  K c K^-1=a,  K d K^-1=E.

For the remaining generator, free cancellation gives

  K U K^-1=b^-1 c^-1 a b^2 a c b.

The displayed packet's calculation, checked below, is

  a^-1(K U K^-1)a
    = b a^-1 (b^-1 c^-1 b^2 c b) a b
    = b a^-1 c^2 a b
    = b c^2 b.

The middle equality uses b^-1 c^-1 b^2 c b=c^2, obtained from the
adjacent b,c braid relation.  The independent eight-step Artin-relator
certificate proves E V E^-1=b c^2 b.  Therefore

  K U K^-1 = (a E) V (a E)^-1.                              (1)

No step here uses only a permutation image.  In particular, the packet's
negative control correctly rejects E d E^-1=b c b^-1 despite equal strand
permutations.

EVIDENCE — CENTRALIZER AND SUBGROUP EQUALITY:

FRZ Theorem 4.4, p. 86, is stated for the centralizer C(r,n) of B_r in
B_n.  At r=2,n=5 its listed generators are

  c, d, A3, A4, A5, a,

where the C/71 specialization gives A3=U and the source's adjacent
conjugation relations give A4=c U c^-1 and A5=d A4 d^-1.  Thus, in the
full affine braid group (not modulo its center),

  C_B5(a)=<a,c,d,U>.                                      (2)

C/71 itself prints the n=4 specialization C_B4(a)=<a,c,U>; it also
records the general FRZ C(r,n) theorem and its primary page-86 import.
Equation (2) is the direct n=5 specialization of that same theorem, not an
inference from the n=4 equality.  The scan's theorem header lists the
general generators sigma_(r+1),...,sigma_(n-1), A_(r+1),...,A_n,C.

Since K a K^-1=c, conjugating (2) and using (1) gives

  C_B5(c)
   = <c,a,E,(aE)V(aE)^-1>
   = <c,a,E,V>
   = <c,L1,L2,L5>.                                       (3)

The reverse equality in the middle is valid because a,E already belong to
the subgroup, so V can be recovered from its conjugate and conversely.
Thus the selected words and c contain the full centralizer.  The exact Sage
check and an independent faithful Artin action on F5 both verify that every
Li commutes with c.  Consequently adjoining L0,L3,L4 cannot enlarge the
subgroup in (3), and

  <c,L0,L1,L2,L3,L4,L5>=C_B5(c).

This is genuine infinite-braid equality; no finite quotient or permutation
surjectivity is used.

BOUNDED REPLAY:

Both supplied checkers returned exit 0.  Sage reported all equalities in
(1)--(3), all six commutations, and both mutation controls true; its stdout
SHA-256 was b651c872ec42c943eb6d82a33ad98495fd425cda8f3cb73f0cb9f3469f0a5146.
The free-word checker reported eight Artin-relator steps PASS; stdout
SHA-256 was 786e16c676aa4739f07f6e36317e3d2e4dc6fbc00660259b0f061922e17ecadb.
Both stderr files were empty (empty-file SHA-256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855).

As a separate exact oracle, I evaluated the same words in the Artin
representation B5 -> Aut(F5), with
sigma_i(x_i)=x_i x_(i+1) x_i^-1 and sigma_i(x_(i+1))=x_i.  The defining
Artin relations, all identities above, all six commutations, and the
permutation-equal but braid-unequal negative control all passed.  This is an
independent word-level check, not a permutation-only check.

REPLACEMENT ARGUMENT: none required in the reviewed scope.

CONDITIONAL SUFFIX THAT SURVIVES:

Once the separate Sol path/radial certificate identifies the frozen L0,...,L5
and normal c as actual smooth-curve peripheral loops in one common root
frame, the normal peripheral image is exactly C_B5(c).  Nothing in this
report certifies that geometric identification.

UNNECESSARY DEPENDENCIES:

Permutation generation, finite-index or finite-quotient calculations,
root-presentation marking, positivity, and the unreviewed geometric
certificate are not used for the subgroup equality.  L0,L3,L4 are not
needed for the lower inclusion once c,L1,L2,L5 are present; their exact
commutation with c is needed only for the upper inclusion for the full
seven-word list.

NON-CLAIMS:

No radial nonvanishing, path homotopy, source-to-root marking, literal
complement-group identification, all-degree propagation, or JC2 conclusion
is certified.

REOPENING CONDITION:

Reopen the algebra only if the project refuses the primary FRZ Theorem 4.4
at r=2,n=5 or the page-86 A4/A5 orientation differs from the frozen scan;
then the exact missing replacement is an explicit n=5 centralizer proof.
Otherwise the remaining blocker is geometric, not subgroup generation.
