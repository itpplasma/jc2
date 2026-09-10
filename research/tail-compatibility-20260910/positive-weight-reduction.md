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

## 3. Non-unit-numerator slopes are impossible

In the extremal-slope setting wt(x)=u, wt(y)=v and δ=u/v<=1. The leading forms are powers of a common primitive weighted-homogeneous H, obtained by extracting the gcd of all factor multiplicities from the common-power leading forms. Its support contains a pure x power and at least one monomial involving y: B_∞ is nonconstant. Thus H is not a monomial.

If u,v>1, the only nonnegative integer solution of ui+vj=u+v is i=j=1. To see this, coprimality gives i=1+vt, j=1−ut for integer t, and nonnegativity forces t=0. The polynomial S from Section 2 is therefore sxy. Equation (1) says H is an eigenvector of [xy,·]=y∂y−x∂x with nonzero eigenvalue. On a fixed weighted-degree space its monomials have distinct eigenvalues j−i: the two equations ui+vj=d and j−i=constant have at most one solution. Consequently H must be a single monomial, a contradiction.

Thus every extremal slope with numerator u>=2 is excluded. Since δ<=1 and is reduced, these are precisely the slopes with u,v>1. This conclusion concerns the actual Keller pair, not just leading-powered-row proportionality.

## 4. Reciprocal slopes admit explicit simultaneous polynomial degree reduction

Let δ=1/v with v>=2. From the degree adapter, A∈C[t^v], A(0)=1, and 1<=deg A<=g. Factor over C as

 A(t)=∏_(j=1)^s (1+c_j t^v)^(e_j),

where the c_j are distinct nonzero constants and e_j>=1. Put E0=Σe_j, so vE0<=g. The weighted top forms, for wt(x)=1 and wt(y)=v, are

 P_[n]=x^(n−vE0 n/g) ∏_(j=1)^s (x^v+c_j y)^(e_j n/g),
 Q_[m]=x^(m−vE0 m/g) ∏_(j=1)^s (x^v+c_j y)^(e_j m/g).         (3)

The exponents are nonnegative integers because g divides n,m. The formulas follow by homogenizing B_∞=A^(n/g) and its m/n power. All lower Magnus parameters have smaller weighted degree and do not change (3).

Choose c_1 and apply the polynomial source automorphism

 φ(x)=x,                 φ(y)=(z−x^v)/c_1,

with polynomial inverse z=x^v+c_1 y. Its Jacobian is 1/c_1. The selected factor becomes z; every other factor becomes (1−c_j/c_1)x^v+(c_j/c_1)z and has ordinary total degree v. Therefore the transformed top form has degree at most

 n−(v−1)e_1 n/g < n

for P, and at most m−(v−1)e_1 m/g<m for Q. Every lower weighted monomial x^i y^j has i+vj<=n−1 (respectively <=m−1), and its substituted total degree is at most i+vj. Hence

 deg φ(P)<=n−1,           deg φ(Q)<=m−1.                     (4)

The bracket remains a nonzero constant, scaled by 1/c_1, and invertibility or noninvertibility is transported by the displayed polynomial inverse source map. This is a genuine degree descent for all g and reciprocal slopes, not merely for g=2.

An all-degree positive control distinguishes reduction from exclusion. For v,k>=2, put H=x^v+y and F=(H,H^k+x). Its bracket is −1, and its polynomial inverse is x=Q−P^k, y=P−(Q−P^k)^v. The source substitution y=z−x^v sends it to (z,z^k+x), lowering the degree pair (v,vk) to (1,k). This is a genuine automorphism and illustrates the same operation; its divisible degrees are not claimed to satisfy the nondividing-degree counterexample stratum.

## 5. What remains at δ=1

The only extremal slope not excluded or reduced above is δ=1. Sections 1–2 then produce an ordinary homogeneous quadratic S with [S,H]=λH, λ≠0. Its Hamiltonian derivation is a trace-zero linear vector field. A nilpotent such field has only zero eigenvalues on every fixed homogeneous-degree space, so it cannot have H as a nonzero-eigenvalue eigenvector. Consequently it has two distinct eigen-linear-forms L_1,L_2, and homogeneity forces

 H=c L_1^a L_2^b,              a,b>=0, a≠b.

If one exponent is zero, primitiveness forces the other to be one. In the depressed extremal normal form the common leading root has a pure x-leading monomial and zero x^(g−1)y coefficient. A single repeated linear form would therefore be x up to scale, making B_∞ constant, contrary to the definition of δ. Thus the surviving branch has a,b>0, a≠b and gcd(a,b)=1, so primitive degree a+b>=3. The two factors occur with unequal multiplicities in the leading pair; the overall common root may still be a proper power of this primitive H.

No contradiction or polynomial reduction has been established for this δ=1, unbalanced-two-line branch. Nor has an induction preserving g been assumed: the explicit descent (4) may change the gcd of component degrees. The proved implication is that a globally minimal polynomial Keller counterexample cannot occur on an excluded positive-weight branch or a reciprocal-slope branch, leaving the stated ordinary-degree leading geometry as a necessary condition.
