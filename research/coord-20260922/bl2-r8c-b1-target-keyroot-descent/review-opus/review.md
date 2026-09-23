# Fresh review of bl2-r8c-b1-target-keyroot-descent (Proposition K7, Lemma L0)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Proposition K7. Lemma L0 is a valid implication under its stated hypotheses and stays CONDITIONAL as labelled.
- SCOPE: an actual Keller pair P,Q in C[f,u] (J=kappa!=0) realising the (N) leaf (3,7,4) at the NQ/TD contract: bb2 plane coordinates (f,u), chart (0),
  twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N with E1-E3 of boundary valence 2, L0={f=0}. The E2 chart identity v_E2=-deg_u is NOT used.
- EXCLUDED: every such realisation with h_N=7, i.e. (p_N,q_N)=(14,21). The residual (b1) floor becomes h_N>=8 at this contract.
- NOT EXCLUDED: h_N>=8, the (N) leaf, row 8c; producing the NQ contract from an arbitrary residual row-8c source (the open (b1) adapter).
- DEPENDENCIES: NQ (i)-(iii) Opus IPWS (bb3 review-opus; bb2 structure lemma reconstructed there), TD (ii)-(iii) Opus IPWS (bl1 review-opus). No unreviewed input.
- COMPUTATION: author check reruns byte-identical (exit 0). Own oracle review-opus/oracle.py (dict polynomials over GF(1000003), no sympy), oracle.log exit 0.
- CONTROLS: Morrow-shaped pair in f^3u passes (c) at rho=-28 and dies only at (Q1)/(d); forced-shape non-Keller pairs die at (c). Needs plane and mate.
- NOVELTY: extends C_20260923_ROW8C_AM_STUCK_14_21_EXCLUSION (same leading forms, marked chart with v_E2=-deg_u) by dropping the E2 identity. Cite it.
- MINOR: J(Q,R)=-3 kappa P^2 (sign; unused). TD's specific lambda=A0(0)^3 is not needed in (c)-(d): c^3=lambda c'^2 from dependence suffices.

## 1. Frozen inputs
Base HEAD 0e45682c (no commits since). sha256 prefixes: proof.md ae62e9971bcca65a, check_hn7.py 963db0e8bb156b88, check_hn7.log 684d3c2238973d37.
Read also: bb3 NQ proof and its Opus review card, bl1 TD proof and its Opus review card, registry line of C_20260923_ROW8C_AM_STUCK_14_21_EXCLUSION.

## 2. Reconstruction of K7
(a) Twig relations (NQ s.3, (div P).E_i=0): p_2=2+z1, p_3=2+2z1+z2, p_N=6+7z1+4z2+z3; q likewise from 3. TD(iii): z=2m, z'=3m. Then p_N=14 gives
7m1+4m2+m3=4, so m=(0,1,0) or (0,0,4); both give q_N=21. NQ(Q2): if P(0,u) has degree d>=1 then P contains u^d, and since v_E3=(1,-5), v_N=(4,-19)
are monomial on C[f,u], p_3>=5d and p_N>=19d. m=(0,0,4): (p_3,q_3)=(2,3), so P,Q are constant on L0, contradicting (Q1) (etale => L0 not contracted).
m=(0,1,0): (p_3,q_3)=(4,6), so P(0,u)=p0 and deg Q(0,u)<=1; (Q1) gives Q(0,u)=a+bu, b!=0. Verified.
(b) in_N P=c m^2 with m in C[f,u] of weight -7 (C[f,u] integrally closed). Weight -7 monomials are f^(3+19k)u^(1+4k); the top-k monomial of m^2
has v_E3=-4-2K and survives, while every monomial of P has v_E3>=-p_3=-4. So K=0, m=gamma f^3u, in_N Q=c' f^9u^3 with c^3=lambda c'^2. Verified.
(c) R=P^3-lambda Q^2 is nonzero (else J(P,Q)=0). J(P,R)=-2 lambda Q J(P,Q)=-2 lambda kappa Q has every monomial of weight >=-21, with minimum -21.
The (4,-19) grading gives wt J(A,B)=wt A+wt B+15, so every monomial of J(P,R) has weight >=rho+1, hence rho<=-22. If rho<-22 the weight-(rho+1)
part J(in P,in R) must vanish. J(f^6u^2,f^iu^j)=(6j-2i)f^(i+5)u^(j+1) is injective on monomial indices, so the kernel is spanned by the monomials
with i=3j, i.e. in R=r(f^3u)^j and rho=-7j. TD(ii) (equivalently in_N P^3=lambda in_N Q^2) gives rho>-42. So rho in {-22,-28,-35}. Verified.
(d) R(0,u)=p0^3-lambda(a+bu)^2 has u^2-coefficient -lambda b^2!=0, so u^2 is a monomial of R and, v_N being monomial, rho<=v_N(u^2)=-38.
The window (-42,-38] = {-41,...,-38} meets neither -22 nor a multiple of 7. Contradiction. Verified.
Note: the weight-0 monomial t=f^19u^4 makes graded pieces infinite-dimensional; the argument never needs finiteness (monomial injectivity).

