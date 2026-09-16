# R9-09: exact two-shift radial lift and its ramification obstruction

Status: AUTHOR PROOF, unreviewed, at the explicit radial-sector scope. The full marked completion mission remains OPEN. This continues note 05, not a final checkpoint. Base main: 2eee20e8262c66033c8242ba76061f175d71436d; branch worker/r9-09-alpha1-20260915.

## Working packet

TERMINAL CLAIM: all-label marked completion emptiness. ESTABLISHED HERE: a closed-form all-orders lift of the ENTIRE source, and an all-parameter proof that this lift is never rational for nonzero shifts. FIRST GAP afterward: arbitrary genuine kernel deformations are not proved equivalent to this radial sector. FALSIFIER of the stated theorem: a nonzero source specialization making the radial pair rational despite the computed fractional valuation. FORBIDDEN: formal lift implies polynomial descent; rationality obstruction for one sector implies full emptiness; gauge away a nonradial mode. CHECK: check_06_radial_lift.py; exact direct Laurent Jacobians, not just substitution into the claimed scalar equation.

## 1. Frozen notation and actual face hypotheses

Use note 05's notation and hypotheses:

    B>=3, s=B-2, C=B(B-1)-1=PN, N=K+L,
    PK=Ba-e, PL=Bc-1+e, a+c=B-1,
    m=KQ+a, n=LQ+c, R=BQ+P,
    t=r v^B, u=r^(-Q)v^(-R),
    F0=t^m A(u), G0=t^n D(u),
    deg A=K, deg D=L, A(0),D(0)!=0,
    J(F0,G0)=chi r^s, chi!=0.

Every coefficient of A,D is retained, including zeros; their terminal coefficients are nonzero. The letter D here denotes the G-profile polynomial, not note 05's vector field. K,L>=1, so 0<K,L<N. The sole identities about the face needed below are the displayed expressions and Jacobian. Nothing from an unregistered nonlinear-contraction theorem is consumed.

## 2. Closed-form scalar lift with no scalar-zero stratum

Define the Laurent polynomial

    Z(r,v;sigma,tau)=
      sum_(k,l>=0,k+l<=s)
        s!/[k! l! (s-k-l)!]
        * C/[C-B(k+l)-k]
        * sigma^k tau^l v^k r^(-k-l).                     (1)

All denominators are positive integers, since

    C-B(k+l)-k >= C-(B+1)s=1.                              (2)

Thus (1) is defined on EVERY profile and EVERY shift stratum; in particular tau=0 is not removed. For E=B r partial_r-v partial_v, direct action on each monomial proves

    (E+C)Z=C*(1+(sigma v+tau)/r)^s.                        (3)

Indeed E(r^(-k-l)v^k)=(-B(k+l)-k)r^(-k-l)v^k, which cancels the denominator in (1). This is a finite identity, not a truncated differential equation.

For formal lifting, work in the (sigma,tau)-adic completion of k(r,v)[sigma,tau]. Since Z=1 modulo (sigma,tau), its rational powers have their unique binomial branch with constant term 1. Define

    F_rad=t^m A(u Z^(1/N)),
    G_rad=t^n D(u Z^(1/N)).                                (4)

**Theorem 6.1.** The pair (4) satisfies the COMPLETE identity

    J(F_rad,G_rad)=chi*(r+sigma v+tau)^s                    (5)

to ALL orders. It reduces to the prescribed face at sigma=tau=0 and leaves the top t^m,t^n terms unchanged. It is a formal/algebraic lift, not a polynomial completion.

Proof. Put q=Z^(B/C) and define

    r_tilde=r q, v_tilde=v q^(-1/B).

Then r_tilde v_tilde^B=t, while

    r_tilde^(-Q) v_tilde^(-R)=u q^(P/B)=u Z^(1/N).

So (4) is precisely (F0,G0) composed with this formal coordinate change. Direct differentiation gives

    J(r_tilde,v_tilde)
      =q^(1-1/B)*(1+r q_r/q-v q_v/(Bq)).

The chain rule and J(F0,G0)=chi r^s yield

    J(F_rad,G_rad)/(chi r^s)
      =q^(s+1-1/B)*(1+(E q)/(Bq))
      =Z+(E Z)/C,

because s+1-1/B=C/B. Equation (3) proves (5). These operations take place in a complete characteristic-zero formal ring with r,v invertible, so every rational power and derivative is defined. No convergence or polynomiality inference is made. QED.

The first sigma,tau coefficients of (4) are exactly the independent bounded lifts of note 05. This is also checked by direct expansion.

