# Uniform weighted-Wronskian rigidity on the original polynomial source

1 October 2026. Controller theorem candidate; independent review pending.
Consumer W16_SCOPE_ASSEMBLY / U3. No JC2 proof or universal producer is claimed.

## Statement

Over C let P,Q in C[x,y] be monic in x of degrees n,m>=2. Suppose

    W := n*P*Q_x - m*P_x*Q = c(y) in C[y].

If c=0, then P,Q are algebraically dependent and J_xy(P,Q)=0. If c!=0,
put w=n+m-1. Then, without any bound on n,m or y-degrees,

    J_xy(P,Q) = -c'(y)/w.

Moreover, if c is nonconstant, it is a proper polynomial power up to a
nonzero scalar. In particular it cannot have a simple zero. Consequently
no such pair with n,m>=2 has constant nonzero Jacobian.

This is a source-global obstruction with an explicit missing producer:
showing W in C[y] for an arbitrary hypothetical noninverse is NOT proved.
An actual polynomial automorphism with n,m>=2 has W depending on x; the
last section keeps that countercontrol, so Kellerness alone does not
supply the Wronskian hypothesis in a preselected frame.

## 1. Simultaneous depression is an actual polynomial source change

Write the x^(n-1),x^(m-1) coefficients as a(y),b(y). The x^(n+m-2)
coefficient of W is m*a-n*b. Since n+m-2>0, it vanishes. Thus b=m*a/n.
The polynomial source substitution x -> x-a(y)/n removes both coefficients
simultaneously. Its inverse is x -> x+a(y)/n, with y fixed, and its
Jacobian is one. It preserves c(y), the x degrees and the source Jacobian.
All conclusions may therefore be transported back to the original pair.
Use depressed monic P,Q in the proof below.

## 2. Infinitesimal rigidity at any nonzero constant Wronskian

Let F be any characteristic-zero field. Take depressed monic P,Q in F[x]
with degrees n,m>=2 and W=c in F*. Let p,q be variations of degrees
at most n-2,m-2 satisfying the full linearized equation

    n*p*Q_x+n*P*q_x-m*p_x*Q-m*P_x*q=0.

Then p=q=0. This is not a formal-series uniqueness assumption.

Indeed P,Q are coprime, since a shared irreducible factor would divide W.
Set H=P^m/Q^n and use the x-adic expansion at infinity. Since

    H_x/H=-c/(P*Q),  P*Q=x^(w+1)*(1+O(x^-2)),

and H has leading constant one,

    log(H)=(c/w)*x^-w+O(x^(-w-2)).

This formal logarithm is defined because H=1+O(x^-1). Varying P,Q while
fixing c and the depressed monic coefficients gives

    delta log(H)=m*p/P-n*q/Q=O(x^(-w-2)).

But

    delta H/H_x = (n*P*q-m*Q*p)/c

is a polynomial in x. The same expansion makes it O(x^-1), hence zero.
Thus m*p*Q=n*P*q. Coprimality and deg(p)<deg(P), deg(q)<deg(Q) force
p=q=0. No numerical rank, finite degree cutoff or external theorem is used.

## 3. A polynomial Euler variation gives the exact Jacobian identity

Apply section 2 over F=C(y) with c=c(y)!=0. Define the polynomial
variations (coefficients may be regarded as elements of F)

    p=w*c*P_y+c'*(x*P_x-n*P),
    q=w*c*Q_y+c'*(x*Q_x-m*Q).

Their x degrees are at most n-2,m-2. The y variation of W is c', whereas
the weighted x scaling has variation x*W_x-w*W=-w*c. Their displayed
combination therefore has delta W=w*c*c'-w*c*c'=0. Rigidity gives

    w*c*P_y=c'*(n*P-x*P_x),
    w*c*Q_y=c'*(m*Q-x*Q_x).

Substitute these identities into J_xy(P,Q). It equals

    (c'/(w*c))*(m*P_x*Q-n*P*Q_x)=-c'/w.

This is a rational-function calculation proving an identity of the original
polynomials. It introduces no integrality, normalizer or cover assumption.

For any nonzero lower coefficient A_i(y) of P or Q, where its x exponent
is n-i or m-i respectively, the same Euler identity gives

    w*c*A_i'=i*c'*A_i,  2<=i<=max(n,m)<w.

Thus A_i^w/c^i is constant. At every zero of c of multiplicity r,
w divides i*r. Hence all r are divisible by ell=w/gcd(w,i)>=2, and
c=gamma*h(y)^ell. At least one lower coefficient is nonzero, since otherwise
P=x^n,Q=x^m would give c=0. This proves the proper-power conclusion.
A constant nonzero source Jacobian would force c'=-w*kappa and make c
linear with a simple zero, contradicting that conclusion.

If c=0, Q^n/P^m is constant in x. Monicity makes it one. With d=gcd(n,m),
unique factorization gives P=G^(n/d), Q=G^(m/d), for monic G in C[y][x]
of degree d (or first over C(y), with polynomial coefficients from monicity
and integral closure of C[y]). Thus J(P,Q)=0. The nonzero-c hypothesis is
essential to the infinitesimal argument.

## 4. Consequence for complete pure-power coefficient systems

For a Laurent series C=x+O(x^-1) with polynomial y coefficients, suppose
P=C^n and Q in C[x,y] is the polynomial part of C^m, and

    Q-C^m = y*x^(1-n)+O(x^-n).

Then the full identity, not just its leading truncation, gives

    n*P*Q_x-m*P_x*Q=-n*w*y.

Indeed its Laurent expansion has that constant x term and only negative
remaining powers, while it is polynomial in x. The theorem excludes every
such complete system for n,m>=2, with arbitrary gcd and output degrees.

The zero-parameter fiber is different: with Q-C^m=O(x^-n), the Wronskian
vanishes, and the exact family is C=G^(1/d), P=G^(n/d),Q=G^(m/d), where
G is any depressed monic degree-d polynomial and d=gcd(n,m). For d>=2
this gives a (d-1)-dimensional family. Nonzero-parameter rigidity therefore
does NOT imply properness or finiteness of the whole coefficient family.
Nor can lower target parameters be discarded to assume a pure-power system.

## Controls and remaining producer

Verify exact proper-power examples at (n,m)=(2,3),(4,6), the tangent kernel
at nonzero W, and a nontrivial zero-W tangent. Also verify the actual Keller
pair P=x^2+y, Q=P^2+x: J=-1 but W=2y-6x^2 depends on x. The n>=2,m>=2
condition is tested against P=x,Q=x^3+y, which has W=-3y and J=1.

The 2025 Ramirez-Valqui primary paper (arXiv:2506.05697v1, introduction and
section 3) motivates the complete pure-power system; its cited computation
assumes n=3 and all lower nu_i=0. Our proof imports no result from that paper
and proves neither that lower parameters vanish nor a universal source
selector. Generic normal-parameter primitivity does not force W in C[y].
The full primitive W16 R/B complement and unrestricted JC2 remain OPEN.
