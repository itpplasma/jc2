# A universal half-sheet obstruction for original plane Keller maps

9 September 2026. PROVED HERE as a complete author argument; independent review pending. This extends the fixed-normalization budget at jc2@aefe00365db9bca5362ea36f7b8d8eb8d5db5ca8. It does not resolve unrestricted JC2. Historical priority is not certified. The irreducible-branch argument has an explicit degree-six precedent in alok/jacobian-two, docs/refined-six-sheet-budget.md, Section 4, blob 279ff1e29f9c8a1f11d0137c3eb95137ff4dada1; the argument below states and proves the uniform version and its all-degree consequences.

## 1. Unrestricted input and main conclusion

Let F=(P,Q):U=A^2_C -> Y=A^2_C be any ORIGINAL polynomial map with det JF in C*. Use the actual finite normalization pi:X -> Y in L=C(x,y) over K=C(P,Q), and let mu=[L:K]. The map U -> X is the open immersion of proof.md. No birationality, properness, genericity, monodromy type, polynomial degree, or smoothness of X is assumed.

Let Delta be the reduced branch locus of pi. Over Y minus Delta the FINITE map pi is etale, so it defines a connected finite topological cover and a transitive permutation group G on mu sheets. This is the actual monodromy action, equivalently the normal-closure Galois action on the embeddings of L. The normal closure need not be contained in L and is not asserted to have a plane source.

**Theorem HS.** If mu>1, some generic meridian about an irreducible component of Delta has nonidentity monodromy sigma with

    2 <= #supp(sigma) <= floor(mu/2).                       (HS1)

Thus the minimal degree of G (the smallest support of a nonidentity permutation in THIS action) is at most floor(mu/2). In particular an original plane Keller map is an automorphism if its monodromy action has all nonidentity supports greater than mu/2.

This is a necessary theorem about EVERY original plane Keller map, not an assumption of favorable monodromy. The following whole classes are excluded without a degree bound:

**Corollary AF.** A noninvertible original plane Keller map cannot have its sheet action permutation-isomorphic to a transitive subgroup of AGL_d(F_p) on F_p^d, for ANY odd prime p and any d>=1. The linear subgroup need not be solvable. More generally a Frobenius permutation action of degree mu>2 is excluded. The assertion is about the specified natural action, not the abstract isomorphism type of a group.

The proof also gives an exact residual statement in characteristic two, in Section 7. The field defining the ORIGINAL map remains C throughout; F_p here is only the finite set carrying a possible permutation action. It is not a reduction of F modulo p.

## 2. The exact pointwise refinement of the entire-boundary budget

We recall the proved input of normalization-boundary-budget.md, with every missing component retained. The boundary curves Z_j of X minus U are pairwise disjoint and have finite bijective normalizations nu_j:A^1 -> Z_j. Let D_j=pi(Z_j), and factor the restriction through its target normalization:

    A^1 --psi_j--> D_j^nu=A^1 --eta_j--> D_j,
    deg psi_j=f_j,    divisorial ramification index=e_j.

At t put z=nu_j(t), v=pi(z), and

    ell_j(t)=dim_C O_(X,z)/m_v O_(X,z),
    k_j(t)=ord_t(psi_j-psi_j(t)),
    b_j(t)=ell_j(t)-e_j k_j(t)>=0.

Only finitely many b_j(t) are nonzero. The previously proved exact identity is

    mu=1+M+B,   M=sum_j e_j f_j,   B=sum_(j,t) b_j(t).  (HS2)

For each DISTINCT image curve D in pi(X minus U), define

    m_D=sum_(j:D_j=D) e_j f_j,
    r_D(v)=# eta_D^(-1)(v), with r_D(v)=0 if v not in D,
    B_v=sum_(j,t:pi nu_j(t)=v) b_j(t).

**Theorem PF (every closed target point).**

    #F^(-1)(v)=mu-sum_D m_D r_D(v)-B_v.                 (HS3)

**Proof.** In a finite flat degree-mu fiber the sum of all local lengths is mu. Points in the original source have length one. Since the boundary components are disjoint and their normalizations bijective, their contribution is the sum of ell_j(t) over the indicated t, with no duplicate point counting. For a fixed point u of D^nu over v, the finite polynomial map psi_j has

    sum_(t:psi_j(t)=u) k_j(t)=f_j.

