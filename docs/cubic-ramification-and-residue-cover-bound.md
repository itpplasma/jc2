# Index-three ramification has residue-cover degree at most two

9 September 2026. Research base: `itpplasma/jc2@532d4988afe112df2d4aa1777cd2807d844daac4`.

**PROVED HERE, as an author paper argument using the banked QS/QSE, ZC and boundary-budget theorems. Independent review passed with scope: the C3 deductions are valid conditional on the cited QS/QSE/ZC, boundary-budget, PF/IB, and plane-source inputs; that review does not independently certify those inputs or historical priority.** See [the scoped review](../research/jobs/COVERING_GLOBAL/r4-residue/c3-author-review-20260925/review.md). Original unrestricted JC2 remains OPEN. The new restriction is uniform in the generic field degree and in the polynomial degrees. It is not a low-degree search and does not assume that every boundary component has index three.

## 1. Original carrier, conventions and statements

Let F=(P,Q):U=A^2_C -> Y=A^2_C be an arbitrary polynomial map with det JF in C*. Let pi:X -> Y be the full finite normalization in C(x,y)/C(P,Q), and use the original open immersion U -> X. Write mu for this field degree. The existing proofs give finite local freeness of degree mu, pairwise disjoint reduced boundary components E_j=X minus U, and finite maps

    E_j=A^1 --psi_j--> D_j^nu=A^1 --eta_j--> D_j,
    f_j=deg psi_j,           e_j=divisorial ramification index.

At t in E_j, z=t and v=pi(z), retain

    ell_j(t)=dim_C O_(X,z)/m_v O_(X,z),
    k_j(t)=local degree of psi_j,
    b_j(t)=ell_j(t)-e_j*k_j(t) >= 0.

Only finitely many b_j(t) are nonzero. All boundary components and selected individual branches are retained. An image point can have several normalization preimages, which are not identified in this proof. The integers e,f,k,ell,mu are not polynomial degrees.

**Theorem C3.** For EVERY component E with e=3, its residue-cover degree satisfies

    f in {1,2}.                                           (C3.1)

If f=2, then X is smooth along the entire E, psi is affine-equivalent to t -> t^2, and its unique critical point maps to an individual target branch with one Puiseux pair (m,2m-1), for an integer m>=2. At this point

    k=2,        ell=4m,        b=4m-6.                    (C3.2)

At every other point of E, k=1. Its entire contribution to the fixed boundary budget is

    3f+sum_t b(t) = 4m + 2 sum_(q != q0) beta(q) >= 8,    (C3.3)

where q0 is the critical value in D^nu, and beta(q) is specified intrinsically in Section 6. In particular an original plane Keller map possessing such an e=3,f=2 component has

    mu >= 11.                                             (C3.4)

This does NOT say that every noninvertible plane Keller map has degree at least eleven. It is a restriction on maps containing the stated component.

**Local theorem RC, in every index.** At a smooth point of X on a ramified boundary component with e>=2, if rank d(pi)=1, then k=1. For a selected branch of multiplicity m,

    ell=(e-1)m+1,       b=(e-1)(m-1).                     (RC)

For m=1 it is the smooth cyclic germ; for m>=2 the branch has one Puiseux pair (m,(e-1)m+1).

Neither theorem asserts that the boundary is empty, that pi is etale everywhere, or that the original F is invertible.

## 2. Exact imported project inputs and dimension gate

We use the following already printed author theorems, not additional hypotheses on F:

- QS: every E_j is a smooth affine line and contains at most one singular point of X. At a singular point on an e=3 component, the actual pair is 1/2(1,1).
- QSE in that e=3 case: k=1, the selected image branch has pair (m,2m-1), ell=2m and b=2m-3, with m>=2.
- The entire-boundary and pointwise identities, nonnegativity of b, and IB: a sole branch curve of a nontrivial finite normalization cannot have injective normalization.
- ZC and its converse: a smooth selected image branch is exactly the local cyclic model and has b=0.

These inputs are in `ramification-controls-normalization-singularities.md`, `zero-correction-cyclic-germs.md`, `normalization-boundary-budget.md` and `uniform-small-support-monodromy.md` at the research base. Their review boundary remains author-proof-review-pending; this note is not a new independent certification of their complete dependencies.

The plane input is substantive: the actual source compactification gives endpoint rational chains, not arbitrary normal surface germs. Orevkov's unrestricted Lemma 2.1 supplies that resolution. Borisov's Theorem 3.4 explicitly records the at-most-one affine singular point per dicritical. QS/QSE supply the pair, character and local map adapters used here. The smooth rank-zero calculation below is supplied in full rather than assumed from those sources.

