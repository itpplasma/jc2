# bn2: the e=0 (2k,3k) bracket-x lemma is a Keller-pair statement (Step 0), and the layer no-go

| Card | |
|---|---|
| Claim | (Thm 0) For A,B in C[x,y] even in x: J(A,B)=cx iff A=P(x^2/2,y), B=Q(x^2/2,y) with J(P,Q)=c. Via C1 (IPWS), the even e=0 survivors are exactly S=y^eps(y^2-bx^2)^m, b!=0, gcd(eps,m)=1, (eps,m)!=(1,1) [(T3), k=eps+2m>=4] and S=y^2-bx^2 [(T2), k=2]. So the e=0 lemma, even in x, is EQUIVALENT to (H): no plane Keller pair has (2,1)-weighted tops c(y^eps X^m)^2, c'(y^eps X^m)^3 in graded coordinates. (H) at eps=1 is a positive-slope-edge exclusion (Lang type). (Prop 3) Via psi=(1/x,x^3y) the lemma, over chart outputs, is the row-8c (b2) chart exclusion itself. (N1) The layer identity J(A,R*)=2cxB, R* free, holds for every c. |
| Status | Thm 0, Cor 0.1, Prop 3, N1: AUTHOR-PROOF (elementary), checks EXACT-COMPUTATION-SCOPED (step0_check.log). Unreviewed. The target e=0 lemma: OPEN, now shown JC2-type hard. Uniform layer-(k+2) exclusion: NOT PROVED, retired as a standalone mechanism (N1). |
| Base | assigned 94a2552d; read at local HEAD 7a64bc9b (child adding only a Slurm rule line). No git writes. |
| Cell | FA/08 row 8c (b2), d-uniform polynomial chart consumer (G44-style bracket-x reduction). |
| Mechanism | Step 0 falsifier: pull back by maps of Jacobian x ((x^2/2,y) and psi); C1 root rule; Newton-polygon reading. |
| Depends on | Thm C1 (bn1-chart-2k3k-uniform-lemma, Opus IPWS); quadratic-field pair (reviewed control, IPWS). Lang 1991 framing only as quoted in research/literature/03-prior-art-collisions.md l.16-24 (QUOTED, not rechecked). |
| Removed hyp. | none added to the task lemma; (H) removes the chart hypotheses (edge powers, reciprocal outputs). |
| Ctrl C*xC / punctured plane | A bracket-x pair IS an etale map on {x!=0}=C*xC. The quadratic-field pair (S=x^3y^8, e=3) realises every hypothesis but e=0 (Opus review s.3): fails at the line "S coprime to x", nowhere in Thm 0. It shows JC2 alone cannot imply the lemma's e>0 analogue. |
| Ctrl Danielewski A^2->Y_(l+1) | Target Y_(l+1) is not A^2; no pair (A,B) in C[x,y] with J=cx. Fails at the hypothesis line of Thm 0. |
| Ctrl fold cusp W=(z^3+wz,w) | Jacobian 3z^2+w is not cx for any coordinate x (irreducible conic-type curve). Fails at "J(A,B)=cx". |
| Ctrl Briancon (no mate) | No B; fails at "B with top S^3". RK maps: rational, fail at "A,B polynomial". |
| Ctrl 3D (control-normalization.md) | Thm 0 is dimension-free (x_1^2/2 pullback); it is an equivalence, not an invertibility proof, so the 3D control realises its 3D analogue harmlessly. Cor 0.1 uses C1 (plane F1 + P^1 ODE). |
| Positive control | S=x^k (e=k): explicit pair A=(x^k+y)^2+2x, B=(x^k+y)^3+3x(x^k+y), J=6x (bn1-fullspace) is not even and has e=k; untouched. |
| First gap | The chart-restricted (T2) lemma needs the coupled system (R*=B^2-A^3-eps A-eps0, i.e. every layer of A^(3/2)) plus the original edge powers; no finite top-layer identity can do it (N1). Repaired full-space oracle NOT built (budget). |

## 0. Setting

A,B in C[x,y], A_top=S^2, B_top=S^3, deg S=k>=2, S not a proper power, x not dividing S
(e=0), J(A,B)=cx, c!=0. Thm C1 (IPWS) leaves at e=0 only (T2) (two roots, 3p not in {k,2k}) and
(T3) (three roots u_i, sum(k-3m_i)u_i=0, 3m_i!=k).

## 1. Step 0: the even pullback (Thm 0 and Cor 0.1)

Thm 0. Let A,B be even in x. Then J(A,B)=cx iff A=P(x^2/2,y), B=Q(x^2/2,y) with P,Q in
C[X,y] and J(P,Q)=c. The ordinary top of A is P_w(x^2/2,y), P_w the (2,1)-weighted top.