## 3. Lemma L0 (general h, conditional)
With radical weight -h and m not a proper power: rho<=-19D<-5h<=-h-15 (h>=4), so J(in P,in R)=0 at weight rho-2h+15<-3h. Two-variable Jacobian
zero means dependence; C[g] (algebraic closure of C[m^2] in C[f,u]) is stable under the C* action of the grading, and since the weights are nonzero
g can be taken homogeneous; m not a proper power forces in R=r m^j. Then -6h<-jh<-5h has no integer j. Valid under the stated hypotheses.
The hypotheses "m not a proper power" and 19D>5h are genuinely restrictive (D<=6h/19 always); the lemma is correctly labelled CONDITIONAL, not a closure.

## 4. Section 3 (target level-2 reading)
Checked: nu=F_*v_N has nu(e)=7, nu(y)=rho+42, A_loc=a(N)+6h_N=27 with a(N)=-15 (TD), and A_loc>=nu(e)+nu(y) reproduces rho<=-22, the same
inequality as (c). For rho=-35,-28, R'=R-mu PQ changes J(P,.) only at weight -14 (J(P,PQ)=kappa P), so (c) reapplies and the chain ends at -22,
giving the (7,20)-monomial valuation in (e,y-g(e)), o=1, a(D')=-15=a(N). Consistent. Not load-bearing: it retires "target-side (V)+delta>=0 at
level 2 excludes h_N=7" as a mechanism, which is right because none of it uses the L0 datum.

## 5. Oracle (own code path)
oracle.py: (A) twig poles from a row-by-row solve of the intersection equations over a box of m; exactly the two data; (Q2) degree caps (0,0),(0,1).
(B) 200 random weight -7 generators: only gamma f^3u satisfies the E3 bound. (C) images of J(f^6u^2,.) on weight-rho monomials (j<30) for
rho in [-41,-22]: kernel only at -28 ((f^3u)^4) and -35 ((f^3u)^5); at -22 only f^4u^2 reaches f^9u^3. (D) behavioural: 40 random non-Keller pairs
of the forced shape (in_N P=c f^6u^2, in_N Q=f^9u^3, c^3=lambda, P(0,u)=p0, Q(0,u)=a+bu, random admissible tails): always rho in (-42,-38], 7 !| rho,
and v_N(J(P,Q))=rho+22<0, so J is never constant, exactly as (c)-(d) predict; identity J(P,R)=-2 lambda Q J(P,Q) checked. (E) control below.

## 6. Controls and dimension two
- Morrow-shaped plane pair P=c f^6u^2+p0, Q=f^9u^3+a (both in C[f^3u]): rho=-28, in R=(f^3u)^4, admissible in (c); no u^2 in R; J=0.
  It fails exactly at (Q1)/(d): without the mate, L0 is contracted and the window has no input. The Keller mate is decisive.
- Random forced-shape pairs keep the L0 monomial but have nonconstant J: they fail at (c). The plane input is decisive at (a),(b),(d): monomiality of
  v_N, v_E3 on C[f,u] and the line L0 over the node point (NQ s.1); the graded C x C* pair and RK/C* x C sources have no such N or L0.
- 3D control: no twig, no node weight, no L0; the argument does not start. No dimension-free step proves the control invertible.

## 7. Scope remarks for the coordinator
K7 is at the same contract as the reviewed TD and NQ. It is strictly stronger than C_20260923_ROW8C_AM_STUCK_14_21_EXCLUSION only in dropping
v_E2=-deg_u; both still need the NQ plane coordinates, whose production for an arbitrary residual row-8c source is the open (b1) adapter.
Next checkpoint as the author states: h_N=8 ((16,24)), where m may be a proper power and L0 cancellation can occur.
