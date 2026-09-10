# Full scalar-tail algebra, exact resultants, and descent obstructions

10 September 2026. Initial input: 2af76efc2afc0b57ccb71775ba80d6bea960f0f4.
Concurrent signed-weight input: 78cac8e939675ebc83ac45d0fee884cc9bf1c7d6.
AUTHOR DERIVATIONS; independent review pending. This is not unrestricted JC2.

## 1. Fixed notation and all parameters

Let m>n>=2, A=t^n+sum_{j=2}^n u_j t^(n-j), and

 S=sum_{i=0}^{m+n-2} nu_i A^((m-i)/n),  nu_0=1,
 B=S_+,  T_l=[t^-l]S,  Phi=(T_1,...,T_{n-1}).

Powers are formal binomial expansions at infinity. No lower nu is discarded.
Every T_l is a polynomial in u_j and nu_i over Q. Let J=dPhi/d(u_2,...,u_n).
The determinant convention below is Res(f,g)=lc(f)^deg(g) product_{f(r)=0}g(r),
with multiplicities. This fixes the sign when the two degrees are odd.

## 2. An original-high-tail determinant certificate

There is an explicit identity over the universal coefficient ring

 n^(m+n-2) det J - Res_t(A_t,B_t) in (T_1,...,T_{n-3}).       (1)

The right ideal is zero for n=2,3. Only nonzero rational integers are divided
out, so this identity also holds over nonreduced commutative Q-algebras.
This is a certificate in the normalized high tails, NOT a certificate in the
original universal JC2 ideal without the separate normalization/descent adapter.

Here is a cofactor compiler and proof. For r=1,...,n-1 and j=2,...,n, set

 L_{r,j}=[t^-r](B_t/A_t)t^(n-j),
 (E_l)_{r,j}=[t^-r]t^(n-j-l-1)/A_t.

Formal differentiation gives S_A A_t=B_t-sum_{l>=1}l T_l t^(-l-1).
Consequently

 J=L-sum_{l=1}^{n-3}l T_l E_l.                              (2)

Indeed E_l can contribute only if r>=j+l, so l>n-3 is invisible.
All the matrices have polynomial coefficients with rational denominators.

Replace the rows of L by those of J in order. Let M_{r,l} have rows <r from J,
rows >r from L, and row r from E_l. Multilinearity gives

 det J-det L=sum_{l=1}^{n-3} T_l C_l,
 C_l=-l sum_{r=1}^{n-1}det M_{r,l}.                          (3)

For the remaining determinant, divide B_t times a polynomial of degree <=n-2
by A_t. The multiplication map modulo the monic polynomial A_t/n has
 determinant Res(A_t,B_t)/n^(m-1). Sending a remainder to the first n-1
negative coefficients of its quotient by A_t has determinant n^(-(n-1)),
using descending monomial order. Thus det L=Res(A_t,B_t)/n^(m+n-2).
Combining with (3) proves (1) with explicit polynomial cofactors.

## 3. The FULL scalar system is already finite etale over C(z)

Fix every nu_i in C, take a nonconstant s(z) in C(z), and impose

 T_1=...=T_{n-2}=0,  T_{n-1}=s(z).                          (4)

Then the coordinate algebra C(z)[u_2,...,u_n]/(4) is finite etale (possibly
zero). There is no gcd(n,m)=1 assumption.

Proof: over an algebraic closure of C(z), its derivation extends uniquely to
algebraic elements. At any solution, B=S_+ and the first prescribed negative
term of S is s t^(1-n). Polynomiality of the bracket implies

 [A,B]_{z,t}=n s'(z).

All remaining terms have negative t-degree. Since s' is nonzero, A_t and B_t
are coprime: (A_z/(n s'))B_t-(B_z/(n s'))A_t=1. Formula (1) makes det J
nonzero. Thus every geometric point is smooth and zero-dimensional; the
finitely generated coordinate algebra is zero-dimensional and reduced,
hence finite etale over C(z). This also rules out any positive-dimensional
component, since such a component would have geometric points of positive
local dimension. Characteristic zero ensures separability.

