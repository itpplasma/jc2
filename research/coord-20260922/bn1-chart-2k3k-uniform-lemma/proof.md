# (2k,3k) tops S^2,S^3 with J(A,B)=cx: the leading-form layer (checkpoint C1)

| field | value |
|---|---|
| claim | Thm C1: k>=2, S a form of degree k that is not a proper power (S != lam*T^e for any e>=2), A,B in C[x,y] of degrees (2k,3k), tops S^2,S^3, J(A,B)=cx, c!=0. Then B^2-A^3 = m(A,B)+R* with m in span(1,A,B,A^2,AB), deg R*=k+3, and top(R*)=(c/k)*L*S with L a cubic form and J(S,L)=k*x*S. Such an L exists only for the root shapes (T2),(T3),(X1),(X2) of sec. 3. Everything else is excluded. |
| status | AUTHOR-PROOF (Thm C1). Exact computation EXACT-COMPUTATION-SCOPED (sec. 5). Unreviewed. The target lemma "S ~ x^k" stays OPEN. |
| base | 18ce45e3 (checked on local HEAD edefa694, a child that touches only unrelated packets) |
| cell | row 8c (b2) polynomial chart. Consumer: any chart cell whose reduction lands on this shape, G44 included (d=22, S=y^3(y-alpha x)^8) |
| mechanism | key root R=B^2-A^3 with J(A,R)=2cxB. The top of the reduced R* solves a leading-form ODE on P^1, which is an algebraic exactness test for s^(-3/k)du |
| depends-on | nothing in the repo; elementary. Two-variable facts used: (F1) forms f,g with J(f,g)=0 are powers of a common form; (F2) Euler identity |
| removed hyp. | none relative to the task's lemma; C1 adds "S not a proper power" (G44: gcd(3,8)=1, so it holds) |
| exact implication | (J=cx, tops S^2,S^3, S not a proper power) => S belongs to one of T2/T3/X1/X2 |
| G44 verdict | S=y^3(y-alpha x)^8 is (T2) with 3p=9 not in {11,22}, so C1 does NOT exclude it; rho is unique (sec. 3) |
| CAS lead verdict | the cascade's "layer-1 identity" is an artifact (sec. 4): zero-fill rebuilds (S^2,S^3) exactly |
| ctrl (i) sweep | m>=2: S=b x^m is a proper power, so it fails the hypothesis at Step 2 (line "rho in C S^j"). Checked: top R ~ x^8, J(S^2,topR)=0, deg J(A,R)=10<12. m=1 (k=1): the Step-3 formula holds, rho=-(c/2)x^2S^2 (checked). |
| ctrl (ii) quad-field face | has bracket -x and the degrees but not the tops S^2,S^3: fails the hypothesis at the definition (Step 1) |
| ctrl 3D / Danielewski / fold cusp / Briancon / RK / C*xC | none is a plane pair with J=cx and tops S^2,S^3; each fails at the hypotheses (Step 1). F1 and the P^1 ODE are the dimension-two inputs |
| first gap | the (T2) shape (G44) passes layer 1. The next layer (degree k+2 of R*, the second forms of A,B with S-denominators) is unanalysed |

## 1. Setup and Step 1 (reduction of the key root)

Write A=S^2+..., B=S^3+... and R=B^2-A^3. Then deg R<=6k-1, and
J(A,R)=2B*J(A,B)=2cxB, J(B,R)=3cxA^2.
Let M=span(1,A,B,A^2,AB). These are the monomials A^iB^j with 2i+3j<6. Their
degrees are 0,2k,3k,4k,5k and their tops are S^0,S^2,S^3,S^4,S^5. Choose m in M
that minimises r*=deg(R-m), and put R*=R-m with top rho. Then
J(A,R*)=cx(2B-eps_B-eps_AB*A), where eps_B and eps_AB are the B and AB
coefficients of m. Its top is 2cxS^3, of degree 3k+1.

## 2. Step 2 (dichotomy; uses "S not a proper power" and F1)

Suppose J(S^2,rho)=0. By F1 and because S is not a proper power, rho=lam*S^j
with jk=r*<=6k-1. For j in {0,2,3,4,5}, subtracting lam*(top element of M)
lowers the degree, which contradicts minimality. For j=1 (and for R*=0),
deg J(A,R*)<=2k+k-3<3k+1, which contradicts sec. 1. Hence J(S^2,rho)!=0. The
top of J(A,R*) is therefore J(S^2,rho)=2S*J(S,rho), of degree 2k+r*-2. Matching
it with 2cxS^3 gives r*=k+3 and

  (LF)  J(S,rho) = c*x*S^2,  rho a form of degree k+3.

J(B,R*) gives nothing new: its top is 3S^2*J(S,rho)=3cxS^4, which matches.
Normal form: replace B by B-(eps_AB/2)A-eps_B/2 and A by A+nu. These moves keep
J and the tops, and give B^2-A^3=eps*A+eps0+R*. In the degree-completed field
(homogeneous series with powers of S as denominators), for k>=2:
B-A^(3/2) has degree <= max(-k, 3-2k) < 0. So B=[A^(3/2)]_{>=0}, the
components of A^(3/2) in degrees (max(-k,3-2k),0) vanish, and the tail
supplies J=cx. This is the intrinsic form of the layer-1 content.

## 3. Step 3 (solving LF: the exactness test on P^1)

