# H10 round 4: uniform full-Newton-path lift on constant-source corners

14 September 2026. **AUTHOR PROOF, unreviewed.** Hypotheses: exact Laurent source descent, J_(u,v)(F,G)=-kappa with kappa nonzero, coprime 1<m<n, and the specified highest rows. The H5 consequence additionally assumes its complete support and BOTH faces for h=m,n. H9 may be imposed but is not proved here. No terminal H10/JC2 or full H5 emptiness claim is made.

This is an appended companion to `r3-h10-universal-endgame-gpt-6-astra-pro-20260914.md`. The simultaneous continuation 1e76dea repaired that file and its checker during this work; both are preserved, not overwritten. Its section 8 and retained v1 supply the source-primitive proof and prior provenance. The present result is a further uniform theorem, not another repair of that source proof. Source inputs were read on main c9b3a901048750c4a06e1f9a63c4aaafbd90d10f, particularly `r3-h5-decide-23-gpt-6-astra-pro-20260914.md` sections 1--6. The H5 worker owns the remaining fixed-system decision; this continuation lifts the Newton argument uniformly instead.

TERMINAL CLAIM: universal residual emptiness on the marked atlas, H9 assumed.
ESTABLISHED HERE: parameter-independent constant-source Newton graph; the single H5 slope and exact next-row order for EVERY coprime m,n, not just (2,3).
FIRST GAP: complete marked nonlinear compatibility on slope three, and the additional equality/resonant alternatives on monomial-source corners.
FALSIFIER: a missed lattice vertex/edge, dropped rational homogeneous mode or zero stratum, or a supported pair violating the stated order while kappa is nonzero.
FORBIDDEN: a finite scan over m,n as a uniform proof; a first-source solution as a full-system solution; deleting negative rows/periods or replacing exact source descent by local regularity.
CHECK: `check_r4_h10_normalized_newton_path_gpt_6_astra_pro.py`, 75 meaningful checks in 1.337 s; no Groebner basis or status promotion.

## 1. A parameter-independent Newton graph for a constant-source corner

**Theorem N1.** Suppose J_(u,v)(F,G)=-kappa, kappa!=0, all Laurent-v coefficients are polynomial in delta=u-xi, and the highest rows have orders (mW,m mu) and (nW,n mu), with gcd(m,n)=1 and 1<m<n. Suppose mu>W and W,mu are positive integers. Then the negative-weight Newton path for wt(delta)=1, wt(v)=-w, w>1, lies in the following FINITE graph, whose vertices and edges do not depend on m,n:

    vertices (L,K): 1<=L<=W, 0<=K<=mu;
    start (W,mu); terminal K<=L; strictly decreasing slopes;
    edge (L,K)->(l,k): 1<=l<L, 0<=k<K,
    p/q=(K-k)/(L-l)>1 reduced, D=Lp-Kq>0,
    r=L(p-q)/D is an integer, r=1 mod q, d=(L-l)/q in Z_{>0}.

There must be a partition d=r_1+...+r_t such that

    r*l!=L, r*r_i!=L for every i, 1+q*t<=r.                 (N1)

These are necessary conditions, not a sufficient existence test. The graph intentionally omits the further inequality (m+n)D>p-q.

*Proof.* Let P(w),Q(w) be the least weights. Where both are negative, the angular initial forms are polynomials divisible by z: negative v-exponents have nonnegative delta order and cannot have negative weight. The Jacobian implies P+Q<=1-w. Equality would require the angular bracket to be a nonzero constant, whereas it is divisible by z. Hence the inequality is strict. The leading bracket vanishes. On monomial intervals the exponent determinant vanishes, so Q/P is constant; continuity across every break, where P<0, propagates its initial value n/m. The connected negative interval cannot end at w0>1: continuity would give P=Q=0 there, contrary to P+Q<=1-w0. Thus the ratio persists throughout w>1.

Consequently corresponding vertices are (mL,mK),(nL,nK); both are integral, and gcd(m,n)=1 makes L,K integers. Negative weight forces L>=1. Traversing toward w=1 decreases L,K and the slopes; the final K is at most L. The homogeneous angular equation gives f=const*H^m, g=const*H^n, with H=z^l Q(z^q), deg H=L and Q(0)!=0. No perfect-power assertion is made without this vanishing bracket and coprimality. In particular d=(L-l)/q is an integer. Each root of Q of multiplicity r_i gives q distinct nonzero roots of H of that multiplicity.

For completeness the source argument retains every resonance. Write F=s^(-mD)f, delta=s^q,v=s^(-p)z. If the first unmatched term of G is s^b phi, its leading bracket is -mD f phi'-b f'phi. Before b*=mD+q-p it must vanish, hence phi=c f^(-b/(mD)). Its rationality follows from being an actual coefficient. The ENTIRE binomial series c F^(-b/(mD)) is a rational-coefficient exact commuting mode. Subtract it and iterate through the finitely many integer orders below b*. This includes every rational effective-root mode and every constant/zero stratum. At b* the nonzero source requires

    mD f phi'+(mD+q-p)f'phi=q kappa.

Putting R=f phi gives

    D R'-(p-q)(H'/H)R=q kappa/m.                           (N2)