## 3. Proof of RC: all corank-one points, not only e=2

Fix a smooth source point and translate its image to zero. Since the differential has rank one, analytic source and target coordinates write pi as

    (z,w) |-> (z,G(z,w)).

Subtract G(z,0) in the second target coordinate. Thus G(z,0)=0, without changing G_w. The only local ramification prime is E: the original U is etale, other boundary components are disjoint, and the trace cokernel has no isolated support. Hence G_w is a local equation of E to power e-1 times a unit.

If z restricted to E has nonzero derivative, write E as w=h(z). Integrating G_w=(w-h(z))^(e-1)a(z,w) and subtracting G(z,h(z)) shows that the second coordinate is (w-h(z))^e times a unit. Taking its local analytic e-th root gives the cyclic germ. This proves the m=1 branch of RC.

Otherwise smoothness of E gives E={z=h(w)}, with h(0)=h'(0)=0. We have

    G_w(z,w)=(z-h(w))^(e-1)a(z,w),       a(0,0)!=0.       (3.1)

The function h is not identically zero: otherwise G(0,w)=0 and pi would contract the curve z=0, contrary to finiteness. Write h(w)=c*w^m+O(w^(m+1)), m>=2, c!=0. Setting z=0 in (3.1) and integrating gives

    ell=ord_w G(0,w)=(e-1)m+1.                          (3.2)

On E, the two image coordinates are h(w) and G(h(w),w). The exact second expression is

    integral_(t=0)^w (h(w)-h(t))^(e-1)a(h(w),t) dt.

Its first coefficient, at order (e-1)m+1, is

    c^(e-1)*a(0,0)*integral_0^1 (1-t^m)^(e-1) dt != 0.  (3.3)

The last integral is a positive rational number; only this finite coefficient is being integrated, not a proposed inverse series. Therefore the image orders are m and (e-1)m+1. Their gcd is one. The degree k from the smooth E to the normalization of its image divides both orders, so k=1. These coprime first orders also give exactly one Puiseux pair. Subtracting e from (3.2) proves RC. QED.

This does not apply at rank-zero points, even when the source surface is smooth.

## 4. Complete smooth rank-zero calculation when e=3

At such a point choose smooth coordinates (u,v) with E={u=0}. Write the translated finite map as (F,G). Both coordinates have order at least two, while

    Jac(F,G)=u^2 times a unit.                           (4.1)

Their quadratic initial forms therefore have nonzero Jacobian proportional to u^2. Write them as

    F2=A*u^2+B*u*v+C*v^2,
    G2=D*u^2+E0*u*v+F0*v^2.

The zero uv and v^2 coefficients of their Jacobian give AF0=CD and BF0=CE0. Its nonzero u^2 coefficient gives AE0-BD!=0. If C!=0 the first two equalities make AE0-BD zero; if C=0,F0!=0 they make A=B=0. Hence C=F0=0. Both quadratic forms have the common factor u, and their residual linear forms are independent.

Choose a generic linear target coordinate f. It has a nondegenerate quadratic part u(alpha*u+beta*v), beta!=0, and can simultaneously be chosen generic on the selected image branch. These are nonempty open conditions on the same coefficient space. The nodal germ f=0 has two smooth transverse branches. Their defining functions give analytic coordinates (a,b) with

    f=a*b.

Choose a to be the branch tangent to E. Then E has equation a=H(b), with H=c*b^l+O(b^(l+1)), l>=2 and c!=0. The order is finite because f was chosen nonconstant on the image of E. Complete f to target coordinates (f,g). In these exact coordinates (4.1) is

    b*g_b-a*g_a=(a-H(b))^2 A0(a,b),   A0(0,0)!=0.        (4.2)

Subtract from g its convergent diagonal series sum_j g_(j,j)*(a*b)^j, using a triangular analytic TARGET coordinate change. This leaves (4.2) unchanged. Assign weights l to a and 1 to b. The Euler operator on the left acts on a^i*b^j by j-i, so after removing its diagonal kernel, all parts of g below weight 2l vanish. Its weight-2l part is exactly

    A0(0,0)*[-a^2/2 - 2c*a*b^l/(l-1)
                         + c^2*b^(2l)/(2l)].            (4.3)

On E its coefficient at b^(2l) equals

    -A0(0,0)*c^2*(l+1)^2/[2l(l-1)] != 0.                (4.4)

Thus the exact orders of the two image coordinates on E are

    ord f|E=l+1,            ord g|E=2l.                 (4.5)

In particular

    k divides gcd(l+1,2l)=gcd(l+1,2), so k=1 or 2.       (4.6)

