# Every actual even-chain nodal pencil supplies the endpoint source obstruction

21 September 2026. DISCOVER / AUTHOR-PROOF; fresh independent review needed.
Scratch only. No repository or Git state changed. All N>=1, including A2.

## 1. Exact delta and theorem

C195/C196 already prove the all-size endpoint support theorem for a group
with its exact Nielsen words and inverse-sign node pairs. C197--199
produce those words for a particular Chebyshev pencil. C191/C192 require
a common quadratic parameter coordinate to reduce other polynomial pairs
to that pencil. None of those polynomial-classification hypotheses is
silently imported here.

This packet constructs a based LEFT-face marking of the abstract oriented
A_(2N) ribbon page whose inverse-positive-multitwist words are EXACTLY
C195's words. The independently reviewed uniform ADE adapter transfers
this whole frame, including its common stable letters and actual node
pairs, to ANY actual A_(2N)-configured pencil from C250. Thus C195's
reviewed support proof applies without another polynomial classification.
The new result is a marked geometric producer and its source composition,
not a new generic carrier lemma.

THEOREM. Let H be the actual noncoordinate pencil of two affine-disjoint
irreducible A^1-normalized curves D_0,D_1, at the reviewed C234/C250 scope.
Suppose its connected actual node configuration is A_(2N). Then there are
actual based fibre generators q_1,...,q_m, m=2N, and positive component
meridians s,t such that, putting q_0=q_(m+1)=1,

    s q_i s^-1=q_i                           (i odd),
    s q_i s^-1=q_(i-1) q_i q_(i+1)^-1        (i even),
    t q_i t^-1=q_i                           (i even),
    t q_i t^-1=q_(i-1) q_i q_(i+1)^-1        (i odd).       (1)

The q_i are a FREE fibre basis; together with s,t they generate the actual
complement group. Every odd node has actual positive branch pair
(s,q_i^-1s), every even node (t,q_i^-1t), in this same frame. Consequently
no polynomial Keller map can have COMPLETE nonproper divisor D_0 union D_1.

No claim is made about the E6/E8 alternatives, intersecting components,
extra omitted components, or unrestricted JC2. C250 is consumed only for
the actual connected configuration; its proof is not duplicated here.

## 2. A uniform oriented chain ribbon, with a literal common-face marking

Use m circles C_1,...,C_m, odd/even coloured 0/1. Circle C_i crosses C_(i+1)
once at vertex i, and there are no other intersections. Orient the circles
so every ordered colour-0/colour-1 crossing is positive. This oriented
ribbon graph is the actual uniform-adapter model, not a Coxeter matrix.

Give the endpoint circles directed loop edges l_1 at vertex 1 and l_m at
vertex m-1. For 2<=i<=m-1 give C_i two directed edges

    h_i : i-1 -> i,       k_i : i -> i-1,

so its positive raw cycle is h_i k_i. At every crossing use the surface
rotation (A_out,B_out,-A_in,-B_in), where A has colour 0. Here minus an
incoming edge means its reversed outgoing flag. This specifies the entire
oriented ribbon, including its signs.

Its regular neighbourhood has one boundary and genus N. The graph has
m-1 vertices and 2m-2 edges, hence Euler characteristic 1-m. Its m circle
classes form an H1 basis by leaf induction. Their skew intersection matrix
is tridiagonal with unit entries immediately above/below the diagonal;
expansion at the first row and column gives det(M_m)=det(M_(m-2)), det(M_0)=1.
For m even this form is nondegenerate, so the neighbourhood has genus m/2
and one boundary. This also checks A2 without requiring an internal vertex.

Traverse the boundary with its face on the RIGHT, starting along l_1.
Equivalently, after an oriented edge e use the next flag after -e in the
displayed crossing rotation. The first m flags visit C_1,...,C_m in order.
Write them e_i and their raw-circle signs sigma_i. Explicitly

    sigma_i=(-1)^floor(i/2),
    e_1=l_1,
    e_i=h_i if sigma_i=+1, and e_i=-k_i if sigma_i=-1
        (2<=i<=m-1),
    e_m=sigma_m l_m.                                      (2)

This is an all-size flag calculation: at crossing j, going from C_j to
C_(j+1), the positive A/B rotation reverses the raw sign if j is odd and
preserves it if j is even. Thus sigma_1=1 and
sigma_(j+1)=(-1)^j sigma_j, giving (2). The chosen internal flag always
travels from vertex i-1 to vertex i, so this initial walk reaches the
right endpoint without revisiting an earlier crossing.

