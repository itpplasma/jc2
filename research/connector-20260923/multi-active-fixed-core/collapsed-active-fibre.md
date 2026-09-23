# No singleton normalization fibre: a stronger collapsed-active-support exclusion

23 September 2026. **AUTHOR-PROOF; independent review required.** Same original-source carrier as proof.md. Initial source snapshot 35209b2a, dependency refresh 1fb50c18, first packet commit 4dee09ab. No authoritative statuses changed.

## 1. The additional actual-source theorem

Let F:X=A2_C -> T=A2_C be a polynomial Keller map, pi:Y->T its full finite normalization, and B the COMPLETE active branch support (images of every missing prime with normal index greater than one). Suppose B is nonempty. In one polynomial target coordinate system (x,y), assume every active component has a finite birational polynomial normalization eta_i(t)=(p_i(t),q_i(t)), with p_i nonconstant.

**Theorem C (one-target-point active collapse).** There do not exist a,b in C such that

    p_i(t)=a  ==>  q_i(t)=b                         (C)

for every active component i and every t. Equivalently, the whole active curve B has its x=a fibre supported at the single target point (a,b).

Unlike proof.md Theorem A, p_i^{-1}(a) may have SEVERAL normalization points. Unlike the concurrent one-fibre-active-core theorem, B may have SEVERAL active components. The inactive part of the full nonproper divisor is completely unrestricted. Smoothness of Y, residue degree one, coprime degrees and a chosen infinity type are not assumptions.

Theorems A and C are complementary: A allows several target points but one normalization point per component; C allows arbitrarily many normalization points but one target point in total. Neither claims an arbitrary projection fibre can be moved into these forms.

## 2. A short old-budget consequence: every finite-normalization fibre has at least two points

Assume mu=[C(X):C(T)]>1. Write a_j for the normal index of every ORIGINAL missing prime M_j, including those of index one; f_j for its residue degree. Keep the actual normalized maps

    M_j^nu=A1 --psi_j--> D_j^nu=A1,

of polynomial degree f_j. At t on M_j^nu put z=nu_j(t),

    ell_j(t)=length(O_(Y,z)/m_(pi(z))O_(Y,z)),
    k_j(t)=local degree of psi_j,
    b_j(t)=ell_j(t)-a_j k_j(t).

The banked entire-boundary budget is

    mu-1 = sum_j a_j f_j + sum_(j,t) b_j(t),
    b_j(t)>=0.                                      (1)

This identity and nonnegativity are NOT claimed as new. They are printed in docs/normalization-boundary-budget.md (B1), and the later genus-drop budget records the same whole-source conservation. The following reconstruction fixes the exact hypotheses, rather than relying on a green label:

(a) A finite normal surface over the regular target surface is Cohen--Macaulay of the same local dimension, hence finite locally free by miracle flatness. Its rank is mu; the sum of local fibre lengths is mu at every target point. This is specific to a normal SURFACE for the Cohen--Macaulay step.
(b) Near a point of M_j, approach the image along the individual branch selected by psi_j(t). There are k_j(t) nearby points of M_j above a generic nearby target point, each of local degree a_j. Conservation of the local degree of the proper finite summand gives ell_j(t)>=a_j k_j(t). This proves b>=0. All jumps occur at finitely many points on these fixed curves.
(c) Integrate the constructible local-length function ell on Y with compactly supported Euler characteristic. Its finite pushforward is the constant mu on T. On X it is one. The disjoint original missing primes have normalization maps that are finite bijective, hence homeomorphisms, from A1. Therefore

    mu = chi_c(X)+sum_j [a_j+sum_t(ell_j(t)-a_j)].

The exact polynomial identity sum_t(k_j(t)-1)=f_j-1 converts this to (1), since chi_c(X)=1. No selected subunion replaces the original boundary. This is the original proof of the budget, restated to delimit its use.

For any missing point z=nu_j(t), k_j(t)<=f_j and all terms in (1) are nonnegative. Consequently

    ell_j(t)=a_j k_j(t)+b_j(t)
             <=a_j f_j+b_j(t)
             <=mu-1.                                (2)

For a point in X the local degree is one, also less than mu. Since all fibre lengths sum to mu, no fibre of pi can be supported at a single point.

**Lemma N.** The FULL finite normalization pi:Y->T of a hypothetical noninvertible plane Keller map has at least two distinct points over EVERY target point. Equivalently, no full local complement-monodromy action on the mu sheets is transitive.

This is a consequence of an existing budget, not a new conjectural producer. It is a statement about pi, NOT about the nonproper original map F. A fibre of F may still have one or zero points while the other normalization points are missing. In particular the lemma does not prove surjectivity of F.

There is an independent reading from proof.md: at a unibranch point of active B, the positive-Euler identity gives an etale singleton orbit; at a multibranch point the nontrivial branch-supported local factors have disjoint supports and cannot form a transitive local group. The budget argument above is shorter and does not require that factorization.

