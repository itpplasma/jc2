# Review: r3-h5-decide-23-gpt-6-astra-pro-20260914.md at tip 640f4a1 (Claude Opus, 14 Sep 2026, delta review over d94af78)

Worktree scratchpad/wt/h5b at 640f4a1. Checker: 179 checks PASS in 6.8 s (log
h5b-checker.log). Independent oracle: oracle_r3_h5_decide_23_astra_opus_2.py (repository copy), 41 checks, 0 failures,
about 20 s (SymPy only, log h5b-oracle.log). Blobs 3c217de0 (U3 note), 6279e5d7 (U3 review),
f00b0d75 (baseline) exist in the worktree. The previous review h5-opus.md
(CONDITIONAL-PASS, q=0,1 empty) was read first; its hypotheses (H1)-(H2) are
inherited unchanged. The note is a rewrite: sections 2-5 (source lemma,
homothety, Newton graph, depressed-face certificate) are new; the old q=0,1
row analysis is retained only as regression checks.

VERDICT: CONDITIONAL-PASS (hypotheses: (H1) the (2,3), d=6 support and both
faces of H5 (1)-(4) including the p=4m -> 6m rescaling, declared a hypothesis
by the note; (H2) the marked system exactly as specified: F and the WHOLE G
have coefficients in C[u] (the membership condition (1) of H5 section 4, which
is what makes every G-monomial have delta-order K>=0 at u=lambda; this is
load-bearing in section 3 and is the same positive-row regularity flagged as
(a) in h5-opus.md), f_12=B^6, g_18=B^9, J_(u,v)=-kappa with kappa!=0, and
c*lambda!=0; (H3) for the shape (14) only: u^6 | f_11, deg f_11=34, leading
coefficient -36c, cited from U3/H5 as reviewed. Under (H1)-(H3) the claim
"every solution has ord_(u-lambda)(f_11)=27 exactly, i.e. b-order 12 only"
is PROVED HERE at the (2,3), d=6 scope. The terminal claim of the packet
(emptiness of the full 18-row system for c*lambda*kappa!=0) remains OPEN,
exactly as the note declares; nothing here decides the b-order-12 stratum.)

FIRST GAP: none within the claimed scope. The note's own first gap is the
correct one: "OPEN: decide the single b-order-12 stratum (14), with all of
(1)-(2), both faces, all 17 endpoint constants, and all five periods
retained." Sections 2-5 are necessary conditions derived from J=-kappa, the
two top forms and polynomiality in u alone; they use no residual row, no
period and no U3 prefix, so they cannot decide the system (the section-6
angular control h=z(z-1)^5, R=z(z-1)(z^2-7z/3+14/9) shows the order-27 face
admits a source solution; oracle A3 confirms J_(s,z)(F,F^(3/2)+s^4 R/f)
= (28/9) s^-3 exactly). Two presentational points, not gaps: (a) section 5
"comparison at z^2 gives r3=2h5/3" is the z^8 row of 6R'h-4Rh'=kh (or the
1/z^2 term at infinity); the value is right (oracle B2). (b) Section 4's
table column "continuation to K<=L: none" means no PATH to a terminal
vertex; single admissible edges do leave (8,14)->(4,6) slope 2,
(10,22)->(4,8) slope 7/3, (6,14)->(2,4) slope 5/2, (8,18)->(2,4) slope 7/3,
(10,24)->(2,4),(6,14) slope 5/2, all dead ends (oracle C4). The note should
say so at integration.

