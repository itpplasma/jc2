# Conductor-jet member adapter and a uniform non-nodal delta bound

Author: GPT-6 Astra Pro, 21 September 2026. **AUTHOR-PROOF; fresh independent review required.** This is a new, explicitly constructed member adapter. It does not inherit the PASS of the ordinary adapter, does not identify a member with every previously proposed jet space, and does not prove universal Keller-source incompatibility.

## Contract, provenance, and exact result

Source main refreshed to `0b2d6c0a7230fc520acb89e01389eff300364250`. The relevant inputs are this directory's `01-two-spare-degree-certificate.md` (committed at `0bbc46a669244f389de778c87246aa56a55841fc`), C/122 (blob `1b68d4abd6fbe0f9695fd0862ff766668c1bc395`), C/123 (`4d050985b3406f362d3637e4bd129f101a6fea00`), C/125 (`6b7533dd7d5ee967ab1b909187bc3753ccbc988d`), and C/200 (`fcd3f15ef46438e822dac1b96fc9fa3fe9167a16`). Concurrent torsion/40 (`abb9cb119865b1ca53d4ade8e848b6433851d847`) supplies the useful general directional count; this proof supplies an explicit local-algebra producer for the profile persistence that count needs. It does not overwrite that author's active file.

**Theorem C (author).** Let `Gamma` be the image of `(p,q_*):A^1 -> A^2`, where `p,q_*` are monic of coprime degrees `2<=r<s`. Let

    delta_bad = sum delta_P(Gamma),

where the sum is over the finite singular points that are **not ordinary nodes** (ordinary cusps are included). There is a canonical fixed-p, full affine linear conductor-jet space `L` containing `q_*` for which inclusion of the actual member induces

    pi_1(A^2 minus Gamma)  ~=  pi_1(Y_L),
    Y_L={(q,u,v): q in L, (u,v) notin image(p,q)}.

Moreover,

    2 delta_bad <= s-2  ==>  pi_1(A^2 minus Gamma)=Z.

Equivalently, a nonabelian complement in this coprime class must satisfy

    2 delta_bad >= s-1.

There is NO indecomposability or monodromy hypothesis. No moving-position stratum or full analytic classification is needed. The proof changes to the canonical conductor space; it does not certify the old minimal-jet space's member adapter. Noncoprime/special-infinity types and reducible complete divisors are outside the theorem.

Novelty is not assessed. The conductor identities are standard imports, not discoveries claimed here. The proposed contribution is the explicit conductor-space construction, its profile proof, and its composition with the bounded line-certificate theorem.

## 1. Normalization and the constant finite delta budget

For every monic `q` of degree `s`, the field degree `[C(t):C(p,q)]` divides both `r` and `s`, hence equals one. Since `p` is monic, `C[t]` is finite over `C[p,q]`; thus the given `A^1` is the actual normalization of every member, not a surrogate covering curve.

The projective image has degree `s` and one point above infinity. In the chart of that point its coordinates have leading orders `s-r` and `s`. Their gcd is one, so the infinity branch has the single Puiseux pair `(s-r,s)` (it is smooth when `s-r=1`) and delta

    delta_infinity=(s-r-1)(s-1)/2.

The normalization is `P^1`. The plane genus formula therefore gives, for EVERY member of these fixed leading degrees,

    sum_(finite P) delta_P = (r-1)(s-1)/2 =: Delta.

This is the budget used below. It is not available unchanged for noncoprime infinity levels.

## 2. The canonical homogeneous jet conditions

Let `B` be the finite set of non-nodal singular points of the original `Gamma`. For `P in B`, let `a_(P,1),...,a_(P,b_P)` be its distinct preimages in the normalization. Use local coordinates `tau_j=t-a_(P,j)` and write

    T_P = direct-sum_j C[[tau_j]],
    A_P = completed local ring of (Gamma,P), embedded in T_P,
    c_P = conductor of A_P in T_P
        = direct-sum_j tau_j^(c_(P,j)) C[[tau_j]].

Here `delta_P=dim_C(T_P/A_P)`. The finite jet algebra

    B_P=A_P/c_P subset T_P/c_P

is a fixed vector subspace and a subalgebra. Define

    I = {f in C[t] : the jets of f at the preimages of every P in B
                    belong to B_P},
    h(t)=product_(P,j) (t-a_(P,j))^(c_(P,j)),
    D=deg h,
    L={q in I : q is monic of degree s},
    L0=I intersect C[t]_(<=s-1).

