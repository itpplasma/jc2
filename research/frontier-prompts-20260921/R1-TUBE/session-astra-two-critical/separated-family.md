# A uniform separated-cluster R1 theorem

2026-09-21. AUTHOR-PROOF; independent review pending. This is a proper infinite subfamily theorem, not closure of C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION. It does NOT use the withdrawn general real-frontier lemma in the historical revision of two-critical-repair.md.

## 1. Exact statement

For each integer m>=4 and a in C put

    p_a(t)=t^m+a*t^(m-1),        Q(t)=t^m(1+t).

For a!=0, assume the reduced image C_a of (p_a,Q) has exactly one nonnodal finite singularity, the unibranch point at t=0, and all other finite singularities are ordinary nodes. The assertion that this point is unibranch includes the requirement that it has no second normalization preimage.

**Theorem S.** Every such C_a is canonical R1 at coordinate degrees (m,m+1), and the actual local complement inclusion at its unique bad point surjects onto pi1(C^2 minus C_a). For any polynomial Keller map whose COMPLETE reduced nonproper divisor is this C_a and whose field degree is mu>1, a connector inside its actual normal-circle tube gives rho(K_1)=rho(G). The original-source consumer C/284--285 then gives a contradiction. The member a=0 is separately excluded by a collapsed-fibre argument.

No upper bound on m and no reality condition on a are imposed. There is no assertion that arbitrary R1 curves admit this form, nor that a complete Keller source realizing one of these curves exists. The theorem is an implication on any such original source. The actual Keller degree mu is not the projection degree m+1.

## 2. Normalization, the singularity, and full canonical R1

Monicity makes t integral over C[p_a,Q]. The extension degree [C(t):C(p_a,Q)] divides both m and m+1 and hence equals one. Thus A1 is the actual finite birational normalization.

For a!=0, the orders at zero are m-1 and m. They are coprime, so the branch has semigroup <m-1,m> and conductor

    M=(m-1)(m-2),        delta=M/2.

One can verify the conductor without assuming a monomial analytic normal form: every integer >=M is a nonnegative combination of m-1 and m; successive leading-term cancellation by monomials in p_a,Q puts every series of order >=M into their complete local algebra. Below the conductor no equal-order distinct monomials occur early enough to introduce an extra value. This proves the stated semigroup and conductor for the actual algebra.

Let A=C[[p_a,Q]]. Products of two nonconstant generators have order at least 2(m-1)>=m+2. Therefore modulo t^(m+2), the entire A is spanned by 1,p_a,Q. A polynomial f of degree <=m belonging to A has

    f=alpha+beta*p_a+gamma*Q  (mod t^(m+2)).

The coefficient of t^(m+1) forces gamma=0. Since f and alpha+beta*p_a both have degree <=m, they are equal. Conversely 1,p_a belong to A. By hypothesis every other finite singularity is a node, which is resolved in the canonical definition. Consequently the FULL canonical space is

    L0=I intersect C[t]_(<=m)=span(1,p_a),

exactly the shear space. This is the canonical full-local-algebra definition, not a conductor-weight proxy. The restriction m>=4 is used in 2(m-1)>=m+2; the proof does not silently include m=3.

The derivative formulas are

    p_a'=t^(m-2)(m*t+(m-1)*a),
    Q'=t^(m-1)((m+1)*t+m).

Write c=-m/(m+1). There is an extra common derivative zero only at

    a_star=m^2/(m^2-1).

It would create another nonimmersive normalization point, forbidden by the stated profile. The only other Q=0 parameter is -1, and p_a(-1)=(-1)^(m-1)(a-1); hence a=1 is also outside the assumed profile. These cases are not claimed away. The Q-fold at c may lie at an ordinary node for some otherwise admissible a; the complex-transport argument below deliberately does not exclude that case.

## 3. Exact all-degree collision equations and small-parameter exhaustion

For distinct nonzero parameters u=z*t, equality of Q and p_a gives

    t=-(1-z^m)/(1-z^(m+1)),
    a=(1-z^m)^2/((1-z^(m-1))(1-z^(m+1))).                 (1)

