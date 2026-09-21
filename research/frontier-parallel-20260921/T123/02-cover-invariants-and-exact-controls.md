# Lifted Seifert residues and strict controls for the new T3 obstruction

21 September 2026. AUTHOR-PROOF plus exact synthetic controls; fresh
independent review pending. Companion to 01-seifert-embedding-obstruction.md.
Source refresh before writing: jc2@3409b34790dde0ab968cf53e4c7508ab7b5d33dc.
Changes since the first checkpoint concerned parallel E6/geometry files;
C/65, torsion/11, and this lane's inputs were unchanged.

## 1. Recovering intrinsic beta, without a missing-filling longitude

Let E be a genuinely marked orientable Seifert exterior with oriented
regular fibre h and an exceptional generator x satisfying

    x^p h^beta=1, gcd(p,beta)=1.

A connected finite cover corresponds to a transitive permutation action.
Centrality of h implies that its cycles all have the same length N. On the
set of h-orbits the induced x-action has cycles of length l dividing p.
For a representative sheet w above one such cycle, write

    x^l(w)=h^k(w),  0<=k<N.

Then the lifted exceptional data are

    alpha'=p/l,
    beta'=(beta+k*alpha')/N.                              (1)

Proof: x^l h^(-k) fixes w and is the lifted cone loop; h^N is the lifted
regular fibre. Therefore

    (x^l h^(-k))^(p/l)=h^(-beta-k*p/l)=(h^N)^(-beta').

The numerator in (1) is divisible by N because x^p=h^(-beta) holds on w.
Changing k by N changes beta' by alpha'. A genuine unbranched cover gives
primitive pairs; the checker verifies this rather than suppressing a bad
input. If alpha'=1 the fibre is ordinary and is omitted from the cone list.

In particular

    N*beta'=beta (mod alpha'),  gcd(N,alpha')=1.            (2)

The gcd conclusion follows from (2) and gcd(beta,alpha')=1. Thus beta'
modulo alpha' can also be obtained using a modular inverse, providing a
second arithmetic check of the direct orbit-shift construction.

With two remaining cones of orders A,B, coming from target coefficients
beta_i,beta_j respectively, Theorem S's condition becomes

    N = +(B*beta_i+A*beta_j) or
    N = -(B*beta_i+A*beta_j)                    (mod A*B). (3)

This follows by multiplying the lifted congruence by N, which is a unit
modulo A*B. This is an intrinsic finite-cover test. The actual source's
missing attachment slopes have not been supplied or inferred.

CAUTION: core words satisfying u^p=v^q do not by themselves specify the
oriented cone-section generators. Their beta signs/exponents must come
from the actual Seifert peripheral presentation. Using (-1,-1) for both
cone coefficients without checking that presentation can turn a genuine
torus-knot exterior into the wrong marked Seifert manifold.

## 2. Degree 10: a strict control with trivial fibre monodromy

Take the exterior of the (3,8) torus knot, in the following genuine
Seifert convention:

    x^3=h, y^8=h^(-3), h central,
    exceptional pairs (3,-1),(8,3), boundary d=(xy)^(-1).

Its residue is 8*(-1)+3*3=1, so the target exterior embeds in S^3.
For example, if u^3=v^8=h is the usual torus-knot presentation, take
x=u and y=v^(-3). The boundary meridian is (xy)^(-1); the Bezout relation
8-9=-1 gives the required primitive peripheral marking.

Permutations below list images of 0,...,9, with left composition:

    x=(1,2,0,4,5,3,7,8,6,9)
    y=(9,2,3,5,1,7,8,6,4,0)
    h=identity.

They define a connected degree-10 cover: x has cycle type 3^3 1, y has
cycle type 8 2, the action is transitive, and all displayed relations hold.
The product xy has six cycles,

    (0 9 1), (2 4), (3), (5 8), (6), (7).

Consequently the base has genus zero and six boundary circles. The cover
has three meridian-fixed sheets. Formula (1) gives exactly the two
exceptional pairs

    (3,-1), (4,3).

The old capped-base quotient is trivial: the two cone orders are coprime.
The new residue is

    4*(-1)+3*3=5 (mod 12),

not +/-1. By Theorem S this covered exterior cannot embed in S^3, whatever
manifolds/slopes one proposes to attach to its boundary. This control has
N=1, so the new residue is not just detecting a nontrivial regular-fibre
monodromy. It is also not just detecting absence of meridian-fixed sheets.

This is a certified topological cover, NOT a Keller source and not a claim
that it passes T1, T2, C3P, or the other source conditions. It demonstrates
strict additional discrimination beyond the former slope-free cone test.

## 3. An infinite degree-13N family with fixed meridian sheets

Use the target (3,4) torus-knot exterior with pairs (3,-1),(4,1). On 13
base sheets take the permutations

    a=(1,2,0,4,5,3,7,8,6,10,11,9,12),
    b=(2,6,3,12,4,1,11,10,7,8,9,5,0).

They have types 3^4 1 and 4^3 1 and generate a transitive action. The
product has cycles

    (0), (1 7 11 3 12), (2 4 5), (6 9), (8), (10).

Let N>=1 be coprime to 12, and use sheets (j,v) with 0<=j<13 and v in Z/N.
Put h(j,v)=(j,v+1). Define

    x(j,v)=(a(j),v+r_x(j)),
    y(j,v)=(b(j),v+r_y(j)).

All unspecified rotations are zero. Set

    r_x(0)=r_x(3)=r_x(6)=r_x(9)=1,
    r_x(12)=3^(-1) mod N;
    r_y(2)=r_y(1)=r_y(7)=-1,
    r_y(4)=-4^(-1) mod N.

Then x^3=h and y^4=h^(-1). The central h gives all rotations in each
base orbit, so the total action is transitive. The base genus is zero,
there are six boundary tori, and the surviving cone orders are 3 and 4.
For N>1 the meridian has 2N fixed sheets (above j=0 and j=8); for N=1
there are three, including j=10.

By (3) the exterior embeds in S^3 exactly when N=+/-1 modulo 12.
Thus N=5 or 7 modulo 12 gives an infinite family ruled out by the new
criterion while passing the old capped-base test. At N=5 its degree is
65, with ten meridian-fixed sheets and pairs (3,1),(4,1).

At N=1 the degree-13 exterior DOES admit an S^3 filling. It is an important
negative control against claiming that the new test alone proves JC2.
No actual source filling, source Euler condition, or global C4 condition
has been certified for that cover.

## 4. Executed checks and their exact scope

Local environment: Python 3.13.5; no Sage, GAP, Lean, or repository checkout
was present. The companion standard-library checker was run directly and
also passed Python byte-compilation. It checks:

* all permutation relations, transitivity, central-fibre orbit quotients,
  exceptional shifts, genus and boundary counts for the displayed covers;
* the 13N family for all 21 positive N<=61 coprime to 12;
* 729 normalized two-cone cases, comparing the modular test with the direct
  abelian-presentation determinant equation, plus section/orientation changes;
* 24 prime-field abelianization ranks against the closed formula in packet 04;
* rejection of malformed permutations and a deliberately wrong cone sign.

The closed formula for the 13N family is proved in section 3, not inferred
from the finite run. The two arithmetic routes are not two independent
mathematical reviewers. A fresh external review of Theorem S and all actual
source adapters is still required.

Tested checker SHA-256:
`b35c1f5ca55200f1bc8f19a7b0ba1ea03c22b49221760fe3c2b64e74f6f8e1cf`.
Tested JSON-output SHA-256:
`6f712ce66d04428a2951bf6b84cba9efc8bb95e50c05a220b01a22df68593a0e`.
Companion files: `check_t123_seifert.py`, `check_t123_seifert.log`.
The full repository gate was not run; none of these checks proves a source
realization or universal T1/T2/T3 incompatibility.
