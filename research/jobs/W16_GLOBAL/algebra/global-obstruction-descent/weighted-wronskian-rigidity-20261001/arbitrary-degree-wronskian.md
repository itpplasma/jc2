# Arbitrary-degree source resultant and binomial exclusion

1 October 2026. Controller candidate for a fresh Luna MAX audit.
Consumer W16_SCOPE_ASSEMBLY / U3; unrestricted JC2 remains OPEN.

## Claim, quantifiers and surviving gap

For actual monic P,Q in S=C[x,y], x-degrees n,m>=2, and
J=P_x Q_y-P_y Q_x=kappa!=0, set W=n P Q_x-m P_x Q,
V=n P Q_y-m P_y Q, lambda=(n+m)kappa, Delta=nm kappa^2.
For every r=deg_x W>=1, its leading coefficient is a nonzero constant.
Normalize that coefficient by the actual source scaling X=a^(1/r)x.
The conjugated field E=V partial_x-W partial_y has W monic in x;
cofactors n*kappa,m*kappa and Delta retain their ORIGINAL values.

Let M_V be multiplication by V on C[y][x]/(W), in basis
1,x,...,x^(r-1). Put N=det M_V and let T be the x^(r-1) coefficient
of adj(M_V)e_0, with e_0 the coefficient column of 1. Then

    N!=0, N divides N'-Delta*T,
    deg N<=deg T+1 when N is nonconstant.

This retains EVERY middle coefficient of W and V and every equilibrium,
including projection ramification and multiple points on a vertical fiber.
It is a necessary constraint, not a forbidden character or integrality producer.

In addition, if the ACTUAL W is a*x^r+c(y), a a nonzero constant,
r>=2, then r>=min(n,m). Equivalently no such binomial W can have
r<min(n,m), with no bound on r,n,m,gcd or coefficient degrees.
The r=2 case is the previously reviewed quadratic theorem. Below is
a uniform proof for all r>=3; no ladder of fixed-degree calculations is used.

Before: only autonomous, linear and quadratic W exclusions were reviewed.
After: the all-root norm constraint covers all W degrees, and the binomial
consumer excludes every low binomial degree at once. The complement is W
with general middle coefficients. A lawful same-source binomial producer
or a uniform obstruction using their full norm is still missing; neither
formal normalization nor this inequality constructs the four JC2 inverses.

All actual source maps used below have polynomial inverses. They transport
literal R=C[P,Q], its fraction field, and L=Frac(S) by the same isomorphism.
N,T are scalar polynomials, not the finite normalization or its boundary ideal.
The formal expansion only embeds those original-source identities injectively.

## 1. Full source and the general norm identity

Direct differentiation gives V_x-W_y=lambda,
E(P)=n kappa P and E(Q)=m kappa Q. If the leading coefficient
of W is a_r(y), integration makes V's leading term
 a_r' x^(r+1)/(r+1). In E(P), the x^(n+r) term is
 n a_r'/(r+1), while W P_y has degree at most n+r-1.
The right side has degree n. Thus a_r'=0 for r>=1.
The x scaling stated above preserves x-degrees and has explicit inverse
x=X/a^(1/r); rescaling the outputs restores monicity if needed.

At E=0, P=Q=0, and differentiation of
 d(P,Q)E=diag(n kappa,m kappa)(P,Q)
gives similarity of dE to that diagonal matrix. Consequently every
zero has determinant Delta!=0. Zeros are isolated, and the ideal
(W,V) is zero-dimensional and reduced (or the unit ideal).
If N were identically zero, W,V would share a curve, impossible.

Over C(y), invert V modulo W and let L extract the x^(r-1)
coefficient of a remainder. Thus L(1/V)=T/N. For every monic W,
the universal norm-differentiation identity is

    N'/N=L((W_x V_y-W_y V_x)/V).                 (**)

At distinct roots x_i(y) of W, differentiate N=product V(x_i,y):
x_i'=-W_y/W_x and L(f)=sum f(x_i)/W_x(x_i), proving (**).
This proves an identity in the universal coefficient ring, after clearing
N. It therefore specializes to all W,V, including persistent repeated
factors; generic reducedness of the actual W is not assumed. Derivatives
of coefficients are separate universal variables in this identity.