SUB-RESULTS:
 1. Section 1 prefix (3)-(4): S=sum A_k F^(k/6)+sum D_i F^(-i/6), [v^-11]S
    = -kappa N/(12B^6), pole order 14 after multiplication by M. Scope
    (2,3), d=6. Status: correctly cited from U3 section 2 (reviewed) and
    from h5-opus.md sub-result 1; not used by sections 2-5. CONDITIONAL
    on (H1)-(H2) (unchanged).
 2. Section 2 source lemma: for coprime b>a, delta=s^a, v=s^-b z, if the
    first s-term of F is s^-D f(z) with D>0 and f a polynomial with >=2
    distinct roots including 0, and J_(delta,v)=-kappa!=0, then after
    finitely many subtractions of c F^(-r/D) in C(z)((s)) the exponent
    r*=D+a-b is reached and R=f*phi is a polynomial with: D R'-(b-a)(f'/f)R
    = a kappa (5); R vanishes to order exactly one at every root of f;
    theta*e!=1 at every e-fold root (theta=(b-a)/D); n=deg R=L theta is
    an integer >= #distinct roots (6); n = 1 mod a (7). Scope: any such
    local face, any (delta,v)-pair with constant nonzero Jacobian and
    coefficients in C(z)((s)). Status: PROVED-HERE (hand-verified line by
    line; oracle A1 chart factor a s^(a-b-1), A2 leading bracket
    -(D f phi'+r f'phi) with no lower term, A3 the full mechanism on a
    concrete face with [F,F^(3/2)]=0 and the constant source, A3c pole
    orders e-1, A4a-e each of (6), the resonance theta*e=1, the root
    count and the a-lattice kill or admit R exactly as the lemma says).
 3. Section 3 homothety: for every w>1, p(w)<0, q(w)=3p(w)/2<0 (8)-(9);
    the pole Newton polygons of F and G at u=lambda are homothetic (ratio
    3/2) on all directions w>1; every vertex reached has even L>0, even
    K>=0; every edge face is a constant times a square; the last vertex
    has K<=L; the first is (12,30). Scope: (H2) only (J=-kappa!=0, the two
    top forms, coefficients in C[u]). Status: PROVED-HERE. The endpoint
    argument (p(w0)=q(w0)=0 contradicts p+q<=1-w0 for w0>1) is correct;
    the weight bound p+q<=1-w holds for all w since -kappa must be a
    bracket term (oracle D1, D2). A free corollary the note does not
    state: ord_delta g_j >= 3j-9 for 3<=j<=18 and g_3(lambda)!=0.
 4. Section 4 necessary graph and (11): with (10) the only admissible
    polygon for w>1 is the single edge (12,30)->(2,0), slope 3; hence
    ord_delta f_j >= 3j-6 (3<=j<=11), f_2(lambda)!=0, ord f_11>=27. Scope:
    (H2). Status: PROVED-HERE. Each condition in (10) is necessary by
    sub-result 2; oracle C1 re-enumerates from the referee's own
    derivation and reproduces exactly the nine first edges (endpoint,
    slope, n) and C2 exactly one path. Oracle C6: dropping the zero-root
    resonance n*l!=L admits two extra polygons ((12,30)->(8,14)->(2,2)
    and (12,30)->(10,22)->(2,2)); dropping the other-root resonance, the
    root count or n=1 mod a changes nothing, so the theta=4 exclusion
    rests on the zero-root resonance theta*l!=1 of the second edge.
 5. Section 5 depressed-face certificate: on the face f=c h^2 of the edge
    (12,30)->(2,0), h5=0 (i.e. ord f_11>27) is impossible: (12) is the
    exact source equation (oracle B4: 6R'h-4Rh'-2qh = -4z^2 x (12)), the
    four pivots and E0, E1 are as stated (B5, B6), and the Groebner basis
    of the rows of (12) in lex order contains q^3 (B7), so q=0, against
    k=2q!=0 (B3). Cofactor identity (13) verified (B8). Scope: the fixed
    face, kappa!=0. Status: PROVED-HERE.
 6. (14) and the terminal statement: f_11 = u^6 (u-lambda)^27 (A u+B0),
    A=-36c, A lambda+B0!=0; b-order exactly 12; all other b-orders
    0..11 and 13 excluded. Scope (2,3), d=6 under (H1)-(H3). Status:
    PROVED-HERE under (H1)-(H3). This supersedes and strictly contains the
    previously integrated q=0,1 exclusion ((u-lambda)^17 | f_11), and
    does so without rows R_-7..R_-1, periods or the U3 prefix.
 7. Section 6 retained regular-multiplier criterion and periods (16):
    cited from d94af78 (h5-opus.md sub-results 3, 8); unchanged, and the
    note correctly says producing its hypotheses on the order-27 face is
    NOT proved. CONDITIONAL (as before).
 8. Reconciliation with H9 section 4 (h9-opus.md sub-result 4): same
    hypotheses (H5 (1)-(4), both faces, polynomial coefficients,
    J=-kappa). H9 Theorem 3's first-slope set {4,3,8/3,13/5} equals the
    slope set of the nine first edges here (oracle C1b). H9's
    "ord f_11 in {26,27,28}, theta=4 forces 26" is refined, not
    contradicted: theta=4 (faces z^8(z-beta)^4, z^10(z-beta)^2, vertices
    (8,14), (10,22)) is killed here by the CONTINUATION test (no path to
    K<=L), which H9 never applied; order 28 is killed by section 5. H9's
    bound ord f_i >= 4i-18 is implied by 3i-6 (oracle D4). Status:
    consistent; H9's calibration row should be updated to "=27" citing
    this note at integration.
 9. Reconciliation with H10's 23 labels (17a): a label (p,q) is the first
    slope p/q (H10's D=6p-15q is half of D=12b-30a here). The 23 labels
    contain (3,1) and (4,1); H10 excluded (8,3),(13,5) which are also
    dead ends here; the labels (p,1), p=5..14, and all q=2,3,4 labels
    fail already the first-edge test here (and H9's Theorem 3). The cuts
    agree and their intersection is the single label (3,1). H10 uses the
    additional inputs U1 (4) and H6 (3), which this note does not need.
    Status: consistent; no cut contradicts another.
10. Terminal claim of the packet (emptiness of the (2,3), d=6 system for
    c*lambda*kappa!=0): OPEN on the b-order-12 stratum; UNSUPPORTED as a
    theorem and not claimed. No statement for any other (m,n), d, corner.

CITATIONS:
 - H5 note (support (1), faces, rows (2), membership condition of section
   4): OK, used at the fixed scope; the note now states explicitly that
   the WHOLE positive part of G obeys (1), which is the hypothesis (H2).
 - U3 note blob 3c217de0 sections 2, 5 and its review blob 6279e5d7: OK,
   blobs present; prefix (3)-(4) restated correctly; periods P_2..P_6
   restated as in h5-opus.md sub-result 8. OK.
 - d94af78 (previous tip, blob 31287365 of the note at that commit; the
   note cites the commit): OK; the regular-multiplier criterion and the
   q=0,1 productions are retained as regression checks only. OK.
 - "u^6 divisibility and degree-34 prescribed leading coefficient -36c"
   for (14): from U3 section 3 / h5-opus.md sub-result 2 (b=f_11/(2M),
   u^3 | b, deg b=16, leading -18c). OK.
 - h2i-rcollapse-family-astra-20260914.md section 3 "read for comparison
   only": the note proves its own lemma; no dependency. OK.
 - H9 section 4 / h9-opus.md sub-result 4 and H10 (17a): see sub-results
   8-9; consistent. OK.
 - Abhyankar 1994 Lemma 3.5 Remark 1: J(C,D)=C verified from the source
   definition (oracle E1). OK.
 - Checker: 179 checks PASS, exit 0 (h5b-checker.log). OK.

CONTROLS:
 - Abhyankar C=x^2y(y+1)^3, D=xy(y+1), dC^dD=C dx^dy: the source lemma
   needs J_(s,z) = -a kappa s^(a-b-1) (a constant Jacobian in the chart);
   J(C,D)=C is not constant (oracle E1b), so sections 2-3 do not apply.
   The "f is a square" step is not a leading-coefficient step: it comes
   from the vanishing of the leading bracket with the exponent 3/2 fixed
   by the two prescribed top forms and from (8), which uses the nonzero
   constant source. The control does not refute it.
 - Jacobian-zero compositions P=H_q^2+1, Q=H_q^3 (kappa=0, ord f_11=15+q,
   every q=0..13): with kappa=0 the weight bound (8) is vacuous and (5)
   has the solution R=0 (V=0 after subtraction); sections 3-5 impose
   nothing. They locate the kappa-dependence at (8)/(5) exactly and show
   the graph is a kappa!=0 statement, as the note says.
 - Completion f+alpha*w (no descent): section 3 needs every G-coefficient
   in C[u] (K>=0 at lambda); a G with a pole at u=lambda would break the
   homothety (a vertex with K<0 is allowed). The control is outside (H2);
   the argument does not apply to it and does not claim to.
 - Max's finite-row family: violates f_12=B^6, used for the initial vertex
   (12,30) and g_18=B^9; outside scope.
 - (32,48) near-Keller and extreme-row controls: other degree pairs; not
   replayed, not applicable to a d=6 statement.
 - Automorphisms P=x+y^n, Q=y+P^k: different top forms; outside scope.
 - Finite-to-universal: none. The graph is enumerated on the fixed lattice
   (12,30); the note says the lattice, the 2:3 homothety, deg R=4 and
   (14) are specific to this calibration. Section 2's lemma is general
   but is only applied at (2,3), d=6.

ORACLE (oracle_r3_h5_decide_23_astra_opus_2.py (repository copy), SymPy only, 41 checks, 0 failures, ~20 s):
 A. Source lemma from definitions: chart factor a s^(a-b-1); leading
    bracket coefficient -(D f phi'+r f'phi) with no lower s-exponent;
    on the section-6 face F=s^-6 h^2, G=s^-9 h^3+s^4 R/h^2 the exact
    Jacobian is (28/9) s^-3 (constant source) and 6R'-4Rh'/h=-28/9; phi
    has poles of order e-1 at the 2-fold and 10-fold roots; solving (5)
    by linear algebra on test faces: no polynomial R when theta L is not
    an integer, when theta*e=1 at a root, when n < #roots; unique
    R=-z(z-1)/2 of degree 2 for f=z^2(z-1)^4, theta=1/3.
 B. Section 5: z^9 row cancels; z^8 row gives r3=2h5/3; z^1 row gives
    k=2q; the source equation equals -4z^2 times (12); pivots
    t3=3p/2, t2=5q/3, t1=3p^2/8, t0=9pq/10; E1=(80q^2-9p^3)/24,
    E0=-57p^2q/40; lex Groebner basis of the rows of (12) contains q^3;
    (13) holds.
 C. Newton graph enumerated from the referee's derivation: nine first
    edges identical to the note's table; slope set {4,3,8/3,13/5} = H9
    Theorem 3; exactly one full path (12,30)->(2,0); no path to K<=L from
    any other first vertex (dead-end edges listed above); the relaxation
    test shows the zero-root resonance of the second edge is what kills
    theta=4.
 D. Bracket of monomials (KJ-LH) delta^(K+H-1) v^(L+J-1), weight
    bookkeeping p+q-1+w, edge data D=6, theta=1/3, n=4, r*=4; H9's
    4i-18 bound implied by 3i-6; b-order 12 and degree 34 for (14).
 E. Abhyankar J(C,D)=C from definitions, nonconstant.

ESCALATION HINT: The order-27 face is now a single stratum with an explicit
angular source solution; the next attempt must lift the face through the
complete Laurent rows: fix h (degree 6, h5!=0) and R (degree 4) from (5),
then impose rows R_-7..R_10 and the five periods at the next s-orders
(the corrections c F^(-r/D) subtracted in section 2 are where the 17
endpoint constants enter), not another b-stratum or first-slope cut.
