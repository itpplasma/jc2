# R12-07.4: exhaustive finite descent for the low-weight target group

Status: AUTHOR PROOF; independent mathematical review pending.
Checker: `check_key_newton_descent.py`.
This strengthens the translation-only result in note 02. It does NOT close
universal A-DESC: the exact remaining degree set is stated in section 6.

## 1. The genuinely dynamic legal group

Keep the full polynomial Keller pair, prepared top data and terminal chart of
note 02. In particular 1<m<n are coprime, p=mU, q=nU, c=H/D>0.
Put N=floor(n/m). Coprimality and m>1 give N*m<n.
For a in C and h in C[T] of degree at most N, set

    P'=P-a,             Q'=Q+h(P).                       (1)

This is an ACTUAL polynomial target automorphism. Its inverse on target
coordinates (r,s) is (r+a,s-h(r+a)); its Jacobian is 1. These maps form a
group: composing two replaces h(T) by h(T)+h_new(T-a), and adds their
translation parameters. There is no formal replacement of the source ring.

The support of h(P) lies inside the Q rectangle because N*m<n. Its strict
successor bound is at most N*m*(V0-U)<n*(V0-U). Thus the prepared rectangles,
unique top monomials and strict-successor bounds remain. In the terminal
chart F'=F-a, G'=G+h(F); maxdeg_t h(F)<=N*m*D<nD, so both original positive
leading degrees and coefficients remain. The FULL equation J(P',Q')=kappa
holds identically, not only on a selected face or row.

## 2. Exact key and marked-form transport