Put D=W_x V_y-W_y V_x=det dE. Because the ideal (W,V) is radical
and D=Delta at every zero, D-Delta=phi V+psi W for polynomial phi,psi.
This includes the empty-zero case (unit ideal). Substitution into (**)
gives exactly

    N'-Delta*T=N*L(phi).

Consequently N divides N'-Delta*T. This proof retains every root and
multiplicity through the finite free algebra, including ramified y
projection and persistent repeated W components away from V=0.
No simple-root formula is applied to a nonreduced actual W. At such a
component higher x-residues may contribute a polynomial part to T/N.
For example W=x^2(x-1), V=xy+1 has its sole equilibrium (1,-1)
with determinant one, N=y+1,T=y^2, and T/N=y-1+1/(y+1).
This is a control for the generalized equilibrium lemma, not a Keller pair.
If deg N>deg T+1, the numerator N'-Delta*T has nonzero degree
deg N-1, contradicting divisibility. This proves the general constraint.
It gives no usable universal upper bound on deg T yet.

## 2. All-r binomial norm and the complete low-c cases

Assume r>=3 and W=x^r+c(y). The full field is

    E=(alpha x+d) partial_x-(x^r+c) partial_y,
    alpha=c'+lambda.

For alpha not identically zero put H=(-d)^r+c alpha^r. It is nonzero:
otherwise x=-d/alpha would be a curve of equilibria. At a regular
root beta with alpha(beta)!=0 the exact determinant formula gives
 H'(beta)=-Delta alpha(beta)^(r-1), so H has a simple root there.
At a root with alpha=d=0, c cannot be zero, since x=0 would have
zero determinant. The r distinct equilibria x^r=-c have determinants

    -r c alpha'+r d' x^(r-1).

All must equal Delta, so d'=0, alpha'!=0 and Delta=-r c alpha'.
Thus H has exactly order r there, and H'+Delta alpha^(r-1) has
order at least r. These exhaust its roots and prove

    H divides H'+Delta alpha^(r-1),
    deg H<=(r-1)deg alpha+1.

Constant H is included; no target-surjectivity premise was used.

If alpha=0, c=-lambda y+c_0. Nonconstant d has a root; the r fiber
points either have zero determinant or cannot all have determinant
Delta, since the values x^(r-1) are distinct. Also d=0 would give
a curve of zeros. Thus d is a nonzero constant. The polynomial shear
eta=y+h(x), with d h'-lambda h=x^r+c_0, reduces E to
 d partial_x+lambda eta partial_eta. For a polynomial eigenfunction,
its highest x coefficient forces its cofactor/lambda to be an integer.
The two required ratios n/(n+m),m/(n+m) lie in (0,1), contradiction.

If c is constant, the bound deg H<=1 makes d constant. Translation of
x and a polynomial shear of y give E=lambda X partial_X+b partial_eta.
If b=0 there is a curve of equilibria. If b!=0, the highest eta
coefficient of an eigenfunction again forces an integer ratio, contradiction.

If c=c_1 y+c_0 is nonconstant affine and alpha!=0, d is constant by
the same bound. Translate the unique equilibrium (x_0,y_0). With
beta=-c_1, {alpha,beta}={n kappa,m kappa}, the field is

    E=alpha X partial_X+(beta Y-sum_(j=1)^r b_j X^j) partial_Y,
    b_j=binom(r,j)*x_0^(r-j).

If alpha=beta, scalar similarity forces b_1=0, hence x_0=0; a degree-r
polynomial shear diagonalizes the field. For alpha!=beta remove every
nonresonant term by eta=Y+sum b_j X^j/(j alpha-beta). If beta=j alpha
for some 2<=j<=r and b_j!=0, an eigenfunction of cofactor beta has
zero linear X coefficient, and the X^j coefficient forces its linear
eta coefficient to vanish too. Its gradient is zero, contradicting the
source Jacobian. If the resonant b_j is zero, all remaining terms can
be removed. In every surviving diagonal case, the smaller-cofactor
output is linear in X,eta, thus has x-degree at most r. This contradicts
r<min(n,m). The shears used for this degree comparison have x-degree
at most r, so the comparison is in the original x frame.

## 3. One Laurent normal form for every remaining degree

Let s=deg c>=2. The degree bound for H forces leading cancellation:

    r*deg d=(r+1)s-r, hence s=k*r and deg d=k(r+1)-1,
    deg H<=(r-1)(kr-1)+1, k>=1.