Sum ell_j=e_j k_j+b_j, first over t above u, then over all u above v, then over all boundary components mapping onto D. The boundary contribution is exactly sum_D m_D r_D(v)+B_v. Subtract it from mu. QED.

This formula includes singular image points, coincident images of different boundary components, omitted target values, and removed UNRAMIFIED sheets. It is not obtained by ignoring residue degrees or taking only generic fibers.

Two useful consequences are immediate but their precise scope matters:

(a) If every individual image curve through v has just ONE normalization point over v, then v is attained by F. Indeed, (HS2)-(HS3) give

    #F^(-1)(v)=1+sum_(D not containing v) m_D+B-B_v>=1.

Intersections between different individually unibranch image curves alone cannot be omitted values. An omitted value requires a self-identification in the normalization of at least one individual image curve. This is necessary, not sufficient for omission.

(b) If m_D>mu/2, its normalization is injective. Otherwise at a double identification the contribution m_D r_D(v) is already greater than mu. The same conclusion holds with any sub-weight of m_D, such as the ramified-sheet weight in Section 5, greater than mu/2.

## 3. No totally ramified point in the actual finite normalization

**Theorem NT.** If mu>1, every fiber of pi has at least TWO distinct points. More precisely, every boundary point z satisfies

    ell(z) <= mu-1.                                     (HS4)

**Proof.** Write z=nu_j(t), uniquely. Since k_j(t)<=f_j and all summands of (HS2) are nonnegative,

    ell(z)=e_j k_j(t)+b_j(t)
          <= e_j f_j+b_j(t)
          <= M+B=mu-1.

At a retained source point the local length is one, also at most mu-1. A fiber consisting of a single point would therefore have total length less than mu, contradicting finite flatness. QED.

This is a constraint on the NORMALIZATION fiber, not just on the original nonproper fiber; the latter may be empty. It is stronger than merely saying that the original affine Jacobian never vanishes. The proof is uniform in mu and does not require a Galois cover.

## 4. A sole branch curve must identify two normalization points

**Theorem IB.** If mu>1 and Delta has exactly one irreducible component D, the finite normalization D^nu -> D is NOT injective.

**Proof.** Assume it is injective. A ramified boundary component maps finitely onto D, so the target-normalization theorem recalled in Section 2 gives D^nu=A^1. A finite bijective complex normalization map is a proper continuous bijection, hence a homeomorphism. Therefore D is topologically contractible.

Use the Lin-Zaidenberg and Abhyankar-Moh-Suzuki theorem in the exact formulation of K. Palka, arXiv:1405.5391v2, Theorem A, page 1: an irreducible topologically contractible complex algebraic plane curve has, after a polynomial change of target coordinates, equation

    u^n=v^m,  gcd(n,m)=1, n>m>0.                       (HS5)

The smooth case is included. This is a QUOTED AND CHECKED primary theorem, not independently reproved here. Its hypotheses have just been established for the actual D. Composing the target with its polynomial automorphism changes neither field degree, fiber local lengths, nor connectedness. No new cover with a conjecturally plane source is introduced.

Let o=(0,0) in these coordinates. For every sufficiently small epsilon>0, the inclusion

    (B_epsilon(o) minus D) -> (C^2 minus D)

induces an isomorphism of fundamental groups. Here is an explicit topological proof rather than an assumption about local monodromy. Positive real weighted dilations

    (u,v) |-> (r^m u,r^n v), r>0,

preserve D. Every such orbit off the origin meets the Euclidean sphere of radius epsilon exactly once: its squared norm is |u|^2 r^(2m)+|v|^2 r^(2n), strictly increasing from zero to infinity. The intersection parameter varies continuously. The global complement is consequently homeomorphic to the link complement in that sphere times (0,infinity), and the small-ball complement to the same link complement times (0,1). Their inclusion induces the asserted isomorphism.

By Theorem NT, pi^(-1)(o) contains at least two points. For a sufficiently small ball about o, the finite proper inverse image separates into disjoint neighborhoods of these fiber points. The finite analytic algebra splits by the local idempotents; each summand has a positive constant rank equal to its local fiber length. Over the ball minus D, each summand is a nonempty finite etale cover. Thus the covering restricted to this local branch complement is disconnected, and its permutation monodromy is intransitive.

