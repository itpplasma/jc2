# Independent T1/T2/T3 lane: intrinsic Seifert embedding obstruction

21 September 2026. DISCOVER / AUTHOR-PROOF. Independent review pending.
Origin: this ChatGPT research session, explicitly assigned the independent
T1/T2/T3 lane by the user. This is not an independent review of its own proof.
Initial source: jc2@d85e402c2bf4bb8b7769b086d217ddb50799092f.
Refresh: c2436404d13e9a9c328f0fe39e132cdc926df9e0; C/65 and torsion/11
were unchanged. Other controllers' geometry/product files are not edited.

## Contract and delta

The terminal target remains: every admissible actual degree-mu>1 record
fails at least one of T1, T2, T3. Here T1 is simple connectivity of the
source, T2 is its integral acyclicity/Euler condition with the appropriate
compact-core hypotheses, and T3 is its ACTUAL collared end being S^3.
This packet does not claim the universal terminal implication.

C/65 kills the whole boundary-torus groups of a Seifert piece. Its quotient
forgets the intrinsic Seifert twisting coefficients. We retain those
coefficients and obtain a strictly stronger, still attachment-independent,
necessary condition for the piece to lie in S^3. No missing prime is
assumed to be a disc and no actual missing attachment is assigned a slope.

Used source adapter, separately supplied: the actual covered link exterior
(or a genuine Seifert subpiece of it) is a compact codimension-zero
submanifold of Z_can, as in C/65 and its source-scoped reviews. Finite
coverings inherit the lifted Seifert fibration. The argument below is
about the actual submanifold, not a manifold assembled from a passport.

## Theorem S: complete intrinsic embedding criterion for one Seifert piece

Let M be a compact connected orientable Seifert 3-manifold with orientable
base of genus g, b>=1 boundary circles, and s exceptional fibres. Fix an
oriented regular fibre h and a section away from the exceptional fibres.
Write the local exceptional-fibre relations as

    q_i^(alpha_i) h^(beta_i)=1,
    alpha_i>=2, gcd(alpha_i,beta_i)=1.

Only beta_i modulo alpha_i is intrinsic to the chosen fibre orientation;
section changes shift beta_i by a multiple of alpha_i.

Then M admits a locally flat embedding in S^3 if and only if:

* g=0; and
* either s<=1; or s=2 and

    alpha_2 beta_1 + alpha_1 beta_2 = +1 or -1 (mod alpha_1 alpha_2).   (S)

The congruence itself implies gcd(alpha_1,alpha_2)=1. A positive embedding
answer for M is NOT an answer that the actual glued Z_can is S^3.

### Proof, step 1: replace an arbitrary embedding, not the actual filling

Fox reembedding gives a new embedding of any compact connected
3-submanifold of S^3 for which each exterior component is a handlebody.
Since every boundary component here is a torus, these handlebodies are
solid tori. Consequently

    M embeds in S^3  <=>  some simultaneous Dehn filling of M is S^3.    (F)

The forward implication concerns the existence of a DIFFERENT embedding.
It says nothing about the complements or slopes in the original source.
The reverse implication is immediate by retaining M inside its filling.
This is the point that avoids the invalid disc-cap inference of C/58.

### Proof, step 2: coarse necessary conditions

Kill every boundary-torus subgroup of pi_1(M). The resulting group is the
orbifold group of the base with its boundary capped by ordinary discs.
An embedding in simply connected S^3 forces this quotient to be trivial,
by the van Kampen quotient argument of C/65. Thus g=0, s<=2, and when
s=2 the two orders are coprime.

For completeness the exclusion of s>=3 does not come from abelianization:
kill all but three exceptional generators to obtain a triangle group.
For orders p,q,r>=2 choose X,Y in SL_2(C) with

    X=diag(zeta,zeta^-1), zeta=exp(pi*i/p),
    a=(2cos(pi/r)-zeta^-1*2cos(pi/q))/(zeta-zeta^-1),
    d=(zeta*2cos(pi/q)-2cos(pi/r))/(zeta-zeta^-1),
    Y=[[a,1],[a*d-1,d]].

Their images in PSL_2(C) have orders p,q and their product has order r.
X is noncentral. This gives a nontrivial representation of the triangle
group, including the spherical and Euclidean cases. For g>0 the quotient
already surjects onto the genus-g closed surface group.

### Proof, step 3: two existing exceptional fibres

Suppose s=2. Choose boundary section curves d_1,...,d_b so that

    q_1 q_2 d_1 ... d_b=1

(the integer obstruction can be absorbed into a boundary section). Any
primitive filling slope on the jth torus has the form d_j^a h^t with
coprime integers a,t.

