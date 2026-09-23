# Every plane Keller pair quadratic in one source coordinate has an explicit inverse

23 September 2026. AUTHOR-PROOF; fresh independent review pending.
Owner: row8c_am_stuck_quadratic_low. Carrier throughout: C[f,u].

## Exact theorem

Let P=A(f)u^2+B(f)u+C(f), where A,B,C are complex polynomials
and A!=0. If Q in C[f,u] satisfies J_(f,u)(P,Q)=k in C*, then
there exist constants a,c,s in C*, d in C, and E in C[t] such that

    A=a^2,
    v=a u+B(f)/(2a),
    P=v^2+c f+d,
    Q=E(P)+s v,
    a c s=k.                                      (1)

In particular A is constant, and (P,Q) is a polynomial automorphism.
There is no bound on the degree of Q and no condition at infinity.
This is a theorem about all pairs quadratic in one specified original
polynomial coordinate, not all plane Keller pairs and not unrestricted
JC2. No historical novelty is asserted.

Relative to the reviewed marked (14,21) proof, this removes the
simple-root hypothesis on the square root of A, and every marked-chart
hypothesis. The first checkpoint is the coefficient recursion on the
generic quadratic fibre. The decisive extra observation is that a
pole there survives on the actual original-plane section u=0.
Consumer: any actual marked source where one output is proved quadratic
in a global plane coordinate; chart-production obligations stay explicit.

## 1. Leading-degree descent forces a square

Suppose deg_u Q=n>=1 and its leading coefficient is q_n(f).
The coefficient of u^(n+1) in J(P,Q)=k gives

    n A' q_n-2A q_n'=0,

so q_n^2/A^n is a nonzero complex constant. For odd n, every
irreducible factor of A has even multiplicity, so A=a^2 with
a in C[f], a!=0. For even n=2m, q_n=b A^m with b in C*.
Replacing Q by Q-bP^m lowers its u-degree and preserves its Jacobian.
The descent cannot finish at degree zero: J(P,q0(f))=-(2Au+B)q0'
is either zero or has positive u-degree. It therefore reaches odd
degree, proving A=a^2. The following argument uses the ORIGINAL Q,
not just its degree-reduced version.

## 2. Exact quadratic-fibre equation

Put t=P, v=au+B/(2a), and R=C-B^2/(4a^2), so v^2=t-R.
The variables f,t are algebraically independent. The function t-R
is not a square in C(f,t), since it has a simple zero as a rational
function of t. Substitution of u=(v-B/(2a))/a and reduction of powers
of v therefore give the unique expression

    Q=E(f,t)+v S(f,t), E,S in C[f,a^-1,t].