These are literal homogeneous linear conditions on finitely many jets; membership in the FIXED subspace `B_P` is linear. They are not an assertion that analytic-equisingularity conditions are generally linear. The original polynomial `q_*`, the polynomial `p`, every polynomial in `p`, and constants lie in `I`. Also `h C[t] subset I`. Thus `L` is nonempty, is the full affine space `q_*+L0`, and has the translation/shear directions C/200 required.

The conductor is an ideal of the normalization contained in `A_P`, so these jet conditions actually imply that the full formal germ of `f` belongs to `A_P`: a chosen representative of its jet is in `A_P`, and their difference lies in `c_P subset A_P`.

For a reduced plane curve singularity the local ring is Gorenstein, and conductor duality gives

    dim_C(A_P/c_P)=dim_C(T_P/A_P)=delta_P,
    sum_j c_(P,j)=dim_C(T_P/c_P)=2 delta_P.

Consequently

    D=2 delta_bad.

The Chinese remainder theorem also gives `dim_C(C[t]/I)=delta_bad`; it is not necessary to guess a jet-weight-to-delta inequality. All preimages in the product defining `h` are distinct. If `B` is empty, take `h=1`, `I=C[t]`, and `D=0`.

Primary reference for the exact conductor-length identity: P. Almiron and M. E. Hernandes, *The Tjurina number of a plane curve with two branches and high intersection multiplicity*, Math. Z. 312, article 64 (2026), DOI `10.1007/s00209-026-03950-8`, Example 2.8, which states the identity for a general reduced plane curve with any number of branches. This is the classical Gorenstein conductor identity, not a restriction to the paper's two-branch main theorem.

## 3. The key local lower bound is forced, not assumed generic

Fix `P in B`. All conductor exponents `c_(P,j)` are positive. Otherwise the conductor would contain a branch idempotent in a local ring, or, in the single-branch case, would make the singular ring normal. Elements of `A_P` have a common residue on its branches. Therefore for each `q in L`, the points `a_(P,j)` still have the same pair of images:

    P(q)=(p(a_(P,j)),q(a_(P,j))).

They remain distinct normalization branches because every global member is birational and its given normalization is `A^1`. Near `q_*`, distinct original singular points and the residual nodes remain in disjoint target neighborhoods.

Let `A_(q,P)` be the completed local ring of the union of these MARKED branches of the new curve at `P(q)`, embedded in the same `T_P`. It is generated by the coordinate germs `p-p(P)` and `q-q(P(q))`. Both belong to the fixed `A_P`, by section 2. Passing to formal power series is legitimate because modulo the conductor the maximal ideal is nilpotent. Hence

    A_(q,P) subset A_P subset T_P,
    delta_(q,P) = dim_C(T_P/A_(q,P)) >= delta_P.

If extra branches were to enter this point, their intersections could only increase the total delta there; the lower bound for the marked subcurve still holds. This is the explicit algebraic replacement for “the generic member has the prescribed singularities.”

### Branch multiplicities are retained

Let `m_(P,j)` be the multiplicity of an original branch, the minimum of the orders of its two coordinate germs. The element supported on branch `j` with value `tau_j^(c_(P,j))` belongs to the conductor and hence to the maximal ideal of `A_P`. Every such element has branch order at least `m_(P,j)`. Therefore

    c_(P,j) >= m_(P,j).

A new `q` has, after subtraction of its common residue, branch order at least `m_(P,j)`, as does `p-p(P)`. Thus the branch multiplicity cannot drop. At `q_*` at least one coordinate has a nonzero coefficient in exactly that order, and it remains nonzero for all sufficiently close `q`. The multiplicities are therefore EXACTLY the original ones near `q_*`.

## 4. Nodes persist and exhaust the remaining budget

For an original ordinary node with distinct normalization preimages `a,b`, the two equations

    p(t1)=p(t2),       q(t1)=q(t2)

have invertible Jacobian in `(t1,t2)` at `(q_*,a,b)`, because the two tangent vectors are nonzero and transverse. The implicit function theorem supplies a nearby ordinary node, with two analytic normalization preimages, for every nearby `q in L`.

Let `n` be the original number of ordinary nodes. The original member satisfies

    Delta = delta_bad + n.

