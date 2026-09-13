# Logarithmic root traces and primitive elimination

13 September 2026. **PROVED HERE at the stated scopes; independently audited.**
Original unrestricted JC2 remains OPEN. The proof below excludes the complete
primitive saturated 2:3 system and forces the source centering constant to
vanish in the actual signed-strip chart. It supplies neither a polynomial
inverse nor a nonprimitive producer.

The argument uses the full polynomial companions to form an antiderivative
and then takes traces over moving root clusters. A derivative of a Laurent
series has zero residue. This handles every earlier coefficient and every
repeated root together; the earlier timing cuts, factor cuts and jet
normalizations are unnecessary.

## 1. General theorem

Write O=C[[x]] and K=C((x)), with the coefficientwise derivative d/dx.
Let A,B belong to K[w], with deg_w A=d>=1, and suppose

    A_x B_w-A_w B_x = c/x,        c in C, c != 0.          (1)

Suppose some scalar a(x) in K* makes f=a(x)A a monic polynomial in O[w].
Then the reduction of f modulo x has only one distinct root in C:

    f(0,w)=(w-b)^d for some b in C.                      (2)

The leading reduction may have arbitrary multiplicity. Neither A nor B is
assumed polynomial in x; arbitrary formal coefficient motion and bounded
Laurent poles are allowed. No squarefreeness of f(0,w) is assumed.

### Proof

First A is squarefree as a polynomial over K. Otherwise some nonconstant
irreducible p in K[w] divides A at least twice. Both A_x and A_w are then
divisible by p, so p divides the left side of (1), a contradiction. Thus
all roots of A in an algebraic closure of K are simple. The coefficient
derivative extends uniquely to each finite algebraic extension: at a root
alpha of a separable polynomial p, it is prescribed by

    alpha'=-p_x(alpha)/p_w(alpha).

Choose F in K[w] satisfying F_w=B A_w. Such F exists by termwise polynomial
integration in w, since the characteristic is zero. Differentiating in w,

    (F_x-B A_x)_w
      = B_x A_w+B A_xw-B_w A_x-B A_xw
      = -c/x.

Consequently, for a common k(x) in K,

    F_x-B A_x = -(c/x)w+k(x).                            (3)

At every algebraic root alpha of A, differentiation of A(x,alpha)=0 gives
A_x(alpha)+A_w(alpha)alpha'=0. Combining this with F_w=B A_w and (3),

    (F(x,alpha))' = -(c/x)alpha+k(x).                    (4)

Now factor the reduction into its distinct root clusters:

    f(0,w)=product_i (w-b_i)^(d_i).

The displayed factors are pairwise coprime. Formal Hensel lifting gives
unique monic polynomials f_i in O[w] of degree d_i whose product is f and
whose reductions are (w-b_i)^(d_i). This assertion retains repeated roots
inside each cluster. For completeness, its construction is coefficientwise:
given a factorization modulo x^n, corrections x^n e_i with deg e_i<d_i
solve a linear congruence modulo x. The map

    (e_i)_i -> sum_i e_i product_(j!=i) (w-b_j)^(d_j)

from the sum of the degree-bounded spaces to polynomials of degree <d is
an isomorphism by the Chinese remainder theorem. This produces the next
coefficient uniquely; completeness of O gives the asserted factorization.

Let alpha range over the d_i roots of f_i. Define the normalized symmetric
traces

    U_i = (1/d_i) sum_(f_i(alpha)=0) F(x,alpha),
    M_i = (1/d_i) sum_(f_i(alpha)=0) alpha.

Since F has coefficients in K and f_i is monic over K, Newton identities
(equivalently, the trace of multiplication in K[w]/(f_i)) give U_i in K.
The coefficient of w^(d_i-1) in f_i gives M_i in O and M_i(0)=b_i.
The sums may be differentiated: the extension of d/dx is unique and hence
commutes with the K-embeddings of the splitting field. Averaging (4),

    U_i'=-(c/x)M_i+k(x).

Subtract the equations for two clusters:

    (U_i-U_j)'=-(c/x)(M_i-M_j).                          (5)

The derivative of a Laurent series in K has zero coefficient of x^-1.
The coefficient of x^-1 on the right side of (5) is -c(b_i-b_j).
Thus c(b_i-b_j)=0, and all b_i are equal. This proves (2).

This is a trace computation on the coefficient algebra only. It makes no
claim that an auxiliary root lies in the original plane fraction field.

## 2. Exact reconstruction of the primitive square/bracket pair

Assume the complete primitive system from the active project notes:

    N^2-HQ=x^rho R,                                      (S)

    Bcal=(xN_x+(rho-2delta)N)Q_w
           -N_w(xQ_x+(2rho-3delta)Q)
          -2((xH_x-delta H)R_w
              -H_w(xR_x+(3rho-4delta)R))
         =kappa*x^(5delta-3rho),                         (J)

where delta,rho are positive integers and kappa is a nonzero constant.
Set

    h=x^-delta H,
    nbar=x^(rho-2delta)N,
    qbar=x^(2rho-3delta)Q,
    rbar=x^(3rho-4delta)R.