Adjoining a marked k satisfying A(k)=C_0(z), B(k)=D_0(z) remains finite over
the field because the first equation is monic in k. This does NOT prove
integrality over C[z] or regularity at z=0.

The normalized coefficients now satisfy the CLOSED rational differential
system, on each genuine branch,

 u'_j = n^(m+n-2) s'(z) adj(J)_{j,n-1}/Res(A_t,B_t).          (5)

Index j in (5) means the column corresponding to u_j. It follows by
differentiating (4). No arbitrary resonance functions remain once the full
scalar equation and all constants have been fixed. The positive-dimensional
INITIAL composition scheme is an escape/degeneration locus, not a
positive-dimensional full generic solution scheme.

Provenance: the invertibility/finiteness mechanism is already present in
Guccione--Guccione--Valqui, arXiv:1406.0886v3, Theorem 2.3, Corollary 2.4 and
Remark 2.5. The reduced determinant identity, cofactor formula, and use here
were derived independently. This is not a novelty claim for generic finiteness.
https://arxiv.org/html/1406.0886v3

### 3.1 The resultant is a Laurent unit on an actual branch

In the actual chart s=eta*z^L and u_j in R=C[z,z^-1], the displayed Bezout
identity holds over R[t], since n*s'=n*eta*L*z^(L-1) is a unit of R. Thus
multiplication by B_t on the finite free R-algebra R[t]/(A_t/n) is invertible.
Its determinant proves

 Res_t(A_t,B_t)=gamma*z^r, gamma in C*, r in Z.               (5a)

By (1), det J is also a Laurent unit. This is stronger than nonvanishing over
the fraction field, but still does not imply regularity at zero. For example,
the exact earlier control with W=t^2-v^-2,
 A=W^2+v*t, B=W^3+(3/2)*v*t*W+(3/8)*v^2,
has [A,B]_(v,t)=-(3/4)*v^2 and resultant 1728*v^5, while A has poles.
The control is not asserted to satisfy original polynomial descent.

Under the signed-strip scaling Ahat(z^beta,w)=z^(L*n)A(z,w/z^L), and similarly
for Bhat, the ordinary resultant scaling formula gives

 Res_w(Ahat_w,Bhat_w)=z^(L*(n-1)*(m-1))*Res_t(A_t,B_t).

The left side belongs to C[x], x=z^beta, so it is a single monomial gamma*x^N
with N>=0. The strip bounds deg_x uhat_j<=j imply
N<=(n-1)*(m-1), by the weighted homogeneity of the resultant. This is an
additional necessary full-equation constraint, not a vanishing certificate.

## 4. An exact-degree Kummer-factor condition for the actual ramified chart

Use the previously derived chart 0<alpha<beta, gcd(alpha,beta)=1,
 n=beta*p, m=beta*q, x=z^beta, h=z^alpha.
Then nu_i=0 unless beta divides i, and s=eta z^L with
 L=beta-alpha>0, eta=c/[p L] nonzero.
Actual polynomial input supplies u_j,k in C[z,z^-1], not merely in an
algebraic extension of C(z).

Let K_0=C(s) and E=K_0(u_2,...,u_n) for such a branch. Section 3 proves
algebraicity. Since E is a subfield of C(z) and s=eta z^L, its degree e over
K_0 divides L. More precisely, C(z)/C(s) is cyclic Kummer of degree L;
every intermediate field is C(z^(L/e)). Thus any admissible branch of the
finite tail algebra over C(s) must be a cyclic Kummer factor with

 e | (beta-alpha),     e <= beta-alpha < beta.               (6)

There is a stronger statement for the MARKED field E_mark=K_0(u_2,...,u_n,k):

 E_mark=C(z), so [E_mark:K_0]=L.                            (6a)

Suppose otherwise. A nonidentity rho in mu_L fixes every u_j and k, hence
also A and B. Reconstructing the ORIGINAL polynomials at rho*z gives

 P(rho^beta*x,y)=P(x,rho^alpha*y),
 Q(rho^beta*x,y)=Q(x,rho^alpha*y).