There is also an exact colength calculation. Restrict (4.2) to the a-axis and b-axis. The orders of g(a,0) and g(0,b) are respectively 2 and 2l. The finite-fiber length on the smooth source is the intersection number

    ell=I_0(ab,g)=2+2l=2(l+1)=2*k*m,                    (4.7)

where m=(l+1)/k is the multiplicity of the selected branch, since f was generic there.

If k=1, then m=l+1>=3, ell=2m, b=2m-3. In the chosen generic image coordinate its FIRST characteristic exponent is 2m-2, which is not divisible by m. When m is even there can be later characteristic exponents: this argument does not call (m,2m-2) a coprime Puiseux pair or erase those later data.

If k=2, then l is odd, m=(l+1)/2>=2, and after passing to the image normalization the two orders are m and 2m-1. Their gcd is one, so there is exactly one Puiseux pair (m,2m-1). Equations (4.7) and b=ell-3k give ell=4m and b=4m-6. This completes the smooth rank-zero calculation.

## 5. Intrinsic recognition and the global polynomial-cover argument

The preceding calculations and the banked e=3 QSE input give the following exhaustive table at a singular SELECTED image branch:

| Source point | k | Image data | ell | b |
|---|---:|---|---:|---:|
| smooth, differential rank one | 1 | pair (m,2m+1), m>=2 | 2m+1 | 2m-2 |
| smooth, differential rank zero, k=1 | 1 | multiplicity m>=3, first characteristic exponent 2m-2; later exponents possible | 2m | 2m-3 |
| smooth, differential rank zero, k=2 | 2 | pair (m,2m-1), m>=2 | 4m | 4m-6 |
| singular X, quotient 1/2(1,1) | 1 | pair (m,2m-1), m>=2 | 2m | 2m-3 |

A smooth selected branch has the cyclic model instead. The first characteristic exponents in the first two rows cannot equal 2m-1. Consequently an image branch of type (m,2m-1) has ONLY the last two source possibilities. This is an intrinsic recognition statement, not a comparison of independently chosen generic coordinate coefficients.

Now fix the ENTIRE polynomial psi:E=A^1 -> D^nu=A^1, of degree f. Every critical point of psi has k=2 and is a smooth rank-zero point by the table. In particular its selected image branch has pair (m,2m-1).

Let q be any critical value of psi, considered as a point of D^nu, not merely of the possibly self-intersecting D. At every point of psi^(-1)(q), the selected branch is that same intrinsic branch. Every preimage is consequently either k=2 at a smooth point, or k=1 at a singular point of X. The component E contains at most one such singular point. If c(q) counts the k=2 points and a(q) the k=1 points, then

    f=2*c(q)+a(q),       a(q) in {0,1}.                 (5.1)

A singular point cannot serve two different values q. Polynomial Riemann-Hurwitz is exact here:

    sum_(t in A^1)(k(t)-1)=f-1.                         (5.2)

If f is even and greater than one, (5.1) forces a(q)=0 and c(q)=f/2 at EVERY critical value. Thus (5.2) makes 2(f-1)/f an integer, which is possible only for f=2.

If f is odd and greater than one, (5.1) forces a(q)=1 at every critical value. There can be at most one critical value, because E has at most one singular X point. That value contributes only (f-1)/2 to (5.2), less than f-1. This is impossible.

This proves f in {1,2}. There is no degree cutoff, generic-fiber sampling, auxiliary cover, or invocation of JC2 on another surface in the argument. The fixed entire polynomial psi and its fibers are the global objects that make the local restriction effective.

For f=2, its derivative has one simple zero, so affine source and target coordinates make psi=t^2. If X had a singular point on E, that point would have k=1 and image type (m,2m-1). The other point of its degree-two psi-fiber would also have k=1, and the table would force it to be a second singular X point on E. This contradicts QS. Thus X is smooth along all E and (C3.2) follows. QED.

## 6. Replication, companions, and the generic-degree consequence

For an f=2 component, let q0 be its unique critical value in D^nu. No other point q of D^nu can select a branch of type (m,2m-1): both preimages would be unramified for psi and smooth on X, which the table excludes.

At q!=q0, the two preimages therefore have the SAME correction beta(q), determined by the intrinsic branch: zero if smooth, 2m-2 for first exponent 2m+1, and 2m-3 for first exponent 2m-2. The distinction remains valid when later characteristic pairs occur in the last case. Thus

    6+sum_t b(t)=6+(4m0-6)+2 sum_(q!=q0) beta(q),

which proves (C3.3).

