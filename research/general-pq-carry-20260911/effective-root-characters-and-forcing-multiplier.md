# G0: effective-root characters and the forcing multiplier

13 September 2026. **AUTHOR PROOF (Astra one-shot, self-audited; 78 exact
SymPy checks in the companion checker); independent audit pending.**
Outcome of worker packet MC-9 (the G0 multimode source producer): no
producer, but the proposed monotonicity mechanism is refuted exactly and the
missing equation is isolated. Durable content, each at its stated scope:

1. **Character decomposition.** With Y=A^(g/p) and U=Phi(Y), the forcing
   generator is V=beta*g*(h*Phi-Y*Phi')=m*U-n*A*U_A. Every complete Magnus
   term lambda_r A^(r/p), U, V and B has trivial character under the full
   source deck action (z,t)->(zeta z, zeta^alpha t); the coefficient a_d(z)
   of t^(n-d) has character alpha*d mod beta; the separate Kummer sectors
   Phi_ell are retained explicitly, and on a strict active-gcd stratum at
   least two nonzero noncomposition Kummer sectors are needed. The literal
   effective-root window in hatted variables has collinear support (zero
   Newton area). Neither the source-character count nor that area is a
   decreasing invariant.
2. **Canonical polynomial multiplier.** With f=A_t, c=J_(z,t)(A,B) and the
   perfect residue pairing Q_f, define T=Q_f^(-1) S_force and
   M=rem_f(T/c); the Bezout identity f_B*A_z=c mod f makes A_z a unit in
   K[t]/(f), the Euler defect is E_A=Delta*rem_f(M*A_z), and M has deck
   character 1 (coefficient of t^k has character 1-alpha*k). All repeated
   roots of A_t are allowed; no discriminant is inverted.
3. **Scalar-multiplier boundary lemma.** Under the actual rational source
   hypotheses, nonzero scalar flux and 0<Delta<beta, M cannot be independent
   of t: the Euler identity would give a common rational scaling v(z) for
   every coefficient of A, the pre-scalar rows would kill every lambda_r with
   -p<r<0, the scalar row F(v)=eta*z^Delta would force a single monomial with
   deg F*deg v=Delta<beta, and then neither t^0 nor t^1 occurs in A, so
   A_z=A_t=0 at t=0, contradicting the chart Jacobian. Hence the exact extra
   equation (MC9) partial_t(Q_f^(-1) S_force)=0, equivalently
   S_1=...=S_(n-2)=0, is impossible on an actual pair: whoever derives (MC9)
   from the canonical, degree and marked ideals closes G0. Adding S_(n-1)=0
   gives literal forcing annihilation T=S=0.
4. **Exact hostile family for every p>=2.** q=2p-1, H_2=binom(q/p,2),
   D=t^2+b/(H_2 s^2), A=D^p+st, U=A^(q/p)+b*A^(-1/p),
   B=D^q+(q/p)s t D^(p-1)+H_2 s^2, sigma=H_3 s^3, z=sigma/eta: the whole
   pre-scalar and scalar window holds, J_(z,t)(A,B)=2p*eta, and for b!=0
   the multiplier is M=(4pb/eta) t D^(p-2) with S_(2k)=4pb(-d)^(k-1). Along
   the infinite source branch s in C^* the source-character count (1), the
   coefficient-character count (2), the active Kummer characters (1), the
   literal window area (0), the expanded window area 3q(q+1), the fibre
   characteristic exponents (2p,4p-2,10p-5) and deg_t M=2p-3 are all
   constant, and the b=0 stratum is exactly control B7. So no complexity
   decreases under source transport or finite-deck splitting. The family is
   not an actual residual packet: z=H_3 s^3/eta prevents rational-source
   descent and its active gcd is 1.
5. **Controls audited.** B7 (M=0, nonzero flux), B9 (p=3,q=5 closure with
   forcing degrees 4, 3, 1 on explicit strata and Res(A_t,B_t)=-65536 d^5/3^17
   on L=0), B10 (carry coefficients 1 and -(2beta-3) recovered), B14
   (zero-flux, T defined but no legitimate Keller normalization), A17 (flux
   3kappa, no inference on M).

First unsupported inference (stopped here): I_canonical+I_degree+I_mark^P
+I_mark^Q => partial_t(Q_f^(-1) S_force)=0, or an admissible transformation
strictly lowering deg_t M. No recursion, degree loss, transverse regularity
or JC2 conclusion is asserted. G0 and JC2 remain OPEN.

Frozen lane files: candidate SHA256 `269e38af3e7cdca92b74708170c45337f88a1fd5b81ae86d1e19bde4ba0f18c7`, checker SHA256 `6ebfbf9fd14e4ff9a5d658c30d0054a0ca36342b58c034e4a8912bf6c1f9e328` (copied
verbatim as `check_effective_root_forcing_multiplier.py`).

The lane text follows unchanged.

---

# G0 lane MC9: effective-root characters and the forcing multiplier

Started 2026-09-13 17:46 UTC. Working reference supplied: branch `chris`, commit `ec36679`. Repository is read-only; all artifacts remain in this directory. No web or delegation.

## Frozen packet (initial)

**MODE: DISCOVER**, followed by FALSIFY/REPAIR at the first unsupported implication.

**TERMINAL CLAIM.** For every polynomial pair P,Q in C[x,y] with nonzero constant Jacobian, construct a polynomial inverse with all four identities, or exhibit an exact genuine plane Keller counterexample. Unrestricted JC2 remains OPEN.

**ESTABLISHED (repository premises to audit before use).** In the source chart, A and B have t-degrees n=beta p and m=beta q; the finite Magnus window has U-B=sigma t^(1-n)+..., sigma=kappa z^Delta/(p Delta). Its moving-root coefficient Jacobian H is invertible on the actual Keller locus. With N=n+m-1, H(N z u'_k-Delta(n-k)u_k)=Delta S_force. All active indices are multiples of the active gcd g. Single noncomposition mode is excluded; the multimode producer is OPEN. The source deck action is (z,t)->(zeta z,zeta^alpha t), zeta^beta=1.

**FIRST GAP.** No justified implication from the canonical window, degree equations and both marked source ideals to S_force=0 or a genuine polynomial degree reduction is known. Invertibility of H alone absorbs forcing.

**FALSIFIER.** An exact source-equivariant moving family with nonzero forcing and constant proposed complexity defeats any claimed decrease based only on those premises it actually satisfies. A local/formal hostile control is not an actual global Keller pair.

**FORBIDDEN INFERENCES.** No dropping Magnus constants, moving roots, zero/discriminant strata; no saturation; no fixed-tuple sampling programme; no leading-degree/tail-order identification; no endpoint-to-global convolution; no formal/coefficient descent promoted to plane polynomial descent; no claim that a control satisfies the entire global system without proof.

**CHECK.** Derive deck weights and effective-root forcing exactly. Identify an additional equation equivalent to forcing annihilation; audit it against B7, B9, B10, B14 and A17 by independently computing Laurent projections and brackets. Symbolic checks support identities, not universal JC2 closure.

## Named prediction BEFORE computation

I do **not** expect the number of active source characters to be a strictly decreasing invariant. I predict that every admissible term lambda_r A^(r/p) has trivial character under the full source deck action (and their negative-tail coefficients have fixed prescribed weights). Effective-root regrouping therefore cannot itself remove multimode forcing. I will test whether a finite coefficient of the Euler defect is precisely a polynomial multiplier of A_t; if so, a weighted-homogeneity equation on this multiplier may be the exact missing extra condition. No monotonicity or existence of a hostile family satisfying the entire global marked system is asserted at this stage.

## Increment 1: exact character decomposition (derived, pending self-audit)

The read-only HEAD is `ec366795d8ea931e36a011563a1bac9c1a74dd4d`.
Write e=p/g, h=q/g (integers on each actual active-gcd stratum),
Y=A^(1/e)=A^(g/p), and Phi(Y)=sum_(s=-e)^h lambda_(gs)Y^s.
Then U=Phi(Y), and the forcing-generating Laurent element is

    V=beta*g*(h*Phi-Y*Phi')=m*U-n*A*U_A.

The desired forcing is S_j=[t^(-j)]V, 1<=j<=n-1. Nothing removes
lambda_(-p): its term in V is present but starts at t^(-n), outside S.
Nonnegative composition terms likewise have zero S, not zero coefficients.

For the actual source deck transformation T_zeta:(z,t)->(zeta*z,zeta^alpha*t),
A is invariant and the selected Y has leading term t^(beta*g), also invariant.
Uniqueness of the monic Laurent root therefore gives T_zeta(Y)=Y. Every
Phi term, U, V, and the polynomial part B has trivial *full* source character.
Writing A=t^n+sum_(d=2)^n a_d(z)t^(n-d), each coefficient has
character alpha*d modulo beta. In hatted source coordinates,

    a_d(z)=sum_(i=0)^d a_(d,i) z^(beta*i-Delta*d).

The entire monomial a_(d,i) z^(beta*i-Delta*d)t^(n-d) has trivial character;
distinct integer exponents within this congruence class are not distinct
characters of the finite deck group. For tails C_(r,j) and S_j, the coefficient
character is alpha*j. Moving-root and canonical digit decompositions preserve
these weights by uniqueness of monic root extraction and Euclidean division.
This does not impose a Kummer fixed-field identity: on Y^e=A the separate
Kummer action sends Y to xi*Y and sorts s modulo e. No positive-part mode
lattice or original-plane field descent is inferred.

In hatted variables Yhat=Ahat^(g/p),

    Uhat=sum_s lambda_(gs) x^((q-g*s)*Delta) Yhat^s.

Its literal finite support in (x,Yhat) is collinear, on i+g*Delta*s=q*Delta.
Its Newton area is zero for every packet; this literal area cannot decrease.
An area computed after expanding A in a different chart is a different
invariant and needs its own definition.

## Increment 2: a canonical polynomial multiplier (prediction before checking)

Let f=A_t, f_B=B_t, c=J_(z,t)(A,B), and K=C(z). Let L_f(h)=[t^-1]h/f and
Q_f=(L_f(t^(i+j)))_(0<=i,j<=n-2). Define uniquely

    T=Q_f^(-1) S in K[t]_(<n-1),
    M=rem_f(T/c),
    v=H^(-1)S=rem_f(M*A_z).

Here T/c already has degree <n-1; the remainder notation emphasizes its
quotient-algebra role. The actual Bezout identity f_B*A_z=c mod f makes
A_z a unit in K[t]/(f). Hence M is the unique reduced polynomial multiplier
of the source direction induced by forcing. All repeated roots are allowed.
The Euler defect E_A=N*z*A_z-Delta*(n*A-t*A_t) satisfies

    E_A=Delta*rem_f(M*A_z).

Under the full source deck action M has character 1, not character 0.
Prediction: if M is independent of t, the rational source equations alone
already contradict 0<Delta<beta, uniformly with all Magnus constants.
The missing general step remains a bound forcing deg_t(M) to decrease; no
such bound is assumed.

## Increment 3: exact hostile family, with all-p prediction

For every integer p>=2, put beta=2, alpha=Delta=1, q=2p-1,

    l=q/p, H2=binom(l,2), H3=binom(l,3)=-H2/(3*p),
    b in C, eta in C*, s in C*, d=b/(H2*s^2), D=t^2+d,
    A=D^p+s*t,
    U=A^(q/p)+b*A^(-1/p),
    B=D^q+l*s*t*D^(p-1)+H2*s^2,
    sigma=H3*s^3, z=sigma/eta.

Named prediction before computation: this entire family has the full
pre-scalar/scalar window, J_(s,t)(A,B)=-2*H2*s^2, and thus
J_(z,t)(A,B)=2*p*eta. For b!=0 its forcing multiplier is

    M=(4*p*b/eta)*t*D^(p-2), deg_t M=2*p-3,
    S_(2k)=4*p*b*(-d)^(k-1) (1<=k<=p-1), S_(odd)=0.

It retains a genuinely moving D and all later tail terms. The b=0 stratum
recovers B7 exactly and has S=M=0. The family is local on the algebraic
source cover z=H3*s^3/eta, with lifted beta-two deck action (s,t)->(-s,-t).
It is NOT a rational-in-z branch and does NOT satisfy the original-plane
finite degree/marked system. For b!=0, all p give an infinite parameter
family with the same nonzero multiplier degree along s!=0. Generic branch
Puiseux data and chart Newton supports must be stated precisely before they
are used as further invariant claims.

## Increment 4: scalar-multiplier boundary lemma (proof candidate)

**Claim, uniform conditional exclusion.** Under the actual rational source
hypotheses, nonzero scalar sigma=eta*z^Delta and 0<Delta<beta, the forcing
multiplier M cannot be independent of t. This includes the M=0 stratum.
It is a conditional consumer of the new equation partial_t M=0, not a
proof that the marked ideal supplies that equation.

Proof. If M=h(z), the exact Euler identity and degree bound on A_z give

    a(z)*A_z=n*A-t*A_t, a(z)=N*z/Delta-h(z).

If a=0, then A=t^n, incompatible with its nonzero Jacobian. Otherwise, for
all nonzero coefficient functions a_j(z) at deficit j, a*a_j'=j*a_j.
Let d0 be the gcd of their (nonempty) set of deficits. Bezout on these
integers produces a rational nonconstant v(z) with a*v'/v=d0, and hence

    A=t^n+sum_j c_j*v^(j/d0)*t^(n-j), c_j in C.

This construction is in the rational function field, not saturation of
parameter space; absent coefficients stay absent and d0 is recomputed on
every zero stratum. In particular d0<=n. Each coefficient of A^(r/p) at
t^-j is either zero or a constant times v^((beta*r+j)/d0), with a
nonnegative integer exponent. Thus every canonical row is a polynomial in
v. Since v is nonconstant, the zero rows vanish identically as polynomials
in v. For -p<r<0, row j=-beta*r is a pre-scalar row and has the unique
constant-in-v contribution lambda_r. Therefore those lambda_r are forced
to vanish under THIS extra scalar-multiplier hypothesis. The r=-p mode
remains untouched; nonnegative composition modes have no negative rows.

The nonzero scalar row is consequently

    F(v(z))=eta*z^Delta,
    F(V)=sum_(r>0) k_r V^e_r,
    e_r=(beta*(p+r)-1)/d0 in Z_(>0).

Each nonzero scalar term implies gcd(d0,beta)=1. Differences of its exponents
are multiples of beta: divisibility by d0 first forces differences of the
corresponding r's to be multiples of d0. A rational v has no finite pole,
since F(v) has none, so v is a nonconstant polynomial. Thus

    deg(F)*deg(v)=Delta<beta.

All nonzero exponents of F lie in one residue class modulo beta, so F is a
single monomial K*V^e. It follows that v=a0*z^h with h>=1 and e*h=Delta.
Let r*>0 be its unique contributing Magnus index. Then

    d0=(beta*(p+r*)-1)*h/Delta > p+r*.

The strict inequality follows from alpha*(p+r*)>1 and h>=1. All powers of
t in A are congruent to n modulo d0. Since gcd(d0,beta)=1 and d0>p,
d0 does not divide n. If d0 divided n-1, the scalar congruence would force
d0 to divide beta*r*, hence r*, contrary to d0>r*. Therefore neither t^0
nor t^1 occurs in A. Both A_z and A_t vanish at t=0, contradicting the
nonzero chart Jacobian. QED, subject to self-audit below.

This lemma changes representation before using rational-map degree: the
common one-variable scaling v is proved from partial_t M=0. Without that
premise, applying rational-map degree to a moving D is precisely forbidden
inference A46.

A literal finite extra annihilator equation, useful independently of the
lemma, is

    partial_t(T)=0 AND [t^(n-2)] rem_f(t^(n-2)*T)=0,
    T=Q_f^(-1)S.

The second equation is n*S_(n-1)=0. The first makes T constant; together they
force T=S=0. Equivalently one may impose partial_t M=0 and the last forcing
moment S_(n-1)=0. The marked equations do not currently imply either missing
condition. This is stated as an exact additional condition, not a produced
ideal containment.

## Increment 5: proof of the hostile family and its invariant values

**AUTHOR PROOF (exact scoped local obstruction).** The family
in Increment 3 is valid for every p>=2, with b arbitrary and s!=0. It has
fixed Magnus constants. One may also add arbitrary lambda_p*A+lambda_0 to
both U and B, and rho/A to U; neither S nor M changes. Every other
noncomposition constant is explicitly zero in this hostile subfamily, not
assumed zero in the general theorem.

Expand the top term by the genuine binomial series in s*t/D^p. Its first
three terms are

    D^q + l*s*t*D^(p-1) + H2*s^2*t^2/D
    = B - H2*s^2*d/D.

The second Magnus term starts b/D and its next term has ordinary t-order
-(2p+1). The equation b=H2*s^2*d cancels the entire D^-1 term, including
all of its moving-root Laurent coefficients. The next top contribution is

    H3*s^3*t^3/D^(p+1)
      = H3*s^3*t/D^p - H3*s^3*d*t/D^(p+1).

All top-binomial contributions of multiplicity >=4 have ordinary t-degree
at most 2-4p<=-2p-2. Thus

    U-B=H3*s^3*t^(1-2p)+O(t^(-2p-1))

before the optional rho/A term is restored. This proves the whole ordinary
window, hence the full pre-scalar and scalar-shape rows. The infinite tail
is bounded, never discarded. Direct differentiation with d_s=-2d/s gives

    J_(s,t)(A,B)=-2*H2*s^2=2p*d(sigma)/ds.

Since z=H3*s^3/eta, this becomes J_(z,t)=2p*eta. This is an exact polynomial-
in-t Keller identity on the algebraic source cover, not on the original plane.

The lower mode is the only forcing contribution:

    V=4p*b*A^(-1/p),
    A^(-1/p)=D^-1+O(t^(-2p-1)).

Therefore its moments are exactly those in Increment 3, including S_(2p-1)=0.
Put f=A_t, T=8p^2*b*t*D^(p-2). The identity

    T/f = 4p*b/D - 4p*b*s/(D*f)

has error order -(2p+1), so its first n-1 moments equal S. This independently
identifies Q_f^(-1)S=T without finding roots or sampling a matrix. The second
identity

    M*A_z-E_A=(4p^2*d^2/s)*D^(p-2)*f,
    E_A=-4p^2*d*D^(p-1), M=T/(2p*eta),

proves the source-direction multiplier formula by an explicit polynomial
quotient. All apparent intermediate D denominators disappear from these
polynomial identities. No root collision is excluded.

Here are precise complexity definitions and their values on each infinite
source branch (fixed p>=2, fixed b!=0, s running through C*):

| Proposed invariant | Exact value | Reason |
|---|---:|---|
| Number of full source-deck characters in U | 1 | Both terms are invariant under (s,t)->(-s,-t). |
| Number of coefficient characters occurring jointly in A and B | 2 | Both even and odd coefficients occur. |
| Number of active Kummer characters in U, separately | 1 | q and -1 are congruent modulo p, although these are TWO noncomposition Magnus exponents. |
| Literal Newton area of the effective-root finite window | 0 | Its two support points are collinear; the general hatted window is already collinear. |
| Expanded finite-window Newton area on the source cover | 3q(q+1) | The convex hull in (s-exponent,t-exponent) has vertices (-2q,0), (0,2q), (3,-q). |
| Number of characteristic gcd drops of the actual fibre branch | 2 | The characteristic exponents are (2p,4p-2,10p-5); the gcds are 2p,2,1. |
| Degree in t of the forcing multiplier M | 2p-3 | Its leading coefficient is 4p*b/eta, nonzero independently of s. |

For the expanded polygon, use the finite ordinary window B+sigma*t^(1-n)
through t^(1-n), after removing the freely retained target composition.
Under source normalization s=s0*xi at ANY s0!=0, coefficients are multiplied
by nonzero powers of s0 and its Newton polygon in (xi,t) is the same. This
is not the ill-defined two-dimensional area of a polynomial after setting
s to a number. Every listed support point lies in the displayed triangle;
the three vertices have nonzero coefficients for b!=0.

For the characteristic calculation use the actual parametrized fibre curve
(A_s(t),B_s(t)) at infinity in P1 x P1, NOT the auxiliary curve (A,U).
The formal parameter w=A^(-1/n) starts with t^-1. In coordinates
X=1/A and Z=1/B, the complete window implies

    X=w^(2p),
    Z=w^(4p-2)-b*w^(8p-2)+sigma*w^(10p-5)+O(w^(10p-4)).

The optional composition terms change earlier even exponents only. Since
sigma!=0, the first exponent reducing gcd 2 to gcd 1 is exactly 10p-5.
This proves the characteristic complexity on every s!=0, including finite
root discriminant strata. The pole parametrization of the separate
(A,U) Kummer curve has different characteristic data and is not substituted
for this fibre curve.

All zero strata have an explicit disposition. At b=0, d=0, S=M=0; the
expanded polygon collapses to area zero, while the scalar flux and the two
infinity characteristic drops remain nonzero/unchanged. This is exactly B7,
not a deleted stratum. The source point s=0 is a boundary with sigma=0
(and a moving-root pole when b!=0), not an accepted punctured-source point.
Repeated roots of A_t are allowed even at b!=0: f_t=0 together with f=0
is compatible with

    t^2=-d/(2p-1),
    s^2=-4p^2*(2p-2)^(2p-2)*d^(2p-1)/(2p-1)^(2p-1).

The nonzero Jacobian still makes B_t invertible modulo A_t there. None of
our formulas uses disc(A_t), disc(D), a root difference, or a nonzero digit
coefficient as a denominator. The only denominators are stated nonzero
integers, eta, and s on the specified source puncture.

**Exact scope of the obstruction.** There is no strict decrease along this
local source transport, under deck decomposition, or under the displayed
source normalization. This does not refute every possible new reduction
operation. It does refute promoting those operations and the complete local
window alone to a decreasing invariant. The global marked/degree system
is essential: the coefficient of t is s and z=H3*s^3/eta, so rational descent
would require ord_0(s)=1/3. The full finite source polynomiality test fails
already at rational-source membership. Also this family's g=gcd(p,q)=1
fails the actual residual strict active-gcd restriction. Neither failure is
silently removed. No hostile family satisfying the entire actual source
ideal has been constructed.

## Increment 6: hostile-control audit and the precise remaining equation

The checker first reproduced the following B9 forcing formula by ordinary
Laurent expansion. Its subsequent independent moment/Euclidean-division
verification is the audit, not a claim that the formula was predicted before
its discovery. All-p family and scalar-multiplier predictions were stated
before their computations. Named predictions for the final audit: the
expanded polygon has area 3q(q+1); the first odd fibre exponent is 10p-5;
repeated A_t roots do not change M or scalar flux; B9's polynomial zero-L
closure has forcing degrees 4,3,1 on the specified strata below.

**B7.** At b=0 our formula specializes to the exact q=2p-1 one-digit family.
M=0, S=0, but sigma=H3*s^3 and J_(z,t)=2p*eta are nonzero. This does not
contradict the boundary lemma: s is not rational in z. With s=a*z^(1/3),
a!=0, the attempted original hatted polynomial is explicitly

    Ahat=(w^2+(b/(H2*a^2))*x^(2/3))^p
          +a*x^(p-1/3)*w, x=z^2, w=z*t.

The coefficient of w is never in C[x], including b=0. Thus the global
source degree/marked system has not been passed. The finite beta-two deck
subgroup has a lift (s,t)->(-s,-t); the extra cube-root coefficient cover
remains distinct from that source cover.

**B9.** Put L for its digit parameter lambda. To avoid deleting L=0,
multiply all six published Magnus coefficients by L^2. The resulting
coefficients, written in check_candidate.py, are polynomials in (d,L,mu),
with declared top degree cap m=10 and lambda_5=lambda_4=L^2. This extends
the scaled open family polynomially; it does not claim finite limits of the
original coefficients divided by L^2. Ordinary Laurent projection gives

    G_1=...=G_4=0,
    G_5=(5dL+2d-135L^5-162L^4-6L^2-4L)/2187,
    S_1=-4L*(135L^2*mu-30L^2+15Ld+54Lmu-10L+2d)/81.

On its nonempty regular open with S_1!=0, deg_t T=deg_t M=4. On L=0,
S_1=0 and S_2=4d(1-6mu)/81, giving degree 3 when d*(1-6mu)!=0. On
L=0, mu=1/6, d!=0, the first nonzero forcing row is S_4=-16d^2/243,
giving degree 1. The derivative resultant on the entire L=0 stratum is

    Res(A_t,B_t)=-65536*d^5/3^17.

Thus the d!=0 portion is regular, including the degree-one-forcing stratum;
the actual B-degree is 4 there and is not replaced by the declared cap 10
in a resultant normalization. L=d=0 has zero forcing and zero flux and is
retained. All other zero loci of S_1, other moments, or resultants remain in
the polynomial equations; no classification or generic exclusion is claimed.
This is the published p=3,q=5 control and its exact parameter closure, not
another tuple sample. A coefficient state is not a supplied global source
trajectory; at regular points its local branch follows from the quoted
coefficient inverse, and still has to pass the full global source test.

**B10.** Its linked cancellation is unchanged by character splitting. For a
path using k digits and a moving-root carry exponent a, the target source
weight beta-1 forces

    k=beta*a+beta-1,
    floor(k*(beta-1)/beta)=(beta-1)*a+beta-2,
    r=r0+((p-1)*beta+2)*a.

The only paths from the two active r's are a=0 and a=1, with carry
coefficients 1 and -(2beta-3). This independently recovers the exact
cancellation coefficient recorded in B10, including the zero-digit stratum.
It has the same full source character on both paths. A single cancelled
face supplies neither the full ordinary scalar window nor a source-line
inverse, so applying the multiplier boundary lemma there would be invalid.

**B14.** Write p=2d, q=3d and A=G^2+e, e=-4a/3. The exact identity

    A^(3/2)+a*A^(1/2)=G^3-aG+(e^3/32)*G^-3+O(G^-5)

makes the whole required window zero, including sigma. Nonetheless
V=4d*a*A^(1/2) has its first forcing coefficient at j=2d,

    S_(2d)=-8d*a^2/3,
    deg_t(Q_f^(-1)S)=2d-1 (a!=0).

The numerator T is always defined because Q_f is perfect. Normalizing it
by a nonzero Keller flux is NOT legitimate on this zero-flux family. At
a=0 both the shift and forcing vanish; this stratum is retained. The
boundary lemma assumes nonzero scalar flux and does not exclude B14 by
pretending its common-root derivative pairing is invertible.

**A17.** The scalar sign is U-B=+kappa*z^2*t^(1-3p)/(2p), whereas the
coefficient in B-U is negative. Independently computing the chart Jacobian
of (z^3,t/z) gives 3z, in agreement with n*sigma'=3*kappa*z. Therefore
z^-1 J(A,B)=3*kappa, never zero for kappa!=0. This statement survives all
root/zero/discriminant choices and keeps the pole at source infinity. The
marked cubic Rhat has order at least two, and its -c*X*W term is permitted;
Rhat^p and Rhat^q satisfy their marked order bounds. No value of M can be
inferred just from these endpoint equations, so no zero forcing or degree
reduction is claimed from A17.

### Exact additional equation and conditional suffix

All quantities below are finite functions of the canonical coefficients,
with integer denominators only in Q_f^(-1). Define T=Q_f^(-1)S. Then

    S=0 iff T=0,
    deg_t T=n-1-min{j:S_j!=0} when S!=0.

The concrete extra equation

    partial_t T=0                                      (MC9)

says that the Euler forcing lies in the one-dimensional source direction;
it is equivalent to S_1=...=S_(n-2)=0. The scalar-multiplier boundary lemma
proves that (MC9) is impossible under the ACTUAL rational source equations.
Thus showing the actual marked/degree ideal supplies (MC9) would already
close this producer, without separately assuming the last forcing moment
zero. If literal forcing annihilation is desired before using rationality,
add S_(n-1)=0: the last residue reads T_constant/n and forces T=0. This
finite additional condition was tested above even where a nonzero Keller
normalization is unavailable.

Equivalently, the stronger weighted effective-root equation

    (N*z*partial_z+Delta*t*partial_t)Y
       =beta*g*Delta*Y

is exactly S=0, using the actual invertible H. This is an equivalence, not
a new implication from marked support. The weak equation (MC9) needs only
weighted homothety after an arbitrary rational reparametrization of the
source, and the boundary lemma excludes that as well.

**FIRST UNSUPPORTED INFERENCE, STOPPED HERE:**

    I_canonical+I_degree+I_mark^P+I_mark^Q
       => partial_t(Q_f^(-1)S_force)=0,

or a constructed admissible transformation strictly lowering its t-degree.
Neither containment nor such a transformation has been produced. No
recursion, degree loss, transverse regularity or unrestricted JC2 conclusion
is asserted. The exact local family obstructs substituting source transport
or finite-deck splitting for that missing operation.

### Additional scope audit (not additional computational evidence)

A15/A19 are respected by the explicit source multiplier; no full-window
kernel is called zero. A16/A17 retain the marked scalar term, nonzero flux
and free rho. A18 and B8/B10/B11/B26 are respected by summing common-Magnus
paths and not applying the full inverse off the full window. A20-A23 and
B22/B25 are not used: no endpoint convolution is promoted to canonical
proper-power digits and no positive-part mode lattice is revived. A24 is
respected termwise, J(A,U)=0; the scalar enters through U-B. A45 is avoided
by perfect residue pairing and the actual Bezout identity, never a
carry-discriminant or Fitting shortcut. For A46, a common scaling variable
is *derived* from (MC9), not assigned to an arbitrary moving D. A47/A48
are respected: no polynomial approximate root erases a later term. B12,
B13 and B15-B21 retain Laurent terms and all later jets; the only finite
cutoff used in computations follows from an explicit ordinary Laurent
exponent bound, not an endpoint-depth guess. B23 has zero flux and is
outside the nonzero-flux lemma by its stated hypothesis. B24 supplies no
fixed-field conclusion here. All source, coefficient and Kummer covers
remain distinguished.

## Increment 7: final representation and scope audit

The source-character calculation also applies coefficient by coefficient.
For the monic approximate root D, each coefficient at deficit j has
character alpha*j. For a digit C_h=sum_(k<beta)c_(h,k)(z)t^k,

    c_(h,k)(zeta*z)=zeta^(-alpha*k)c_(h,k)(z).

This follows from uniqueness of monic approximate-root extraction and monic
D-division; no digit is frozen. It permits several coefficient characters,
but each complete digit monomial has trivial full source character. Counting
integer powers beta*i-Delta*j inside a character is a finer filtration,
not a decomposition into different finite-deck characters.

The separate Kummer decomposition is

    Phi=sum_(ell=0)^(e-1) Phi_ell,
    Phi_ell=sum_(s congruent ell mod e)lambda_(gs)*Y^s.

On an actual strict active-gcd stratum g<gcd(p,q), at least two nonzero
noncomposition Kummer sectors are needed: the top sector h=q/g has
c=gcd(e,h)=gcd(p,q)/g>1, and if every active sector were h or 0 then every
active exponent and e would be divisible by c, contradicting the definition
of g. This is another reason the local g=1=gcd(p,q) hostile family is not
an actual residual packet. Source invariance of Phi does not erase any of
these Kummer sectors or prove Y belongs to the plane fraction field.

At a top-degree-drop stratum retain the declared cap q in N and V. If its
recomputed active gcd no longer divides q, read the effective-root sum as
s<=floor(q/g) and h=q/g as a rational coefficient of the Euler operator.
All actual active exponents remain integral in Y. The h=q/g integer notation
in Increment 1 refers to the actual lambda_q!=0 stratum. Nothing infers an
extra nonzero top coefficient on an auxiliary zero stratum.

### Coupled source branch, separately from the target-fibre branch

To check the characteristic invariant on the *coupled source* object as
well, retain its actual coefficient cover. Put x=r^3 in the displayed
fractional hatted model. It becomes the polynomial equation

    Ahat=(w^2+d0*r^2)^p+a*r^(3p-1)*w=0,
    a!=0, d0=b/(H2*a^2).

Prediction before the following algebraic verification: for b!=0 every
branch has x=r^3, w=gamma*r+O(r^2), with gamma^2=-d0; it has one
characteristic gcd drop 3->1 relative to x. This is constant for all
nonzero b and under source normalization. The proof does not identify this
coefficient cover with the original plane.

For gamma^2=-d0, substitute w=gamma*r+r^2*u. Dividing the exact common
factor r^(3p) leaves

    (2*gamma*u+r*u^2)^p+a*(gamma+r*u)=0.

At r=0, all p roots u0 of (2*gamma*u0)^p+a*gamma=0 are nonzero and simple.
Formal implicit inversion gives one branch u(r) for each. This retains all
2p branches (both gamma's); each has the claimed first exponent 1 in r,
so gcd(3,1)=1 immediately. On the coefficient cover with r as base the
branches are already unramified. Both statements are different from the
two characteristic drops of the target-fibre branch calculated earlier.
Thus either precisely defined characteristic count is constant along the
nonzero-b hostile family.

At b=0, keep the exact factorization

    Ahat=w*(w^(2p-1)+a*r^(3p-1)).

The branch w=0 is retained. Every other normalized branch has
x=tau^(3*(2p-1)), w=c*tau^(3p-1), with c^(2p-1)=-a. The exponents are
coprime because 2*(3p-1)-3*(2p-1)=1. These are explicitly treated zero
strata, not limits on which a vanished coefficient is divided out.

### Self-audit disposition

The rational-source boundary lemma has been rechecked at every bridge:
nonempty coefficient support from nonzero Jacobian; rational scaling v by
integer Bezout; removal of negative modes only from constant coefficients
of polynomial identities in nonconstant v; no finite pole of v; one exponent
class modulo beta; monomiality from degree<beta; and the exclusion of both
constant and linear terms of A. No implication uses generic roots, a
nonzero selected digit, or an unproved marked-ideal containment.

The new arguments are AUTHOR PROOF, self-audited in this lane. The quoted
full inverse and finite-source reconstruction retain their repository
PROVED HERE scopes. No independent review or project promotion is claimed.
The two initial checker failures were symbolic simplification of zero-
stratum expressions (integer powers were not combined); explicit powsimp
and evaluation of the already-polynomial cancellation fixed them without
changing a mathematical statement. The final checker result is recorded
below after all edits.

For completeness, the general quotient multiplier calculation is
H=Q_f*Mult_(B_t), so H^(-1)S=rem_f(A_z*T/c) by the actual Bezout identity.
It uses the whole moving polynomial A. Since E_A is invariant under the
source deck and A_z has character -1, uniqueness of the reduced multiplier
in K[t]/(A_t) gives M(zeta*z,zeta^alpha*t)=zeta*M(z,t). Its coefficient at
t^k therefore has character 1-alpha*k. This is a tensor weight of the source
direction, not an additional vanished character of U.

The b=0 coupled-source parametrizations listed above may differ only by a
root-of-unity change of tau. No claim counts those parametrizations as
separate irreducible branches.

**Final exact replay:** Python 3 with SymPy 1.14.0, check_candidate.py,
78 PASS / 0 FAIL, exit status 0. It checks parameter identities (including
arbitrary symbolic p), ordinary Laurent projections, quotient moments,
source-deck actions, the two explicitly distinguished branch invariants,
and the required B7/B9/B10/B14/A17 controls. It adds no fixed-tuple sampling
campaign. The mathematical arguments, not that finite assertion count,
supply the stated uniform conclusions. Python syntax was parsed without
creating bytecode. No repository file was written and no state-changing git
command, web request, external model or agent was invoked.