Since beta-alpha=L, write lambda=rho^beta=rho^alpha. It is not one because
gcd(beta,L)=1. Thus both P and Q are invariant under
(x,y)->(lambda*x,lambda^-1*y). No invariant polynomial has a linear x or y
term when lambda!=1. All four first derivatives at (0,0) vanish, contradicting
the nonzero original Jacobian there. Galois correspondence proves (6a).
This argument uses genuine original polynomial descent, not cover regularity.

The concurrent signed-weight strip sharpens this to the UNMARKED tail field.
After its allowed constant y translation, k=kappa*z^-L=kappa*eta/s belongs
to K_0. Consequently E_mark=E and

 [C(s,u_2,...,u_n):C(s)]=L=beta-alpha.                        (6b)

The use of the strip is conditional on that packet's author proof, which has
not received an independent review in this run. Equation (6a) does not use it.
The exact-degree statement includes L=1: it then requires a rational branch.

These are necessary, not sufficient conditions. Original constant rows,
cyclic characters, all support bounds, and every original descent jet must
still be imposed. Extra ramification cannot be silently included in the
coefficient field. No uniform exclusion of the compatible degree-L factors
has been proved here.

## 5. Complete quartic/sextic character-compatible obstruction

Take beta=2, alpha=1, p=2, q=3. All surviving parameters in S are retained.
The terms nu_2 A and nu_6 are removable by actual polynomial target shears.
Write the remaining series as

 S=A^(3/2)+lambda A^(1/2)+mu A^(-1/2),
 A=t^4+a t^2+b t+c, D=a^2-4c.

Direct binomial expansion gives

 T_1=b(-3D+8lambda)/16,
 T_2=3D^2/128-3ab^2/16-lambda D/8+mu,
 T_3=b(3aD-8lambda a-2b^2)/32.

The exact polynomial identity

 b^3+16T_3+8aT_1=0                                         (7)

holds BEFORE imposing equations. Therefore T_1=0 and T_3=eta z force
b^3=-16 eta z. There is no such b in C(z), by the integer valuation at zero.
No value of lambda or mu was set to zero, and the b=0 branch is excluded by
the nonzero right side without division by b.

This excludes every original polynomial Keller pair with y-degrees (4,6)
and leading y coefficients x^2,x^3, with arbitrary x-degrees in all lower
coefficients. The rectangle theorem is not needed for this scoped assertion.
It is a transparent replay of a classical special sector, not a new JC2 case.

An original-coefficient consequence makes the descent explicit. Write
 P=x^2 y^4+D_3(x)y^3+E_2(x)y^2+F_1(x)y+G_0(x), [P,Q]=c_J.
Then h=z, k=D_3/(4z^3), and

 b=(D_3^3-4x^2 D_3 E_2+8x^4 F_1)/(8z^9).

With W=D_3^3-4x^2D_3E_2+8x^4F_1, (7) and eta=c_J/2 give

 W^3=-4096 c_J x^14.                                       (8)

The valuation 14 is not divisible by three. This is a pointwise polynomial
identity for actual input, not an untracked universal original-ideal cofactor.

## 6. Complete sextic/nonic character-compatible obstruction

Take beta=3, alpha=1 or 2, p=2, q=3. Again remove only nu_3 A and the constant
nu_9 by polynomial target changes. The remaining S has the SAME three powers
as in Section 5. Write, without loss of coefficients,

 D=t^3+a t+b, E=c t^2+d t+e, A=D^2+E.

Every depressed sextic has this unique presentation. All five coefficients
and lambda,mu are retained. With T_1,...,T_5 defined from S, direct expansion
proves

 T_1=(-3ac^2+6ce+4c lambda+3d^2)/8,
 T_2=(-6acd-3bc^2+6de+4d lambda)/8,
 T_4+aT_2+bT_1=-3c^2d/16,
 T_5+aT_3+bT_2=(2ac^3-3c^2e-2c^2lambda-3cd^2)/16.           (9)

