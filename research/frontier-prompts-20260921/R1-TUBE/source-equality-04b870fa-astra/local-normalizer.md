# The actual equality-case normalizer and its monodromy

21 September 2026. GPT-6 Astra Pro. **AUTHOR-PROOF; independent review pending.**
Dependency proof.md was committed at 91c947bed16241ded858be2dbe95b8f45d2a7d34.
Main refreshed to 9edaecca1ebd81f2e84ca39807488a2fba70a0d4; the two intervening commits change only independent union/T123 files, not this dependency.

## EXACT TARGET / FIRST OPEN APPLICATION

Identify the finite normalizer forced by the equality theorem, using the SAME actual local cover, not just its group order. We prove smoothness of the entire actual affine normalizer, its unique missing-prime germ, and the full actual permutation image. The remaining step is a GLOBAL obstruction to this surface/map/open-A2 configuration. Smoothness, local models, and an alternating/symmetric image alone do not provide that obstruction. The universal R1 parent stays OPEN.

Throughout, F is the actual polynomial Keller map from proof.md section 5: its complete irreducible A1-normalized divisor has N>=1 ordinary nodes and exactly one other singularity, a multiplicity-two unibranch point. No canonical R1 or coprime coordinate-degree premise is needed here. Set e=mu-d. The preceding proof gives

    mu=2e, e>=2; one missing prime M; normal index e, residue degree 1;
    one actual point over the cusp and one missing local orbit of size 2e-1;
    cusp type (2,(2e-1)v), with v a positive odd integer.

The half-retained calculation is credited to the existing one-bad-mult2 packet. Its residue-degree premise has now been replaced by the actual index equality in proof.md, not by a cap construction.

## 1. An explicit finite germ with the required FULL local action

Put q=2e-1 and define rational polynomials

    c_e = integral_0^1 (t^2-1)^(e-1) dt
        = (-1)^(e-1) 2^(2e-2)((e-1)!)^2/(2e-1)!,

    H_e(X,Z) = (1/c_e) sum_(j=0)^(e-1)
                 binom(e-1,j)(-X)^(e-1-j) Z^(2j+1)/(2j+1).

The integral formula proves c_e!=0: its integrand has constant nonzero sign on (0,1). The factorial expression follows by the substitution t^2=s and the beta integral, or by integrating the binomial expansion and induction. Only its nonvanishing and the displayed finite rational sum are needed below.

Consider the finite map of smooth analytic surface germs

    Psi_(e,v):(u,z) -> (u, H_e(u^v,z)).                  (1.1)

It has degree q: the second coordinate is a degree-q polynomial in z with constant nonzero leading coefficient. Its fibre at the origin is supported only at the origin. Direct differentiation and substitution give

    partial_z H_e(X,z)=(z^2-X)^(e-1)/c_e,
    H_e(t^2,t)=t^q,
    det D Psi_(e,v)=(z^2-u^v)^(e-1)/c_e.                (1.2)

Therefore the ramification prime is z^2=u^v, unibranch since v is odd, with normal index e. Its parametrization (u,z)=(t^2,t^v) maps to

    (u,Y)=(t^2,t^(vq)).                                 (1.3)

The reduced branch germ is EXACTLY Y^2=u^(vq), and the normalized map on the ramification prime has degree one. No extra branch values occur because (1.2) accounts for the complete critical locus of this finite map. This is a local finite model, not a Keller map: its displayed determinant vanishes on its ramification prime.

On a small vertical slice u=u0!=0 there are two critical points z=+/-sqrt(u0^v), each of ramification index e, with distinct critical values. The two meridians of the branch germ consequently act by two e-cycles. The complement of the branch preimage in the smooth connected germ is connected. Since those two meridians generate the local branch group, their action on its q sheets is transitive. Their supports have union all q sheets and overlap in exactly one sheet.

Every ordered pair of e-cycles whose supports meet in exactly one point is simultaneously conjugate to

    a=(1 2 ... e), b=(e e+1 ... 2e-1).                  (1.4)

Label the shared point by e, then label each oriented cycle successively. This proves the assertion directly; it is not a comparison of finite group fingerprints.

By proof.md sections 5--6, the two corresponding ACTUAL meridians on the missing local orbit form exactly such a pair and obey the full cusp relation. Thus, in the same chosen standard two-meridian presentation, their representation is isomorphic to the representation of (1.1), by ONE simultaneous relabelling. No independent rewhiskering of the actual retained tests is performed.