Put S_j(z)=(z^j-1)/(z-1). The right sides are -S_m/S_(m+1) and S_m^2/(S_(m-1)S_(m+1)). For each nontrivial m-th root of unity zeta, S_m has a simple zero while

    S_(m-1)(zeta)=-1/zeta,       S_(m+1)(zeta)=1.

Thus a has a zero of exact order two there. After a=b^2, the implicit-function theorem produces two analytic branches near each zeta. On them,

    (t/b)^2 -> -1/zeta.

The 2(m-1) limiting t/b values are all distinct and nonzero. Hence for every sufficiently small nonzero a there are 2(m-1) distinct nonzero collision parameters, all of order O(sqrt(|a|)), with partners specified by (1).

For exhaustion define the divided-difference resultant

    R_a(t)=Res_u((p_a(t)-p_a(u))/(t-u),(Q(t)-Q(u))/(t-u)).

Its degree is m(m-1) and its leading coefficient is a nonzero constant independent of a: take the leading homogeneous divided differences, whose root-ratio factors have coprime degrees m,m+1. For a!=0,1 the local order at t=0 is M. Equivalently use the m local Q-roots: each of the m-1 companion differences of p_a has order m-1 and division by t-u subtracts one. The remaining Q-root near -1 contributes a unit. Thus

    R_a=t^M D_a,           deg D_a=2(m-1).                (2)

The division is polynomial in a since the lower coefficients vanish on a nonempty parameter open set. The 2(m-1) parameters already constructed exhaust D_a, and their distinct leading limits make them simple for all sufficiently small nonzero a.

A simple nonzero resultant root has exactly one partner and transverse intersection. Indeed either divided difference defines a finite free algebra over the t-line, and the resultant is the determinant of multiplication by the other. At a simple zero the local cokernel has length one, hence there is one partner with intersection length one. The derivative gcd rules out a diagonal partner. The divided-difference Jacobian is a nonzero scalar multiple of the two tangent-vector determinant; length one makes this determinant nonzero. Thus every pair is an ordinary node, not a tacnode or a triple point.

This proves, for every fixed m, existence of arbitrarily small positive real a with exactly m-1 nodes and the stated cusp. It is an analytic all-degree exhaustion argument, not extrapolation from a finite computation. By taking a sufficiently small, every nodal normalization parameter satisfies |t|<1/16. Its Q-value then has modulus at most (17/16)*16^(-m).

## 4. A fixed seed disk prevents hidden outside conjugation

Fix one such small positive real a with a<=1/4. Put

    delta_m=3/(8*4^m),       B={|x|<=delta_m},
    D={|y|<=3*4^(-m)}.

Here x=Q and y=p_a. On |t|=1/4,

    |Q(t)| >= (3/4)*4^(-m) > delta_m.

Rouche's theorem therefore puts exactly m roots of Q(t)=x in |t|<1/4 for every x in B, counted with multiplicities. On |t+1|=1/4,

    |Q(t)| >= (1/4)*(3/4)^m > delta_m,

so the remaining root is in |t+1|<1/4. The two parameter disks are disjoint and account for all m+1 roots.

For a<=1/4, the first m roots satisfy

    |p_a(t)| <= 4^(-m)+a*4^(-(m-1)) <= 2*4^(-m),

whereas the outside root satisfies

    |p_a(t)| >= (3/4)^(m-1)*(3/4-a)
               >= (1/2)*(3/4)^(m-1) > 3*4^(-m).

Thus the FIXED disk D contains precisely the m seed punctures over every regular x in B, and its boundary is always disjoint from the actual curve. All nodes have |Q|<delta_m/2 by the bound of Section 3. In particular all their punctures lie inside D. The outside root never crosses its boundary.

Choose a sufficiently small regular x_epsilon near zero. All seed punctures then lie in a still smaller vertical disk inside a local representative of the cusp, chosen to exclude every other singular point. Fix a basepoint y_* on the empty boundary of D. An empty collar identifies the full based punctured D group with the cusp-contained punctured disk group. Transport from x_epsilon to

    x_*=sign(Q(c))*delta_m

