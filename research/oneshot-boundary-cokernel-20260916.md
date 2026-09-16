# Exact boundary cokernels and the nonlinear bracket-one frontier

Date: 2026-09-16. Scope: self-contained algebraic results and an exact conditional counterexample producer. Neither unrestricted JC2 nor a polynomial counterexample is established. No claim of literature priority is made.

## 1. Entire fixed-Hamiltonian cokernel

Let n>=1, let p in C[w] be square-free of degree d>=2 with distinct roots a_1,...,a_d, and put

    R=C[q,w,r]/(q^n r-p(w)).

Use the bracket

    {q,w}=q^n, {q,r}=p'(w), {w,r}=n q^(n-1)r.

Let D={q,-} and M_n=C[q,q^(-1)]/(q^n C[q]). There is an exact sequence of C[q]-modules

    0 -> C[q] -> R --D--> R --Phi--> M_n^(d-1) -> 0.       (1)

Give q,w,r weights 1,0,-n. Every f in R has a unique finite expansion

    f=sum_j q^j H_j(w),
    H_j in I_j=p^m(j) C[w],
    m(j)=max(0,ceil(-j/n)).                              (2)

For i=2,...,d set

    Phi_i(f)=[sum_j q^j integral_(a_1)^(a_i) H_j(w)dw].    (3)

Integrals mean differences of polynomial antiderivatives.

PROOF. The primitive polynomial q^n r-p(w) is irreducible as a degree-one polynomial in r over C(q,w), so R embeds into C[q,q^(-1),w], with r=p(w)/q^n. A weight-j monomial has coefficient divisible by p^b with b>=m(j). Conversely q^(j+nm(j))r^m(j)H realizes every element of I_j. This proves (2).

In the localization D=q^n partial_w, so its image at target weight j has coefficient (I_(j-n))'. For j>=n this is C[w]. For j<n, m(j-n)=m(j)+1. For every m>=0,

    (p^(m+1)C[w])'
      ={H in p^m C[w]: integral_(a_1)^(a_i)H=0 for all i}. (4)

The forward implication follows from vanishing of the primitive at all roots. Conversely K(w)=integral_(a_1)^w H has order at least m+1 at every a_i, because H is divisible by p^m and all its displayed periods vanish. Thus p^(m+1) divides K.

The period map on p^m C[w] is surjective onto C^(d-1): use the Chinese remainder theorem to prescribe arbitrary constant residues for K modulo (w-a_i)^(m+1), and use H=K'. This proves exactness and surjectivity in (1), weight by weight. Multiplication by q shifts the weight but leaves coefficients unchanged, so Phi is C[q]-linear. Finally ker D in the localization is C[q,q^(-1)], whose intersection with R is C[q]. QED.

## 2. Formal solvability and nonclosed polynomial range

M_n is q-divisible and q-primary torsion. Every class is annihilated by some power of q, but q^N M_n=M_n for every N. Hence

    D(R)+q^N R=R for every N>=1,
    while 1 is not in D(R).                              (5)

The latter follows from Phi(1)=([a_2-a_1],...,[a_d-a_1])!=0. Thus every finite q-adic truncation is solvable, although the polynomial slice equation is not. The q-adic completion of the cokernel is zero.

Compatible formal solutions also exist. Hensel lifting gives

    R-hat_(q) = product_(i=1)^d C[r][[q]],

with w=w_i(q,r), w_i(0,r)=a_i. On component i,

    D=p'(w_i(q,r)) partial_r.

This coefficient is a unit. Divide by it and integrate each coefficient in r to prove surjectivity of D on the completion. Its kernel there is product_i C[[q]], rather than the single original kernel C[q]. Independent integration constants on completed components need not form one polynomial integration constant.

For p=T=w(w-1), z=2w-1, explicit compatible approximations are

    G_N=(z/2) sum_(k=1)^N
        (-1)^(k+1) binom(2k,k) q^(n(k-1))r^k,

    {q,G_N}=1+(-1)^(N+1)(2N+1)binom(2N,N)(q^n r)^N.      (6)