A filling using a fibre slope has a=0, |t|=1, and kills h. Eliminate that
boundary generator from the product relation. After all other filling
relations are imposed, the group still surjects onto
C_(alpha_1) * C_(alpha_2): send the other boundary generators to 1.
It cannot be the trivial group of S^3. This works also when several
boundary components are filled by fibre slopes.

If every filling slope is non-fibre, the Seifert fibration extends across
all attached solid tori, with an additional exceptional fibre of order
|a| whenever |a|>1. Three genuine cone points give the nontrivial triangle
quotient above. Hence every filling in (F) producing S^3 must have |a|=1.
After reversing a slope generator its relation is d_j h^(t_j)=1.
Let e=sum_j t_j. The filled abelian presentation on (q_1,q_2,h) has matrix

    [ alpha_1      0       beta_1 ]
    [     0     alpha_2    beta_2 ]
    [     1        1          -e  ].

Its determinant is

    -(alpha_1 alpha_2 e + alpha_2 beta_1 + alpha_1 beta_2).

S^3 requires the absolute value to be one, which is exactly (S), since e
can be any integer. Conversely, if (S) holds, choose e making that
absolute value one, put it in one regular filling and use regular fillings
of slope d_j on the other tori. The resulting orientable Seifert manifold
over S^2 with two exceptional fibres is a union of two solid tori, hence
a lens space (allowing S^2 x S^1). A genus-one gluing with determinant
+/-1 is S^3. This proves necessity and sufficiency for s=2.

### Proof, step 4: zero or one exceptional fibre

For s=0, regular fillings can be chosen to give the circle bundle over
S^2 of Euler number +/-1, namely S^3.
For s=1 with pair (alpha,beta), choose a positive integer a>=2 such that

    a beta = 1 (mod alpha),
    t=(1-a beta)/alpha.

Then gcd(a,t)=1. Fill one boundary by the non-fibre slope introducing
exceptional pair (a,t), and fill the others regularly. The two-fibre
abelian determinant is alpha*t+a*beta=1, so again the resulting lens
space is S^3. This completes the proof.

## Independence of choices and immediate T3 consumer

Replacing beta_i by beta_i+k_i alpha_i changes the left side of (S) by
an integer multiple of alpha_1 alpha_2. Reversing the overall fibre/base
orientation can negate the expression; the +/-1 condition is unchanged.
Permuting the two exceptional fibres also leaves the test unchanged.

For any ACTUAL Seifert piece M in Z_can, violation of Theorem S implies
Z_can is not S^3. In particular a planar two-cone piece with coprime
orders may now be excluded even though its capped-base quotient is
trivial. The test needs intrinsic beta_i, not the unknown slopes of the
remaining source attachments.

Sharp control:

    base disc, exceptional pairs (3,1),(4,1)

has coprime cone orders and trivial capped-base orbifold group, but its
residue is 4+3=7 mod 12, not +/-1. It cannot embed in S^3. In contrast,
(3,-1),(4,1) has residue -1 and does embed. The signs here are deliberate.
The abstract presentation x^3=y^4 alone does not identify these peripheral
Seifert data; the target section and cone orientation must be supplied.

## Precise read depth and review obligations

Primary mathematical exposition read online in this session:

* Kei Nakamura, Fox reimbedding and Bing submanifolds, arXiv:1202.4062v2,
  Theorem 1, PDF p.1; conventions in section 2.1, PDF p.3. The theorem and
  locally-flat PL scope were read in parsed text and the theorem page was
  visually checked. https://arxiv.org/pdf/1202.4062
* Peter Scott, The geometries of 3-manifolds, Bull. London Math. Soc. 15
  (1983), 401-487, section 3, especially the fibre/base sequence and the
  Seifert invariants discussion. The exact determinant calculation and
  fibre-slope case are derived above, not imported from a missing formula.
  https://www.maths.gla.ac.uk/~mpowell/Scott%20-%20Geometries_of_three-manifolds.pdf

The 1948 original Fox article has not been inspected; this packet imports
its exact theorem through Nakamura's research paper, which also proves a
generalization. Novelty: NOVELTY-UNRESOLVED; no priority claim is made.
This may be a classical consequence in the classification of Seifert
submanifolds. Its use here is to strengthen the source-faithful T3 test.

Fresh review should check (F), all fibre/non-fibre filling cases, the
section convention, the lens-space endpoint, and the source-piece adapter.
No arbitrary geometry is classified, no three-test endpoint is promoted,
and no Lean/kernel verification or repository-wide gate is claimed.
