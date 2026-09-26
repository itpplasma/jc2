# bn1: the nodal normal form, identity system and key roots (first checkpoint)

| card | |
|---|---|
| claim | (E) The system (I1)/(I2) and the corrected key root R=P^3-Q^2+2eta P^2+eta^2 P=-fH are equivalent to "F Keller and g(F) in (f)". (FU) Every formal Keller extension of gamma=(u^2,u^3+eta u) is F0 o sigma, where F0 is the h19 pair (explicit form below) and sigma is a unique formal symplectic source change with sigma=id mod f. So every f-order of the recursion is solvable in C[u], and no coefficient is ever forced out of C[u]. (H0) The h19 pair leaves C[f,u] only at the u^0 coefficient of H. (L) For a polynomial nodal F, the pullback X of the fold map G by F is irreducible, of degree 3 over the source and etale over A^2. The lift of F through G is therefore a genuine 3-valued algebraic function. |
| status | E, FU, H0, L: AUTHOR-PROOF (short proofs below). The identities are EXACT-COMPUTATION-SCOPED on two engines: sympy check.py, 26 PASS; PARI/GP oracle.gp, 10 PASS, with an independent Hensel oracle for FU. The nodal impossibility is OPEN. No class is excluded. |
| base commit | task base 18ce45e3; read at HEAD=origin/main 074c1916 (dependencies unchanged). check.py sha256 771ffb04ba5e3a5b, oracle.gp 43cb8daec30c522e |
| cell | FA/08 row 8c (b1): NQ/TD nodal normal form (bm1 Prop U), uniform in h_N |
| mechanism | chain rule for {g(F),.}; f-adic Newton lifting through the invertible dF0; base change of the finite fold map G |
| implication retired | (NG1) Excluding the nodal form by the recursion from (I1)/(I2), or from the key root J(P,R)=-2kappa Q, with f-adic or u-degree coefficient bounds. The whole f-adic germ is F0 o sigma, so the only content left is whether some sigma makes the series terminate. That question is the problem itself. |
| removed hypothesis | none. FU holds for all formal extensions; L needs F polynomial |
| depends-on | bm1 Prop U, bm2 IPWS; quadratic/cubic source-coordinate inverse theorems (QUOTED, frontier index lines 173-174), used only for deg_u P, deg_u Q>=4 |
| controls | table in section 5. The h19 pair fails L at "F polynomial" and H0 at u^0. C x C* fails at eta!=0. Morrow fails at kappa!=0. The automorphism (u^2+f,u) fails L's degree-one exclusion because J(G_B)=1 is a unit. The 3D control, Danielewski, RK and Briancon fail at named hypotheses. |
| consumer | NQ nodal contract (all h_N), and every carrier whose line restriction is this nodal immersion |
| first gap | show that no formal symplectic sigma (fixing L0) makes F0 o sigma polynomial. Equivalently, obstruct an irreducible triple cover X of A^2_src, branched exactly along F^{-1}(Delta) (Delta a cuspidal cubic), with X->A^2_(a,u) etale of degree deg F |

Conventions: {A,B}=A_f B_u-A_u B_f and J=J(P,Q)={P,Q}=kappa. gamma(u)=(u^2,u^3+eta u), eta!=0. The nodal cubic is g=y^2-x(x+eta)^2 with g_X=-(3x^2+4eta x+eta^2) and g_Y=2y. Write g(F)=fH.

## 1. Lemma E: the identity system and the key root carry only the hypotheses

Put L(A)=H A_u+f{H,A}. Then L(A)={fH,A}. By the chain rule, {g(F),A}=g_X(F){P,A}+g_Y(F){Q,A}, so
 (I1) H P_u+f{H,P}={g(F),P}=g_Y(F){Q,P}=-2kappa Q,
 (I2) H Q_u+f{H,Q}={g(F),Q}=g_X(F){P,Q}=kappa g_X(P,Q)=-kappa(3P^2+4eta P+eta^2).
