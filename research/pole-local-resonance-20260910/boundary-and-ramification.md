# One-sided boundary alignment for all powers and the exact ramified adapter

10 September 2026. AUTHOR PROOF, independent review pending. This extends a repository argument and closes a normalization-coverage obligation; it does not prove unrestricted JC2. No historical novelty claim. Input main: e08e5e439ae4824d80506a1589e10c4dda49992e.

## 1. Boundary theorem without coprime component powers

Assume a,b,p,q are positive integers, gcd(a,b)=1, a!=b, and a polynomial pair has [P,Q]=c in C*, ordinary top forms (x^a y^b)^p,(x^a y^b)^q, and the rectangular supports supplied by the existing outer-face theorem. Do NOT assume gcd(p,q)=1.

If b>1, a source translation in x makes

 [y^(bp)]P=x^(ap),             [y^(bq)]Q=x^(aq).             (1)

The symmetric statement holds when a>1. Consequently, if both a,b>1, both boundary rows can be aligned for arbitrary p,q. When one multiplicity is one, only the side with nonintegral degree ratio is asserted. The existing integer-slope control is not contradicted.

Proof. Write U=[y^(bp)]P, V=[y^(bq)]Q, and d=gcd(p,q). The highest Jacobian row gives qU'V-pUV'=0. Monicity and factorization give

 U=h0^(p/d),  V=h0^(q/d),  deg(h0)=ad.

Let r be the gcd of bd and all root multiplicities of h0. Since r divides both ad and bd, coprimality of a,b gives r|d. Put s=d/r, h0=f^r, beta=bs. Then deg(f)=as and

 H=f(x)y^beta,  U y^(bp)=H^(p/s),  V y^(bq)=H^(q/s).

The gcd of beta and all root multiplicities of f is one. Thus H is primitive in the precise sense needed by the rational homogeneous centralizer. Indeed, for R=g(x)y^j with [R,H]=0, the equation beta g'f-jgf'=0 gives g^beta/f^j in C*. Valuations at every root of f imply beta|j; hence R is a constant multiple of H^(j/beta). This includes negative j and does not enlarge the constants to C(x).

Take T=H(1+(Q-H^(q/s))/H^(q/s))^(s/q) in C(x)((y^-1)). It has leading term H and T^(q/s)=Q. Subtract the leading centralizer multiple of an integer power of T from P while the remainder has y-degree greater than 1-bq. Each subtraction preserves [P,Q]=c and lowers an integer degree. A remainder of degree below 1-bq could not produce the nonzero constant bracket. At degree 1-bq, multiplying its leading term by H^(q/s) gives S=A(x)y and

 beta A' - A f'/f = c/(q/s) = lambda != 0.                   (2)

At a finite pole of A of order k<0, with f of multiplicity e>=0, the leading coefficient on the left is multiplied by beta*k-e, which is nonzero. Hence A is polynomial. If ell=deg A>1, its leading term at infinity can cancel only when beta*ell=deg f, equivalently b*ell=a. For b>1 this is impossible. A constant cannot give the nonzero constant right side, so A is linear. Every root of f must be a root of A; otherwise A f'/f has a pole. Hence f has exactly one distinct root. Primitivity then forces gcd(as,bs)=s=1. It follows that f=(x-x0)^a and U=(x-x0)^(ap), V=(x-x0)^(aq), proving (1).

The symmetric translations are compatible: translation in one source variable preserves the highest coefficient in that variable as a polynomial in the other. For an integer-slope side the cancellation b*ell=a can occur, so the old example h0=(x-1)(x+1)^3, beta=2, A=x^2-1, with beta A'-A h0'/h0=2, remains a valid control. It has primitive ordinary multiplicities (a,b)=(2,1), exactly the omitted side.

This is a pointwise theorem on actual complex Keller pairs, using the existing rectangle theorem. It does not assert an ordinary coefficient-ideal certificate or that the interior remainders are Keller pairs.

## 2. One genus-zero ramified chart covers the two-line sector

Exchange the source variables if necessary, retaining the resulting sign in c. Write alpha=min(a,b), beta=max(a,b). Then 0<alpha<beta, gcd(alpha,beta)=1, and beta>=2. Section 1 supplies a source translation for which, with n=beta*p and m=beta*q,

 [y^n]P=x^(alpha*p),           [y^m]Q=x^(alpha*q).            (3)

This holds for every gcd(p,q), not only one. We may exchange the target components so that q>=p; c tracks the sign.

Set x=z^beta, h=z^alpha and

 k(z)=[y^(n-1)]P(z^beta,y)/(n h^(n-1)),  t=h y+k.

Define A(z,t)=P(z^beta,(t-k)/h), B(z,t)=Q(z^beta,(t-k)/h). Then

 A=t^n+sum_(j=2)^n u_j(z)t^(n-j),

and B is monic of t-degree m. All k,u_j and coefficients of B are Laurent polynomials in z. No general algebraic coefficient curve, choice of an unrecorded root, or rational h assumption is needed for this chart.

The FULL chain rule is

 [A,B]_(z,t)=c*beta*z^(beta-alpha-1).                         (4)

Indeed [P(z^beta,y),Q(z^beta,y)]_(z,y)=c*beta*z^(beta-1), while the substitution t=h y+k multiplies [A,B]_(z,t) by h. Dropping either factor would change the scalar equation.

The deck transformations z -> zeta*z, zeta^beta=1, give

 k(zeta*z)=zeta^alpha k(z),
 u_j(zeta*z)=zeta^(alpha*j)u_j(z),
 A(zeta*z,zeta^alpha*t)=A(z,t), B(zeta*z,zeta^alpha*t)=B(z,t). (5)

These are necessary descent constraints, not optional simplifications.

## 3. All Magnus constants, with forced character selection