On the other hand X is integral, so pi^(-1)(Y minus D) is irreducible and its analytification is connected. The global finite etale covering therefore has transitive monodromy. The local-to-global fundamental-group isomorphism just proved makes the local and global permutation images identical, a contradiction. QED.

Unramified REMOVED sheets or other nonproper-value curves cause no problem here. The cover used is the entire pi^-1(Y minus Delta), not the original F restricted after deleting only its branch values. No claim that branch and nonproper loci coincide has entered.

## 5. From the entire boundary to a small-support generic inertia

For each distinct irreducible branch curve D, choose a generic smooth point away from all other branch components and exceptional images, and a small positively oriented transverse meridian. Its permutation sigma_D has, for every ramified boundary component Z_j mapping to D, exactly f_j disjoint cycles of length e_j. This follows from the tame local form (u,w)->(u^(e_j),w), after separating the f_j residue sheets. Every other sheet is fixed. Hence

    w_D:=#supp(sigma_D)=sum_(j:D_j=D,e_j>1) e_j f_j,
    0<w_D<=m_D,
    sum_(D subset Delta) w_D<=M<=mu-1.                 (HS6)

This is geometric generic inertia, not an arbitrary permutation chosen to fit a numerical graph. All ramification primes are removed, since the original F is etale. A branch curve exists when mu>1: otherwise pi is finite etale over all C^2, whose connected finite covers have one sheet. The trace criterion and all-four-identities consumer are in proof.md.

Suppose every w_D were greater than mu/2. Equation (HS6) allows at most one branch curve. For that curve, w_D<=m_D and Theorem PF(b) force injectivity of its normalization. Theorem IB forbids this. Therefore at least one w_D is at most floor(mu/2). A nonidentity permutation moves at least two points, proving (HS1) and Theorem HS. QED.

Do NOT strengthen HS to a bound on every branch weight individually. A component with w_D>mu/2 would have injective normalization, but additional small-weight branch curves can destroy the local-to-global isomorphism used in Theorem IB. The proof establishes existence of at least one small-weight branch, not that stronger assertion.

## 6. Entire all-degree permutation classes excluded

Let the actual sheet set be V=F_p^d and let a nonidentity affine permutation be g(v)=Av+b. If it has a fixed point, its fixed set is a translate of ker(A-I). This is a proper affine subspace, so it has at most p^(d-1)=mu/p points. If it has no fixed point its support is mu. For odd p, in either case

    #supp(g)>=mu(1-1/p)>mu/2.

This contradicts HS for any nontrivial original Keller map with this natural affine action. It proves Corollary AF in every dimension d of the finite vector space, even when the linear group is nonsolvable and even when the affine subgroup is not primitive. No classification of finite simple groups or classification of small transitive groups is used.

For a Frobenius permutation group, by definition a nonidentity element fixes at most one point. When mu>2 its support is at least mu-1>mu/2, again impossible. For mu=2, HS itself would require a nonidentity permutation moving at most one point, which is impossible. Likewise HS directly excludes mu=3. These last familiar low-degree exclusions are not advertised as new results or as a bound on polynomial degree.

The excluded class does NOT include all transitive groups of prime-power degree, all solvable groups, all possible imprimitive groups, or the symmetric and alternating actions. Abstract group isomorphism without the specified permutation action is insufficient. No assertion that the generic degree must be prime, or that the extension L/K is Galois, is made.

## 7. Exact binary-affine residual, not an omitted endpoint

Suppose mu>1 and G is contained in AGL_d(F_2) in its natural action. Every nonidentity affine element moves at least mu/2 points. Thus (HS6) allows exactly ONE branch curve D. Theorem HS forces its generic inertia support to be exactly mu/2.

An affine permutation with exactly mu/2 fixed points has a fixed affine hyperplane. After translation to a fixed point, its linear part has rank(A-I)=1. Write A=I+u lambda with lambda a nonzero linear functional. Invertibility over F_2 implies lambda(u)=0 (otherwise A(u)=0). Hence (A-I)^2=0 and A^2=I. The permutation is an affine transvection. It is the product of mu/4 disjoint transpositions, fixing the other mu/2 points; in particular d>=2. This is a statement about INERTIA, not an assumption that all elements of G are transvections.