along any path in B avoiding its finite discriminant. The root motion is supported inside the fixed D and can be realized by an isotopy fixed on its boundary. Therefore the whole based seed subgroup image H at x_* is the transported image of the cusp-contained group along this actual boundary path.

This step permits arbitrary braiding INSIDE D, including every small node. It never reroutes a cut across an outside puncture. It is exactly the extra geometric separation absent from the withdrawn general real-frontier draft.

## 5. The clean terminal fold absorbs the one remaining puncture

The other critical value is

    v=Q(c)=(-1)^m*m^m/(m+1)^(m+1).

Its modulus exceeds 2^(-(m+1)) (evaluate |Q| at -1/2 on the critical interval), and delta_m<2^(-(m+1)). On the real interval from x_* to v there are no projected nodes, since all nodal values lie in |x|<delta_m/2, and there are no critical values before v.

Two real normalization roots in (-1,0), one approaching -1 and the other zero as x approaches zero, coalesce at c. Their y=p_a values are real. A nonreal normalization root could have real y only if its conjugate gave the same image, creating a node on this interval; there are none. Thus all other nonreal punctures stay off the real axis. Any additional real puncture keeps its order, because changing order would create a collision.

At c, a!=a_star gives p_a'(c)!=0, Q''(c)!=0, and the nodal-value bound excludes any other branch at its image. This is a globally smooth simple fold. Just before v its two real y-values are adjacent and separated from every other puncture; the same holds all the way back to x_*. Their straight real interval is therefore the ACTUAL transported vanishing arc, disjoint from every other puncture. There is no guessed twisting word.

At x_* take a thin convex disk E around this interval. It contains exactly the fold's two endpoint punctures. One lies in D and one outside D; D intersect E is a disk containing exactly the common endpoint, and D union E is a disk containing all m+1 punctures. Use one basepoint in the overlap and move the entire previously based configuration there along one common path. Ordinary based van Kampen gives a fibre group generated by H and the outside meridian b. The actual smooth-fold relation, in the two-meridian basis adapted to E, identifies b with its seed partner a_0 in H. Thus the generic fibre image is H.

For this fixed monic image equation, the generic fibre group surjects onto G=pi1(C^2 minus C_a): over the finite discriminant complement it generates together with base lifts; a monic root-bound section over each restoring base disk contracts those base lifts when the exceptional fibres are restored. This is the direct fixed-polynomial argument of C/267 and C/280, not transfer from a universal coefficient space.

Consequently G=H. Since H was transported from a disk in the cusp local complement, that local image is all of G. This proves the geometric theorem for the small positive real members.

## 6. Every admissible complex parameter is connected to the separated member

The residual D_a in (2) has fixed degree and nonzero constant leading coefficient. For a!=0,1,a_star, require

    D_a(0)!=0,          Disc_t(D_a)!=0.                   (3)

By the local length argument in Section 3, (3) is equivalent to the required ordinary residual nodal profile. There are no other nonimmersive parameters by the derivative formulas. Hence the allowed nonzero parameters form a nonempty Zariski open U in the affine a-line, obtained by deleting finitely many points. The small real members prove that these discriminant polynomials are not identically zero. Every original parameter in the theorem's scope is in U.

In particular U is path connected. Choose a piecewise analytic path in U from the original a to a separated small real member. DO NOT remove parameters merely because Q(c) becomes a nodal projection value or because c becomes a normalization preimage of a node: those are projection coincidences, not a change in the intrinsic cusp-plus-nodes profile. No globally smooth fold is required on the original member, only on the separated member used to construct paths.

Along this path the cusp has fixed semigroup <m-1,m>, the m-1 nodes stay ordinary and distinct, and there is one point at infinity. The degree-(m+1) projective parametrization has orders (1,m+1) in its infinity chart: the curve is smooth there and has fixed contact m+1 with the line at infinity.