Let C=A^(1/n)=t+O(t^-1). Repeated leading-term subtraction from B gives

 B=sum_(i=0)^(m+n-2) nu_i C^(m-i)+F,
 nu_i in C, nu_0=1, deg_t F<=1-n.                           (6)

For a remainder a_j(z)t^j with j>1-n, the coefficient of t^(n+j-1) in its bracket with A is -n a_j'(z). Equation (4) has t-degree zero, so a_j is constant. This proves the constant-field assertion directly on the ramified chart.

Uniqueness of the monic root gives C(zeta*z,zeta^alpha*t)=zeta^alpha C(z,t). Comparing distinct leading t-degrees in (6) therefore forces

 nu_i=0 unless beta divides i.                              (7)

This is derived from actual polynomial descent, NOT an arbitrary specialization of the lower Magnus parameters. Every surviving constant must be retained. In the original coefficient field, put R=P^(1/p), with leading term x^alpha y^beta. Then (6) is equivalently built from

 S=sum_(ell=1-p)^q lambda_ell R^ell, lambda_ell in C,
 lambda_q=1, Q=S_+.                                         (8)

All roots in (8) are formal binomial roots with the stated leading monomial, so their coefficients lie in C[x,x^-1]. Negative ell remain part of the tail constraints. No source or target polynomial shear by R is claimed.

## 4. The scalar row and its complete pole-coefficient recurrence

Let T_j=[t^-j]sum nu_i C^(m-i). Polynomiality gives T_1=...=T_(n-2)=0. Since F_(1-n)=-T_(n-1), (4) gives

 n dT_(n-1)/dz=c*beta*z^(beta-alpha-1).

Hence

 T_(n-1)=c/[p*(beta-alpha)] z^(beta-alpha).                   (9)

The possible integration constant is zero: this coefficient has nontrivial deck character zeta^(-alpha). In particular, in this orientation the scalar tail is REGULAR and vanishes at zero. An argument assuming it must have a pole would have the wrong sign or orientation.

Let tau_k=[y^-k]S in (8), and write P=sum_(j=0)^n f_j(x)y^(n-j), f_0=x^(alpha*p). The first prescribed tail is

 tau_1=...=tau_(n-2)=0,
 tau_(n-1)=c/[p*(beta-alpha)] x^(1-alpha*p).                  (10)

One can obtain (10) from (9) by multiplying by h^(1-n), or directly from

 n x^(alpha*p) tau'_(n-1)
 +alpha*p*(n-1)x^(alpha*p-1)tau_(n-1)=c.

The homogeneous solution has exponent -alpha*p+alpha/beta and is not rational in x; thus it contributes no hidden integration parameter.

For every k>=n-1, with tau_l=0 when l<n-1, the full equation [P,Q]=c gives

 n x^(alpha*p) tau'_k + k*alpha*p*x^(alpha*p-1)tau_k
 = c delta_(k,n-1)
   -sum_(j=1)^n ((n-j)f_j tau'_(k-j)+(k-j)f'_j tau_(k-j)).    (11)

No mixed lower row is dropped. With f_(j,ell)=[x^ell]f_j and tau_(k,v)=[x^v]tau_k, this is exactly

 p*(beta*v+alpha*k)*tau_(k,v)
 = c delta_(k,n-1)delta_(v,1-alpha*p)
 -sum_(j=1)^n sum_(ell>=0)
   ((n-j)*(v+alpha*p-ell)+(k-j)*ell)
   *f_(j,ell)*tau_(k-j,v+alpha*p-ell).                        (12)

The sums are finite. Resonance occurs only for beta|k and v=-alpha*k/beta. At resonance retain the compatibility equation and the undetermined coefficient. Away from it, division is only by a fixed nonzero rational number. The first scalar row has multiplier p*(beta-alpha), which is NONZERO: the scalar forcing is accommodated, not killed, at that step.

Equations (8), polynomial support, and the original Jacobian equations must remain together. The differential recurrence alone does not prove that its tails originate from a polynomial Q or terminate appropriately.

## 5. Exact remaining regularity implication

Let g=gcd(n,m)=beta*gcd(p,q). The existing relative-finiteness theorem, in noncoprime-resonance-algebra.md, applies to (6) with constant rows A(k)=P(z^beta,0), B(k)=Q(z^beta,0). Its base parameters are k,d_2,...,d_(g-1), where the d_j are coefficients of (A^(g/n))_+.

If all those parameters were regular at z=0, relative finiteness and normality of C[z]_(z) would make all normalization coefficients regular there. Substituting t=z^alpha*y+k(z) would then make P(0,y) and Q(0,y) constant in y. Thus P_y(0,y)=Q_y(0,y)=0, contradicting [P,Q]=c!=0. This proves the regularity-to-contradiction suffix even in the ramified case; it does not improperly treat c*beta*z^(beta-1) as a unit.

What is NOT proved is that the full support, deck characters, and coupled equations force those resonance parameters to be regular. The new coverage theorem removes the separate arbitrary-powers normalization obstruction, but this all-degree producer remains open. In particular, finiteness over the resonance parameters is still not finiteness over the coefficient base.

## Provenance and scope

The starting zero-weight slice proof is research/two-line-compatibility-20260910/zero-weight-boundary.md; this note explicitly redoes its primitive extraction without gcd(p,q)=1. It uses the previously established rectangle theorem, not a new proof of it. The approximate-root method is the one in Guccione--Guccione--Valqui, A system of polynomial equations related to the Jacobian Conjecture, arXiv:1406.0886v3, Section 1, https://arxiv.org/html/1406.0886v3. The chain rules, character selection, and recurrence above are derived here. No external code or proof prose was copied. Neither novelty, independent review, formal verification, nor unrestricted JC2 is claimed.
