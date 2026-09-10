# Positive-weight pole removal and reciprocal-slope degree reduction

10 September 2026. Author derivation, independent review pending; no novelty or general JC2 proof claimed. The earlier gcd-two-reduction.md is unchanged. Inputs: the finite-tail adapter and its extremal polynomial B_∞=A^(n/g), with g=gcd(n,m), A(0)=1, deg A<=g, A'(0)=0, and A∈C[t^v] for extremal slope δ=u/v in lowest terms. Here m>n>1, deg_y p_j<=j, and all Magnus parameters are retained. The adapter supplies an actual polynomial Keller pair. The following proofs use only that pair, weighted homogeneous algebra, and explicit source automorphisms.

## 1. Rational slice for arbitrary positive weights

Let wt(x)=u, wt(y)=v be coprime positive integers, e=u+v. Suppose a polynomial Keller pair has positive weighted leading forms

 P_D=aH^p,          Q_M=bH^q,

where H is a nonconstant primitive weighted-homogeneous polynomial, d=wt(H)>0, D=pd, M=qd, and primitive means that the gcd of its irreducible-factor multiplicities is one. Scalar target rescaling absorbs a,b and changes the nonzero bracket constant to c0.

If a nonzero rational weighted-homogeneous R of weight r satisfies [R,H]=0, weighted Euler gives d(dR)=rR dlog H. Thus R^d/H^r is constant. Valuations at the irreducible factors of primitive H imply d|r, and unique factorization then gives R=cH^(r/d). This argument includes r=0 and negative r.

In the ring of formal descending rational homogeneous series, define

 T=H(1+(Q−H^q)/H^q)^(1/q).

It satisfies T^q=Q and [T,Q]=0. Starting from P, whenever the current remainder R has leading weight r>e−M, the leading part of [R,Q]=c0 has positive weight and must vanish. The centralizer result identifies R_r=cH^k; subtract cT^k. Each subtraction preserves [R,Q]=c0 and strictly decreases the integer leading weight. All resonant centralizer powers are retained. After finitely many steps the remainder has weight exactly e−M: it cannot be zero or have smaller weight because its bracket with Q is the nonzero constant c0. Therefore

 [R_(e−M),H^q]=c0.

Set S=R_(e−M)H^q. It is rational weighted homogeneous of weight e and satisfies

 [S,H]=λH,                    λ=c0/q≠0.                       (1)

Fractional powers here are formal algebra used to obtain (1); they are not polynomial coordinate changes.

## 2. Weighted Euler removes every possible pole

For E=ux∂x+vy∂y, EH=dH and ES=eS. Combining these with (1) gives the exact differential identity

 d·dS−eS·dlog H = λ(vy dx−ux dy).                             (2)

Indeed its dx coefficient follows from dH S_x−eS H_x=vy[S,H], and its dy coefficient from dH S_y−eS H_y=−ux[S,H], after division by H.

Suppose an irreducible polynomial h occurs as a pole of S, with ord_h S=k<0; let ord_h H=r>=0. Localize at the prime (h), write S=h^k a and H=h^r b with a,b units. On the left of (2), the term of least h-adic order is

 (dk−er)a h^(k−1) dh.

Its coefficient is nonzero because d,e>0, k<0 and r>=0. At least one partial derivative of the irreducible h is nonzero modulo h in characteristic zero, so this leading differential term cannot be canceled by the remaining terms, which have order at least k. It contradicts the polynomial right side of (2). Hence S has no poles and is a polynomial of weighted degree u+v. This covers coordinate-axis primes as well as every other prime.