Write S=x^e*prod_{i=1..N}(y-u_i x)^{m_i} with distinct u_i, u=y/x,
s(u)=S(1,u) of degree k-e, and rho=x^(k+3)r(u) with deg r<=k+3. The Euler
identity x*J(f,g)=deg(f)*f*g_y-deg(g)*g*f_y turns LF into
k s r' - (k+3) r s' = c s^2. Put r=(c/k)*g*s with g in C[u,1/s]. Then

  g' + g * sum_i lam_i/(u-u_i) = 1,   lam_i = -3 m_i/k < 0.

(a) g has no poles: a pole of order n>=1 at u_i gives leading coefficient
(lam_i-n)!=0 in front of (u-u_i)^(-n-1). So g is a polynomial of degree d.
(b) Multiply by (u-u_i) and set u=u_i: lam_i*g(u_i)=0, so prod(u-u_i) divides g
and N<=d.
(c) At infinity the leading coefficient is (d+sum lam_i)u^(d-1), so d>=2
forces d=-sum lam_i=3(k-e)/k<=3.
Hence rho=(c/k)*L*S with L=x^(3-d)*G(x,y) cubic (G the homogenisation of g),
and J(S,L)=k*x*S. Case list (N=1 with e=0 would make S=l^k, excluded):
- e=0, so d=3 and N in {2,3}.
  (T2) N=2 needs g=u(u-alpha)(beta u+gamma). The constant condition gives
  L ~ y(y-alpha x)(y-theta alpha x) with theta=(2k-3p)/k, and
  J(S,L)=((k-3p)(2k-3p)alpha^2/k)*x*S. Solvable iff 3p not in {k,2k}.
  (T3) N=3 needs g=kap*prod(u-u_i) and P(u)=sum(1+lam_i)prod_{j!=i}(u-u_j)
  constant and nonzero. Its u^2 coefficient is 3+sum lam_i=0. Solvable iff
  sum_i (k-3m_i)u_i=0 and 3m_i!=k for all i.
  N>=4 is impossible (N<=d=3).
- e>=1, so d<=2, and d=2 forces 3e=k.
  (X1) N=1: solvable iff 3m!=k or 3e=k.
  (X2) N=2: solvable iff 3e=k and 3m_1!=k.
  N>=3 is impossible.
For G44 (T2, p=3, q=8, k=11), theta=13/11 and rho is unique (the kernel of
J(S,.) in degree 14 is 0). So layer 1 is passed. A consequence: at k=3 the
shapes y(y-ax)^2, xy(y-ax), x^2y and y(y-x)(y+x) are excluded by C1.

## 4. The CAS lead (cas-2k3k-cascade) is an artifact

cascade.py uses fill='zero' (lines 155-164). Take layer n. When all lower
layers chosen so far are zero, the linear system for its new unknowns is
homogeneous, because J(S^2,S^3)=0. Its rref particular solution with free
variables set to zero is 0. By induction the canonical completion is exactly
(S^2,S^3), with J=0. The "residual [0,-1]" at degree 1 is therefore just 0!=1.
It places no constraint on general completions, and randomised earlier rounds
fail because the quadratic coupling is not solved. Retired: "layer-1 identity
forces J=0" as evidence for the lemma. Note that the tested shape
y^3(y-ax)^(k-3) at k=4..6 is (T2) with 3p=9 not in {k,2k}, so C1 does not
exclude it at layer 1 either.

## 5. Checks (all `timeout 120`, exact over Q, sympy)

- check_leading.py -> check_leading.log. Oracle 1 is a generic linear solve of
  LF. Oracle 2 is the closed form of (T2). They agree for (p,q) in (1,1),(1,3),
  (2,3),(3,4),(3,5),(3,8) with kernel 0. Both report unsolvable for (1,2),(2,1).
  Control (i): m=1 satisfies J(S,topR)=c x S^2 exactly. m=3 has top R
  -675/196 x^8, J(S^2,topR)=0, and deg J(A,R)=10.
- check_classify.py -> check_classify.log. Oracle A (linear solve) against
  oracle B (the sec. 3 rule on root data only): 104 shapes, k=2..7, e=0..6,
  N=1..4, gcd=1, including hyperplane-tuned (T3) configurations. Result: 104
  agree, 0 disagree, 33 solvable.
- Not run: full-space Groebner confirmation of the k=3 exclusions. The Singular
  script fullspace_singular.py timed out at 110 s even for k=2 (31 unknowns).
  The parallel task bn1-chart-2k3k-fullspace-cas owns that check.
- Not done: the comparison with Santibanez-Leal v0.34 (perfect-power tops). The
  related repo mechanism is the IPWS "first-free global leading integral"
  (registry line 394), the same exactness idea on a different carrier.

## 6. What C1 retires and what is next

Retired: the idea that a first-layer (leading-form) analysis of J(A,R)=2cxB
alone forces S~x^k. The two-root shapes (T2), G44 included, pass it with a
unique rho. The high-degree graded parts of J=cx and of J=const coincide, so
any exclusion of (T2) must use the lower layers where x enters. Next
checkpoint: the degree-(k+2) component of R*, i.e. the S-denominator
polynomiality of the next component of A^(3/2) combined with the tail
identity J(A,A^(3/2)-B)=-cx. Test it first on (T2) at k=4,5 with the
full-space output of the parallel task.
