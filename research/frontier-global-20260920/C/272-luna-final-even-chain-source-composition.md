# Independent proof audit — all-even-chain marked source composition

VERDICT: PASS (scoped; conditional only on the frozen C250 actual-pencil
input, the reviewed C253--254 based adapter, and the reviewed C31/C126 plus
C201/C202 source interfaces)

## REVIEWED SCOPE AND FROZEN INPUTS

The new packet and checker were independently hashed before review:

* `astra-even-chain-marked-source-consumer.md`: SHA-256
  `26539e0205c83d52bafe08bd31506d1195f05596cb1fa62c0aaef56bb2cf695e`;
* `astra-even-chain-ribbon-check.py`: SHA-256
  `c43d29a850529b287240819ae34b38bc70c5cb6d310aae27079e8d643c2fc210`.

The exact research files consumed are:

* C195 endpoint consumer: `cf3977ef57bec66cb4cde32a53e207ffeb2eefafd4884b633ff98ef98a675ee0`;
* C196 source/permutation review: `06b52575ea6b123335d352b35730691df8530189081a4b465d3a0b3e0e498a46`;
* C250 actual ADE-pencil composition: `e3c9c4622166043ee85d61347d4879dfcdd4d966c7c2ba29223f964b4f3e2f73`;
* C253 uniform based adapter: `1878a71585d28f500ce4ea0a8a6b783bdeb305ccae5ab4dc6e276b02779d6f3c`;
* C254 adapter review: `418cf616615ea8c43b97e4dce84e59942e75f27b96a444e5a25ffe81288cf052`;
* C31 local source-Euler adapter: `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`;
* C126 branch-separation review: `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`;
* C201 actual Keller boundary interface: `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`;
* C202 interface review: `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.

The C199 degree-one edge adapter, used only for the final `mu=1` sentence,
is SHA-256 `7ed04d4076e7a97a847d178dcb0765ce92c1ee797ee3de997af71f65c3377ffa`.

## FIRST BAD BRIDGE

None in the requested composition. C195/C196's abstract consumer requires
the exact Nielsen table and the four inverse-sign, same-frame endpoint pairs;
the new packet supplies both by a direct all-size ribbon calculation and by
the reviewed C253/C254 actual based transfer. It does not use an outer-action
fingerprint or independently conjugated node labels.

## 1. ALL-N RIBBON WORD CHECK

The model has `m=2N` core circles, `m-1` crossing vertices and `2m-2`
edges. Its circle cycles are an integral rose basis. The tridiagonal
intersection matrix has unit adjacent entries and nonzero determinant for
even `m`; hence the regular neighbourhood has genus `N` and one boundary.
This agrees with the actual one-ended genus-`N` page supplied by C250/C253.

For the boundary face on the right, the local rotation
`(A_out,B_out,-A_in,-B_in)` is exactly C253's positive-crossing rotation.
The first `m` boundary flags visit the cores in order. At crossing `j` the
raw sign changes by `(-1)^j`, so

    sigma_1=1, sigma_(j+1)=(-1)^j sigma_j,
    epsilon_i=-sigma_i=(-1)^(floor(i/2)+1).

With raw rose generators `x_1=l_1`, `x_i=k_i` internally, `x_m=l_m`, the
face-tail loops are

    P_1=1, P_2=x_1,
    P_(i+1)=P_i x_i^-1 if epsilon_i=+1, otherwise P_i,
    q_i=P_i x_i^(epsilon_i) P_i^-1.

Each `P_i` uses earlier raw generators only. Solving successively for `x_i`
is a triangular Nielsen transformation, so the q's are a free fibre basis,
not merely an H1 basis. This is the same basis convention consumed by C195.

For an internal core, write `(u_i,v_i)=(x_i^-1,1)` when epsilon is `-1`
and `(1,x_i)` when epsilon is `+1`; then `u_i v_i=x_i^epsilon` and
`P_(i+1)=P_i v_i^-1`. The inverse-positive transport about opposite-colour
cores inserts only the two adjacent cores. The signed crossing rotation gives

    kappa_i=epsilon_i       (i odd),
    kappa_i=-epsilon_i      (i even),

and therefore `kappa_i=epsilon_(i-1)=-epsilon_(i+1)`. The raw word is

    R_i(q_i)=P_i x_(i-1)^(epsilon_(i-1)) u_i
             x_(i+1)^(-epsilon_(i+1)) v_i P_i^-1
           =q_(i-1) q_i q_(i+1)^-1.

The endpoint computations are not inferred from the internal recurrence:

    R_1(q_1)=q_1 q_2^-1,
    R_m(q_m)=q_(m-1)q_m       (m even).

Thus the full table is exactly C195/C196's table, with same-colour cores
fixed. For `m=2`, `q_1=x_1^-1`, `q_2=x_1x_2x_1^-1`; the first and last
endpoint equations are the complete table. The four endpoint references
are only two actual nodes repeated, and the support proof uses no assumption
that they are four distinct nodes.

## 2. ACTUAL MARKED TRANSFER

C250 supplies an actual connected `A_(2N)` configuration in the noncoordinate
common-pencil branch; each of the two irreducible A1-normalized components
has `N` ordinary nodes. C253's ADE adapter applies to this actual signed
ribbon, not to an abstract graph: its annular extension carries the entire
common-face frame and all left tails at once. C253/C254's relative collar
square gives, with positive local orientation,

    (s,q_i^-1 s) for odd i,
    (t,q_i^-1 t) for even i.

The same section meridians are used at every node of a colour; no nodewise
point-pushing conjugator remains. The adapter also identifies positive stable
letter conjugation with inverse geometric transport, exactly the `R_i` used
above. The actual fibre q-basis and section lifts s,t generate the actual
complement group. Hence C195's support consumer is applicable to the actual
group and not a quotient or deformed pencil.

For any transitive finite action of degree `mu>1`, the endpoint support
argument is valid verbatim. From the first pair and
`q_1=s(q_1^-1s)^-1`, the support of q1 is the disjoint union of the supports
of two conjugate meridians. The i=1 relation gives
`q_2^-1t=q_1^-1tq_1`, hence `Supp(t) subset Supp(q_1)`. Forward recurrence
recovers every q_i from s,t,q1; transitivity forces this support partition,
so `|Fix(s)|=mu/2`. The right endpoint gives the independent partition and
`|Fix(t)|=mu/2`. The same argument works for `m=2`, where the two pairs are
reused rather than duplicated geometrically.

## 3. ORIGINAL-SOURCE EULER COMPOSITION

C201/C202 provide the actual finite normalization, no-isolated-omission
property, full SNC source boundary, connected finite etale complement cover,
and the retained labels required by C31/C126. The complement action is
transitive because it is the connected cover over a nonempty open of the
irreducible source plane.

Let `d_0,d_1` be the actual retained generic degrees. Each component has `N`
nodes, so

    chi(D_i^smooth)=1-2N,
    chi(D_i)=1-N,
    chi(A^2 minus (D_0 union D_1))=2N-1.

At each actual node on component i, C31/C126 give exactly `2d_i-mu` source
points: the two branch retained sets have size `d_i`, their complements are
disjoint, and their intersection is fixed by the whole local node group.
Euler additivity on the ORIGINAL source is therefore

    1=(2N-1)mu +(1-2N)(d_0+d_1)
       +N(2d_0-mu)+N(2d_1-mu)
     =d_0+d_1-mu.

Thus `d_0+d_1=mu+1`, while actual retained sheets are fixed by their own
component meridian and the support partitions give
`d_0+d_1 <= |Fix(s)|+|Fix(t)|=mu`, a contradiction.

The `mu=1` case is separate and sound: the finite normalization is the target
plane, the actual source is an open immersion, and no nonempty divisor can be
the complement of an affine-plane open isomorphic to affine plane (a defining
equation would restrict to a unit, hence a constant by density). Thus a
nonempty complete pair forces `mu>1`; this is also the C199 edge adapter.

## 4. BOUNDED CHECK AND SCOPE

Executed the frozen checker with Python 3.14.7:

    python3 astra-even-chain-ribbon-check.py

It exits 0 for `m=2,4,...,64`, independently checking the raw signed flag
walk, triangular basis and mutual inverses, both twist tables, boundary word,
endpoint words, and deliberate wrong-leaf/wrong-inverse/dropped-insertion
mutations. This is regression evidence only, not the all-N proof.

The result is only the A-even branch under C250's actual noncoordinate
complete-disjoint-pair hypotheses. It does not promote E6/E8 consumers,
coordinate pencils, intersecting or extra components, arbitrary nodal unions,
or unrestricted JC2. Reopen if C250 supplies only an abstract graph, if C253
does not transfer the entire based frame, if inverse endpoint words or
positive orientations change, or if the C31/C126 actual-source hypotheses
are weakened to a quotient/auxiliary source.