Here is the marked transport needed, rather than an unmarked group isomorphism. Resolve the cusp by its fixed Euclidean point-blowup sequence; the nonzero leading coefficient a prevents any change of its characteristic. Resolve each labelled ordinary node by one blowup. Resolve the contact with the line at infinity by its fixed sequence. On a sufficiently small parameter neighborhood the centres are analytic sections, and distinct centres remain disjoint. This produces a proper family of smooth resolved surfaces with a relative simple-normal-crossing divisor, including every exceptional component and the labelled infinity divisor. A horizontal vector field tangent to all divisor strata exists in normal-crossing coordinates; partition of unity patches these lifts. Properness integrates them over a small parameter interval. Since every exceptional fibre is preserved as its labelled union, the resulting homeomorphism descends through blowdown. Concatenate over the compact path.

The resulting ambient homeomorphism of (P2,C_a union line at infinity) transports local complement inclusions and continuously carries positive normal disks and their tubes. Pulling the separated member's actual paths back proves local surjectivity for the original curve. This construction does not assert that a Keller map deforms along the path.

Primary literature comparison checked on 2026-09-21: Parusinski--Paunescu, *Arc-wise analytic stratification, Whitney fibering conjecture and Zariski equisingularity*, Advances in Mathematics 309 (2017), 254--305, DOI 10.1016/j.aim.2017.01.016, Theorems 2.1--2.2. Their analytic-family hypothesis is reduced discriminant equal to a coordinate power times a unit. Locally our fixed Puiseux/contact data and nonzero characteristic coefficients satisfy that hypothesis. This supplies a local comparison only; the infinity marking and proper blowdown descent above are not omitted in reliance on the citation. Novelty is not claimed established.

## 7. Same actual tube, original source, and the a=0 boundary

For the original member the single bad local image is G. Let P be the actual normal-circle tube of its smooth curve and choose a connector inside P from its basepoint to a local tube point near the cusp. P is connected. Replacing the connector used in the geometric construction by this connector conjugates the ONE image G and leaves it G. This is legitimate for a surjective single local group; it is not C/285's invalid independent rewhiskering of several proper groups.

Now keep the original polynomial Keller source, finite normalization, complete divisor, original sheet set Omega and action rho. C/284--285 applies with k=1 and N=m-1, yielding

    n_1=1,       n_1=|R intersect Fix(rho(K_1))|.

But rho(K_1)=rho(G), and a connected transitive action on mu>1 sheets has no global fixed sheet. Contradiction. All nodes are still present in the source Euler ledger; none was discarded by the small-real model or the topological transport.

At a=0, p=t^m and Q=t^m(1+t). The p=0 fibre consists only of t=0; all m generic p-fibre punctures collapse into its local group. The same fixed-polynomial fibre-surjection proof gives local surjectivity. This handles a=0 separately; its different cusp semigroup <m,m+1> is not transported through an equisingular path from a!=0.

## 8. Controls, review obligations and the open parent

The proof uses a proved fixed disk and an actually empty final corridor. It neither asserts that every ramification tree embeds in this way nor transports across an uncontrolled conjugate-seed node. The S4 cut countercontrol in the accompanying checker explains why that distinction is material.

The numerical value a=1/1000000 has been checked exactly for m=4,5,6,7: the resultant residual is squarefree of degree 2(m-1), the canonical low-jet space has dimension two, and a rational Rouche inequality puts every residual root inside |t|<1/16. These finite calibrations are NOT the universal proof; Sections 2--6 supply the all-degree arguments. Python 3.13.5 and SymPy 1.14.0 were used. The checker does not certify topology or a Keller realization.

Fresh review must reconstruct: the all-degree collision exhaustion; the exact-profile parameter open set; the fixed-D based subgroup transport and D/E fold overlap; the marked simultaneous resolution including infinity; and the k=1 source composition. This packet is AUTHOR-PROOF, not independently reviewed.

The assigned UNIVERSAL R1 producer remains OPEN. In particular a=1, a=a_star and more general multibad configurations are outside this theorem's assumptions; no claim is made that every surviving R1 member can be reduced to this family. `multi-fold-boundary.md` already forbids one naive affine reduction. The next genuine step is a multi-cluster source theorem with actual compatible tube connectors, not extending a finite table.

Write base: live main 58323c98fdca759207f49c58e9f932f53c8d32d7. The inspected new r1-wall-closure.md concerns reduced degree r=1, not canonical rigid R1 and does not duplicate this theorem. Shared PLAN.md and the authoritative proof graph are not edited.