More generally fix a distinct image curve D with some e=3,f=2 component. Every other e=3,f=2 component has that SAME critical value q0, because it too would require an intrinsic branch of type (m,2m-1). Every e=3,f=1 component over D has its unique singular X point over q0; elsewhere it is smooth. Its contribution is 3+(2m0-3)+sum beta(q). Consequently, with d3(D)=sum_(j:D_j=D,e_j=3) f_j,

    sum_(j:D_j=D,e_j=3) [3f_j+sum_t b_j(t)]
       = d3(D)*[2m0+sum_(q!=q0) beta(q)] >= 4*d3(D).    (6.1)

This is an exact shared-image cost, not permission to allocate corrections independently among components. Contributions from other ramification indices and from other image curves remain in the full boundary budget.

Finally the contribution of a single f=2 component is at least eight, so mu>=9. If mu were nine or ten, the remaining budget would be at most one. A second distinct branch curve requires at least one ramified component, with contribution at least two, and is therefore impossible. The branch locus would have a sole component D. IB then forces its normalization to identify at least two points. But m_D>=3*2=6, and the full pointwise formula would require at least twelve sheets at that value, more than mu. Contradiction. This proves mu>=11 under the stated component hypothesis.

## 7. Exact sharp finite models, and the first failed global upgrade

For every m>=2 put l=2m-1 and define on a genuine smooth affine plane

    s=u*v,
    r=u^2-2*u*v^l/(m-1)-v^(2l)/l.                       (7.1)

Termwise differentiation gives the full identity

    Jac(r,s)=2*(u+v^l)^2.                                (7.2)

The reduced critical curve E={u=-v^l} is a smooth A^1. Its image is

    s=-v^(2m),
    r=[2m^2/((m-1)(2m-1))]*v^(4m-2).

It has residue degree two onto the branch with pair (m,2m-1). At the origin ell=4m by I(uv,r)=2+2l, and b=4m-6.

This is an ACTUAL finite map, not just a germ or finite jet. The monic equation

    v^(4m)+[2l/(m-1)]*s*v^(2m)+l*r*v^2-l*s^2=0          (7.3)

makes v integral over C[r,s]. The equation for r, replacing uv by s, then makes u integral over that finite algebra. Thus C[u,v] is finite over C[r,s]. The smooth source and regular target give finite flatness. Its zero fiber is concentrated at the origin with length 4m, so its generic degree is 4m too. The source is normal, hence is the full finite normalization in this field extension.

These maps attain the local residue degree and correction bounds but are NOT Keller maps: (7.2) is nonconstant. Nor can their unramified locus contain a dense original A^2 open, because u+v^l is a nonconstant unit there, whereas every unit on A^2 is scalar. Density would force it to be constant in C[u,v]. Their concentrated fiber also fails the original-plane NT theorem.

Thus f<=2 is not strengthened to f=1 by local calculations alone. The next original-plane implication is to exclude, or realize, the global f=2 configurations and the remaining f=1/higher-index configurations while retaining the original U, all boundary valuations and the finite-algebra multiplication. No such global elimination is proved here.

## 8. Source, computation and independence boundaries

Primary structural sources rechecked in this continuation:

- S. Yu. Orevkov, *On three-sheeted polynomial mappings of C^2*, Lemma 2.1 and its proof, https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf . The lemma is before the sheet-degree restriction. The actual rendered proof page was inspected.
- A. Borisov, *On the Stein factorization of resolutions of two-dimensional Keller maps*, Theorem 3.4, https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf . Its rendered statement gives at most one affine singular point per dicritical. Its separate Theorem 3.5 power-map assertion is NOT a dependency of the new Riemann-Hurwitz proof. No stronger ramification-concentration premise is silently imported.

The preceding QS/QSE proofs provide the precise pair and singular local-map statements. RC, the complete smooth rank-zero calculation, intrinsic recognition, the global polynomial-cover count, and the replicated costs are supplied above. No additional claim of historical novelty follows from this focused comparison.

The checker `research/check_cubic_shear_bridge.py` is a finite exact regression on the printed models, their colengths, identities and arithmetic. It is not a verification of an unknown original Keller map or a substitute for the universal argument. No independent reviewer, agent team, formal kernel, or new proof of the banked topology is claimed.

WHY THIS IS PLANE-SPECIFIC: the argument uses the original plane endpoint geometry, smooth one-dimensional boundary normalizations, at most one singular surface point on each, and a polynomial map between affine lines whose total finite ramification is f-1. In the original three-variable control the boundary is a surface, so this local-curve/Riemann-Hurwitz argument has no corresponding hypothesis. Smooth finite freeness alone would not supply it.