## 2. From this cover isomorphism to the actual analytic normalization

For clarity the normal-extension uniqueness step is explicit. Over the complement of the branch germ, the permutation representations determine isomorphic finite topological covers. The isomorphism is holomorphic because both projections are locally biholomorphic and it is a map over the same base. Each side already has a finite normal analytic extension across the branch.

In a small finite representative, any local coordinate on either normal extension is integral over the base analytic ring. A monic integral equation bounds its values above a compact subneighborhood by the elementary root bound. Transporting this coordinate through the holomorphic cover isomorphism therefore gives a locally bounded holomorphic function off the pulled-back branch on the other extension. On its smooth locus the Riemann removable-singularity theorem extends the function over that divisor; normality then extends the locally bounded function over the singular locus as well. Apply this to local ambient coordinates in each direction. Their defining equations and both inverse compositions hold on the dense complement and hence after extension. The extensions are mutually inverse analytic maps over the original base.

Only the standard normal-space extension property is imported here. A primary statement read for this use is Merker--Porten, arXiv:0704.3216v1, section 2, definition of normality and equation (2.1): locally bounded weakly holomorphic functions coincide with holomorphic functions on a normal complex space. Their global Hartogs theorem is NOT being applied. The ordinary smooth Riemann extension across an analytic divisor precedes that normal-space step.

It follows that the ACTUAL finite-normalizer germ at its missing cusp point is analytically (1.1). In particular the surface germ is smooth, and its unique missing curve has full analytic type

    M at that point: z^2=u^v.                           (2.1)

It is smooth when v=1 and has cusp type (2,v) when v>1. This is not a claim that all smooth finite normalizers have smooth missing divisors.

## 3. All other points of the actual affine normalizer

Outside C, pi is finite etale and Y is smooth. Over a smooth point of C the actual meridian has one e-cycle and e retained fixed sheets. The finite normal extensions are the smooth Kummer germ (x,z)->(x,z^e) and e identity germs, by the same uniqueness argument.

At any ordinary node, C/126 supplies disjoint missing sets of size e for the two branches. They exhaust the 2e sheets since the source count is zero. The local node group is generated by two commuting meridians. On each of its two size-e orbits exactly one of them acts as an e-cycle and the other is identity. The local extensions are therefore two smooth Kummer germs, each ramified along just one target branch. This uses the entire local representation of Z^2, not just the cycle types without basing.

At the exceptional cusp, section 2 supplies one smooth missing germ and the one identity germ corresponding to the actual source point. These exhaust all finite points of Y. Consequently

    the entire ACTUAL affine finite normalization Y is smooth;
    M is its only missing prime and has normalization A1;
    M is smooth except possibly for the single (2,v) germ in (2.1).  (3.1)

The A1 normalization is the reviewed C/126 boundary consequence. Since the unique missing prime has residue degree one, its map on normalizations to C^nu=A1 is an isomorphism. No completion, filling slope, or new algebraic source was substituted in this argument.

## 4. The literal local group, uniformly in e

Let H=<a,b> on q=2e-1 labels as in (1.4). First ab=c0=(1 2 ... q). A block system for a group containing this regular cycle must, on labelling the points by Z/q, have blocks the cosets of a subgroup: the block containing zero is closed under translations by each of its members. Thus a nontrivial system consists of congruence classes modulo k, for a proper divisor 1<k<q.

Since q is odd, k<=q/3<=e-1. The e-1 consecutive points fixed by a meet every congruence class modulo k. Because a preserves the block system and fixes a point in every block, it must fix every block setwise. But a(1)=2 belongs to a different congruence class. This is impossible. For q=3 there is no nontrivial block system. Thus H is primitive for every e>=2.

The commutator [a,b] is the 3-cycle on {1,e,e+1}, with orientation fixed by the rightmost-first permutation convention. Its normal closure T in H is nontrivial. Orbits of a normal subgroup form blocks, so primitivity makes T transitive.

We use the following elementary lemma instead of a finite-group classification theorem:

    A transitive permutation group generated by 3-cycles is the full
    alternating group on its support.