For each i follow this SAME boundary face to the midpoint of e_i, traverse
C_i OPPOSITE to e_i, and return along the tail. Denote the resulting loop
q_i. Its tail is on its LEFT. The midpoint instruction is literal: subdivide
the selected edges and collapse their first halves in the boundary direction
together with the spanning tree consisting of the h_i. This prevents an
endpoint crossing from being counted twice or omitted.

Collapse that tree and denote the remaining raw rose generators by
x_1=l_1, x_i=k_i (2<=i<=m-1), x_m=l_m. Put epsilon_i=-sigma_i, and set

    P_1=1, P_2=x_1,
    P_(i+1)=P_i x_i^-1 if epsilon_i=+1, otherwise P_i
        (2<=i<m).

Then the actual face-tail words are

    q_i=P_i x_i^(epsilon_i) P_i^-1.                       (3)

Each P_i uses only x_j with j<i. Consequently these q_i form a FREE basis:
solve successively x_i=P_i^-1 q_i^(epsilon_i) P_i, replacing earlier x_j
by their already obtained q-words. This is a triangular Nielsen change of
free generators, not just independence in homology.

## 3. Symbolic midpoint insertion proves the entire table

Let R_i be inverse positive geometric transport about all opposite-colour
cores. The same-colour product fixes q_i, since its tail avoids the other
same-colour annuli and a twist fixes its own based core loop. For R_i only
the adjacent cores C_(i-1),C_(i+1) can insert letters.

For an internal vertex 2<=i<=m-1 put

    (u_i,v_i)=(x_i^-1,1) if epsilon_i=-1,
              (1,x_i)   if epsilon_i=+1.

Thus u_i v_i=x_i^(epsilon_i), and P_(i+1)=P_i v_i^-1.
Starting at the selected midpoint and moving opposite its flag, q_i first
reaches the LEFT crossing, traverses the other full edge, then reaches the
RIGHT crossing and returns to its midpoint. In raw rose words the own-core
segments are u_i followed by v_i. The inverse-positive-twist insertion rule
at a positive A/B crossing inserts A^-1 into positively traversed B, and
B into positively traversed A; reversing traversal reverses that exponent.
This is the local crossing rule used in reviewed C235, not an Artin-group
identification. Tails lie in the common face and are fixed.

For C_i this insertion exponent is

    kappa_i=epsilon_i        if i odd,
             -epsilon_i     if i even.

By (2), kappa_i=epsilon_(i-1)=-epsilon_(i+1). Therefore the EXACT raw image is

    R_i(q_i)=P_i x_(i-1)^(epsilon_(i-1)) u_i
                 x_(i+1)^(-epsilon_(i+1)) v_i P_i^-1.    (4)

No insertion occurs after the final half-edge at the initial midpoint.
Every sign and the order of the two insertions has thus been fixed.

Because P_i=P_(i-1)x_(i-1)^a for some integer a, the previous generator
can also be written q_(i-1)=P_i x_(i-1)^(epsilon_(i-1)) P_i^-1.
Also (3) and P_(i+1)=P_i v_i^-1 give

    q_(i+1)=P_i v_i^-1 x_(i+1)^(epsilon_(i+1)) v_i P_i^-1.

Multiply these two identities with q_i between them: (4) becomes

    R_i(q_i)=q_(i-1) q_i q_(i+1)^-1.

At the LEFT endpoint, q_1=x_1^-1 and q_2=x_1 x_2 x_1^-1.
There is one crossing, with insertion x_2^-1 before x_1^-1, so

    R_1(q_1)=x_2^-1 x_1^-1=q_1 q_2^-1.                  (5)

At the RIGHT endpoint m even, kappa_m=-epsilon_m=epsilon_(m-1).
Its one insertion precedes x_m^(epsilon_m); hence

    R_m(q_m)=P_m x_(m-1)^(epsilon_(m-1))
                     x_m^(epsilon_m) P_m^-1=q_(m-1)q_m. (6)

Equations (4)--(6) prove (1) for every positive even m. The proof is a
uniform local flag/word calculation. Bounded computer checks below are
regressions of this derivation, not its all-N justification.

## 4. Transfer to the actual pencil, with all source labels retained

Apply the frozen, independently reviewed uniform ADE adapter to THIS
oriented chain ribbon and its specified first-m-flag LEFT tails. C250 gives
the actual connected chain; C224/C234 supply its integral basis, one-ended
genus-N page, end trivialization and compact nodal family. The adapter gives
an oriented ribbon homeomorphism, extended across the annular complement,
and an actual affine section over a disk containing both critical values.

