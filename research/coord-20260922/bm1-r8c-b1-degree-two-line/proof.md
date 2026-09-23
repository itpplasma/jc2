# Row 8c (b1): the degree-two line, its node, and the second preimage branch

MECHANISM (one line): a global double-point Gwozdziewicz argument. Write F^{-1}(F(L0)) = L0 + V(H), with H in C[f,u]; the node's second branches lie on V(H); then close using global properties of V(H).

| card | |
|---|---|
| claim | (U) at NQ/TD, every open h_N in 19..28 has one normal form, F\|L0=(u^2,u^3+eta u) with eta!=0, so F is noninvertible automatically. (N) First checkpoint, the node structure for (0,4,0), which is the same for all three triples: F^{-1}(F(L0))=L0+V(H), H(0,u)=-kappa(u^2+eta), transverse branches B+-. (S) the u-graded skeleton has no polynomial realization. (NG) the node-local data cannot decide: control (b) is the fold cusp W composed with a square root |
| status | (U),(N),(S) AUTHOR-PROOF (short exact proofs); identities A,B,C,D,S EXACT-COMPUTATION-SCOPED on two engines (sympy check.py, Sage check_sage.sage); h_N=19 exclusion OPEN; uniform "deg P(0,u)=2 => automorphism" OPEN |
| base commit | 6ec31595 (dependencies unchanged at cd38ce69) |
| cell | FA/08 row 8c, sub-cell (b1): NQ/TD contract on the original plane C[f,u], v_N=min{4i-19j} |
| mechanism | etale pullback of the plane equation of the nodal cubic, plus Gwozdziewicz's proof read step by step |
| depends-on | NQ/TD (bb3, bl1 reviewed); line floor C_20260923_ROW8C_NQ_LINE_INJECTIVITY_H19_FLOOR; h19 packet C_20260923_ROW8C_NQ_H19_NODAL_LINE_CONTROL; Gwozdziewicz alg-geom/9305008v1 (cached in row8c-line-injectivity-floor-low/sources) |
| control (a) C x C*, (u^2,u^3+lam f/u) | fails at U, line "eta!=0 by immersion at u=0": L0 minus 0 is only C*, the restriction is the cusp (u^2,u^3), and Q is not in C[f,u] |
| control (b) formal h19 pair | satisfies U and N(i)-(iii) (only J restricted to L0 is used); first fails at N(ii), "H in C[f,u]", and hence at N(iv); see section 4 |
| (c) Morrow J=0 | fails at N(ii): H(0,u)=-(u^2+eta)J(0,u)=0, so the pullback is not reduced and there is no etale branch count |
| fold cusp W=(z^3+wz,w) | J=3z^2+w is not constant, so it fails at N(ii). Control (b) equals W after an automorphism, composed with a square-root branch (section 4) |
| Briancon (no mate) | fails at the hypothesis that a mate Q exists; U and N use Q |
| Danielewski A^2->Y_(l+1), RK maps | N is etale-local and excludes nothing, so these are not contradicted by N. They fail at the closing step (Gwozdziewicz or Abhyankar-Moh straightening, which needs source and target A^2). For RK, the source is not the original plane (registry: chi(X)=1) |
| 3D control | the dimension-two step is N(ii): F(L0) is a hypersurface V(g), so g o F = f H is a divisor; in dimension 3 the image of a line has codimension 2. The 3D control is also injective on its line |
| first gap | no theorem turns the global data of V(H) (a closed curve, meeting L0 in exactly 2 points, with normalization etale over A^1_t, degree d-1 over C off S_F) into a contradiction |

## 1. Gwozdziewicz 1993, Theorem 1.1: where injectivity enters

I read the whole proof (page 2 of the source text). Injectivity is used once. It makes gamma(x)=H(x,0) an embedding: injectivity plus gamma'!=0, which is Jacobian-driven. Abhyankar-Moh then gives H1 in Aut with gamma(x)=H1(x,0). Lemma 2.3 is applied to G=H1^{-1} o H with G(x,0)=(x,0). Its Newton-polygon step reads: (1,0) in N_f gives (deg g/deg f,0) in N_g, which contradicts g(x,0)=0.

For the nodal image both steps fail:
- The Abhyankar-Moh step fails because C=F(L0) is singular, so no automorphism takes it to a line.
- The nodal analogue of Lemma 2.3, with H(x,0)=(x^2,x^3+eta x), passes the polygon test. (2,0) in N_P gives (3,0) in N_Q, as required, since deg Q/deg P=3/2.

So a double-point version needs new global input beyond the Newton polygon at the axis.

## 2. Proposition U: one normal form for the whole band 19<=h_N<=28

Let F=(P,Q) at NQ/TD with J=kappa in C*, p_N=2h_N and q_N=3h_N, with 38<=p_N<57, i.e. 19<=h_N<=28.