The signs agree with the task (C1b,c; O1b,c; the identities hold with J in place of kappa for any pair).

Converse. Suppose P,Q,H satisfy (I1),(I2) with J=kappa!=0, and put D=g(F)-fH. Then {D,P}={D,Q}=0. This is a linear system for (D_f,D_u) with determinant J=kappa, so D is constant. At f=0, D=g(gamma)=0.

Key root. R:=-g(F)=P^3-Q^2+2eta P^2+eta^2 P=-fH. Then J(P,R)=-g_Y J=-2kappa Q (C1d,e; O1d). So the corrected key root with lower terms is exactly -fH. K7's root P^3-lam Q^2 differs from it only by 2eta P^2+eta^2 P.

Consequence: (I1), (I2) and the key-root identity add nothing to "Keller and F(L0) in V(g)". Any contradiction must come from polynomiality.

## 2. The recursion (first checkpoint) and Theorem FU

Write P=sum f^n p_n, Q=sum f^n q_n and H=sum f^n h_n, with p_0=u^2 and q_0=u^3+eta u. Order n gives the following (C2a,b, symbolic generic coefficients, n=0,1,2):
 [J]_n=(n+1)[(3u^2+eta)p_(n+1)-2u q_(n+1)]+(terms in p_<=n, q_<=n),
 h_n=(u^2+eta)[2u q_(n+1)-(3u^2+eta)p_(n+1)]+(terms in p_<=n, q_<=n),
 order 0: (3u^2+eta)p_1-2u q_1=kappa, so h_0=-kappa(u^2+eta).
By Lemma E, (I1)_n and (I2)_n then hold automatically. The recursion is therefore one scalar equation per order,
 (3u^2+eta)X-2uY=rho_n in C[u].
It is always solvable because gcd(3u^2+eta,2u)=1 when eta!=0. The solutions are one particular solution plus phi(u)(2u,3u^2+eta) with phi in C[u] free (C2c). One can take p_(n+1)=rho_n(0)/eta constant.
Answer to the checkpoint question: no coefficient is ever forced out of C[u], at any order.

**Theorem FU.** Let a(f) in fC[[f]] be the root of eta a+(3/4)a^2=kappa f. Put
 G(a,u)=(u^2+a, u^3+(eta+3a/2)u),  F0(f,u)=G(a(f),u).
Let F in C[u][[f]]^2 have J_(f,u)F=kappa in C* and F(0,u)=gamma. Then there is a unique sigma in C[u][[f]]^2 with sigma_f=f mod f^2, sigma_u=u mod f, J(sigma)=1 and F=F0 o sigma.

Proof.
- J_(a,u)G=eta+3a/2 (C3a), and da/df=kappa/(eta+3a/2), so J_(f,u)F0=kappa (C3b). F0 restricts to gamma.
- dF0 has determinant kappa, a unit. Newton iteration sigma<-sigma+dF0(sigma)^(-1)(F-F0 o sigma) starts at sigma=id with error in (f). Substituting f->sigma_f is legitimate because sigma_f is in (f). The error squares f-adically, so sigma exists. Uniqueness follows from invertibility of dF0 by f-adic induction.
- J(sigma)=J(F)/J(F0)(sigma)=1. If sigma_f=f(1+alpha_0(u))+O(f^2), then J(sigma) at f=0 equals 1+alpha_0, so alpha_0=0. QED.
Direct form: normalize p_(n+1) to be constant. Then P=u^2+a(f), and J=kappa becomes Q_u-2uQ_a=kappa f'(a) along characteristics. Q(0,u)=u^3+eta u forces f(a) to be the quadratic above and Q=u^3+(eta+3a/2)u. This is bm1 Lemma S. The injective case B=const gives f(a) linear, a polynomial and F0 an automorphism. That is exactly the dichotomy "injective iff automorphism" in dimension two.
Checks: C5a-d (a random extension built by the recursion equals F0 o sigma mod f^5, with J(sigma)=1). O3a-c is an independent oracle: sigma is recovered by Hensel on the cubic -T^3/2+(eta+3P/2)T-Q=0, and J(f(P-T^2),T)=1 is verified.