The full square equation, without truncation, is

    rbar=nbar^2-h*qbar.                                  (6)

Define the actual formal Laurent polynomial pair

    A=h^2+nbar=x^-2delta(H^2+x^rho N),
    B=h^3+(3/2)h*nbar+(3/8)qbar
      =x^-3delta(H^3+(3/2)x^rho HN+(3/8)x^(2rho)Q).       (7)

An identity of differential two-forms, valid for arbitrary h,nbar,qbar, is

    dA wedge dB
      =(3/8)(dnbar wedge dqbar-2dh wedge drbar),           (8)

because (6) gives
drbar=2nbar*dnbar-qbar*dh-h*dqbar. In the coordinates (x,w), the right side
of (8) has coefficient

    (3/8)x^(3rho-5delta-1)*Bcal.

Therefore (J) gives exactly

    J_xw(A,B)=(3kappa)/(8x).                             (9)

All terms of H,N,Q,R and all convolutions of their coefficients remain in
(6)-(9). No remainder-mode normalization has been made.

## 3. Exclusion of the full primitive system

Use the coefficient bounds from the active hypotheses: H_0=G, deg G=g,
deg H_i<=g and deg N_i,deg Q_i,deg R_i<g. These bounds imply H,N,Q,R lie
in O[w], so A,B from (7) lie in K[w]. The coefficient h_g(x) of w^g in H
is a unit of O, since h_g(0) is the nonzero leading coefficient of G.

Thus

    f=h_g(x)^-2*(H^2+x^rho N)

is monic in O[w], has degree 2g, and is proportional to A. Its reduction is

    f(0,w)=(G(w)/lc(G))^2.

The theorem in section 1 and (9) imply that G has just one distinct root.

The saturated leading hypotheses are

    G=D T^3,
    n=(gamma^2/6)D T^2 S,
    q=gamma D T S^2,
    r=D S^3,
    gamma^3=36,  gcd(T,S)=1,

with D,T,S nonzero, and G primitive (the gcd of its positive root
multiplicities is one). The degree inequality deg r<g gives deg S<deg T.
Therefore deg T>=1 and g>=3. A degree-g polynomial with a single distinct
root has sole multiplicity g>=3 and is a proper power, contradicting the
primitive hypothesis.

Hence there are no solutions to the complete primitive system (S),(J),(L),(D),
for any allowed scalar timing, any root multiplicities, and any earlier
moving coefficients. The old surviving restrictions 4rho<5delta, T^2|D,
and high normal degree are all included and need not be used in the proof.

The stronger intermediate conclusion, with no primitivity premise, is that
every solution satisfying the bounded-degree and leading hypotheses forces
G to have one distinct root. A one-root nonprimitive sector is not excluded
by this proof.

## 4. Exactness on the original source

Here P,Q are the literal polynomials in C[x,y], with
J(P,Q)=kappa in C*. The polynomial one-form

    P dQ+kappa*y dx

is closed. It has a polynomial primitive Psi. Explicitly, take

    Psi(x,y)=integral_(0..y) P(x,v) Q_y(x,v) dv
                +integral_(0..x) P(u,0) Q_x(u,0) du,

where both integrals mean coefficientwise polynomial antiderivatives. Then

    Psi_y=P Q_y,          Psi_x=P Q_x+kappa*y.

On the generic fibre P=s, with s constant for source differentiation,

    d(Psi-sQ)=kappa*y dx.                                (10)

This is an identity on the actual fibre. It does not assume properness,
rationality of that fibre, or membership of an auxiliary Kummer packet in
the plane field.

### 4.1 The centering coefficient has zero finite residues

Write P=sum_(j=0)^n a_j(x)y^j, n>0. The finite C(s,x)-algebra

    E=C(s,x)[y]/(P-s)

is separable. Indeed a repeated factor of P-s would divide both its x and
y derivatives, contradicting the nonzero Jacobian. Derivations extend to
this separable algebra and commute with its trace, also if it is a product.
Consequently the rational function

    U=(1/n)*Tr_E(Psi-sQ)

satisfies, by (10) and the sum-of-roots formula,

    U_x=-(kappa/n)*a_(n-1)(x)/a_n(x).                     (11)

A rational derivative has zero residue at every finite x pole. Thus the
ratio a_(n-1)/a_n has zero residue at every finite pole.

In the actual aligned signed-strip front end, a constant polynomial source
translation removes the constant part of this ratio, leaving

    a_n=x^(alpha*p),     a_(n-1)=n*kappa0*x^(alpha*p-1).

Equation (11) therefore proves kappa0=0 directly. It does not require
endpoint common powers or finite-packet regularity. The coefficient formula
and the allowed translation are in
`../signed-weight-resonance-20260910/README.md`, section 2.
The source constant kappa0 is distinct from the nonzero Jacobian kappa.

### 4.2 Collapse of the hatted zero endpoint

Fix M>0 and kappa0 in C. Suppose

    f(x,w)=x^M P(x,(w-kappa0)/x)