Proof. The hypergraph of supports of the generating 3-cycles is connected. Start with one triple, on which its cycle generates A3. If a new triple meets a known alternating support in two points, conjugating by the alternating subgroup and taking inverses supplies the cycles needed to add its third point. If it meets in one point s, write its other points u,v. Conjugate (s u v) by an element taking s to a different known point t. The product of (s u v) with the inverse of (t u v) is a 3-cycle on s,u,t, so the preceding two-point step adds u, and then v. A finite connected collection of triples can be added in that order. The resulting group contains every 3-cycle and equals the alternating group. This also covers the initial known support of size three. QED.

The subgroup T is generated by H-conjugates of its 3-cycle, so T=A_q. The parity of an e-cycle now proves

    H = S_(2e-1) if e is even,
    H = A_(2e-1) if e is odd.                            (4.1)

This is a proof for arbitrary e, not an extrapolation from a group-order table.

## 5. The actual global permutation image

Write G0=rho(G) for the original connected 2e-sheet action. Its local subgroup contains A_(2e-1) and fixes the unique retained cusp sheet w. Transitivity supplies g in G0 with g(w)!=w. The two local alternating supports, Omega minus {w} and Omega minus {g(w)}, overlap in 2e-2 points and cover Omega. The preceding support lemma makes their join contain A_(2e).

For an irreducible affine plane curve, the global complement is normally generated by one positive meridian. This can be proved by a transverse disk filling any loop in A2; all smooth meridians are conjugate through its connected smooth locus. Every meridian here acts as one e-cycle, so all are even when e is odd. When e is even the actual image contains an odd permutation. Hence

    rho(G)=S_(2e) if e is even,
    rho(G)=A_(2e) if e is odd.                            (5.1)

The source degree is mu=2e throughout; it is not a coordinate degree. The normal-generation argument is used only for the parity conclusion, not to manufacture ordinary local generation or a fixed sheet.

## 6. Canonical class: a valid consequence, not a contradiction

The smooth affine Y has open X=A2 with complement the single prime M. Restricting divisors to X gives Cl(Y) generated by [M] because Cl(X)=0. There is no nonzero principal relation n[M]=0: a rational function with divisor supported on M restricts to a nowhere-zero regular function on X, hence to a constant, and is that constant in the shared function field. Therefore

    Pic(Y)=Cl(Y)=Z[M].

The regular two-form pi^*(dP_target wedge dQ_target) vanishes generically to order e-1 on M and nowhere else in codimension one, since X is etale. It is a nonzero section of the canonical bundle, so

    [K_Y]=(e-1)[M] !=0.                                 (6.1)

This is consistent with a smooth affine surface. It excludes any attempted additional hypothesis making K_Y torsion, including a global affine complete-intersection presentation; that torsion consumer already occurs in C/299 and is not new prior art here. We do not infer torsion merely from smoothness, simple connectivity, or the open A2.

## 7. Controls, limitations, and next source step

The map Psi_(e,v) supplies an EXACT local existence control for every e>=2 and every odd v>=1. It prevents a false local impossibility claim: all the forced finite-germ data are analytically realizable. It is not a Keller counterexample because its Jacobian is the nonconstant vanishing polynomial in (1.2), and its source contains the ramification divisor rather than removing it to give the original affine plane.

Even v is not an exceptional case silently dropped: then z^2=u^v has two analytic branches and violates the actual one-missing-branch premise. Independent conjugation of the two meridians is forbidden and can destroy generation; simultaneous relabelling in (1.4) is all that is used. Smoothness of Y does NOT imply that M is smooth: (2.1) explicitly permits v>1.

The next missing implication is GLOBAL: exclude, or derive the required same-tube generation from, a finite map Y->A2 with the actual open X=A2, single prime M, (3.1), (5.1), (6.1), and the complete original infinity data. No theorem in this packet supplies its marked cap/corner. Multiple bad points, higher multiplicity and the entire universal R1 producer remain outside the equality theorem. The separate existing one-bad-mult2 cap/classification author packet may use the new residue-degree-one result only with its other hypotheses still explicit.

Finite checker: check_source_equality.py tests the exact index identities, cycle overlap/Artin congruence, group controls, polynomial identities, full missing one-cycle case, and seven deliberate mutations. The universal arguments are the paper proofs above, not those tests. All new mathematics remains AUTHOR-PROOF pending fresh independent reconstruction. Novelty is unresolved; the elementary group and normal-extension ingredients are classical.