Use y_old=t y+u_0, x_old=t^(1/r)x, with t!=0, to normalize
c=-y^(kr)+O(y^(kr-2)). Here c_new=c(t y+u_0)/t and the shared
lambda is preserved. These are actual affine source isomorphisms.
In C((y^-1)), choose u=(-c)^(1/r)=y^k(1+O(y^-2)). A root-of-unity
x scaling chooses the leading sign so d=-alpha u+epsilon. Factoring
H=(-d)^r-(alpha u)^r shows exactly

    epsilon=O(y^(1-k(r-1))).

The denominator has degree (r-1)(k(r+1)-1) and nonzero leading
coefficient r*(-kr)^(r-1). No Laurent tail is discarded.
Set v=u^(1/k)=y+O(y^-1), formally invert it, and put b=dv/dy=1+O(v^-2).
The original source embeds injectively in C((v^-1))[x]. Dividing its
conjugated field by b gives D=D_0+(lambda/b)D_1+(epsilon/b)partial_x,
where

    D_0=-r*k*v^(kr-1)(x-v^k) partial_x-(x^r-v^(kr)) partial_v,
    D_1=(x-v^k) partial_x.

With weights (k,1), D_0 raises weight by delta=kr-1, D_1 preserves
weight, and the two error operators lower by at least 2 and delta.
For F=P(x,y(v)), DF=(n kappa/b)F. Each weight extraction is finite.
Put g(t)=t^(r+1)-(r+1)t+r and G=v^(k(r+1))*g(x/v^k).
The root 1 of g is double; its other r-1 roots are distinct and simple:
g'=(r+1)(t^r-1), g''(1)=r(r+1)!=0, and a common root of g,g'
must be 1.

For a homogeneous F_A=v^A R(t), t=x/v^k, the leading operator is

    D_0 F_A=v^(A+delta)[k*g*R'-A*g'*R/(r+1)].

Its polynomial kernel consists of constants times G^j, j>=0: the
logarithmic derivative is A*g'/(k(r+1)g), and a simple root of g
forces j=A/(k(r+1)) to be an integer. Monicity and deg_x F=n then
force n=(r+1)ell and F_kn=G^ell. All intervening weights kn-h,
1<=h<delta, vanish, since delta<k(r+1) and they cannot be kernel
weights. At the first cofactor weight, B=kn-delta=k(n-r)+1, we get

    k*g*R'-B*g'*R/(r+1)
      =g^(ell-1)[n*kappa*g-lambda*ell*(t-1)*g'].          (*)

At t=1, orders force ord R>=2ell-1; a smaller order j has nonzero
leading factor k*j-2B/(r+1), at most -2(k+1)/(r+1).
At each simple root eta!=1, orders force ord R>=ell-1; a smaller
order h has nonzero factor k*h-B/(r+1), at most
-[k(r+2)+1]/(r+1). Thus R=(t-1)g^(ell-1)*U, with deg R>=n-r.
Its leading-degree coefficient in (*) is k*deg R-B.

For k>=2, this coefficient is nonzero at every degree greater than
n-r, whose left degree exceeds n. Hence U=C is constant. Substitution
gives C[k*g-(k+1)(t-1)g'/(r+1)]. The two polynomials g,(t-1)g'
are independent, so Ck=n*kappa and C(k+1)=n*lambda. Thus
lambda/kappa=(k+1)/k<=3/2, contradicting n+m>2r>=6.

For k=1 the degree bound allows U=a*t+b. Equation (*) becomes

    g[(2t-1)a+b-n*kappa]
      =(t-1)g'[2(a*t+b)/(r+1)-lambda*ell].

At the r-1>=2 distinct simple roots, the right affine bracket must
vanish. Hence a=0,b=n*lambda/2. The equation then gives b=n*kappa,
so lambda=2*kappa, again impossible. This treats all s,r together.
The binomial theorem follows; r=2 is supplied by its frozen prior review.

## Evidence, scope and next action

verify_arbitrary_degree.py checks the symbolic all-r operator algebra,
ramified and repeated-fiber norm controls, a wrong-index mutation, and
actual all-r Keller automorphisms reaching r=min(n,m). Review must audit
the complete trace and Laurent proofs, not infer them from these checks.
No arbitrary-source binomial selector is supplied. For general middle
coefficients, T remains unbounded by the present argument. Seek a uniform
bound or a lawful reduction from that full resultant and both outputs;
do not replace polynomial source coordinates by a formal x-root.