Proof.
1. Monomiality of v_N gives deg P(0,u)<=floor(p_N/19)=2 and deg Q(0,u)<=floor(q_N/19)<=4. If deg P(0,u)<=1, the line floor makes F an automorphism, so assume degree 2.
2. Apply a source translation u->u+b, which keeps L0={f=0}, and an affine map of the target x-coordinate so that P(0,u)=u^2.
3. Write Q(0,u)=A(u^2)+uB(u^2) with deg A<=2 and deg B<=1, and apply the triangular target automorphism y->y-A(x). The restriction becomes (u^2,uB(u^2)).
4. Etale at (0,0) means the immersion (2u,B(u^2)+2u^2B'(u^2)) is nonzero at u=0, so B(0)!=0.
5. Collisions: u1!=u2 with u1^2=u2^2 forces u2=-u1!=0, and then B(u1^2)=0. So F|L0 is injective iff B is constant. In that case Gwozdziewicz makes F an automorphism, contrary to noninvertibility.
6. Otherwise B has degree 1, and scaling gives (u^2,u^3+eta u) with eta!=0. QED.

Consequences.
(a) All seven open values 19, 21, 22, 24, 25, 26, 28 share the single nodal normal form. Any nonexistence theorem for "Keller map on the original plane with F|L0=(u^2,u^3+eta u)" closes all of them at once, given the respective NQ supports.
(b) Such an F is never an automorphism, since it identifies (0,u+) and (0,u-). So the target statement "deg P(0,u)=2 forces an automorphism" is equivalent to nonexistence of the nodal normal form. The injective case B=const is realized, for example by (u^2+f,u).
(c) For h_N>=29, deg P(0,u)<=3 and more normal forms appear. U does not cover them.

## 3. Proposition N (first checkpoint): the node, its preimages and the branches

Take the triple (0,4,0), so (p3,q3)=(10,15), P: i>=5j-10, Q: i>=5j-15. The statement uses only the normal form, and holds verbatim for (1,2,1) and (2,0,2).

Setup: g(x,y)=y^2-x(x+eta)^2 cuts out C=F(L0). Its node is n0=(-eta,0), and u+-=+-sqrt(-eta).

(i) F^{-1}(n0) meets L0 exactly in (0,u+) and (0,u-). Hence the generic degree satisfies d>=2.
(ii) g o F=f*H with H in C[f,u] and H(0,u)=-kappa(u^2+eta). In particular f does not divide H, and F^{-1}(C)=L0 u V(H) as reduced divisors.
(iii) V(H) meets L0 exactly at (0,u+-), each with intersection multiplicity 1, so V(H) is smooth there and transverse to L0.
  - At (0,u+) the germ of F^{-1}(C) is exactly L0 u B+. Here B+ is the germ of V(H), and F maps B+ isomorphically onto the branch of C at n0 that is the image of L0 near u-. The same holds with + and - exchanged.
  - Tangent of B+: (8 u+ eta/kappa, -1-4 eta P_f(0,u+)/kappa).
  - Every singular point of L0 u V(H) lies over n0 and is an ordinary node. The points of V(H) over n0 other than (0,u+-) are not determined by any finite jet.
(iv) Let D be a component of V(H), with normalization D~. Then F|D lifts to a map D~ -> A^1_t, the normalization of C, which is unramified. A missing point of D~ over a finite t0 is a place at infinity of D along which F tends to gamma(t0). By the definition of the non-properness set, gamma(t0) lies in S_F.

Proof.
- (i): gamma(u)=gamma(u') with u!=u' iff u'=-u and u^2=-eta.
- (ii): the identity (d/df)(g o F)|_{f=0}=-(u^2+eta)*J(0,u) holds for all P,Q with this L0 restriction (identity A, both engines). Set J=kappa.
- (iii): H(0,u) has simple roots at u+-. F is a local analytic isomorphism at each point, so F^{-1}(C) is locally isomorphic to C: two transverse branches over n0 and one branch elsewhere. The tangent follows by solving dF(0,u+)(a,b)=gamma'(u-) with Cramer's rule, using det=kappa and Q_u(0,u+)=-2 eta (identity B).
- (iv): every analytic branch of D maps isomorphically onto a branch of C, and the branches of C correspond bijectively to the points of A^1_t. D~ is normal, so it lifts to the normalization of C. D is closed in C^2, so D~ -> D is finite. QED.

Why N alone excludes nothing: (i)-(iii) follow from J restricted to L0 (identity A). Every germ statement also holds for control (b). Section 4 checks this.

## 4. Control (b) is the fold cusp composed with a square root

Control (b) is the h19 packet's pair: c(f)^2=4/9+4f/3 with c(0)=-2/3, P=u^2+c, Q=u^3+(3/2)c u. Put f(c)=(3/4)c^2-1/3, so c(f) is the branch at c=-2/3 of the inverse of this double cover.

In the coordinates (c,u), the pair is the polynomial map G(c,u)=(-W2/3,-W1/2) o B with W(z,w)=(z^3+wz,w) and B(c,u)=(u,-3(c+u^2)), a polynomial automorphism (identity C2).
- J_(c,u)(P,Q)=(3/2)c: the fold of W sits at c=0, i.e. f=-1/3 (identity C3).
- dc/df=1/((3/2)c), so J_(f,u)=1: the fold of W and the branch point of the square root cancel.
- The series c(f) has radius exactly 1/3 because its branch point sits on the fold.

Its preimage of C, computed exactly in (c,u) (identities D0-D2, both engines):
- G^{-1}(C) is {c=c0} together with C'_c, the image of the hyperbola (u-t)(u+2t)=-2, which is isomorphic to C*.
- The node has three preimages: (c0,+-1) on the line, and (1/3,0), which is a node of C'_c.
- The map C'_c -> A^1_t ramifies exactly at the two points of C'_c on the fold c=0.

Pulled back to f near 0, the germs at (0,+-1) satisfy N(i)-(iii) literally, with eta=-1 and kappa=1. The third preimage c=1/3 lies over f=-1/4, on the other sheet, since c(-1/4)=-1/3.

First failing line: N(ii) "H in C[f,u]". The formal H is in C[[f]][u] and defines no closed curve in C^2_(f,u). Its continuation lives on the double cover, where N(iv)'s unramifiedness fails at the fold. So control (b) passes every germ-along-L0 statement and fails exactly at global polynomiality in f. This matches the task's requirement for this control.

## 5. Lemma S: the u-graded skeleton has no polynomial realization

Let P=u^2+a(f) and Q=u^3+b(f)u+e(f) with a,b,e in C[f], and J_(f,u)(P,Q)=kappa!=0.

Then J=(3a'-2b')u^2-2e'u+a'b (identity S, both engines), so:
- b'=(3/2)a' and e'=0;
- (3/4)a^2+beta a=kappa f+gamma, where b=(3/2)a+beta.

If deg a=m>=1, the left side has degree 2m, which is not 1. If a is constant, then a'=0, and J=a'b=0 contradicts kappa!=0. So no such pair exists, while control (b) is exactly the C[[f]] solution a=c(f).

This is the smallest polynomiality-in-f obstruction. It excludes only realizations whose E3 skeleton has no terms beyond u-degree (2,3). The h19 supports allow f^5u^3, f^10u^4, ... in P, so it does not exclude h19.

## 6. No-go statement (what is retired)

Retired implication (NG): take any argument whose inputs are the NQ supports, F|L0, the full f-adic germ of F along L0, the Newton polygon on the u-axis, and the local branch structure of F^{-1}(F(L0)) at the node preimages, i.e. N(i)-(iii) and any finite amount of branch jet data. Such an argument cannot exclude h_N=19, because control (b) realizes all of these inputs.

This extends the reviewed finite-jet retirement (route ledger, h19) to the node-branch mechanism. The local half of the double-point Gwozdziewicz route is a consequence of J|L0 (identity A) and carries no new information.

Retained: N(iv) and the global curve V(H). Control (b) fails at those, and they are the only inputs of this route that see polynomiality in f.

Not claimed:
- no exclusion of h_N=19 or of any open h;
- no equivalence with JC2. Whether every Keller counterexample has, up to automorphisms, a line with a nodal (u^2,uB(u^2)) image is unknown.

## 7. First gap and next checkpoint

The gap: a contradiction from V(H) that uses global algebraicity. N(iv) alone is too weak. Unramified quasi-finite maps from affine curves to A^1 exist (for example the inclusion C* -> A^1), so an unramified normalization is not contradictory by itself.

Candidate global counts (unproved):
- (1) The projective degree of V(H): deg H = 2 + (intersection of the closures at the point at infinity [0:1:0]). Compute its local contribution from the N/E3 supports and the key root R=P^3-Q^2, for which R|L0=-eta u^2(2u^2+eta) in this normalization.
- (2) V(H) -> C has degree d-1 off S_F. Compare the places of V(H) at infinity with the E1/M boundary of the NQ completion.
- (3) The fibre over n0: #F^{-1}(n0)<=d. In control (b) the count is 3, achieved by the fold.

Next checkpoint: for (0,4,0), compute the Newton polygon of H at the point [0:1:0] at infinity, from the support region P: i>=5j-10, Q: i>=5j-15, and test whether V(H) can have the places required by (2).

## Files and replay

- check.py (sympy): identities A0, A1 (generic degree-5 f^1,f^2 coefficients), B, C0-C3 (series to f^12), D0-D2, S. Log: check.log, 11 PASS.
- check_sage.sage (Sage; independent code path): the same identities via random rational specializations, a number field, a power series ring and elimination ideals. Log: check_sage.log, 16 PASS.
- Both run under timeout 120.