If c=0, T_1=0 forces d=0; then T_5=-aT_3=0, contradicting s nonzero.
Thus c is nonzero in the function field. Equations T_1=...=T_4=0 yield

 d=b=0, e=ac/2-2lambda/3,
 c^3=(3/2)a^2 c^2+K,    K=16mu-(8/3)lambda^2,
 T_5=ac^3/32=s.

Eliminating a (permitted after the separate zero-stratum check) gives

 c^4(c^3-K)=1536 s^2.                                     (10)

For s=eta z^L with L=1 or 2, the right side is a unit of C[z,z^-1]. Hence
both c and c^3-K must be Laurent units. Write c=C z^r. If K is nonzero,
r=0 makes the left side constant and r!=0 makes c^3-K a nonunit two-term
Laurent polynomial. Both are impossible. If K=0, (10) forces 7r=2L, also
impossible. Thus no Laurent branch exists, with all parameters retained.

This excludes y-degrees (6,9) with leading coefficients x^(2alpha),x^(3alpha),
alpha=1,2, without bounds on other x-degrees. As in Section 5, these are
calibration sectors already covered by classical arithmetic criteria; their
purpose is to test an exact all-parameter descent mechanism, not to replace
the unrestricted target by more small examples.

## 7. A uniform obstruction at infinity, with all lower parameters

In the chart of Section 4 put M=m+n-1=beta(p+q)-1 and
 delta=max_j deg_z(u_j)/j, omitting zero coefficients. For a Laurent branch
s=eta z^L, delta is positive and

 delta*M > L.                                             (11)

Indeed if delta<=0 or delta*M<L, the last tail cannot have degree L. In the
equality case retain the coefficients a_j of z^(delta*j) in u_j and form
A_*=t^n+sum a_jt^(n-j). Lower nu terms lose positive degree, so
B_*=(A_*^(m/n))_+ has its first n-2 tails zero and last tail eta. Therefore

 n A_* B_*' - m A_*' B_* = n M eta !=0.                     (12)

Set d_*=M/gcd(M,L). Every nonzero a_j has d_*|j, and the same support rule
holds for B_*. Evaluating (12) at t=0 forces either d_*|n and d_*|(m-1),
or d_*|(n-1) and d_*|m. But gcd(d_*,beta)=1 and
 d_*>=M/L>p+q,
so these alternatives would imply d_*|p or d_*|q, respectively, impossible.
This proves (11).

Consequently the dominant infinity system has ALL first n-1 tails zero.
Its Wronskian is zero and unique factorization gives
 A_*=D_*^(n/g), B_*=D_*^(m/g), g=gcd(n,m)>1.
It is genuinely nontrivial since delta>0. In the nondividing-degree minimal
counterexample sector, n/g and m/g are both greater than one. Thus in that
sector the branch escapes along a proper-power composition locus at infinity;
outside it the conclusion is only the stated common-power factorization.

For actual polynomial input it must also have a pole at z=0: if every u_j
were regular there, the monic relation A(k)=P(z^beta,0) would make k regular;
then substituting t=z^alpha y+k would make both original constant-x fibers
constant in y, contrary to the unit Jacobian. Scaling the pole terms at zero
again kills all lower nu and the scalar right side, giving a common-power
initial system there as well, proper in the same nondividing sector.

This isolates a TWO-ENDED resonant escape problem, rather than proving it
impossible. In particular the exact earlier ramified control has a balanced
infinity end and extra ramification; it does not close this remaining case.
No theorem eliminating all compatible two-ended Kummer factors is supplied.

## 8. Evidence and status

Run python check.py with SymPy. The executed file passed 1374 exact checks in
two fresh processes with identical output. The cofactor formula is replayed
on 30 full-parameter rational instances; separate symbolic differentiation
checks the tail Jacobian, and symbolic identities retain all constants in
Sections 5 and 6. Arithmetic examples test (11)'s integer argument, not its
all-degree scope. The paper proofs supply that scope. The additional marked-
field/Galois argument in Section 4 is a paper derivation, not an extra executed
checker group. No independent review,
Lean build, cluster computation, or unrestricted inverse certificate is claimed.
