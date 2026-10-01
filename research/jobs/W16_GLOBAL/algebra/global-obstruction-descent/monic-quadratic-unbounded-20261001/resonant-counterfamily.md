# Nonfinite quadratic power-Jacobian pairs for every exponent

1 October 2026. AUTHOR exact counterfamily, review pending. For every
integer m>=1 there are A_m,B_m in C[u,c] with J(A_m,B_m)=u^m, quadratic
A_m, noncollapsed critical line, and a quasifinite nonfinite map.
This defeats universal quadratic finiteness without the actual source
regularity premise. These pairs are not Keller pairs and do not refute JC2.

Put d=2m+2 and v=u+1/(2c). Define

    A_m=c^d*v^2+c*v
       =c^(2m+2)*u^2+(c+c^(2m+1))*u+1/2+c^(2m)/4.

For 0<=k<=m and k<=l<=2k+1 set

    t_k=binomial(m,k)*(-1/2)^(m-k),
    b_(k,k)=-t_k/m,
    b_(k,l)=2*(2k+2-l)/(2l-2k-1)*b_(k,l-1)   (l>k),
    j_(k,l)=(2m+1)*l-m*(2k+1).

Take the finite Laurent expression

    B_m=sum_(k=0)^m sum_(l=k)^(2k+1) b_(k,l)*c^j_(k,l)*v^l.

## Polynomiality and exact Jacobian

The l=k terms sum to

    -(1/m)*sum binomial(m,k)*(-1/2)^(m-k)*c^(k-m)*v^k
      =-(1/m)*(v-1/(2c))^m=-u^m/m.

For every other term, j_(k,l)-l=m*(2(l-k)-1)>=m. Expanding
c^j v^l=c^j*(u+1/(2c))^l therefore has no negative c powers. Thus B_m
is polynomial, including at c=0; no localization is part of its output.

For delta=J(A_m,-) in the (v,c) coordinates, direct differentiation gives

    delta(c^j*v^l)=(j-l)*c^j*v^l+(2j-d*l)*c^(j+d-1)*v^(l+1).

At j=j_(k,l), these coefficients are m*(2l-2k-1) and
2m*(l-2k-1). The recurrence cancels consecutive terms in the inner sum;
the second coefficient is zero at l=2k+1. At l=k the first coefficient
is -m. Hence the inner sum has derivative t_k*c^(k-m)*v^k. Summing yields
delta B_m=(v-1/(2c))^m=u^m. The coordinate change v=u+1/(2c) has
Jacobian one on c!=0, so the identity is the polynomial identity
J_(u,c)(A_m,B_m)=u^m on the whole plane.

## Noncollapse, quasifiniteness and nonfiniteness

At u=0, A_m=1/2+c^(2m)/4 is nonconstant. The entire critical set is
the line u=0, since the exact determinant is u^m. Any positive-dimensional
fiber would be contained in that line, whose image is nonconstant.
Thus every fiber is zero-dimensional and the map is quasifinite.

On the algebraic arc u=-t/2,c=1/t, with t!=0, one has v=0 and

    A_m=0,  B_m=-(-1/2)^m*t^m/m.

Both target coordinates are regular at t=0, while c has a pole. If
C[u,c] were integral over C[A_m,B_m], the monic equation for c would
contradict this valuation. Thus the map is nonfinite. Its discriminant
is always D=c^2, while deg alpha=2m+2: this is the resonant regime.

For m=1 the construction is exactly the pair in `odd-source-quadratic.md`.
For example at m=2 its Laurent expression before cancellation is

    B_2=-v^2/2-3c^5v^3-4c^10v^4-(8/5)c^15v^5
         +v/(2c)+2c^4v^2+(4/3)c^9v^3-1/(8c^2)-c^3v/4.

The source-valuation obstruction in `valuation-quadratic-obstruction.md`
requires v(U)<0 and v(c)>0. The escaping valuation above has the opposite
signs and is not that retained source valuation. The counterfamily
therefore tests the scope of the source theorem, not its conclusion.