Indeed D(z)=2q^n, D(r)=z, and z^2=1+4q^n r, so

    D(z q^(n(k-1))r^k)
      =k(q^n r)^(k-1)+(4k+2)(q^n r)^k.

Adjacent terms cancel by (k+1)binom(2k+2,k+1)=(4k+2)binom(2k,k). The first constant is 1 and the final uncancelled term is exactly (6).

## 3. Complete universal linear Poisson obstruction

Let [R,R]_P be the C-linear span of all brackets. Then

    R/[R,R]_P = C^(d-1),                                 (7)

with full quotient map

    Lambda_i(f)=integral_(a_1)^(a_i) H_(n-1)(w)dw.         (8)

For p=T every C-linear functional annihilating all brackets is a multiple of

    Lambda(f)=integral_0^1 H_(n-1)(w)dw.                  (9)

For n>=2 it annihilates 1. Therefore no universal linear Poisson trace separates 1 from brackets. This does not exclude an F-dependent adjoint functional obstructing {F,G}=1.

PROOF. The symplectic form omega=q^(-n)dq wedge dw is regular at q=0 because p'(w) is a unit there and omega=dq wedge dr/p'(w). Set E(q)=q, E(w)=0, E(r)=-nr. Then L_E omega=(1-n)omega. Choose A,B in C[w] with Ap+Bp'=1. Its contraction is the global polynomial one-form

    alpha=i_E omega=Aqr dw+B(nr dq+q dr).                 (10)

For homogeneous f of weight k,

    d(f alpha)=(k+1-n)f omega.                            (11)

Since f alpha is a finite sum of polynomial coefficients times dq,dw,dr, its derivative is a sum of da wedge db={a,b}omega. Thus every weight other than n-1 lies in [R,R]_P.

For homogeneous inputs,

    {q^kH,q^ell K}
      =q^(k+ell+n-1)(kHK'-ell H'K).                      (12)

Output weight n-1 requires ell=-k. For k=0 the bracket vanishes. Otherwise it is kq^(n-1)(HK)', where one input has negative weight, so p divides HK. Conversely

    {q^n,rL(w)}=nq^(n-1)(pL)'.                           (13)

Hence the only quotient is the weight-(n-1) copy of C[w]/(pC[w])', whose quotient coordinates are exactly the d-1 periods by (4). QED.

In the quadratic case, an explicit identity is

    {q,(2w-1)r}=1+6T, {w,qr}=(n-1)T,
    1={q,(2w-1)r}-6/(n-1){w,qr},  n>=2.                 (14)

Also omega is globally exact, with primitive

    [n(2w-1)r dq+q(2w-1)dr-4qr dw]/(1-n).               (15)

These are explicit falsifiers to exactness or universal-linear-trace exclusions of the producer.

## 4. Polynomial collision producer for every n>=2

Put s=1+xy^n and define

    q=ys, w=1-s^n,
    r=sum_(j=1)^n binom(n,j)x^j y^(n(j-1)).               (16)

These are literal polynomials, and y^n r=s^n-1 gives q^n r=w(w-1). Since ds wedge dq=y^n s dx wedge dy and dw=-n s^(n-1)ds,

    J(q,w)=nq^n.

Taking brackets of the defining relation with q and w gives, first on q!=0 and then as polynomial identities,

    J(q,r)=n(2w-1), J(w,r)=n^2 q^(n-1)r.                 (17)

Thus J(F o phi_n,G o phi_n)=n{F,G} o phi_n. Every (-1,zeta) with zeta^n=1 maps to (0,1,-1). An actual bracket-one pair would therefore give

    P=F o phi_n, Q=(G o phi_n)/n,

with J(P,Q)=1 and n explicit colliding points. No such pair is established here.

Its fraction-field degree is n: s^n=1-w, y=q/s, x=(s-1)/y^n, and S^n-(1-w) is Eisenstein at 1-w over C(q)[w]. The producer does not require even n.

The associated cyclic transformations

    (x,y) -> (zeta x+(zeta-1)y^(-n),zeta^(-1)y)

are rational, not polynomial for zeta!=1. They do not license a polynomial-group fixed-point argument or a claim that C(x,y)/C(P,Q) is Galois.