By Theorem IB the normalization of D has a collision. At any such value v, r_D(v)>=2. Formula (HS3), with m_D>=w_D=mu/2, now forces ALL of the following:

    r_D(v)=2,   m_D=mu/2,   B_v=0,
    v is on no other boundary-image curve,
    #F^(-1)(v)=0.                                      (HS7)

Thus every normalization collision of this sole branch curve is an omitted original target value. There are no removed unramified sheets over D, because m_D=w_D. The remaining budget satisfies sum_(D'!=D) m_(D')+B=mu/2-1 and is not proved zero.

This is a sharply constrained but NOT excluded residual. The argument does not prove that every local branch at a collision is smooth, that the tangent-cover maps psi_j are unramified, or that its abstract ramification graph can be realized by a Keller map. Nor does it prove the counterexample exists. Attempting to transfer JC2 to an intermediate normal surface at this point would be circular.

## 8. Exact dimension gate and hostile control

The common normalization, trace pairing, and finite-flat fiber-length statements alone are not plane-specific. The decisive plane input is (HS2): the resolved-boundary argument gives disjoint affine-LINE normalizations, and the exceptional terms are a FINITE SUM of nonnegative point corrections. It gives (HS4) and then the local-to-global contradiction for a sole contractible branch. This is the first place that the three-variable control fails the needed conclusion.

On the ORIGINAL degree-three map in control-normalization.md, the smooth finite free normalization on c!=0 is

    C[b,c,c^(-1),t],   a=(ct^3-2t^2+bt)/2.

At (a,b,c)=(4/27,4/3,1), its fiber polynomial is

    ct^3-2t^2+bt-2a=(t-2/3)^3.

There is only one normalization point in this fiber, of local length THREE. All three sheets have coalesced at a removed point. This contradicts the would-be three-dimensional version of (HS4), even though the normalization is smooth and finite free.

The generic branch has one transposition, support two>3/2. Its actual transitive cubic group is S_3 (a transitive subgroup of S_3 containing a transposition), which is the natural AGL_1(F_3). Thus it falsifies a dimension-independent version of HS and AF exactly, not merely an approximation or localization. In normalization-boundary-budget.md its local-degree jump is carried by the hyperbola 3ct-2=0, isomorphic to C*, whose Euler characteristic is zero. It cannot be counted as a positive finite set of exceptional POINTS. This is why CMness, smoothness, or a free normalization basis is insufficient.

For a triangular automorphism and its compositions, mu=1, the boundary and branch are empty and none of HS's conditional nontrivial-cover conclusions is invoked. In characteristic p the Artin-Schreier map (x,y)->(x^p-x,y) is a finite etale degree-p cover with Jacobian -1, showing why characteristic zero and finite-cover triviality cannot be omitted. It does not test the complex theorem by changing its base field silently.

## 9. Source, computation, and next universal implication

The mathematical inputs are: the full normalization and all-four-identities suffix in proof.md; the proved entire-boundary theorem at aefe0036; tame DVR ramification and finite-flat local-length conservation as reconstructed there; and the primary contractible-curve classification in Palka, arXiv:1405.5391v2, Theorem A (page 1, checked in text and screenshot). Basic finite-cover topology, weighted radial parametrization, and affine fixed-space counting are proved explicitly above.

The degree-six irreducible-branch precedent was read before claiming this extension. Its statements are not independently certified here and no small-group enumeration from it is needed. The uniform proof and all-degree affine exclusions above do not by themselves establish historical novelty. No independent mathematical reviewer, agent team, Lean kernel, or external comparator ran. Finite affine-group and polynomial checks, when recorded, are only regressions of the explicit identities and support counts; the written geometric proof is essential.

The first remaining universal implication is NOT existence of a finite carrier or a nonnegative budget. It is a realizability or exclusion theorem that rules out the SMALL-SUPPORT inertia now forced by HS while retaining the original source A^2. Symmetric actions with transpositions, alternating actions with small cycles, and the binary-affine residual are not excluded. A normal closure or a quotient surface is not automatically another plane Keller source. No protected same-map support-removing operation has yet been supplied.
