# Geometric infinity sign supplies the spectral bound, without filling

2026-09-21. AUTHOR-PROOF; independent review required. Unrestricted JC2 OPEN.
Pin: f3cc67ef9f71abe250479e7b73f276c0d1b00c3b.

## Contract

This packet supplies the geometric-spectrum input of 01 for the actual
polynomial pencil of 05. It complements, rather than replaces, the active
based E6/spider producer. The incoming graph theorem is reviewed in C/222;
03 and 05 remain separately reviewable author dependencies. No conclusion
here identifies based source meridians or excludes a Keller map by itself.

The new stronger input is the SIGN of geometric infinity twisting. It is
not homological quasi-unipotence and is not a claim about guessed source caps.

## 1. Geometric infinity lemma

Let H:C^2 -> C have smooth connected generic fibre F, with exactly one
puncture and genus g>=1. Assume every finite value is regular at infinity.
Let phi be geometric monodromy of F around a large COUNTERCLOCKWISE circle
in the finite t-plane, regarded in Mod(F), with the puncture retained.
Then for some integer e>0,

    phi^e = product_j T_(gamma_j)^(-m_j),   m_j>0,          (1)

where the gamma_j are pairwise disjoint essential nonperipheral curves.
The product is allowed to be empty. Duplicate isotopy classes are combined;
nullhomotopic and puncture-parallel twists are omitted since they are trivial
in this mapping class group. In particular phi has no pseudo-Anosov component.

### Proof

Let K=C(t). The smooth projective model of the generic fibre has a single
geometric point outside F. In characteristic zero this unique point is
K-rational, so the projective curve has a marked rational section. Its
geometric connectedness gives H^0(C_generic,O)=K.

Apply semistable reduction to the local DVR of the base at t=infinity.
After a finite extension of that DVR, obtain a proper regular model with
reduced nodal central fibre. The primary statement valid for ALL genera is
Stacks Theorem 55.18.1, tag 0CDN. Regularization while preserving nodal
fibres is Lemma 55.14.3; Definition 55.14.6 and Lemma 55.14.5 give the
precise model convention. These results apply to the actual projective
generic fibre, not to a speculative compactification of an abstract action.

Over a small complex analytic disk on the extended base, write z=1/t=s^e
up to an analytic change by a unit, where e>0 is the ramification index.
Algebraic models and their finite extension spread out to this disk after
shrinking. The unique marked point extends by properness to a section. It
cannot meet a node of the reduced central fibre on the regular model:
locally such a node has equation uv=s, while a section through the node
would give positive integer orders ord_s u and ord_s v whose sum is 1.
The section consequently lies in the smooth locus of the model.

Remove disjoint small node neighborhoods. The remaining compact family,
with its marked section, is smooth over the entire disk and can be smoothly
trivialized there. At each removed node, the holomorphic plumbing uv=s
contributes one POSITIVE Dehn twist for a positive loop of s. Thus geometric
monodromy around positive s is a product of positive twists in disjoint
annuli, including the possibility of topologically trivial annuli. This
statement follows from the local plumbing, not from its induced H_1 map.

A positive loop in s maps to e positive loops in z=1/t, hence to e NEGATIVE
loops in t. Therefore phi^(-e) is that positive multitwist. Taking inverses
and combining parallel factors proves (1). The single puncture agrees with
the section used above. This identification is precisely why a statement
about the closed, unmarked fibre would not have been enough. QED.

## 2. A nonfilling two-multitwist spectral lemma

Let A and B be essential multicurves on an oriented finite-type surface.
Assume no component is common to both lists and take minimal-position
representatives. Let C_ij=i(a_i,b_j), with its actual nonnegative geometric
intersection multiplicities. Suppose phi=T_A T_B has a positive power
which is a multitwist. Then EVERY connected component of the geometric
intersection graph has spectral radius at most two.

This lemma does NOT assume A union B fills the whole surface.

### Proof

Saturate a regular neighborhood of A union B by adding complementary disks,
once-punctured disks, and boundary collars. Cut out its components and cap
remaining boundary circles by disks with a marked point. Each resulting
component carrying both colours is filled by its multicurves. Isolated
single-curve components have radius zero and need no argument.

