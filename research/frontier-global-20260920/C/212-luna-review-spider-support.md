# Independent audit: marked spider support theorem (§6)

21 September 2026. Scratch review only; no repository or Git state changed.

## Verdict and frozen scope

**VERDICT: PASS, exactly for §6 as an abstract finite-permutation theorem.**

Frozen candidate:

    /home/ert/proj/jc2-scratch.WuqWEE/astra-general-disjoint-nodal-source.md
    SHA-256 c0f74a1e2f2e61389480a36eb5de62df21794fa91d5777acfca7ffa99b199b34

I audited only lines 242--361 (§6): hypotheses 1--5, the support proof,
endpoint signs, arm length one, the path/A-chain specialization, and the
membership-versus-equality issue. Sections 3--5, source production, and the
claim that a polynomial pencil supplies the spider data are not consumed.

For provenance, the cited source-interface blobs are C31
426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0 and C126
6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065, read at
the packet's immutable research scope. They enter only when converting the
abstract node pairs to actual retained source tests.

## Abstract proof

Let u_i=|Supp(s_i)|. At a vertex v, hypothesis 2 gives

    q_v=r_v c_v^{-1},
    Supp(q_v)=Supp(r_v) disjoint-union Supp(c_v),
    |Supp(q_v)|=2u_epsilon(v).                         (1)

The last equality uses conjugacy of r_v and c_v; the support disjointness
makes the support of the product exactly the disjoint union, including when
one factor is the identity.

Take a leaf l of colour i and its neighbour v, of colour 1-i. Write
D_l=Supp(q_l), B=Supp(s_(1-i)), and let eta=eta_l. Hypothesis 3 says

    c_v=q_l^{-eta} s_(1-i) q_l^eta.

Hypothesis 2 therefore gives

    B intersect q_l^{-eta}(B)=emptyset.                  (2)

If x in B were fixed by q_l, then x would lie in the intersection in (2).
Thus B is contained in D_l. Since every permutation preserves its own moved
support, q_l^{-eta}(B) is also contained in D_l. The two sets have equal
size and are disjoint, so

    2u_(1-i) <= |D_l|=2u_i.                              (3)

Leaves of both colours give both inequalities and hence u_0=u_1=:u.
This sign check works identically for eta=1 and eta=-1; no inverse-side
assumption is hidden.

Equation (1) says each leaf carrier D_l contains its own base support
Supp(s_i), while (2)--(3) show it also contains Supp(s_(1-i)). Hence every
generator s_0,s_1 fixes the complement of D_l, as does q_l.

The neighbour permutation q_v belongs to L_l=<s_0,s_1,q_l>:
substitute hypothesis 3 into q_v=r_v c_v^{-1}. This remains true for either
sign of eta. Along the arm l=v_0,v_1,...,v_k=z, condition 4 recursively
places q_(v_(j+1)) in L_l from q_(v_(j-1)),q_(v_j), the two base
permutations, and membership only. Therefore q_z belongs to L_l and

    Supp(q_z) subset D_l.                                (4)

This explicitly handles an arm of length one: the recurrence range
1<=j<k is empty, but q_z=q_v is already supplied by the leaf identity.
For longer arms, induction gives the same conclusion. No equality of
q-elements or supports is assumed from condition 4.

By (1) and u_0=u_1, every q_v, including q_z, has support size 2u.
Thus (4) is an equality for every leaf: D_l=Supp(q_z)=:D. Each vertex lies
on an arm, so the same induction places every q_v in a leaf-generated
L_l and hence supports every q_v inside D. Both base supports are also
inside D. If u=0, (1) makes all q_v and both base permutations trivial,
contradicting joint transitivity on mu>1 points. Otherwise D is nonempty;
transitivity then forces D=Omega, since every generator fixes Omega minus D.

Consequently mu=|D|=2u, so

    |Supp(s_0)|=|Supp(s_1)|=mu/2,
    |Fix(s_0)|+|Fix(s_1)|=mu.                            (5)

The conclusion is valid for arbitrary finite spiders satisfying the literal
hypotheses. It does not use a central-vertex monodromy relation.

## Edge cases and named shapes

A nonempty arm has at least one edge, so every leaf has a neighbour and the
leaf argument applies. If a path has an interior centre, each arm is treated
independently; the theorem additionally requires endpoint leaves of both
colours. A path whose endpoints have the same colour fails hypothesis 5 and
is not covered. E6 arms (1,2,2) and E8 arms (1,2,4) have both leaf colours,
so the stated application is correct once their literal marked data exist.
An even-vertex A-chain with an interior centre is covered exactly when its
two endpoint colours differ; no conclusion is silently claimed for the
same-colour endpoint case.

The proof also covers repeated support carriers and degenerate q_v
permutations. The case u=0 is explicitly impossible under transitivity;
there is no division by u or hidden assumption that q_v is nontrivial.

## Source-facing conditional suffix and boundary

If C31/C126 supply actual positive node pairs satisfying hypotheses 2--3,
and the target producer supplies the based memberships in hypothesis 4, then
the source retained tests lie in Fix(s_0) and Fix(s_1). Combining (5) with
the original-source Euler demand d_0+d_1=mu+1 gives the advertised
contradiction. This is a valid conditional consumer.

The first unresolved implication outside §6 is geometric: an actual pencil
must produce the same-frame positive pairs, both signs in the leaf
conjugation identity, and the degree-two based memberships on every arm.
An incidence graph, Tietze presentation, or unbased Coxeter fingerprint does
not supply those words. The abstract theorem does not certify the generic
boundary interface, source realization, or any universal disjoint-pair
classification.

## Reopening condition

Reopen the abstract proof only if hypothesis 3 is changed from literal
permutation conjugacy, hypothesis 4 is weakened from group membership to
unbased intersection/incidence, an arm of length zero is admitted, or
transitivity is replaced by a weaker orbit statement. Otherwise the §6
support theorem is ready for a separately reviewed geometric producer.