Its relative node-collar square identifies each first branch meridian with
the SAME positive section meridian s or t. Since the selected tail is on
the left, its local uv coordinate gives q=m_u m_v^-1, hence the pairs are

    (s,q_i^-1 s) for i odd; (t,q_i^-1 t) for i even.       (7)

These are actual positive branch meridians, not separately chosen
conjugacy classes. The disk trivializations use the same tails as section 2;
there is no hidden nodewise or point-pushing conjugator. In traversal-order
multiplication, positive section conjugation is inverse geometric transport.
Consequently section 3 is precisely the actual automorphism table (1).

Equation (3) is a free-basis statement on the ribbon page and therefore on
the actual fibre. The fibre-bundle exact sequence and the section lifts of
the two base generators show that s,t,q_1,...,q_m generate the actual group
pi_1(C^2 minus (D_0 union D_1)). No presentation injectivity, Artin quotient,
hyperelliptic structure, or deformation of the polynomial target is used.

## 5. The reviewed endpoint support proof, including A2

For precision, its short proof is recalled rather than hidden in a family
name. Let the displayed actual group act transitively on a finite set
Omega, |Omega|=mu>1. Assume disjoint moved supports for the actual pairs
(7) and conjugacy of each pair's entries. The latter holds for positive
branch meridians of one irreducible global component.

Write Supp(g) for the points moved by a permutation. Two elementary facts:
disjoint supports of A,C give Supp(AC^-1)=Supp(A) disjoint-union Supp(C);
disjoint supports of B and Q^-1 B Q imply Supp(B) is contained in Supp(Q).
For the second fact, a Q-fixed point moved by B is moved by its conjugate
also, contradiction.

At the left endpoint c=q_1^-1s and q_1=s c^-1 give

    Supp(q_1)=Supp(s) disjoint-union Supp(c).

The first nontrivial relation in (1) is

    t q_1 t^-1=q_1 q_2^-1,
    q_2^-1t=q_1^-1 t q_1.

The node pair at i=2 therefore gives Supp(t) subset Supp(q_1). Moreover
all fibre generators are recovered from s,t,q_1 by

    q_(i+1)=(R_i q_i R_i^-1)^-1 q_(i-1) q_i,
    R_i=t for odd i, and s for even i.                   (8)

Every point outside Supp(q_1) would be globally fixed. Transitivity with
mu>1 excludes it. Conjugacy of s,c therefore implies |Fix(s)|=mu/2.

At the right endpoint e=q_m^-1t similarly gives

    Supp(q_m)=Supp(t) disjoint-union Supp(e).

The other endpoint relation, with its exact order, is

    s q_m s^-1=q_(m-1)q_m,
    q_(m-1)^-1s=q_m s q_m^-1.

The penultimate node pair gives Supp(s) subset Supp(q_m). Backward recovery

    q_(i-1)=R_i q_i R_i^-1 q_(i+1) q_i^-1              (9)

shows that s,t,q_m also generate the entire image. The same transitivity
argument, separately at this end, gives |Fix(t)|=mu/2. Thus

    |Fix(s)|+|Fix(t)|=mu.                               (10)

For A2, m=2, equations (5)--(6) are already the entire nontrivial table:
t q_1 t^-1=q_1q_2^-1 and s q_2 s^-1=q_1q_2. Equations (8)--(9) each
make just one recovery. The four endpoint-adjacent tests list the same TWO
actual nodes twice; nothing requires four distinct nodes. The argument
above is valid unchanged. No internal-vertex or non-A2 hypothesis is used.

## 6. Original-source Euler contradiction and degree one

Let F be a polynomial Keller map whose COMPLETE nonproper divisor is this
disjoint pair. C201/C202 supply its actual finite normalization, no isolated
omissions, full source SNC boundary and C31/C126 applicability. Over the
complement it is the original connected finite etale cover, so the actual
mu-sheet action used above is transitive. C126 supplies disjoint moved
supports at every actual node (7), with the literal retained labels.

Let d_0,d_1 be the retained generic degrees on the two components. C234
gives N nodes on each. The smooth component stratum has Euler characteristic
1-2N, the full component has 1-N, and the complement has 2N-1. At every
node on component i, C31/C126 give exactly 2d_i-mu source points: the two
actual branch retained tests of size d_i have disjoint complements, and
their intersection is fixed by the whole node group. Hence on ORIGINAL X

    1=chi(X)=(2N-1)mu+(1-2N)(d_0+d_1)
                         +N(2d_0-mu)+N(2d_1-mu)
              =d_0+d_1-mu.