Direct differentiation, without using a polynomial inverse of the Keller
pair, gives

    K'=K-ma*Q_x/(c*kappa)
          +[m(P-a)h'(P)-n*h(P)]*P_x/(c*kappa).           (2)

The corresponding Euler field is reconstructed from the NEW P',Q'. It is
not kept fixed. For every k<=N, the additional polynomial P^k P_x satisfies

    maxdeg_t (P^k P_x)(X,Y)
       <= (k*m+m)*D-R = (k*m-n)*D-H < -H.               (3)

The Q_x term has degree at most -mD-H as before. Thus the strict terminal
key order is preserved by the whole group (1), including its compositions.
No polynomiality is inferred from a formal limit; every step is finite.

Let H_h in C[T] be any polynomial antiderivative of h. For the weighted
one-form omega=nQ dP-mP dQ, the COMPLETE change is

    omega'-omega = d[ma Q+(m+n)H_h(P)-m(P-a)h(P)].        (4)

The derivative of the bracket is ma dQ+[nh-m(P-a)h']dP, which is the
change obtained directly from (1). This supplies the exact polynomial
boundary primitive. As in note 02, additional numerically fixed U1 labels
must be transported from this formula and the complete raw coefficients;
we do not assert that they stay numerically unchanged. The theorem is at the
full original polynomial plus displayed terminal-chart interface.

## 3. The entire key orbit is a finite affine space

For fixed a define an operator on C[T]_{<=N} by

    L_a(h)=m(T-a)h'-n h.

(The notation means polynomials of degree at most N.) On T^k it has leading
coefficient m*k-n, which is nonzero for every 0<=k<=N. It is triangular,
with lower term -ma*k*T^(k-1), and is therefore invertible. Explicitly, for
r(T)=sum r_k T^k and h(T)=sum h_k T^k, solve DOWNWARD:

    h_N=r_N/(m*N-n),
    h_k=[r_k+ma(k+1)h_(k+1)]/(m*k-n), k=N-1,...,0.       (5)

Every denominator is a nonzero scalar. Thus (2), for all choices a,h, gives
EXACTLY the affine space

    K + C*Q_x + sum_(k=0)^N C*(P^k P_x).                 (6)

For any prescribed coefficient of Q_x choose a accordingly, then use (5)
to realize the desired remaining coefficients. This proves BOTH containments
in (6), not only an upper bound on the orbit. The vector-space description
is a statement about this legal group of target automorphisms, not an
illicit C(P)-span of source coefficients.

The displayed basis has pairwise DISTINCT x degrees

    q-1,        (k+1)*p-1 for 0<=k<=N.                   (7)

Equality between q-1 and a second degree would imply n=(k+1)m, impossible.
Consequently no nonzero linear combination of these directions can cancel
its highest-degree basis term by another direction. This finite-dimensional
fact is exact over C, retaining the whole coefficient polynomial in y.

## 4. Leading rigidity produces every possible pivot automatically

Let d=deg_x K>=1 and use the general leading-key relation

    [x^p]P=a0 Rx^m, [x^q]Q=b0 Rx^n,
    Rx^(d+1)=gamma*k_d^U,  gamma*a0*b0!=0.                (8)

If d=q-1, unique factorization gives k_d=eta Rx^n; the target translation
P'=P-a of note 02, with a=c*kappa*eta/(m*q*b0), cancels it exactly.

If d=(k+1)p-1 for 0<=k<=N, (8) gives k_d=eta Rx^((k+1)m).
The leading coefficient of P^k P_x is p*a0^(k+1)*Rx^((k+1)m).
Choose the single low-weight shear

    P'=P, Q'=Q+b P^k,
    b=c*kappa*eta/[(n-m*k)*p*a0^(k+1)].                 (9)

Formula (2) with a=0 shows that its degree-d contribution to K is -k_d*x^d,
so the new key has STRICTLY smaller x degree. Its denominator is nonzero.
For k=0 this is a target translation of Q; k>=1 gives genuinely new pivots
not present in the translation-only theorem. No pure-right-edge assumption
is required: repeated roots and the exceptional non-pure sector are included.

Conversely, if d does not occur in (7), no element of group (1) lowers it.
Proof: in a hypothetical lowering combination from (6), every direction
of degree greater than d must have coefficient zero, starting with the
largest and descending, since degrees are distinct. The remaining directions
all have degree less than d, so they cannot change k_d. This is a contradiction.
At a pivot degree, the same comparison shows that a scalar leading ratio is
necessary; (8) supplies it. This proves an exact NECESSARY AND SUFFICIENT
lowering criterion at the stated terminal interface.

## 5. Monotonicity, finite termination, and the base contradiction

Recompute the new pair, K and V after each step. Equations (1)-(4) preserve
the polynomial source and the displayed terminal assumptions. The general
leading identity (8) therefore applies again if the new key has x degree
at least 1. Whenever a pivot is available, (9) or the P translation strictly
lowers the nonnegative integer degree. This is a well-founded descent.

It has at most N+2 STRICT steps. There are N+2 distinct degrees in (7); each
can occur at most once in a decreasing sequence. Their values do not change:
p and q, the top coefficients, and U,m,n remain fixed under (1). More
intrinsically the span in (6) remains the same after any transformation:
(P-a)^k P_x is related triangularly to P^k P_x, and Q'_x-Q_x=h'(P)P_x
belongs to that same span.

If the sequence reaches x degree <=0 (or the zero polynomial), note 02
section 4 supplies the explicit FULL-KELLER contradiction by restriction
to y=0. Thus reaching that base really is impossible, not merely a chosen
normal form. If instead it stops with d>=1, section 4 proves it is degree-
minimal under the ENTIRE group (1), including arbitrary finite compositions
and paths which first increase the degree. This is stronger than failure
of one chosen greedy move.

## 6. Exact remaining obstruction, not a claimed universal solution

Since d+1=alpha*ell and U=alpha*dT, the pivot set is

    ell in {n*dT} union {j*m*dT : 1<=j<=N+1}.             (10)

The proven algorithm can still stop at a positive ell outside (10).
The numerical control of note 02 has m=2,n=3,dT=3,ell=1, hence remains
outside the enlarged set {6,9,12}. No claim is made that this numerical
record is realizable by a Keller pair; it shows only that the listed
arithmetic facts do not themselves force a pivot.

This exhausts degree-lowering within this specific low-weight target group.
It does not exhaust marked source transformations, general target
transformations with higher weighted degree, or recentering/reweighting
operations with separately proved source descent. One of those genuinely
different mechanisms, or a full-source nonresonant exclusion, is still needed
for universal A-DESC. Its full fixed-U1 covariance must also be proved.
No H9, H10, A-DESC or unrestricted JC2 promotion is asserted.
