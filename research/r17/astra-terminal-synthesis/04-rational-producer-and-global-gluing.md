# Complete rational-mate classification and a non-diagonal original-source polar vector

17 September 2026. AUTHOR-PROOF; independent review pending. This continues the actual original-fibre calculation of note 02 rather than replacing it by a local different test. It is a sector theorem, not unrestricted JC2.

## 1. Rational classification

**Theorem R.** Let d>=2 and f in C[x] be nonconstant. The polynomial

    P=x+f(x)y^d

has a rational mate Q in C(x,y) with J(P,Q)=kappa!=0 if and only if

    f=c*(x-a)^(kd+1), c!=0, a in C, k>=1 integer.     (R1)

The degrees and coefficients are arbitrary within this statement.

**Necessity.** Note 02, sections 1-3, works for every rational mate: its character-one projection is y*q(x,p), where p=P, q belongs to C(p)[x], q vanishes at every root of f, and

    d*f*(p-x)*q_x-[f+(p-x)*f']*q=-kappa*f,
    d*deg_x(q)=M-1, M=deg(f).                        (R2)

In particular M=1 mod d and M>=d+1. Expand the finitely many rational-p coefficients of q at p=infinity. If N is their greatest Laurent exponent, write

    q=p^N*b(x)+lower powers of p, b in C[x], b!=0.

Each root of f is a zero of b. If N>=0, the coefficient of p^(N+1) in (R2) gives d*f*b'-f'*b=0, so b^d is a nonzero scalar multiple of f and d divides M, contradicting M=1 mod d. If N<=-2, every term on the left has strictly negative p-degree, while the right is a nonzero constant in p. Consequently N=-1, and the coefficient of p^0 gives

    d*f*b'-f'*b=-kappa*f.                            (R3)

Let K=deg(b). The zeros just noted give K>=1. If K>1, the leading x coefficient in (R3) forces d*K=M, again impossible. Hence b is linear. Since b vanishes at every root of f, f has only one distinct root a, proving (R1). This argument neither assumes square-free f nor discards a repeated-root stratum.

## 2. Exact rational producer, with every index retained

Conversely suppose (R1), and put

    z=x-a,
    t=z^k*y,
    p-a=z*(1+c*t^d),
    I(t)=sum_(j=0)^(k-1) binom(k-1,j)*c^j*t^(dj+1)/(dj+1).

Define the explicit rational function

    Q0=kappa*I(t)/(P-a)^k.                           (R4)

Since dy=z^(-k)dt-k*z^(-k-1)t dz, one has

    dx wedge dy=z^(-k) dz wedge dt,
    dp wedge dt=(1+c*t^d) dz wedge dt,
    I'(t)=(1+c*t^d)^(k-1).

Substituting (R4) gives dp wedge dQ0=kappa dx wedge dy, hence J(P,Q0)=kappa exactly. These are rational identities in the original field, so verification on the dense set where denominators are nonzero proves the identity everywhere it is defined. No polynomiality of Q0 is asserted.

For k=1 this specializes to Q0=kappa*y/(1+c*z^d*y^d), the sharp control in note 02. For k>1 the producer includes multiple finite missing ramification points on the actual generic fibre.

## 3. All rational mates differ only by a function of P

The original geometric generic fibre remains integral: over an algebraic closure of C(p), the relation y^d=(p-x)/f(x) is still Eisenstein at x=p. Thus C(p) is relatively algebraically closed in the original field. A rational constant of the nonzero fibre derivation is algebraic over C(p), since otherwise that derivation would vanish on a transcendence basis and hence on the separable function field. It therefore lies in C(p).

Consequently every rational mate is Q0+h(P), with h in C(p). This observation is used below only to test whether any rational correction can remove all original affine poles simultaneously.

## 4. Explicit original-source polar obstruction: no correction works

Let tau_1,...,tau_d be the distinct nonzero roots of 1+c*t^d. The actual special fibre P=a has d+1 distinct irreducible components:

    z=0, and z^k*y=tau_i (1<=i<=d).

At z=0, Q0 is regular: cancel z^k in (R4), obtaining

    Q0=kappa*y *
       [sum_(j=0)^(k-1) binom(k-1,j)*c^j*z^(kdj)*y^(dj)/(dj+1)]
       /(1+c*z^(kd)*y^d)^k.

Its value on z=0 is kappa*y. Thus its coefficient of (P-a)^(-k) on this component is zero.

At the component t=tau_i, P-a is a local parameter at its generic point. The coefficient of (P-a)^(-k) in Q0 is

    kappa*I(tau_i)=kappa*B_(d,k)*tau_i,
    B_(d,k)=sum_(j=0)^(k-1) (-1)^j binom(k-1,j)/(dj+1)
            =d^(k-1)*(k-1)! / product_(j=1)^(k-1)(dj+1) !=0.   (R5)

The empty product for k=1 is one. For an algebraic proof of the identity, integrate the polynomial (1-s^d)^(k-1) coefficientwise from 0 to 1 and use integration by parts; it yields B_(d,k)=d(k-1)B_(d,k-1)/(d(k-1)+1), with B_(d,1)=1.

Therefore the componentwise polar coefficient vector is exactly

    (0, kappa*B_(d,k)*tau_1, ..., kappa*B_(d,k)*tau_d).          (R6)

It is not diagonal. Adding h(P) adds the same Laurent coefficient on every component. A higher pole of h would already create a pole on z=0, and an order-k correction cannot cancel (R6). Thus no rational mate can become polynomial by a common fibre-constant correction.

This is a global ORIGINAL-SOURCE obstruction. It does not infer a differential principal part from the inverse different, the implication falsified by D1. The zero and nonzero coefficients occur on distinct actual affine components of one fibre, and no sum of residues has replaced them.

## 5. Precise finite-end information, not an FE theorem for arbitrary P

In the original generic fibre,

    z=(p-a)/(1+c*t^d),
    y=t*(1+c*t^d)^k/(p-a)^k,
    dQ0=kappa*(1+c*t^d)^(k-1)dt/(p-a)^k.

The finite missing points t=tau_i have ramification index k for Q0; infinity is its pole. When k>=2 these are genuine finite ramified ends. Their polynomial-mate failure is the explicit non-diagonal vector (R6), not the existence of the ramification by itself. When k=1, there is still the polar obstruction even though these finite missing ends are unramified.

There is no argument here that arbitrary primitive mixed RNS supports reduce to (R1) or to the one-block scalar connection. In particular the arbitrary-rank multi-row transfer remains unproved.

## 6. Computation contract, recorded before the new experiment

Hypothesis: Theorem R's proposed classification and the producer/polar formulas hold at every d,k, and the previous local necessary condition M=1 mod d is insufficient when f has multiple distinct roots.
Expected checks: exact original-plane Jacobians of (R4) equal kappa; I' and the all-index identity (R5) hold; the scalar connection has a solution in C(p)[x] of degree (M-1)/d for one-root f of the specified exponent and none for the declared two-root controls, even when they satisfy the degree congruence. Either a surviving two-root solution or a failed producer/polar identity falsifies the corresponding step. The degree bound used to exhaust the scalar connection is proved in note 02; finite coefficient tests alone do not establish the all-f classification.

The checker is extended below this commit and the executed evidence is recorded in verification.json. No independent review, whole-repository gate, or terminal promotion is claimed.