This is the nonfilling construction in Leininger, section 10, pp.1350--1351.
Its capping kernel consists of boundary twists; extension to the original
surface introduces no kernel affecting the capped mapping class. In
particular a pseudo-Anosov restriction on one of these essential filled
pieces persists as a pseudo-Anosov component on the original surface.
Equivalently, its exponential intersection growth cannot be removed by
boundary twists or by adjoining the complementary pieces.

For one filled piece with geometric spectral radius lambda, Thurston's
construction gives derivative matrices

    D(T_A)=[1 lambda;0 1],   D(T_B)=[1 0;-lambda 1].

If lambda>2 their product has trace 2-lambda^2<-2 and is hyperbolic, hence
T_A T_B is pseudo-Anosov on that piece. Every positive power remains so.
But a multitwist has no pseudo-Anosov piece: in disjoint twist annuli the
intersection growth is at most linear in its power. This is a contradiction.
Thus lambda<=2 on every piece. QED.

The same nonfilling inference is used explicitly in Leininger's proof of
Theorem 9.9 on p.1350. This packet does not use a free-group or homological
criterion in place of the geometric mapping-class assertion.

## 3. Actual disjoint rational polynomial fibres

Let D0,D1 be disjoint irreducible plane curves normalized by A^1. Use the
pencil H and its noncoordinate case from 05. All hypotheses needed below
are supplied there at author scope:

    finite critical values exactly c0,c1;
    N nodes over each value;
    regular fibre genus N, one puncture;
    all finite values regular at infinity;
    full large-circle monodromy phi=T_A T_B.

The two transported node systems have N curves each. By 03, their homology
classes form an integral basis; in particular they are distinct essential
curves and each colour list is a maximal cut system. Put C_ij=i(a_i,b_j).
Packet 03 gives det(C) odd.

Section 1 gives a multitwist power of the SAME full phi=T_A T_B. Section 2
therefore gives

    rho([0 C;C^t 0]) <= 2.

The independently reviewed graph theorem 01/C222 now implies that each
connected component is one of

    A_(2k), k>=1;       E6;       E8.                    (2)

In particular all pairwise intersections are zero or one, every component
is a tree, and the geometric spectral radius is strictly below two. This
is an ACTUAL-target component-template theorem in all degrees, conditional
only on independent acceptance of the explicitly proved/imported upstream
packets. It is not a bounded enumeration result.

Connectedness is NOT asserted by this section: the valid matrix I_2 still
shows it does not follow from parity and spectrum alone. The negative sign
in (1) supplies additional information for a separate connectedness proof.
Exact based node/arm words also remain separate.

## 4. Controls, references and intake

The genus-three surface control 04 has a filling geometric spectrum greater
than two, although its homological monodromy has finite order 18. It fails
the GEOMETRIC multitwist-power hypothesis of section 2. Thus 04 is compatible
with, and remains a necessary guard for, this stronger argument.

The Broughton degree-drop calibration of 05 fails the uniform discriminant
input; it may not be passed through 05 to identify finite nodal monodromy
with the full monodromy. Its exact resultant replay now resides in
check_discriminant_regularity.py, commit 90bf1757eb2085e9324c86f683b4c0fb1bbb1069.
Executed with SymPy 1.14.0: PASS. Checker SHA256:
237e4af1c0381df3377095d587d1ee58cd16b91a41148277b36cc27a983c8f8a.
No computation establishes the topological assertions in this packet.

Primary sources read at exact scopes:

* Stacks Project, Theorem 55.18.1, https://stacks.math.columbia.edu/tag/0CDN;
  section 55.14, https://stacks.math.columbia.edu/tag/0CDB, especially the
  local forms uv=pi^n, regularization, and the semistable definition.
* Leininger, Geometry & Topology 8 (2004), 1301--1359,
  https://arxiv.org/pdf/math/0304163v3, Theorem 3.1, section 5.1,
  and section 10. The text of pp.1350--1351 and the preceding application
  in Theorem 9.9 were read. Screenshot requests for those two pages failed;
  no assertion here is read off their commutative diagram.

Novelty: the semistable and two-multitwist theorems are CLASSICAL-IMPORTED.
The precise actual-pencil application is NOVELTY-UNRESOLVED; no priority
claim is made. Proposed source-facing graph intake is an AUTHOR node with
03,05,01/C222 and the named primary imports as dependencies. Codex retains
canonical integration and fresh independent review. The live producer
assignment for marked E6/spider source words is unchanged. JC2 remains OPEN.