## 3. Uniform nonrationality, for every nonzero shift specialization

Now fix constants (sigma,tau)!=(0,0) in a characteristic-zero field. View Z as an element of k(v)(r), with the r-adic valuation normalized by val(r)=1. The coefficient of r^(-s) in Z is the polynomial

    T_s(v)=sum_(k=0)^s binom(s,k)
                    C/[C-Bs-k] sigma^k tau^(s-k) v^k.

It cannot vanish identically. If sigma!=0, its leading coefficient is C sigma^s, because C-(B+1)s=1. If sigma=0 and tau!=0, its constant is C/(B-1)*tau^s. Therefore

    val_r Z=-s.                                           (6)

Moreover C=s^2+3s+1, hence gcd(C,s)=1. Since N divides C,

    gcd(N,s)=1.                                           (7)

Let H be ANY algebraic branch satisfying H^N=Z. In an extension of the r-adic valuation,

    val_r H=-s/N.

The j-th term of F_rad has valuation

    m-Qj-sj/N.

These valuations strictly decrease with j. Since x_K!=0, the UNIQUE smallest valuation is at j=K; there is no possible cancellation by a missing middle coefficient or a special actual root. Likewise for G at j=L. Consequently

    val_r F_rad=a-sK/N=((B-1)a+s e)/C,
    val_r G_rad=c-sL/N=((B-1)c+s(1-e))/C.                  (8)

Both numbers lie strictly between 0 and 1: their numerators are positive and their sum is C. In particular neither is an integer.

**Theorem 6.2.** For every actual label/profile and every nonzero shift pair, neither F_rad nor G_rad belongs to k(r,v). In particular neither is a polynomial completion. This holds for EVERY algebraic branch of H and for both e strata.

Proof. Every nonzero rational function in k(v)(r) has integer r-adic valuation, contrary to (8). QED.

Equivalently, (6)-(7) imply that X^N-Z has degree N over k(v)(r): the fractional valuation of a root has denominator N, forcing ramification index at least N, while its defining polynomial has degree N. But the elementary fractional-valuation proof above already excludes rationality of the individual coordinates without importing an irreducibility theorem.

No scalar multiplier has been assumed generic. The complete zero stratum of the pole coefficient T_s(v), as a polynomial in v, is exactly sigma=tau=0. At that stratum Z=1 and the original polynomial face is recovered.

## 4. What the obstruction survives, and what it does not

The exact polynomial target gauges of note 02 cannot remove this obstruction. More generally, if a polynomial target automorphism sent (F_rad,G_rad) to a rational pair, applying its polynomial inverse would make the original pair rational, contradicting Theorem 6.2. Thus the entire polynomial-target-gauge orbit of the radial lift is excluded.

However an arbitrary genuine homological kernel deformation is NOT proved to arise from such a target automorphism or to preserve t=r v^B. Its nonlinear integration could alter the fractional ramification character. It is forbidden to set those modes to zero or use (8) as the valuation of an arbitrary completion. No universal source-radical or marked-descent theorem is asserted.

The new global invariant for this sector is the r-adic ramification class -s/N in Q/Z, not the raw late-row coefficient from note 03. Its nontriviality is independent of Q and all middle profile zeros. A full theorem would require a proof that admissible kernel-deformed polynomial completions cannot cancel or transfer this class; that invariance is presently an explicit missing implication.

## Checks and controls

check_06_radial_lift.py reports 1526 exact assertions. It checks (3) with symbolic sigma,tau for B=3,...,12; independently reconstructs BOTH exact B=3,Q=2 rational profiles; differentiates their Laurent expansions through source order 4 in pure-sigma, pure-tau and mixed-source strata; checks agreement with note 05 at first order; and checks gcd(N,s)=1 across all divisors of C for B=3,...,300. These are finite regressions of the printed proof, not evidence of full completion emptiness.

The construction intentionally lives in an algebraic/formal extension and then FAILS rationality: it therefore respects the completion-control warning that formal or Laurent solvability is not descent. No v-prefix is accepted. All coefficients and both endpoint strata are retained. The theorem needs an actual nonzero monomial face Jacobian; it does not apply its conclusion to Jacobian-zero compositions, constant-Jacobian automorphisms or the Abhyankar C,D pair.

## First gap and continued work

Theorems 6.1 and 6.2 are complete author proofs at the stated scope. Full mission gap: control the complete inhomogeneous lifting cokernel and the effect of every genuine kernel variable on ramification/descent. The next step is an exact polynomial-primitive cokernel presentation, with a Q-independent bound on each block's size and with all nonlinear forcing retained.