The Jacobian equation along t fixed reads dQ/df=-k/(2av).
Independence of 1,v yields E_f=0, hence E in C[t], and

    (t-R) S_f-(R'/2)S=-k/(2a).                    (2)

In particular S!=0. Also R is nonconstant: if R were constant,
evaluation at t=R would contradict (2). Write

    S=sum_{j=0}^N s_j(f)t^j, s_N!=0.

The coefficient of t^(N+1) in (2) gives s_N'=0, so s_N is a
nonzero constant. The coefficients of t^j, for j=N,...,1, give

    s_(j-1)'=R s_j'+(R'/2)s_j.                    (3)

By descending induction, s_j=T_j(R) for polynomials T_j in C[X]
of exact degree N-j with nonzero leading coefficient. Indeed T_N=s_N,
and, given T_j, choose a polynomial antiderivative T_(j-1) satisfying

    T_(j-1)'(X)=X T_j'(X)+T_j(X)/2.

Equation (3) says s_(j-1)-T_(j-1)(R) has zero rational derivative,
so it is a constant, absorbed into T_(j-1). If T_j has degree h and
leading coefficient b, T_(j-1) has leading coefficient
b(h+1/2)/(h+1), which is nonzero. This proves the induction, including
its claimed exact degrees; there is no formal infinite series.

Finally the coefficient of t^0 in (2) gives

    a R' H(R)=k,
    H(X)=2X T_0'(X)+T_0(X).                       (4)

The polynomial H has exact degree N and nonzero leading coefficient,
since its leading coefficient is (2N+1) times that of T_0.

## 3. Every root of a is impossible

Assume a has a root r. All valuations in this section are at the
finite point f=r on the ORIGINAL f-line, and C is regular there.

If R is regular at r, then R' and H(R) are regular, whereas a
vanishes. The left side of (4) therefore vanishes at r, contradicting
k!=0. Thus R must have a pole at r.

Let e>0 be the pole order of R. Since R=C-B^2/(4a^2) and C is
regular, B/(2a) has a pole, e is even, and its pole order is e/2.
Because T_j has exact degree N-j and nonzero leading coefficient,
T_j(R) has pole order (N-j)e. Now evaluate the original polynomial
Q on the original plane section u=0. There t=C(f), v=B/(2a), so

    Q(f,0)=E(C(f))+(B/(2a)) sum_{j=0}^N T_j(R) C(f)^j.       (5)

For j=0, the summand T_0(R) has exact pole order Ne (order zero
when N=0). For every j>=1, regularity of C gives pole order at most
(N-j)e, strictly smaller than Ne. Thus the sum in (5) has exact
pole order Ne: its leading pole cannot cancel. Multiplying by B/(2a)
gives exact positive pole order (N+1/2)e. The term E(C) is regular
and cannot cancel it. This contradicts that Q(f,0) is a polynomial.

Both alternatives are impossible. Therefore a has no roots over C,
so a is a nonzero constant and A=a^2 is constant. This step covers
arbitrary repeated roots; it does not assume B(r) is nonzero.

## 4. Classification and all four inverse identities

Now R=C-B^2/(4a^2) is a nonconstant polynomial. If D=deg R>=1,
the left side of (4) has degree

    (D-1)+ND = D(N+1)-1.

Since it equals a nonzero constant, D=1 and N=0. Hence R=cf+d
with c!=0, S=s in C*, and (4) says a c s=k. This is exactly (1).

For independent target variables x,y define

    W(x,y)=(y-E(x))/s,
    U(x,y)=(x-W(x,y)^2-d)/c,
    V(x,y)=(W(x,y)-B(U(x,y))/(2a))/a.

These are polynomials. Substitution into (1) gives directly

    U(P(f,u),Q(f,u))=f,
    V(P(f,u),Q(f,u))=u,
    P(U(x,y),V(x,y))=x,
    Q(U(x,y),V(x,y))=y.

For the first pair, W(P,Q)=v, then U(P,Q)=f and V(P,Q)=u.
For the second pair, v(U,V)=W, so P(U,V)=W^2+cU+d=x and
Q(U,V)=E(x)+sW=y. This verifies all four identities without a
set-theoretic or birational shortcut.

## Controls and source limits

The coordinate example P=f+u^2, Q=u has k=1 and is reproduced by
a=c=s=1, d=0, B=0, E=0. More generally every displayed form (1)
has constant Jacobian a c s and the inverse above.

A cheap hostile test for the pole step is
P=f^6u^2+f^2u, a=f^3, B=f^2, C=0, R=-1/(4f^2).
The rational function v=f^3u+1/(2f) satisfies J(P,v)=1/2:
indeed a R'=1/2. Thus the rational mate equation DOES allow a
repeated-root example; excluding it by (4) alone would be wrong.
Its mate v has an actual pole on u=0, exactly the obstruction in (5).
No polynomial mate is supplied by this control.

The source-side bb2 model P=g^2,Q=g^3 has Jacobian zero and is
outside the theorem. No critical-point argument replaces the mate
equation. No finite search, computation, or literature claim is
load-bearing. The argument is exact for every polynomial mate degree.

The dimension-two input is the quadratic generic fibre of one
polynomial in two global plane coordinates, and the two-variable
Jacobian equation on it. The three-dimensional normalization control
does not supply these hypotheses. General JC2 remains OPEN: no claim
is made that arbitrary Keller pairs can be moved into this quadratic
form, and no marked local coordinate is silently promoted to a
global plane coordinate.

Provenance: this continues the independently reviewed simple-root
argument in row8c-am-stuck-quadratic-low/proof.md, itself using the
quadratic-field decomposition in row8c-joint-mate-low/proof.md and
its Luna review. Neither reviewed packet is modified. The new
load-bearing parts are the full coefficient recursion, the u=0 pole
test, and the classification/inverse. Exact base and patch hashes
are recorded in freeze.json for independent review.