Consequence (NG1). The nodal problem is equivalent to: some sigma in Aut_1 (formal, symplectic, identity on L0) makes F0 o sigma a polynomial pair. So f-adic data, coefficient degrees and the recursion are exhausted. This sharpens bm1 (NG): the germ along L0 is not only uninformative, it is unique up to sigma.

## 3. Where the h19 pair leaves C[f,u] (Prop H0)

For F0: g(F0)=f H0 with H0=-kappa(u^2+eta+phi), phi=a(4a+5eta)/(3a+4eta) (C4a; O2b).
- The u^2 coefficient of H0 is the constant -kappa.
- The only nonpolynomial coefficient is the one at u^0, namely -kappa(eta+phi(f)).
- C[f] inside C(a) is the fixed field of the deck involution a->-4eta/3-a. phi is not fixed (C4b), so phi is not in C(f).
- phi has a pole at a=-4eta/3, the second preimage of f=0 (C4c).
For general F=F0 o sigma, H=(sigma_f/f)(H0 o sigma), and V(H) is the formal curve sigma^(-1){u^2=-eta-phi(f)} near L0.
Polynomiality of H is thus the single-valuedness of a sigma-twisted square-root branch. The h19 pair fails exactly at its u^0 coefficient.

## 4. Theorem L: the lift through the fold map is a 3-valued algebraic function

G is finite, flat and of degree 3. With x=u^2+a, the second coordinate is y=-(1/2)u^3+(eta+3x/2)u. Hence
 C[a,u]=C[x,y][T]/(Phi), Phi(T)=T^3-(2eta+3x)T+2y, a=x-T^2.
Here disc_T Phi=108((x+2eta/3)^3-y^2). Delta={(x+2eta/3)^3=y^2} is the cuspidal cubic G(fold), and the fold is {a=-2eta/3} (C6a,b,d).

**Theorem L.** Let F=(P,Q) be a polynomial Keller pair with J=kappa and F(0,u)=gamma. Then Phi_F(T)=T^3-(2eta+3P)T+2Q has a root T=sigma_u in C[u][[f]] with T=u mod f, but it has no root in C(f,u). Hence:
- X=Spec C[f,u][T]/(Phi_F), the pullback of G by F, is an irreducible smooth surface;
- X is finite of degree 3 over A^2_(f,u) and branched exactly over F^{-1}(Delta)=V((P+2eta/3)^3-Q^2), which is nonempty;
- X is etale of degree deg F over A^2_(a,u).
The formal lift tau=(P-T^2,T), with G o tau=F, is the germ along L0 of a 3-valued algebraic function.

Proof.
- Root: Phi_F(u)=0 and dPhi_F/dT=-2eta at f=0 (C6c), so Hensel's lemma gives the root. It is sigma_u of Theorem FU, and a(sigma_f)=P-T^2.
- Suppose T is a root in C(f,u). Phi_F is monic over the integrally closed ring C[f,u], so T lies in C[f,u]. Then tau=(P-T^2,T) is polynomial with G o tau=F, and kappa=J(F)=(eta+3tau_a/2)J(tau). A product of two polynomials that equals a nonzero constant has constant factors, so tau_a is constant. Then F(A^2) lies inside the curve G({a=tau_a}), contradicting that the Keller map F is dominant.
- A cubic with no root is irreducible, so X is irreducible. X is etale over A^2_(a,u) as the base change of F, so X is smooth.
- If (P+2eta/3)^3-Q^2 had no zero, it would be a nonzero constant, and again F(A^2) would lie in a curve. So F^{-1}(Delta) is nonempty. QED.