Proof. Evenness gives A,B in C[x^2,y], so P,Q exist and are unique. The chain rule gives
J(A,B)=x*J(P,Q)(x^2/2,y). Hence J(A,B)=cx iff J(P,Q)(x^2/2,y)=c, iff J(P,Q)=c, because
(x^2/2,y) is dominant. The monomial X^i y^j goes to 2^(-i)x^(2i)y^j, of ordinary degree 2i+j.
This map is injective on monomials, so tops correspond. QED. (Check (1): a tame automorphism
pulls back to J(A,B)=x exactly.)

Cor 0.1. Let S be even, not a proper power, and coprime to x. Then
S=y^eps*prod(y^2-b_i x^2)^(m_i), with roots 0 (if eps>0) and ±sqrt(b_i). By C1 at e=0,
N in {2,3}.
- N=2 needs eps=0 and a single b, so S=(y^2-bx^2)^m, which is a non-power only for m=1 (k=2).
- N=3 needs eps>=1 and a single b, so S=y^eps(y^2-bx^2)^m with gcd(eps,m)=1.
  The (T3) hyperplane (k-3eps)*0+(k-3m)(sqrt b-sqrt b)=0 holds automatically (x->-x symmetry).
  The condition 3m_i!=k reduces to eps!=m, i.e. (eps,m)!=(1,1).

Check (6): a generic linear solve of LF J(S,rho)=xS^2 agrees with this rule on 8 cases
(1,1),(2,1),(1,2),(3,1),(3,2),(2,3),(1,3),(4,1): only (1,1) fails. The (1,1) failure is C1's
k=3 exclusion of y(y-x)(y+x).

In the pullback, U(X,y)=y^eps(y^2-2bX)^m. The graded automorphism sigma: X->(y^2-X)/(2b) has
weight 2, constant Jacobian, and preserves the (2,1) grading. It maps U to (2b)^(-m)*y^eps*X^m
(check (3)). Hence:

  e=0 lemma restricted to x-even pairs  <=>  (H): no plane Keller pair (P,Q) has (2,1)-tops
  c(y^eps X^m)^2, c'(y^eps X^m)^3 with gcd(eps,m)=1, (eps,m)!=(1,1) [k>=4], or X^2, X^3 [k=2].

(H) is a Newton-polygon exclusion; for eps=1 it is a positive-slope-edge one. Take eps=1.
Every monomial X^iy^j of P has 2i+j<=4m+2, with equality only at (2m,2). So max deg_X P=2m.
The (1,0)-tops X^(2m)p(y) and X^(3m)q(y) have bracket 0 (weight 5m>1), so p=r^2 and q=r^3
up to constants, with r linear. Translate y to the root of r (the tops are unchanged). Then
the vertex (2m,2) is joined to a point with j<2 and i<2m. Such a point exists: otherwise
y^2 | P, and then y | J(P,Q). That edge has positive slope. (For eps>=2, points
right of 2m are possible and the reading is only a vertex exclusion.) So proving the
lemma for all k proves a family of Lang-type positive-slope exclusions for pairs of ratio 2:3,
the degree ratio of the whole row-8c chart. The prior-art note (l.16-24) quotes Lang 1991: the
general positive-slope exclusion is JC2. We know no proof of the family (H). Small k are
covered by published degree bounds (Moh <=100, QUOTED, not rechecked), so a CAS confirmation at
k=3..8 cannot discriminate. VERDICT: the unrestricted e=0 lemma is JC2-type hard. The
restriction to chart hypotheses is mandatory.

## 2. Step 0 continued: psi-pullbacks are the chart itself (Prop 3)

Prop 3. psi(x,y)=(1/x, x^3y) has det Dpsi=-x (check (4)). A,B in C[x,y] with J(A,B)=cx is
equivalent to P=A(1/X, X^3Y), Q=B(1/X, X^3Y) in C[X^(±1),Y] with J(P,Q)=-c. Here
supp P lies in the cone {i<=3j}: X^iY^j goes to x^(3j-i)y^j, of ordinary degree 4j-i, so
the ordinary top is the (-1,4)-face. e=0 says the face meets the cone wall i=3j. For
S=y^p(y-ax)^q: U=X^(3p-q)Y^p(YX^4-a)^q. This is exactly the G44 construction
(row8c-g44-polynomial-consumer-low: P∘phi with phi the Laurent shear, then psi; G44 has
p=3, q=8). So (T2) at e=0, over chart outputs, is the (b2) exclusion for every single-root
cell at once. It is not a reduction of the residual; it restates the residual.
Consequence: every bracket-x pair is an etale map C*xC -> C^2. There, non-injective maps
exist (quadratic-field pair, e=3), so no implication "JC2 => e=0 lemma" is available either.
A proof must use e=0, or the chart hypotheses, in an essential way.

## 3. No-go N1: the layer-(k+2) identity alone cannot force c=0