At a root of H of multiplicity e, a pole of R of order k has coefficient -(Dk+(p-q)e)c; off H the coefficient is -Dkc. None can vanish because D>0,p>q. Thus R is polynomial. Every H-root must be a simple R-root, and theta e=1 is forbidden, where theta=(p-q)/D. Comparing degrees gives r=deg R=L(p-q)/D>=2. Averaging by the q-th roots of unity gives a solution whose exponents are 1 modulo q. Its degree cannot drop: it still vanishes at the at least two distinct H-roots, and the same leading-degree balance applies. Root counting and the forbidden resonances give (N1). This proves the finite graph reduction for all stated m,n, not by sampling those integers. QED.

## 2. Uniform H5 consequence, beyond the (2,3) calibration

**Theorem N2.** Impose the H5 support and BOTH faces with h=m,n, as in the H5 decision note, section 1, for arbitrary coprime 1<m<n and c*lambda*kappa!=0. Then the only pole edge at u=lambda, w>1, is (6m,15m)->(m,0); its slope is 3. Moreover

    ord_lambda f_(6m-1)=15m-3,
    f_(6m-1)=u^(3m)(u-lambda)^(15m-3)(-18mc*u+b_F),
    -18mc*lambda+b_F != 0.                                (N3)

The identical statement holds for g_(6n-1) with m replaced by n. Thus the earlier FOUR-label H5 remainder reduces to the SINGLE label (3,1) uniformly in m,n. At (2,3) this includes the reviewed order-27 cut, but the proof does not assume its fixed ratio.

*Proof.* The marked top rows give W=6,mu=15 in N1. Exhausting its finite lattice gives 130 allowed edges in the entire box and the nine first edges listed below. Two independent finite enumerations, one using reduced fractions and partitions, the other primitive normals and ordered compositions, give the same edge set. Independent depth-first and breadth-first traversals give the unique terminal path (6,15)->(1,0). This fixed graph computation proves the reduced finite graph statement; N1, rather than extrapolation, supplies its universal quantifiers.

    endpoint: (1,0) (1,2) (2,3) (3,6) (3,7) (4,7) (4,9) (5,11) (5,12)
    slope:      3   13/5    3     3    8/3     4     3      4      3
    deg R:      4    16     4     4     10     2     4      2      4
    terminal continuation: only (1,0).

At this edge H is monic of degree six, H(0)=0, H'(0)!=0. Normalize R monic in (N2), giving 6R'-4R H'/H=k!=0, deg R=4. The certificate in H5 decision section 5 is independent of m,n and applies verbatim. Its four top pivots and cofactors are rederived by the companion checker:
if H=z^6+h5*z^5+... has h5=0, then R=z^4+pz^2+qz with q!=0, and H=zT gives

    (z^3+pz+q)T'=(5z^2+2p)T,
    T=z^5+(3p/2)z^3+(5q/3)z^2+(3p^2/8)z+9pq/10.

The remaining rows are E0=-57p^2q/40, E1=(80q^2-9p^3)/24, and

    q^3=(3/10)q E1-(3/38)p E0.                            (N4)

This contradicts q!=0; hence h5!=0. The coefficient of z^(6m-1) in H^m is m*h5!=0. Its delta order is 3(6m-1)-3m=15m-3. The support makes f_(6m-1) divisible by u^(3m) and bounds its degree by 18m-2; the other face fixes its leading coefficient to -18mc, by extracting the first coefficient of (1-6cz+9c^2z^2-4c^3z^3)^(3m). These facts give (N3), including its nonzero value at lambda, without generic saturation. The same H^n gives G. QED.

## 3. Exact scope and controls

N1 works on constant-source corners; a general corner with source z^(a-1), a>1, can have a genuine critical/equality branch. It is NOT removed here. N2 works on the marked H5 corner for every coprime ratio; W=6,mu=15 and the degree-six/quartic certificate are specific to that corner. For another constant-source corner N1 supplies its own finite (W,mu) graph. No coverage theorem is silently added.

For the remaining H5 slope-three completion all eighteen rows at (2,3), all five U3 periods, the negative block and the shared infinity equation must hold on the SAME global F,G. Neither (N1) nor (N3) implies that. The nondepressed source-soluble H=z(z-1)^5 is retained; it prevents mistaking this theorem for complete residual emptiness. The H5 decision worker remains responsible for that fixed-system completion, and any result used from that lane must be cited when merged to main.

The independent checker contains no hard-coded survivor filter, tautology or irrelevant padding. It enumerates the graph twice, reconstructs (N4) from differentiated coefficient equations, differentiates the toric equality operator, checks arbitrary rational resonant modes symbolically, and replays all eighteen Laurent residue identities with independent binomial and recurrence expansions. These eighteen are identity regressions, NOT a decision of the marked eighteen-row system. It also keeps the source-soluble 8/3 and 13/5 faces, the nondepressed face, Abhyankar's nonconstant bracket, zero-source compositions and genuine triangular automorphisms. The incomplete finite-row/near-Keller/extreme-row fixtures are not rerun; nothing is inferred from their truncated equations. Completion f+alpha*w still lacks descent.

Prediction record: before the graph probe the unique normalized path was predicted even after removing the (m+n)D inequality; both edge and path oracles confirm it. In the first angular coefficient test the selected degrees were 3..6 instead of 2..5, leaving t0 unsolved. Correcting that selection gives the predicted certificate. Final run: 75 substantive checks PASS in 1.337 s, SymPy 1.14.0, a 55-second deadline. The repository-wide gate and an independent review were not run. The concurrent 1e76dea note/checker are preserved verbatim; this companion isolates the new uniform theorem so their work is not overwritten.