## 3. Proof of Theorem C on the actual branch complement

Use the connected finite etale cover pi over T minus B, with its transitive action rho. Inactive components of the nonproper divisor are not branch components of pi, so they do not have to be deleted here. Nothing asserts that the original source itself is finite over T minus B.

Each p_i is finite. Thus the equation of B is monic in y. Under (C), as x approaches a, all its generic vertical punctures tend to the SAME target point (a,b). There is no finite-base escape because all p_i are polynomials. On a sufficiently close regular vertical line every puncture lies in one disk inside one small ball around (a,b).

The disk-meridian generators of that fibre lie in the local complement ball. Monic affine Zariski--van Kampen gives surjectivity of the generic-fibre group onto pi_1(T minus B), exactly as reconstructed in proof.md section 4 and in C/267. Hence the WHOLE local group at (a,b) surjects onto the global group. Its image under rho is transitive on all mu sheets.

For a finite normal map, local monodromy orbits correspond to the distinct points of the full fibre, with orbit sizes the local degrees. Thus this transitivity says that pi^{-1}(a,b) is a singleton, contradicting Lemma N. This proves Theorem C. No separate rewhiskering of local branches occurs anywhere in this argument.

## 4. Consequences for the old polynomial-twist mechanism

**Corollary C1 (sole active nonconstant twist).** Let B have exactly one active component, normalized by (p,q), p nonconstant. If

    q(t)=A(p(t))+C(p(t))*h(t),
    A,C in C[x], h in C[t], deg C>=1,

then no such noninvertible Keller source exists, even with arbitrary inactive components and singular Y. Choose any complex root a of C and put b=A(a). Condition (C) is immediate for EVERY root of p(t)=a, not only a unique root.

This strictly removes the unique-normalization-preimage restriction from the concurrent one-fibre-active-core theorem in the collapsed-target case. It is also the inactive-decoration extension of C/267's old nonconstant-twist exclusion. It does not produce a twist representation for an arbitrary active curve.

**Corollary C2 (simultaneous twists).** The same holds for any finite number of active components when

    q_i=A_i(p_i)+C_i(p_i)h_i,

and one a satisfies C_i(a)=0 and A_i(a)=b for all i, for one common b. The C_i, h_i and degrees may differ. All inactive components remain arbitrary.

**Corollary C3 (lower-degree template).** In C1, if deg h<deg q and deg p does not divide deg q, then C must be nonconstant: otherwise the top degree of q would have to come from A(p), which is divisible by deg p. Thus such a supplied lower-degree template is excluded for a sole ACTIVE curve, not only a complete irreducible nonproper divisor. This is the older polynomial-twist R2 TEMPLATE, not the unrelated two-missing-prime R2 cell label.

Polynomiality matters. With p=t(t-1), C(x)=x and rational h=t/p, q=t has different values at the two roots of p=0; C1 does not apply. A generic curve need not possess any a,b satisfying (C).

## 5. Controls and exact remaining gap

- Fold cusp (z,w)->(w,z^3+wz): its finite map has a singleton fibre of length three at the origin. The etale source is C x C*, not the marked A2. Its one missing critical curve has a=2,f=1 and b=1 at the cusp, so the correct Euler formula is 3=0+2+1. Resetting that zero Euler characteristic to one is precisely the forbidden step. Lemma N therefore does not exclude this valid control.
- Three-dimensional control: its boundary is a surface and the exceptional local-length jump can live on a set of Euler characteristic zero. The positive finite sum (1) is not supplied. Nothing in this packet asserts the higher-dimensional JC.
- Arbitrary nonproper support: only the ACTIVE support is allowed in the monic branch-complement argument. An omitted unramified curve is retained in (1), not discarded from the accounting.
- Local branch generation: the proof uses an actual surjection of the WHOLE local group. No normal-generation/ordinary-generation substitution occurs.
- No proof is supplied that every surviving R5/R6/R7 active support has a common collapsed fibre, a polynomial twist, or a common-power coordinate. No top-level cell is promoted by this manuscript.

The next source-specific producer can aim at either common-fibre condition A or C, or at fixed-core invariance in proof.md, instead of first forcing all but one active component to disappear. These are alternative sufficient mechanisms, not a claim that any is automatic.

## 6. Priority and dependency receipt

C/one-fibre-r2-source-exclusion-20260921.md already proved the complete-irreducible nonconstant-twist theorem. Its local geometric surjection works for any monic curve. The contribution here is the exact transfer through the FULL finite normalization to an arbitrary active subunion of a larger nonproper divisor, using (2). The one-active pure-power application appeared concurrently at 1fb50c18 and is credited. The no-singleton inequality is a direct old-budget consequence; no novelty for it is asserted.

All source hypotheses are frozen as in proof.md. This argument and its geometric transfer require fresh independent review. Algebraic/checker agreement is not that review.