Normal form (C1 s.2): B^2-A^3=eps*A+eps0+R*, deg R*=k+3, top rho=(c/k)LS, and
J(A,R*)=2cxB. Write A=S^2+a_1+..., B=S^3+b_1+..., R*=rho+r_1+... (graded, deg r_1=k+2).
B=[A^(3/2)]_(>=0) gives b_1=(3/2)S a_1. The degree-3k component (the "layer k+2") reads

  2S*J(S,r_1) + J(a_1,rho) = 3c*x*S*a_1.

N1. For every c, and every S admitting rho (every (T2)/(T3) shape), the triple
(A,B,R*)=(S^2,S^3,rho) satisfies J(A,R*)=2cxB in EVERY degree. Its layer-(k+2) identity holds
with a_1=r_1=0. (Check (5): even (T3), eps=1, m=2, c=1,3,-2; the residual is exactly 0.) The
model violates only the DEFINITION R*=B^2-A^3-eps*A-eps0 (here B^2-A^3=0, not rho).
Consequence. An x-coefficient identity read off J(A,R*)=2cxB, with R* treated as a free form,
never forces c=0. At no finite depth and in no k is it enough. Any exclusion must use the
coupling of R* with all layers of A: the vanishing of the components of A^(3/2) in degrees
(max(-k,3-2k),0), and S-denominator polynomiality down to degree 3-2k. For even (T3) this
coupled system at fixed k is equivalent, by Thm 0, to (H) at that k. So the "uniform in k"
layer mechanism for (T3) would prove the (H) family (s.1). RETIRED: "layer-(k+2) x-coefficient
identity forces c=0 uniformly in k" as a standalone mechanism, for (T2) and (T3) alike.
The (T2) argument is literally the same (rho exists by C1, a_1=r_1=0).
Not retired: an argument through the coupled system that uses e=0, or the chart hypotheses.

## 4. Which version is (not) proved

Proved here: Thm 0, Cor 0.1, Prop 3, N1 (all elementary; AUTHOR-PROOF).
Not proved: the e=0 lemma, in any version. The version a consumer can use must add the
chart hypotheses of row8c-g44-original-frame-low: P a genuine plane Keller pair (not only a
Laurent one), original edge powers, and a single-root upper face making the reciprocal outputs
polynomial. Under Prop 3 that version is the per-cell chart exclusion. G44's own exclusion used
the E1 pole return (actual-source input), not a bracket-x layer identity. That is evidence that
the uniform consumer needs the pole/edge data, not only (A,B).

## 5. Consumer: d=24 cells and the G44-style bracket-x reduction

The reduction (row8c-g44-polynomial-consumer-low) needs a single-root upper face
X(X^2Y-r)^D after the Laurent shear. The consumer then gives v_(1,-3)=0 and polynomial
(A,B)=psi(phi(P,Q)). Per cell (source: bn1-chart-d24-cell-list-pole-return s.4, not re-derived):
- C42 (84,126), A0=(12,30), chain length 2, t_24=-12. Obstruction: s.1 fails (length>=2,
  clause (13) does not identify A0'), and s.3 has a w-top tie j=20,21 at weight 42. Upper face
  unknown. Reduction NOT available.
- C45 (90,135), length 1. s.1 and s.2 transfer (auxiliary F=UV h(t), deg h=7). Obstruction at
  s.3: the E1 w-top can sit at u^22f^68, and the top form c u^22 f^66(alpha f+beta u)^2 with
  beta!=0 is a TWO-root face. The single-root premise fails. Reduction NOT available (unless
  beta=0 is forced, the unverified power-6 remark).
- C48a-e (96,144), 2G=4d as G44. s.3 transfers (in_w P=b f^72u^24, in_w Q=c f^108u^36). Obstruction
  at s.1: every chain has length >=2. C48a/C48e start with a (1,0) transition (two-point top
  u-column), so A0' and the upper face (hence D) are unknown. Reduction NOT available.
None of the seven cells currently admits the reduction. Even where it would, Prop 3 shows the
e=0 lemma would restate that cell rather than close it.

## 6. Controls, files, next

Controls: see card. The quadratic-field pair is the decisive hostile control. It passes every
step of s.1-3 except the e=0 line, and N1 applies to it as well.
Files: step0_check.py -> step0_check.log (sympy over Q, timeout 120, ~5 s). Oracles:
(2)/(6) use a generic linear solve against the C1 closed-form rule; (1)/(4) use chain-rule
behaviour on explicit maps.
Not done: the repaired full-space oracle (y^k vs (y-x)^k invariance) and the k=3,4,5,7,8 runs.
Per s.1 such runs are non-discriminating for even (T3) at small k.
Directory note: the harness assigned bn2-chart-2k3k-e0-uniform-layer; the inner task text said
bo1-...; only bn2 was written.
Next (decisive): a coupled-system theorem for (T2) that uses the chart's original edge powers,
tested first against (H) at eps=1, m=2 (k=5, P of (2,1)-degree 10). Any argument that also
proves (H) for all m is a JC2-type claim and needs a Lang-level review.