For every sufficiently nearby member, section 3 contributes at least `delta_bad` at the retained marked points and the persisting nodes contribute `n`. Section 1 says the total finite delta is EXACTLY `Delta`. Hence all these inequalities are equalities. There are no additional singular points, no extra branches at a retained point, and no missing node.

In fact `A_(q,P) subset A_P` and equality of their finite codimensions imply `A_(q,P)=A_P` as subrings of the fixed normalization. We do not need to infer analytic type from an arbitrary list of jet equations: the local algebra inclusion and the global delta budget have supplied the equality.

Thus, near the original member, the number of singular points and every branch multiplicity are fixed. The normalization parameters of non-nodal branches are the fixed `a_(P,j)`; the ordinary-node parameters vary analytically. This is a nonempty local profile neighborhood in the FULL affine space `L`, not a replacement of that base by an exact-type open subset.

## 5. Actual off-exceptional-locus proof in a nonvertical direction

Use target coordinates

    w=v-lambda*u,       ell=u.

Choose a finite `lambda` generic for the ORIGINAL member. As in C/122's directional argument, there are only finitely many excluded directions: lines joining distinct singular points, tangents through them, flexes, bitangents, and multiple roots of the derivative pencil. For completeness, finiteness of the bitangent exceptions follows from the birational dual parametrization:

    lambda(t)=q_*'(t)/p'(t),
    eta(t)=q_*(t)-lambda(t)p(t).

The rational function `lambda(t)` is nonconstant. In `K=C(lambda,eta)`, the derivation with respect to `lambda` extends uniquely in characteristic zero, and `d eta/d lambda=-p`; hence `p,q_* in K` and birationality gives `K=C(t)`. The dual curve therefore has only finitely many singular/self-intersection exceptions. Tangents through a fixed point add a finite set: an entire dual curve of such tangents would imply `p` constant by the same derivative identity. The basepoint-free derivative pencil, after its fixed gcd is removed, has simple roots for generic `lambda`.

Write

    G=sum_(P,j)(m_(P,j)-1),
    N0=(number of original finite singular points)+(s-1)-G.

The chosen original projection has one bifurcation value per singular point and one per smooth tangency, all distinct; hence exactly `N0` values. This is torsion/40's count, now accompanied by the producer needed for its use.

By section 4, in a neighborhood of `q_*` the common derivative factor is precisely

    g(t)=product_(P,j)(t-a_(P,j))^(m_(P,j)-1).

Its degree is `G`. The polynomial `(q'-lambda*p')/g` has fixed degree `s-1-G`, fixed nonzero leading coefficient, and simple roots at the original member, disjoint from the marked parameters. These roots and their projected values continue analytically. The retained singular points and persisting nodes also give analytic projected values. All values remain distinct after shrinking the neighborhood.

There is no escape: the singularities have already exhausted the constant finite delta budget, and the remaining critical parameters are roots of a fixed-degree polynomial with a nonvanishing fixed leading coefficient. Their source coordinates and images remain bounded locally. Consequently the reduced universal bifurcation divisor over this neighborhood consists of exactly `N0` disjoint analytic graphs `w=w_j(q)`.

Now form the ACTUAL directional resultant

    F(q,w,ell)=(-1)^s Res_t(q(t)-lambda*p(t)-w, p(t)-ell).

It is monic of degree `s` in `ell`, for every parameter of the full affine `L`. Every member is birational, so its generic fibre has `s` distinct points. No entire `w`-line over a parameter is contained in the discriminant support.

Let `d(q,w)` be a reduced polynomial defining this support. The absence of whole lines rules out parameter-only factors. Its generic degree `N` in `w` equals `N0`: a sufficiently small analytic parameter neighborhood meets the Zariski-generic set, and all its members have exactly the `N0` values just constructed, with no escape. At `q_*` they are simple roots of the reduced equation; its support there is a disjoint union of analytic graphs, with multiplicity one. Thus

    leading_w(d)(q_*) != 0,       disc_w(d)(q_*) != 0.

This verifies the literal exceptional-locus test of C/122 section 1, rather than defining “generic” to mean the desired conclusion.

Apply that abstract directional line lemma to `Z=L`, the above monic `F`, and this verified parameter. Its hypotheses have all been checked, so inclusion induces

    pi_1(A^2 minus Gamma) ~= pi_1(Y_L).