Scope: the formal h19 pair has a formal root and is not polynomial, so it is not an instance of L. What L retires: every attempt to write F=G o tau with a polynomial (single-valued) tau, i.e. to "untwist" the square root globally. Galois closure: the group is S_3, or A_3 exactly when (P+2eta/3)^3-Q^2 is a square in C[f,u]. Not decided here.

## 5. Hostile controls (first failing line)

| control | E | FU | H0 / L |
|---|---|---|---|
| formal h19 pair (bm1 control (b)) | passes | IS F0 (sigma=id) | H0: fails H in C[f,u] exactly at the u^0 coefficient phi(f). L: not polynomial, so L's "no root" step has no content for it |
| C x C*, (u^2,u^3+lam f/u) | Q not in C[f,u] | fails "eta!=0": gamma=(u^2,u^3), so da/df=kappa/eta is undefined and Hensel's unit -2eta is 0 | fails the same line |
| Morrow J=0 | H(0,u)=0 | fails "det dF0=kappa is a unit" (Newton step) | kappa=0 makes the tau_a-constant step vacuous |
| automorphism (u^2+f,u) (B const) | passes with H=-1 (O4) | analogue passes: f(a) linear, a=kappa f, sigma polynomial | L's analogue fails at "eta+3tau_a/2 is a nonunit": G_B=(u^2+a,u) has J=1, so the polynomial lift exists (degree-1 component) |
| fold cusp W=(z^3+wz,w) | not Keller | G equals W up to automorphisms; J(G) nonconstant, so W itself fails FU's hypothesis J=kappa | W is the model F0 twists by the square root |
| Danielewski A^2->Y_(l+1) | no nodal-line/V(g) setup in target A^2 | FU is germ-local and excludes nothing | L needs target A^2 (G: A^2->A^2) |
| Briancon | no mate Q | no mate | no mate |
| RK maps | source not A^2 | as Danielewski | L's integral-closure/unit step uses the source C[f,u] |
| 3D control (docs/control-normalization.md) | its line image has codimension 2: no g, so E fails at "g(F)=fH" | the Newton half of FU is dimension-free, which is why FU excludes nothing. The explicit F0/G and the scalar recursion (3u^2+eta)X-2uY=rho use codimension one | not applicable (no plane cubic image) |

## 6. No-go (first-class deliverable) and non-claims

Retired (NG1): any exclusion of the nodal normal form whose inputs are
- the identity system (I1)/(I2),
- the corrected key-root identity J(P,R)=-2kappa Q,
- the f-power recursion with u-degree bounds on the coefficients.
Reason: E makes the identities vacuous. FU shows every order is solvable in C[u] and the full germ is F0 o sigma. The h19 pair realizes every order. Any obstruction must see termination of F0 o sigma, a global property. Plan step (2), "a coefficient forced nonpolynomial", is therefore false as stated.
Retired (NG2): factoring F=G o tau polynomially. Theorem L shows this never happens, so the square-root twist of F0 is never globally undone.
Not attempted: plan step (3), the approximate-root descent. deg_u P and deg_u Q are at least 4 by the quoted quadratic/cubic inverse theorems. The tame control in the route ledger shows that a descent must transform both outputs and keep J constant. Nothing here supplies such a transformation.
Not claimed: no exclusion of any h_N, no scoped E1-transport result, no equivalence with JC2.

## 7. First gap and next checkpoint

The gap: an obstruction to a polynomial F with Phi_F irreducible and a formal root T=u mod f. Equivalently, a sigma in Aut_1 with F0 o sigma polynomial.
Next checkpoint: compute the Galois group of Phi_F, S_3 versus A_3, for the NQ supports at h_N=19. Then test whether X, a smooth affine triple cover of A^2 branched over F^{-1}(Delta), etale of degree d over A^2 and containing the section over L0, violates an Euler-characteristic or branch-degree count. Compare with the h19 formal pair, whose X-germ splits 1+2 along L0.

Files: check.py and check.log (sympy, 26 PASS); oracle.gp and oracle.log (PARI/GP, 10 PASS). Both run under timeout 120.
