# Hodge theory of the covering local system is blind to retention (no-go)

| Card | |
|---|---|
| Claim | Theorem H: for an actual curve S in A^2 and transitive rho, every mixed-Hodge invariant of (U,V_0), U=A^2\S, reduces to (a) q=p_g=0 of the compactified cover Ytilde_rho, (b) genus / dual-graph counts. (a) follows from Q-acyclicity of the retained filling; (b) is Riemann-Hurwitz and (RT1). The MHS depends on (S,rho) only, never on the retained set R, while Keller-ness is a condition on R. Corollary H': the mechanism excludes no RED cell and no rho whose completion is rational. |
| Status | Theorem H, Cor. H': AUTHOR-PROOF (no-go). Fold control: EXACT-COMPUTATION-SCOPED (`fold_check.py`, two independent checks, `fold_check.out`). Not reviewed. |
| Base commit | beb26c00 |
| Cell (FA/08) | uniform, all RED cells; tested on row 8c (b) AM-stuck z=(1,6,1) and R7(ii) (V),(L) |
| Mechanism | Deligne weights on H^*(U,F_*Q)=H^*(Utilde); IC pushforward under the finite normalizer |
| Depends on | pi1-covering Thm 1 (F1)-(F5) (AP; F5 reviewed); RT1 (R/w5r1-rational-t1-theorem0-general, AP); genus-drop Thm A (IPWS); standard: Deligne Hodge II/III, decomposition theorem for finite maps and surface resolutions, Riemann existence |
| Control: fold W=(z^3+wz,w) | PASSES every Hodge statement (same (S,rho) as a would-be Keller datum with R = residual parabola); fails only F5/RT1-with-retained. Line: s.3 (C1) |
| Control: punctured plane CxC* | passes (rational completion, H^1 pure weight 2); fails (B)/chi=1 elsewhere, not here. s.3 (C2) |
| Control: Danielewski A^2->Y_(l+1) | passes (source A^2): the IH statement is about the source. s.3 (C3) |
| Control: 3D docs/control-normalization.md | passes the 3D analogue: the mechanism is dimension-free. s.3 (C4) |
| Control: Vitushkin/Kulikov | fails at step (H0) (no algebraic compactification, no MHS). s.3 (C5) |
| Control: Briancon; RK maps | Briancon: no cover, vacuous. RK G1: passes (X_G1 rational); fails Lemma R/(B) elsewhere. s.3 (C6) |
| First gap | none inside the route: the route is retired. Any exclusion must use R (which sheets are filled), i.e. F5 / (B) / Stein-type input, not Hodge data of V_0. |

## 0. Setting

F: A^2 -> A^2 hypothetical Keller map of degree mu >= 2; S = S_F with components S_k; U = A^2 \ S;
D = F^{-1}(S); Utilde = A^2 \ D; p = F|: Utilde -> U finite etale (pi1-covering (F1)); rho the monodromy,
H = Stab(1). F_*Q = p_*Q_Utilde = Q + V_0. pi: X -> A^2 the normalizer, Xbar_rho its normal completion
over P^2, Ytilde_rho a resolution with snc boundary B = Ytilde \ Utilde. R = retained set: the boundary
components over S that are filled in the source (fixed points of meridians, (F4)).

For ABSTRACT (S,rho) all of Utilde, Xbar_rho, Ytilde_rho exist algebraically (Riemann existence, (F2));
this is step (H0). The Keller conditions are: every non-fixed cycle of every meridian is missing (F4)
and U tilde union R-components = A^2 (F5 / Ramanujam).

## 1. Theorem H (exact Hodge content)

(H1) IH^*(P^2, j_!* V_0) = IH^*(Xbar_rho) minus IH^*(P^2), as pure Hodge structures. Hence
     IH^1(P^2,V_0) = H^1(Ytilde_rho), IH^3 = H^3(Ytilde_rho), and the (2,0)-part of IH^2(P^2,V_0)
     equals H^{2,0}(Ytilde_rho). For every irreducible sigma of the Galois group G with sigma^H != 0
     the same holds summand-wise: IH^1(P^2,V_sigma)=0 and IH^2(V_sigma)^{2,0}=0 iff Ytilde has no
     H-invariant holomorphic 1-forms / 2-forms on the Galois closure, i.e. q=p_g=0 for Ytilde_rho.
     Representations with sigma^H = 0 are unconstrained by the source.
(H2) W_1 H^1(U,V_0) = W_1 H^1(Utilde) = H^1(Ytilde_rho). Gr^W_2 H^1(U,V_0) has dimension
     b_1(Utilde) - b_1(U) - 2q.