lies in C[[x]][w] and has a unit leading coefficient of w-degree n>0.
For a generic s, the polynomial f_s=f-s*x^M has the same degree and
reduction as f. Divide by its leading unit and use the Hensel construction
in section 1 over an algebraic closure of C(s).

For a root cluster specializing to b, let M_b in C(s)^alg[[x]] be the
normalized mean of its w roots, so M_b(0)=b. Substitute
y=(w-kappa0)/x into Psi-sQ and take the normalized trace on this cluster.
It is a Laurent series V_b in C(s)^alg((x)); the substituted expression is
polynomial in w with Laurent coefficients. Equation (10) gives

    (V_b)_x=kappa*(M_b-kappa0)/x.

Its residue is zero, hence b=kappa0. All roots and their full multiplicities
are retained, and therefore

    f(0,w)=lc_w(f)(0)*(w-kappa0)^n.                       (12)

In the literal signed-strip chart

    Delta=beta-alpha>0,     x=z^beta,
    t=z^alpha*y+kappa0*z^(-Delta),     w=z^Delta*t,
    A(z,t)=P(x,y),          n=beta*p,  M=p*Delta,

the monic depressed A gives a monic depressed f, since
beta*M=Delta*n. Assume also that

    Bhat=x^(q*Delta)Q(x,(w-kappa0)/x)

belongs to C[[x]][w] and is monic of degree beta*q. Thus (12) again
forces kappa0=0 and gives

    Ahat(0,w)=w^(beta*p),     Bhat(0,w)=w^(beta*q).        (13)

For Bhat, apply the same argument to the swapped Keller pair, with its
Jacobian sign reversed. No depression of B is needed. If d=gcd(p,q), the
common monic endpoint root is exactly w^(beta*d).

This is uniform in p,q and their gcd. It is an endpoint theorem about the
actual source pair, not a claim that the full polynomials are powers.

## 5. Exact controls

The polynomial-companion and simple-pole hypotheses of section 1 are
essential.

* A=x+x^(-2)w^2, B=x^(-1)w has J=1/x and normalized polynomial
  w^2+x^3. Its two ramified roots have the same specialization. Repeated
  special-fibre roots are allowed.
* A=w^2-1+x, B=w has J=1 and two specialization roots. A regular Jacobian
  does not give the nonzero residue used in the proof.
* A=(w^2-1)/x^2, B=w/x has J=2/x^4 and two specialization roots.
  A higher Jacobian pole cannot replace the simple pole.
* A=x(w^2-1), B=w/[x(w^2-1)] has J=1/x and two normalized specialization
  roots, but B is rational in w. Here B A_w has nonzero residues at w=1
  and w=-1; its antiderivative is not polynomial.

The original-source theorem also requires polynomial Q. The exact pair

    P=x*y^2+c*y,      Q=-1/y,        c != 0

has J=1, but x*P(x,w/x)=w(w+c) has two zero-end roots. Its form
P dQ+y dx=d(xy)+c*dy/y has a logarithmic term, so the polynomial primitive
used in section 4 does not exist.

The genuine automorphism P=x+y^n, Q=y+P^k satisfies (10)-(13) wherever their
chart hypotheses apply. Its zero endpoint is w^n. Its nonregular transverse
finite packet, recorded in `finite-magnus-transverse-packet.md`, remains a
valid control against inferring transverse regularity from these conclusions.

## 6. Verification and scope

Run

    python research/general-pq-carry-20260911/check_logarithmic_root_trace.py

The checker verifies the complete free-jet weighted reconstruction, exact
moving-root periods, polynomial source primitives and the contrasting
controls above. Its behavioral oracles are actual Jacobians, derivatives and
residues; finite counts are not the proof of the universal claims.

The first independent audit passed the trace/Hensel theorem and the
primitive application. Its immutable input was the proof packet with SHA256
`00f60dbf5490f42cf91b2aeecbc67e7f7565b5c865276d00a4a0e7131950a7a1`,
at base `3fd22f7a99cf7bec8a7830c3451c12b955fa82eb` with empty tracked patch.
The controller separately replayed the exact full square/bracket identity.
A separate audit checked the original-source primitive and literal chart
transfer from packet SHA256
`4f9e8e5a84bc629053efbbdd66ddc1b8d427e8c87c1d51abe6e4281fa2e97cc1`
at the same base, together with the direct trace corollary (11).
The Hensel/trace proofs are included here and need no external expansion
theorem. No historical novelty or theorem-prover certification is claimed.

The primitive system is excluded for every scalar timing and every moving
coefficient allowed by its uniform degree bounds. No earlier jet has been
removed, no later square or bracket row has been discarded, and no
zero-coefficient stratum has been saturated away. Sections 1-3 also force
one-root leading data when primitivity is omitted, but do not exclude that
nonprimitive case.

The unrestricted front-end audit, nonprimitive and general p:q production,
and residual-specific transverse regularity remain separate obligations.
The source result fixes kappa0 and the whole zero endpoint. It does not
give the stronger divisibilities of the later resonance coefficients or
plane-field membership of V. Historical primitive timing/factor results
remain valid but supply no premise needed by this proof.