Thus d_0+d_1=mu+1. Actual retained sheets are fixed by their own component
meridian, so d_0<=|Fix(s)| and d_1<=|Fix(t)|. For mu>1, (10) contradicts
this identity. No retained set or Euler equation descends to a quotient,
generic fibre, different polynomial, or auxiliary reconstructed source.

For mu=1, the reviewed degree-one adapter in C199 applies independently.
Indeed the finite normalization is the target plane itself, so F is an
open immersion by Zariski's Main Theorem. C201 excludes isolated omissions.
An omitted prime divisor with equation a would make a(P,Q) a nonzero
constant, since it is a nowhere-zero polynomial on the source plane.
Dominance then forces a constant, contradiction. There is no omission,
F is an automorphism, and its nonproper divisor is empty, not this pair.
This handles covering degree one separately from the A2 graph case.

## 7. Checks, exact scope, and frozen dependencies

The all-N proof is sections 2--3. The companion standard-library checker
constructs signed crossing rotations and the actual boundary flag walk,
performs literal midpoint insertions in the raw free rose, and compares
them to the separate symbolic triangular-basis/Nielsen formulas. It checks
mutual basis inverses, inverse automorphisms, the fixed boundary and both
endpoint words. Executed command:

    python3 astra-even-chain-ribbon-check.py

Exit 0, for m=2,4,...,64. Wrong leaf sign, wrong transport inverse and a
dropped crossing insertion are rejected. The dropped insertion is checked
against the raw ribbon oracle: boundary preservation ALONE cannot detect
every missing twist. This is bounded exact regression, not all-N proof,
independent review, finite-action enumeration, or a source realization.

The incoming support-recovery/01--04 were inspected for scope: their
recovery/presentation and decorated-node results are not needed here.
C211's internal-centre spider formulation also need not be extended to
A2; the already reviewed C195/C196 endpoint proof directly covers it.

New claims awaiting review: the all-size marked chain construction and its
composition with the reviewed actual ADE adapter. No new spectral or
connectedness premise is asserted. Once independently accepted, this
settles the A-even branch of the actual disjoint-pair source exclusion;
the independently owned E6/E8 and final combined composition remain outside
this author's promotion authority. Novelty is unresolved.

Frozen input content hashes (C paths under research/frontier-global-20260920):

    C/195-chebyshev-endpoint-support.md
      cf3977ef57bec66cb4cde32a53e207ffeb2eefafd4884b633ff98ef98a675ee0
    C/196-luna-review-chebyshev-source.md
      06b52575ea6b123335d352b35730691df8530189081a4b465d3a0b3e0e498a46
    C/199-luna-review-chebyshev-composition.md [degree-one adapter]
      7ed04d4076e7a97a847d178dcb0765ce92c1ee797ee3de997af71f65c3377ffa
    C/201-actual-keller-source-interface.md
      1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    C/202-luna-review-actual-keller-source.md
      ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
    C/250-luna-final-disjoint-ade-template.md
      e3c9c4622166043ee85d61347d4879dfcdd4d966c7c2ba29223f964b4f3e2f73
    C/31-local-retention-and-source-euler.md
      426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0
    C/126-luna-review-t123-branch-separation.md
      6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
    C/235-e6-quartic-marked-producer.md [local crossing convention]
      f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306
    Scratch under /home/ert/proj/jc2-scratch.WuqWEE/:
    astra-uniform-ade-marked-source-adapter.md
      1878a71585d28f500ce4ea0a8a6b783bdeb305ccae5ab4dc6e276b02779d6f3c
    luna-review-uniform-ade-source-adapter.md
      418cf616615ea8c43b97e4dce84e59942e75f27b96a444e5a25ffe81288cf052
    astra-even-chain-ribbon-check.py
      c43d29a850529b287240819ae34b38bc70c5cb6d310aae27079e8d643c2fc210

The target C234/C224 and collar inputs are pinned transitively in the
reviewed uniform adapter. C191/C192 and the Chebyshev-specific C197/C198
geometry are comparison context, NOT dependencies of this new producer.
Math-frontier kept the actual based-path proof separate from its source
consumer and the bounded free-word check. Fresh independent review is the
next step; no repository gate or canonical status update was performed.