(H3) Gr^W_2 H^2(Utilde) = H^2(Ytilde)/<[B_j]>; Gr^W_3 H^2(Utilde) = sum_j H^1(B_j);
     Gr^W_4 H^2(Utilde) = H_1(dual graph of B)(-2). For a Keller datum all three are counts:
     Gr_2 = 0, dim Gr_3 = sum_j 2g(Dbar_j) (the Z_i and S_k are rational by Thm A and (F1)),
     dim Gr_4 = b_1(dual graph); the V_0-part is the difference with the target configuration.

Proof. (H1) pi is finite, so pi_* IC_{Xbar} is perverse, satisfies the support and cosupport
conditions (zero-dimensional fibres) and restricts to F_*Q on U; hence pi_* IC_{Xbar} = IC(F_*Q)
= IC(Q) + IC(V_0). Taking hypercohomology gives the first statement. For a normal projective surface
the decomposition theorem for a resolution gives H^k(Ytilde) = IH^k(Xbar) for k != 2 and
H^2(Ytilde) = IH^2(Xbar) + Q(-1)^{#exceptional curves}; exceptional classes are (1,1). The sigma form
follows by applying the H-invariant projector on the Galois closure (IC of Ind_H^G 1).
(H2) Deligne: for smooth Ytilde containing Utilde as dense open, H^1(Ytilde) -> H^1(Utilde) is
injective with image W_1; H^1(U) is pure weight 2 (U open in A^2), and F_*Q = Q + V_0 splits the MHS
through the algebraic trace correspondence.
(H3) The weight spectral sequence of (Ytilde,B) degenerates at E_2:
Gr_2 H^2 = coker(H^0(B^[1])(-1) -> H^2(Ytilde)), Gr_3 H^2 = H^1(B^[1])(-1) (H^3(Ytilde)=0 for rational
Ytilde, and in general the kernel to H^3), Gr_4 H^2 = ker(H^0(B^[2])(-2) -> H^2(B^[1])(-1)), which is
the cycle space of the dual graph. For a Keller datum, B contains the compactifying divisor of A^2,
which spans H^2(Ytilde) because H^2(A^2)=0; so Gr_2 = 0. B consists of Dbar_j (genus g_j), curves
at infinity and exceptional curves over points of D, all rational. QED.

## 2. Corollary H' (no-go) and what it retires

(i) Retention blindness. All objects in Theorem H depend only on (S,rho): the MHS of (U,V_0) is the MHS
of the etale cover Utilde -> U. The Keller hypothesis is a statement about R ((F4),(F5)). Two data
(S,rho,R), (S,rho,R') have identical Hodge invariants.

(ii) The only non-count content is q(Ytilde_rho)=p_g(Ytilde_rho)=0. Both follow from Q-acyclicity of
the retained filling Xo = Utilde union R-components (weaker than Xo = A^2):
 - q: H_1(Utilde) -> H_1(Ytilde) is onto with kernel generated by boundary meridians; Q-acyclicity of
   Xo gives H_1(Utilde;Q) spanned by the R-meridians (this is (RT1)); so H_1(Ytilde;Q)=0.
 - p_g: H^2_{Ytilde\Xo}(Ytilde) = H^BM_2(Ytilde\Xo) is spanned by curve classes and surjects onto
   H^2(Ytilde) since H^2(Xo;Q)=0; so H^2(Ytilde;Q) = NS_Q is of type (1,1) and p_g = 0.
 (Conversely q != 0 already contradicts (RT1)-with-retained, a topological test.)

(iii) The graded dimensions in (H2),(H3) are b_1(Utilde) = c(D) (RT1), b_2(Utilde) = h^1_c(D) (RT1),
genera of Dbar_j (Riemann-Hurwitz for Dtilde_j -> Stilde_k = P^1, branched only over singular points
of S and infinity, the local data (F3)) and dual-graph Betti numbers. These are Euler identities of the
type shown to admit no squeeze in R/coordinate-squeeze (Corollary N) and R/global-inequality Thm 3.1.

(iv) Extension classes of the MHS (Abel-Jacobi images of boundary points in Jac(Dbar_j)) are carried
by algebraic maps; the V_0 summand is cut out by an algebraic correspondence, so any compatibility is
automatic once the configuration exists. They impose nothing on rho.

Retired implication: "purity/weights of H^*(U,V_0), vanishing of IH^1(P^2,j_!*V_0), (2,0)-parts of
IH^2, or weight-2 dual-graph cycles of D constrain a Keller covering beyond F5, (RT1), (B) and
Riemann-Hurwitz." Correction to the task premise: the weight-2 part of H^2(Utilde) VANISHES for a
Keller source; dual-graph cycles give weight 4, genera weight 3.

## 3. Controls (where each fails, or why it passes)

(C1) Fold W(z,w) = (z^3+wz, w), exact (`fold_check.out`). Delta = 4w^3+27x^2 (cusp).
W^*Delta = (w+3z^2)^2 (4w+3z^2). Over the rational cusp point (x,w) = (2s^3,-3s^2), s=5/7, the fibre is
z = -5/7 (double, on the critical parabola w=-3z^2) and z = 10/7 (simple, on 4w=-3z^2). So the meridian
has type (2,1); Utilde = A^2 minus two rational parabolas meeting only at 0 (checked) and at one point
at infinity. H^1(U,V_0) = Q(-1) (pure), H^2(U,V_0) = Q(-2) (h^1_c(D) = 1, h^1_c(cusp) = 0; weight 4,
one dual-graph cycle; Gr_3 = 0 since both components are rational), IH^*(V_0) = IH^*(Xbar) - IH^*(P^2)
with Xbar rational: every statement of Theorem H holds. A Keller datum with this (S,rho) would need
R = {4w+3z^2=0} and the critical parabola missing: Xo = A^2 \ {w=-3z^2}, b_1 = 1, failing (RT1)-with-
retained exactly as recorded in the registry (RT1 line). The Hodge mechanism never reaches that line.
Independent oracle: factorization vs. root multiplicities at a rational point (two methods).
(C2) Punctured-plane sources C x C^*: completion rational, H^1 of any curve complement in C x C^* is
pure weight 2; (H1)-(H3) hold with Gr_2 H^2 possibly nonzero only through algebraic classes. They fail
chi(A^2)=1 in (B) (pi1-covering T2 audit, Section 7), which Theorem H does not strengthen.
(C3) Danielewski A^2 -> Y_(l+1): the IH statement concerns the SOURCE completion, rational here; the
target change only replaces IH^*(P^2) by IH^* of a completion of Y_(l+1). Passes. It fails the target
= A^2 hypothesis (control review-luna), not Theorem H.
(C4) 3D control (docs/control-normalization.md): the three-dimensional analogue of (H1)-(H2) holds
(IH^*(P^3,V_0) = IH^*(completion of the finite normalization) minus IH^*(P^3); source contains A^3,
so rational). Passes. Hence the mechanism is dimension-free and, by the control rule, cannot prove JC2.
(C5) Vitushkin/Kulikov non-algebraic maps: fail at (H0): the cover is analytic, not the analytification
of an algebraic cover of an algebraic curve complement, so no Deligne MHS and no IC decomposition on a
projective completion. (This is the only control the mechanism can even see.)
(C6) Briancon: no mate, no cover; vacuous. RK G1 (R/r1-rk-controls-t123): X_G1 = V((x^2+4st^2)^2 - s)
is rational, so q = p_g = 0 and Theorem H holds; G1 fails Lemma R/(B), outside this mechanism.

## 4. Targets

Row 8c (b), AM-stuck, deg_u P >= 3, m=u, p_N=38, z=(1,6,1) (R/bb5-r8c-am-stuck). The leaf lives in the
marked original-plane chart of an ACTUAL source A^2; hence Xo = A^2, and by Cor. H'(ii) q = p_g = 0 for
every rho and every (P,Q) in the chart; by (iii) the remaining numbers are the RH/(RT1) identities the
leaf already satisfies. No constraint on p_N, z, deg_u P or the mate degree results.
Row 8c (a), (N)/(1,9) j=2, mu > 54 (R/bb4-r8c-two-level-u): same; moreover the leaf's open items
((U0),(Kc),(Kp)) are statements about which sheets fill, i.e. about R, to which Theorem H is blind.
R7(ii) equal kappa (V) D = C+(0,d), (L) (R/bb5-r7-equal-kappa-zvk): for S = two (2,3) cusps, the
admissible rho are those passing (RT1)-with-retained; Cor. H'(ii) shows every such rho already has
q = p_g = 0, so the proposed prefilter "IH^1(V_sigma)=0 for sigma^H != 0" is implied by the tests
already applied in any rho search that checks (RT1). R7 sole-active (H3) and the R6 consumers: same
reasoning; the (H3) gap tau(X)=X is a statement about fixed sheets (R), invisible to Theorem H.

## 5. Why the mechanism must fail, and the one Hodge object that sees R

The Keller condition distinguishes a finite polynomial map (fold: ramified cycle FILLED) from a Keller
map (ramified cycle MISSING) with the same (S,rho). Theorem H's invariants are functions of the local
system V_0 on U, i.e. of (S,rho); (C1) realizes the same Hodge data by a non-Keller polynomial map. So
no statement about the VHS V_0, its weights, IH, or parabolic cohomology can separate them. The only
Hodge objects that see R are the MHS of Xo (or of the partial extension of F_*Q across R), and for a
Keller datum these ARE H^*(A^2): their content is exactly the filling condition F5 plus Q-acyclicity,
i.e. the covering formulation, already known to be equivalent to JC2 (registry, AP). No-go stands:
Hodge theory of the covering local system adds no constraint beyond F5, (RT1), (B) and Riemann-Hurwitz.

Non-claims: no RED cell is excluded; no review; standard theorems (Deligne weights, decomposition
theorem, Riemann existence) are used as textbook statements, not re-read in this pass.