## 5. Exact remaining nonlinear condition; complete linear parametrization

Fix n=2, p=T, V=B_2/C, and beta:exterior^2 V -> B_2 given by beta([a] wedge [b])={a,b}. Equation (14) gives the rank-four solution

    xi_0=[q] wedge [(2w-1)r]-6[w] wedge [qr], beta(xi_0)=1. (18)

The four displayed classes are independent in the normal-form basis.
An explicit right inverse sigma of beta on ker Lambda is as follows. For homogeneous f of weight k!=1 set

    sigma(f)=(2[f(2w-1)r] wedge [q]
                 +[fq(2w-1)] wedge [r]
                 -4[fqr] wedge [w])/(k-1).              (19)

For f=qH(w) of weight 1 with integral_0^1 H=0, set

    L(w)=(integral_0^w H(t)dt)/T(w),
    sigma(f)=(1/2)[q^2] wedge [rL(w)].                   (20)

L is polynomial by the endpoint conditions. Equations (11) and (13) prove beta sigma=id. Extend by weight decomposition.

Let e_i be any fixed ordering of the normal-form monomials [q^a r^b w^epsilon], a,b>=0, epsilon=0,1, excluding the constant. Define

    K_ij=e_i wedge e_j-sigma({e_i,e_j}).                  (21)

These explicitly generate ker beta: for any two-vector zeta, zeta-sigma beta(zeta) expands as that same finite linear combination of K_ij. All linear solutions are therefore

    xi=xi_0+sum_(i<j)a_ij K_ij, with finite support.        (22)

Writing xi=sum_(i<j)c_ij e_i wedge e_j, the remaining condition for ONE bracket is

    c_ij c_kl-c_ik c_jl+c_il c_jk=0 for all i<j<k<l.      (23)

These are the rank-at-most-two Pluecker equations, equivalent to xi wedge xi=0 for a finite-support two-vector in characteristic zero. Rank zero is excluded by beta(xi)=1. Thus the unresolved question is an explicit finite-support rank-two point in (22), with all linear bracket equations already eliminated.

Extraction is exact. If c_ab=c!=0, use polynomial representatives and set

    F=(1/c)sum_i c_ib e_i, G=sum_i c_ai e_i.

The Pluecker equations imply xi=[F] wedge [G], hence {F,G}=1. Formula (16), n=2, would then give a characteristic-zero plane counterexample.

No rank-two point, and no all-support rank-at-least-four theorem, is proved. Nonexistence would exclude this producer but would not itself prove unrestricted JC2. The rank formulation is not claimed as terminal closure.

## 6. Plane negative control

A fixed-Hamiltonian cokernel cannot by itself obstruct global Darboux coordinates on a surface. On the standard plane, {x,y}=1, let H=x+x^2y. Then

    D_H=-x^2 partial_x+(1+2xy)partial_y

has no zero and no polynomial slice. After localizing at x,

    C[x,y,x^(-1)]=C[x,x^(-1),H], D_H=-x^2 partial_x |_H.

Every slice there is x^(-1)+h(H), h in C[H]. It is not polynomial, since multiplying by x and setting x=0 gives 1=0. Nevertheless (x,y) is a global polynomial Darboux pair. Thus (1) cannot be promoted to an all-F obstruction without additional information.

## Provenance and exact checks

The inspected R15-X1 file research/general-pq-carry-20260911/r15/x1-poisson-counterexample/01-fixed-q-obstruction.md on worker/r15-x1-poisson-counterexample-20260916 already excludes a mate for q by a last-row recurrence. That exclusion is not claimed as new here. The additional content is the whole cokernel, q-divisible torsion structure, all universal traces, and the explicit splitting of the linear bracket map.

Independent exact SymPy checks passed for: all three producer brackets, relation and collision for n=2,...,6; (6) for n=2,3,4,7 and N=1,...,6; (11) on q^a r^b w^epsilon with a=0,...,3, b=0,...,2 and epsilon=0,1; endpoint primitive divisibility for m=0,...,7; and the plane negative control. These are sanity checks. The unrestricted algebraic statements in this packet are justified by the proofs above, not by finite computations.