The ordinary-member application in C/123 is not being promoted by analogy; the abstract lemma is reused with a new, fully displayed profile argument. A fresh review of this extension is still required.

## 6. The universal complement in the small-conductor range

Suppose `D<=s-2`. The theorem in `01-two-spare-degree-certificate.md` applies to the exact homogeneous conductor-jet space of section 2. It gives `q0 in L`, `m in L0`, and a squarefree `p`-fibre avoiding `h=0`, on which

    v=q0(x_i)+tau*m(x_i)

are `r` affine lines with pairwise distinct slopes and no triple concurrence.

Here is the universal-space argument explicitly, without a member shortcut. Put `B=L x C_u` and

    f(q,u,v)=(-1)^r Res_t(p(t)-u,q(t)-v).

It is monic of degree `r` in `v`, and the certificate supplies a whole fibre with `r` distinct punctures. Over the complement of its reduced discriminant support, `Y_L` is a bundle of `r`-punctured lines. For each discriminant component, its vertical divisor in `Y_L` is a nonempty connected principal open in that component times `C_v`, because `f` is monic. Restoring these vertical divisors kills the base meridians modulo the normal fibre image; the base `B` is affine and simply connected. Therefore the generic fibre group surjects onto `pi_1(Y_L)` (the corrected C/125 fibre-surjection argument).

The certificate's two-plane contains such a whole generic fibre. Its complement group therefore also surjects onto `pi_1(Y_L)`. By Hattori's theorem for general-position affine lines it is `Z^r` (for `r=2`, two transverse lines give `(C*)^2` directly). Hence `pi_1(Y_L)` is abelian.

To get `Z`, rather than merely an abelian quotient, consider the root incidence

    L x A^1 -> L x A^2,       (q,t) |-> (q,p(t),q(t)).

It is finite onto its image since `t` satisfies the monic equation `p(t)-u=0`; its source is irreducible, so its image is an irreducible hypersurface, exactly the resultant support. The complement of a reduced irreducible affine hypersurface has `H1=Z`, generated by one meridian. One justification is the relative homology sequence of the contractible ambient affine space: after avoiding the singular set of real codimension at least four, the Thom isomorphism for the smooth divisor identifies the relevant relative `H2` with `H0` of its connected smooth locus. Resultant multiplicities do not change the complement. Thus

    pi_1(Y_L)=H1(Y_L;Z)=Z.

The primary hyperplane import is A. Hattori, *Topology of C^n minus a finite number of affine hyperplanes in general position*, J. Fac. Sci. Univ. Tokyo 22 (1975), 205--219, DOI `10.15083/00039752`. The corrected incidence/fibre/H1 scope is recorded in C/125; no claim about arbitrary members is imported from it.

Combine this universal conclusion with section 5 and `D=2 delta_bad` from section 2 to prove Theorem C.

## 7. Decisive finite controls and explicit non-claims

The finite local-algebra controls should include unibranch A2, A4, E6 and E8; a tacnode with two smooth branches; and an ordinary triple point. In each case compute the actual truncated subalgebra generated by the coordinate jets, rather than merely guessing its dimension. The conductor length is twice delta, and a forbidden lower jet must be rejected.

An exact global projection control is

    p=t^2, q_*=t^5+t^3, lambda=1.

It has an A2 point at zero and one ordinary node from `t=+/-i`, so `delta_bad=1`, `D=2<=s-2=3`. Its directional equation and discriminant are

    F(w,ell)=ell^3(ell+1)^2-(w+ell)^2,
    disc_ell F = w^3(w-1)^2(3125w^3-3750w^2+933w+124).

The reduced discriminant has five distinct roots, in agreement with `N0=2+4-1=5`. This exact calculation tests the count and conventions; it is not a computational proof of the general adapter or a standalone fundamental-group computation.

The new bound is an intrinsic necessary condition for the stated coprime irreducible class, not an exclusion of all heavy singularities. Actual Keller-source Euler/defect forcing is still needed to rule that class out. Reducible nongraph sources, noncoprime/special infinity, R2 marked source recursion, and JC2 itself remain open. The old arbitrary minimal-jet stratum can still require its own adapter; this proof deliberately uses another explicit space. Do not transfer this AUTHOR status to a reviewed-green node without a fresh source-pinned audit.
