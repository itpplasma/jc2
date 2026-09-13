# G0: the explicit source ideals and the containment partial_t T=0

13 September 2026. **AUTHOR PROOF (Astra one-shot, lane L-G0; 118 exact
SymPy checks); independent audit pending.** Outcome: the containment
I_canonical+I_degree+I_mark^P+I_mark^Q (with kappa invertible) =>
partial_t(Q_f^(-1) S_force)=0 is neither proved nor refuted by an
all-hypothesis finite state. Durable content:

1. **Explicit generators.** Polynomial generators for the complete marked
   ideals, the rectangles, the signed strip, the degree bounds, both
   integral endpoints, the canonical Magnus window and the active-gcd
   strata are written out, with nonzero flux encoded by kappa*nu-1=0.
2. **Three attacks and their boundaries.** (a) Common coefficient scaling
   (the boundary lemma run backwards) needs quadratic
   logarithmic-derivative minors whose vanishing is unproved. (b) The exact
   identity T=n(N sigma-rem_(A_t)(A B_t)), N=n+m-1, gives marked
   coefficient bounds whose intervals still allow every positive t-degree.
   (c) The opposite-end conditions kill the leading homogeneous part of the
   hatted numerator but supply no interior coefficient equations.
3. **Uniform zero-flux control.** For admissible slopes with Delta>=2 and
   arbitrary nondividing degree pairs with gcd(p,q)>1, H=X^alpha Y^beta+bY,
   P=H^p+aH^(p-1), Q=H^q (a!=0) has rational source descent, both complete
   marked ideals, pure endpoints, active gcd one, a cuspidal
   parametrization, every Magnus coefficient explicit including the free
   lambda_(-p), and deg_t T=n-beta-1>0 (e.g. H=XY^3+Y, P=H^4+H^3, Q=H^6:
   S_3=-6561/8192, deg_t T=8). Its Jacobian is zero, so it fails only the
   flux-inverse equation: containment in the raw ideal allowing zero flux
   is REFUTED, the actual nonzero-flux containment is not.

First unsupported implication: the full ideal with kappa invertible forces
S_1=...=S_(n-2)=0; by the scalar-multiplier boundary lemma this is
equivalent to emptiness of the actual finite source ideal. G0 and JC2
remain OPEN.

Frozen lane files: candidate SHA256 `9342dc0fbb4d02ad8bb1eb100d1d37ac0d3b3615f6d868887c69c462d1b58675`, checker SHA256 `005a59b482de68ca136f2dcc8b46339eabffd6011c8acff287e14f62f8be23ce` (copied
verbatim as `check_g0_source_ideals.py`).

The lane text follows unchanged.

---

# G0 marked-ideal containment: bounded lane

Started 2026-09-13. Repository is read-only throughout; all generated files are in this scratch directory. No delegation or web.

TERMINAL CLAIM: original unrestricted plane JC2 over C, including all four polynomial inverse identities, remains OPEN.
ESTABLISHED: to be restricted to the specified author-proof statements after reading their exact hypotheses.
FIRST GAP: whether the complete canonical, degree and marked source conditions imply the vanishing of the nonconstant forcing moments.
FALSIFIER: an exact coefficient state satisfying every explicitly stated finite polynomial condition, retaining zero strata, with a nonzero nonconstant forcing moment.
FORBIDDEN INFERENCES: finite computation is not proof; local-window families are not actual residual packets; zero flux is not nonzero flux; coefficient descent is not polynomial descent; no discarded zero strata.
CHECK: write the exact actual-chart conditions, audit the three proposed implications in order, and replay any exact discriminator independently.

## Working log

Initial task freeze. Required definitions and controls are being read before selecting a computable prediction.

## Increment 1: authoritative definitions located

The requested finite-source and inverse notes are present under their current names `initial-fibre-finite-source-reconstruction.md` and `full-carry-residue-pairing.md`; both were read in full. Also read the entire forcing-multiplier note, the Newton–Magnus, scalar-flux and top-layer notes, PLAN's Independent route P0, target, relevant proof-graph nodes, front-end source theorem and route/obstruction audits. The quoted scalar-multiplier lemma remains AUTHOR PROOF, independent audit pending. No promotion is made here.

A full accepted finite state already reconstructs a polynomial Keller pair. Consequently a control with every actual hypothesis, including nonzero flux, cannot be supplied by reusing a zero-flux or coefficient-cover example. The actual nonzero condition will be encoded with an inverse variable, not silently omitted.

## Named prediction P1 — before any CAS computation

Use the original-plane polynomial

    H=X*Y^3+Y, P=H^4+H, Q=H^6,
    alpha=1, beta=3, Delta=2, p=4, q=6, n=12, m=18.

Its literal source root is D=t^3+z^(-1)*t; its hatted root is Rhat=w^3+x*w. Predict that the Magnus constants

    lambda_6=1, lambda_3=-3/2, lambda_0=3/4,
    lambda_(-3)=-5/64, lambda_(-4)=rho,

with every other constant explicitly zero in this control, give the entire pre-scalar/scalar window with scalar zero, while

    S_1=...=S_8=S_10=0,
    S_9=-27/32, S_11=81/(32*z),
    T=-(27/8)*D_t=-(81/8)*t^2-27/(8*z).

Predict that all rectangles, signed strip, full marked ideals, both integral hatted ends and pure endpoint conditions hold. The active gcd is 1<gcd(4,6)=2. The source coefficients at deficits 2 and 9 are 4/z and 1, so there is no common nonconstant rational scaling of the type required in route (a). The Jacobian is zero. This is deliberately NOT an all-hypothesis nonzero-flux control: it will test whether an argument uses the indispensable nonzero-flux equation. T is defined by the perfect residue pairing, whereas M=T/c is not defined here.

This example, if verified, refutes raw unspecialized polynomial-ideal containment with eta allowed to vanish, and any support-only proof of the desired homothety or multiplier bound. It does not refute the actual nonzero-flux containment.

## Increment 2: explicit finite coefficient ideal (before checking P1)

Use `x,w` for hatted variables, `X,Y` for the original plane, and `z,t` for the literal source chart. Fix integers 0<alpha<beta, gcd(alpha,beta)=1, p>=2, q>p, p not dividing q. Put Delta=beta-alpha, n=beta*p, m=beta*q, N=n+m-1 and Lambda=(p+q)*Delta. On the live residual sector also Delta>=2 and g<d=gcd(p,q), with g the actual active gcd.

For a finite ambient coefficient ring take

    Ahat=sum_(i=0)^n sum_(k=0)^n a_(i,k) x^i w^k,
    Bhat=sum_(i=0)^m sum_(k=0)^m b_(i,k) x^i w^k.

All coefficients, eta, kappa, kappa0, the Magnus constants lambda_(-p),...,lambda_q, and the explicitly mentioned auxiliary variables are polynomial unknowns over Q. The following list gives actual generators, not an instruction to discard components.

1. **Normalization.** a_(0,n)-1; a_(i,n) for i>0; a_(i,n-1) for every i. For the actual monic second coordinate: b_(0,m)-1, b_(i,m) for i>0, and lambda_q-1. Nonleading Magnus coefficients can all vanish independently. If a declared-cap rather than exact-degree chart is desired, replace the last normalization by b_(0,m)-lambda_q and retain lambda_q=0; this is a different stratum and is not silently used as an actual monic degree-m chart.

2. **Degree ideal.**

       I_degree=(a_(i,k):i+k>n)+(b_(i,k):i+k>m).

   Thus, writing U_d(x)=[w^(n-d)]Ahat for 2<=d<=n, deg_x U_d<=d. No stronger bound such as p*Delta-i on the w-degree of a source row is imposed.

3. **Full marked ideals.** In W=w-kappa0 their coefficient generators are

       I_mark^P=(sum_(k=j)^n binom(k,j) kappa0^(k-j) a_(i,k)
                    : 0<=i<=n, 0<=j<=n, i+j<p*Delta),
       I_mark^Q=(sum_(k=j)^m binom(k,j) kappa0^(k-j) b_(i,k)
                    : 0<=i<=m, 0<=j<=m, i+j<q*Delta).

   These are exactly Ahat in (x,w-kappa0)^(p*Delta) and Bhat in (x,w-kappa0)^(q*Delta). They act on the complete polynomials, not independently on approximate-root digits.

4. **Actual zero endpoint.** The audited residue theorem permits adding kappa0=0, a_(0,k)=0 for k<n, and b_(0,k)=0 for k<m. Hence Ahat(0,w)=w^n and Bhat(0,w)=w^m. With kappa0=0, the marked generators reduce to the indicated individual coefficients a_(i,j), b_(i,j).

5. **Integral opposite chart and its endpoint.** Define

       Ainf(u,v)=u^n Ahat(1/u,v/u)
                =sum a_(i,k) u^(n-i-k) v^k,
       Binf(u,v)=u^m Bhat(1/u,v/u).

   Their integrality is exactly I_degree, rather than a new unproved descent. Their endpoint polynomials are

       Ainf(0,v)=sum_(i+k=n) a_(i,k) v^k,
       Binf(0,v)=sum_(i+k=m) b_(i,k) v^k.

   Introduce a monic polynomial Ginf(v) of degree beta*d, with arbitrary lower coefficients (including repeated roots). The opposite common-power conditions are the coefficient equations

       Ainf(0,v)=Ginf(v)^(p/d),
       Binf(0,v)=Ginf(v)^(q/d).

   The first depression implies [v^(beta*d-1)]Ginf=0; it can equivalently be added as a generator. On precisely the scopes alpha>1 or g>1, the audited horizontal-corner theorem permits replacing Ginf by v^(beta*d). On alpha=1,g=1 retain the general Ginf; purity is not assumed there.

   Indeed Ainf=u^(alpha*p) P(1/u,v-kappa0*u), so this is the actual opposite leading-x edge. Both original rectangles and the signed strip follow exactly from items 2–3: a marked monomial x^i W^j becomes X^(i+j-p*Delta)Y^j with 0<=i+j-p*Delta<=alpha*p, 0<=j<=beta*p, and j-(i+j-p*Delta)=p*Delta-i<=p*Delta. Conversely those original support inequalities give the same generators. The analogous calculation holds for Q. No separate auxiliary cover is introduced.

6. **All Magnus data and the full canonical window.** In the quotient by normalization and I_degree write

       Ahat=w^n*(1+sum_(d=2)^n U_d(x) w^(-d)).

   For every integer r in [-p,q] and any needed exponent k, define the explicit polynomial

       C_(r,k)(x)=sum_(nu_d>=0, sum d*nu_d=beta*r-k)
          binom(r/p,|nu|) * |nu|!/prod(nu_d!) * prod U_d(x)^nu_d.

   An empty sum is zero, and the zero multi-index contributes 1 when its deficit is zero. Then C_(r,k)=[w^k]Ahat^(r/p), including negative r. Define

       F_j=sum_(r=-p)^q lambda_r*x^((q-r)*Delta)*C_(r,-j),
       Bcan_k=sum_(r=-p)^q lambda_r*x^((q-r)*Delta)*C_(r,k).

   I_canonical is generated by all coefficients in x of

       [w^k]Bhat-Bcan_k        (0<=k<=m),
       F_j                    (1<=j<=n-2),
       F_(n-1)-eta*x^Lambda.

   After the degree equations it suffices to extract x-degrees 0,...,N: deg F_j<=m+j<=N and deg Bcan_k<=m-k. This is an exact finite binomial coefficient formula for every generator. It retains all tied Magnus paths. The r=-p mode contributes to none of these equations or Bcan, but remains a variable (rho); no post-scalar row is set to zero.

7. **Nonzero flux, indispensable.** Add p*Delta*eta-kappa and kappa*nu-1. This retains precisely the specified nonzero-flux locus. Omitting the second equation would permit controls with kappa=eta=0. This is not saturation by a digit or a discriminant. An optional initial-fibre presentation instead adds v*det(H0)-1, justified on actual Keller branches, and the reconstruction coefficients u_(k,ell)=0 for n-k<ell<=N; the direct coefficient presentation above requires no inversion of H0.

8. **Exact active-gcd strata, without selecting a nonzero digit.** For each g|d with 1<=g<d, set lambda_r=0 whenever g does not divide r (r in [1-p,q]). For each prime l dividing p/g add auxiliary variables e_(l,r) and the equation

       sum_(g|r, l*g does not divide r) e_(l,r)*lambda_r-1=0.

   Its solvability says that at least one of the displayed coefficients is nonzero, exactly what is required to prevent the active gcd from being divisible by l*g. The union over all allowable g retains every actual coefficient-zero stratum; no one coefficient is inverted. lambda_(-p) and composition terms are retained.

Call the sum of these ideals I_actual. Items 4–5 and 8 are the stated proved residual restrictions; they do not replace any full canonical or marked equation.

**Faithfulness.** Directly set

    P=X^(-p*Delta) Ahat(X,XY+kappa0),
    Q=X^(-q*Delta) Bhat(X,XY+kappa0).

The displayed support generators make P,Q polynomials. Scaling x=z^beta, w=z^Delta*t gives literal A=P(z^beta,z^(-alpha)t-kappa0*z^(-beta)) and B similarly. The full scalar window gives J_(z,t)(A,B)=n*eta*Delta*z^(Delta-1), and hence J_(X,Y)(P,Q)=kappa. This is an exact converse; a solution of I_actual is not merely a finite jet. The cutoff N in the alternative initial-fibre presentation is source Taylor order at x=1, not endpoint bracket depth.

## Increment 3: the three routes, in the requested order

### (a) Rational-source descent and common scaling

Write A=t^n+sum_(d=2)^n a_d(z)t^(n-d), a_d=z^(-Delta*d)U_d(z^beta). A necessary condition for a common nonconstant rational scaling a_d=c_d*v^(d/d0) is

    Omega_(d,e)=d*a_d*a_e'-e*a_e*a_d'=0 for every d,e.

On a nonconstant source family these minors also suffice for the common logarithmic derivative; the integer Bezout construction in the quoted boundary lemma then produces v on each actual nonzero-support stratum. Coefficients that are identically zero stay zero. In hatted coordinates the exact polynomial generators needed for this step are

    [x^s](d*U_d*x*U_e'-e*U_e*x*U_d')
      =sum_(i+j=s)(d*j-e*i)*a_(i,n-d)*a_(j,n-e).

Indeed Omega_(d,e) is beta times the corresponding sum with z exponent beta*s-Delta*(d+e)-1. Thus the missing homothety implication has a concrete list of quadratic coefficient minors. The linear support conditions do not themselves set these minors to zero. P1 predicts Omega_(2,9)=36/z^2.

**First unsupported inference in route (a):** I_actual implies these minors vanish. Rationality alone only restricts each a_d to its finite Laurent support. It does not identify the logarithmic derivatives of distinct coefficients. The boundary lemma's forward construction cannot be run backward without this missing assertion.

### (b) Exact degree and marked-support bounds on T

Set f=A_t and V=m*U-n*A*U_A. For its first n-1 negative moments S_j define T=Q_f^(-1)S. There is an entirely polynomial formula requiring neither a discriminant nor nonzero flux:

    T=[f*sum_(j=1)^(n-1) S_j*t^(-j)]_+.

The error after dividing by f starts at t^(-n), so this polynomial has exactly the required first n-1 moments. It follows at once that deg_t T<=n-2, and for S!=0,

    deg_t T=n-1-min{j:S_j!=0}.

On the full canonical window there is also the useful remainder formula

    T=n*(N*sigma-rem_f(A*B_t)).                         (R)

Proof: the weighted coefficient Euler identity gives H(nA-tA_t)=N*sigma*e_last-S. Under H=Q_f*Mult_(B_t), multiplication by Q_f^(-1) turns the right scalar basis vector into n. Reduction modulo f gives (R). Equivalently, it follows from the polynomial part of fV after using U-B=sigma*t^(1-n)+O(t^-n). This identity holds at zero flux too; M=T/c requires c!=0 separately.

Define Shat_j=[w^-j] sum_r beta*(q-r)*lambda_r*x^((q-r)*Delta)*Ahat^(r/p), fhat=Ahat_w, and

    That=Q_(fhat)^(-1)*Shat=z^(N*Delta)*T(z,t),
    That=n*(N*eta*x^Lambda-rem_(fhat)(Ahat*Bhat_w)).

These are polynomial coefficient functions. Put h0=alpha*p+1. The full centered marked conditions and zero endpoint imply that every nonleading monomial x^i in U_d has

    i>=max(1,d-alpha*p), i<=d, hence d<=h0*i.

On a fixed active-gcd stratum g, top-mode forcing is zero and every other active noncomposition index is at most q-g. A contributing monomial in [w^k]That from index r has total coefficient deficit

    D=beta*r+n-1-k,

and x-degree (q-r)*Delta plus a sum of coefficient indices. Therefore, for 0<=k<=n-2, every coefficient of That satisfies the exact interval bound

    g*Delta+ceil((N-beta*g-k)/h0)
       <= x-exponent <= N-k-alpha*g.                  (B)

Proof of the lower bound: the sum of the coefficient indices is at least ceil(D/h0); coefficients of fhat obey the same deficit inequality. As r decreases, (q-r)*Delta+ceil((beta*r+n-1-k)/h0) cannot decrease, because Delta>beta/h0, equivalent to alpha*(p*Delta-1)>0. The upper bound is sum indices<=D. Vanishing terms, composition modes and zero coefficients do not invalidate either bound. Noncontributing negative-deficit terms are absent by the exact binomial formula, not by saturation.

For every k in the displayed range, H=N-beta*g-k>=beta*(q-g)+1>0. The width in (B) is H-ceil(H/h0)>=0. Thus this actual marked-support estimate, even with the active-gcd gap, eliminates **no** positive t-degree coefficient by a disjoint degree interval. This does not prove that arbitrary coefficients in the interval solve the canonical equations.

**First unsupported inference in route (b):** replacing these nonempty support intervals by a bound deg_t T<=0 (or an equivalent vanishing coefficient identity) using the remaining canonical coupling. Inverting Q_f or the full coefficient Jacobian supplies no such extra bound.

### (c) Opposite-end constraints on T

Because Ahat(0,w)=w^n and Bhat(0,w)=w^m, formula (R) gives That(0,w)=0. At the opposite endpoint let Ainf(0,v)=Ginf^a, Binf(0,v)=Ginf^b, a=p/d, b=q/d. Then

    Ainf(0,v)*partial_v Binf(0,v)
       =(b/a)*Ginf^b*partial_v Ainf(0,v).

Its remainder is zero. Polynomial division is compatible with the total-degree leading form, since fhat has the constant monic leading w-coefficient n. As Lambda<N, the total-degree-N part of That is therefore zero. Thus the opposite-end condition forces total_degree(That)<=N-1, with all repeated roots of Ginf allowed. It does not force the entire polynomial to vanish. The sharper upper side of (B) already implies this since alpha*g>=1.

On the additional pure-opposite stratum, every nonleading coefficient monomial has i<=d-1. A term of total deficit D then loses at least ceil(D/n) from its maximum x-degree. This can sharpen (B), but positive-degree intervals remain; no conclusion T_t=0 follows simply by subtracting endpoint orders.

**First unsupported inference in route (c):** two-end integrality and these leading endpoint vanishings imply vanishing of all interior coefficients of That. The full scalar-window coupling with kappa invertible still has to supply that implication.

## Named prediction P2 — before CAS: a uniform zero-flux control

P1 extends for every even p>=4, q=2p-2, alpha=1, beta=3, Delta=2. Put H=X*Y^3+b*Y, P=H^p+a*H, Q=H^q and retain a,b,rho. Predict that the entire zero-flux canonical window is given by

    lambda_q=1,
    lambda_(p-1)=-2*(p-1)*a/p,
    lambda_0=(p-1)*a^2/p,
    lambda_(1-p)=-(p^2-1)*a^3/(3*p^3),
    lambda_(-p)=rho,

with other coefficients explicitly zero only in this family. For a!=0 its active gcd is 1<2=gcd(p,q). Predict the exact quotient numerator

    T=-6*(p-1)^2*a^3/p^2 * (3*t^2+b/z),
    That=-6*(p-1)^2*a^3/p^2
              *(3*x^(6*p-6)*w^2+b*x^(6*p-5)).

Hence T has degree two when a!=0, while That vanishes at both hatted leading endpoints and the full marked ideals hold. All a=0, b=0 and rho strata will be checked without inversion. With a,b nonzero, the homothety minor at deficits 2 and 3(p-1) is 3*p*(p-1)*a*b/z^2, not zero.

## Increment 4: first exact replay and a sharper discriminator

P1 and P2 passed the first exact replay: 79 PASS / 0 FAIL, Python 3 / SymPy 1.14. The checker includes the full hatted coefficient window, both complete marked ideals, both integral endpoints, direct plane/source Jacobians, all forcing moments, and an independent Euclidean-residue calculation. It explicitly rejects the control with kappa*nu-1=-1. The required B7/B9/B10/B14/A17 and all-p controls also passed at their recorded scopes.

The control is not evidence against the nonzero-flux containment. In fact its boundary parametrization (H^p+aH,H^(2p-2)) is immersed for a!=0, so it should not be mistaken for the remaining cuspidal branch in the broader programme. The next discriminator deliberately keeps a common critical point instead.

## Named prediction P3 — before computing: cuspidal, global, strict-gcd control

For every even p>=4 let q=2p-2 and retain alpha=1,beta=3,Delta=2. Set

    H=X*Y^3+b*Y, P=H^p+a*H^(p-1), Q=H^q,
    D=t^3+(b/z)*t, A=D^p+a*D^(p-1), B=D^q.

For 1-p<=r<=q, predict the exact Magnus coefficients

    lambda_r=(q/r)*binom(-r/p,q-r)*a^(q-r),  r!=0,
    lambda_0=(-1)^q*a^q/p,
    lambda_(-p)=rho (arbitrary).

Predict all pre-scalar/scalar rows zero, all actual polynomial support and endpoint conditions valid, and active gcd 1<2 for a!=0, since lambda_(q-1)=-q*a/p. Unlike P2, the boundary derivatives share H^(p-2), so the cusp is retained.

Writing

    C=q*(p-1)^q*a^(q+1)/p^(q+1),

predict

    T=-3*p*C*D^(p-2)*D_t,
    deg_t T=3*p-4=n-beta-1 for a!=0,
    S_1=S_2=0, S_3=-3*C.

In hatted coordinates, Rhat=w^3+b*x*w and

    That=-3*p*C*x^(4*p-2)*Rhat^(p-2)*Rhat_w.

This vanishes at both leading endpoints but is not zero. At p=4,

    C=2187*a^7/8192,
    S_3=-6561*a^7/8192,
    T=-(6561*a^7/2048)*D^2*(3*t^2+b/z).

Predict the nonconstant-scaling minor Omega_(2,3)=3*p*a*b/z^2. This is a sharper degree-bound hostile control, still with zero flux and therefore still excluded by exactly the nonzero-flux generator among the coefficient conditions listed above (when a!=0). No actual Keller counterexample is claimed.

## Increment 5: uniform proof of the sharper control

**AUTHOR PROOF, scoped zero-flux obstruction; no independent review or repository promotion.** The P3 derivation works in fact for every tuple

    0<alpha<beta, gcd(alpha,beta)=1, Delta=beta-alpha>=2,
    q>p>=2, p not dividing q, d=gcd(p,q)>=2,

with actual active gcd g=1. This includes g*Delta>2 and arbitrary component-degree gcd d. It is not a new fixed-tuple search.

### Named prediction P4, before the final symbolic replay

For a,b in C, set

    H=X^alpha*Y^beta+b*Y,
    P=H^p+a*H^(p-1), Q=H^q,
    D=t^beta+b*z^(-alpha)*t,
    Rhat=w^beta+b*x^(Delta-1)*w.

Keep exactly the general Magnus formula in P3 (now with arbitrary q), including free rho=lambda_(-p). Predict

    C=(-1)^q*q*(p-1)^q*a^(q+1)/p^(q+1),
    T=-beta*p*C*D^(p-2)*D_t,
    S_1=...=S_(beta-1)=0, S_beta=-beta*C,
    deg_t T=n-beta-1 (a!=0),
    That=-beta*p*C*x^((q+1)*Delta)*Rhat^(p-2)*Rhat_w.

The exact hatted orders for a,b nonzero are

    ord_(x,w) That=Lambda-1,
    total_degree That=N-alpha*(q+1),

and both leading endpoint values of That are zero. The scaling minor is

    Omega_(beta-1,beta)=alpha*beta*p*a*b*z^(-alpha-1).

#### Proof of the whole finite window, not a truncated guess

Use an independent one-variable symbol s and set A0(s)=s^p+a*s^(p-1). The monic formal root W=A0(s)^(1/p)=s+O(1) has a unique compositional inverse s=s(W). Expand s(W)^q=sum_(r<=q) lambda_r W^r. Formal residue change of variable and integration by parts give, for r!=0,

    lambda_r=[W^-1]s(W)^q*W^(-r-1)
      =(1/p)[s^-1]s^q*A0'(s)*A0(s)^(-r/p-1)
      =(q/r)[s^-1]s^(q-1)*A0(s)^(-r/p)
      =(q/r)*binom(-r/p,q-r)*a^(q-r).

This uses only the integer r!=0. For the r=0 stratum there is a separate calculation, not a limit or division by r:

    lambda_0=(1/p)[s^-1]s^q*((p-1)/s+1/(s+a))
            =(-1)^q*a^q/p.

Keeping r>=1-p leaves an exact formal remainder O(W^-p). Replacing W by A^(1/p), with s replaced by the whole moving polynomial D, gives

    sum_(r=1-p)^q lambda_r*A^(r/p)-D^q=O(t^(-beta*p)).

Adding arbitrary rho/A changes only order -n and later. Thus B=D^q and every required pre-scalar/scalar row is zero. The omitted tail is retained with a proved order bound; it is not set to zero. Since lambda_q=1 and lambda_(q-1)=-q*a/p, a!=0 gives

    gcd(p,{active r})=gcd(p,q,q-1)=1<d.

No Kummer sector has been erased.

#### Proof of every support and endpoint assertion

The full hatted polynomials are

    Ahat=Rhat^p+a*x^Delta*Rhat^(p-1), Bhat=Rhat^q.

Rhat has total degree beta and marked order at least Delta; for b!=0 its marked order is exactly Delta. Therefore Ahat and Bhat lie in their full marked ideals and have total degrees n,m. Since Delta-1>=1, their x=0 endpoints are w^n,w^m. At total degree n,m only w^n,w^m remain, so both opposite integral endpoints are pure too. These statements imply all the original rectangles and signed strips by the exact dictionary already proved. Depression holds because the first possible deficits of A are beta-1>=2 and beta>=3. Both P,Q are literally polynomials in H, so their Jacobian is zero.

The complete boundary derivatives are

    A0'=s^(p-2)*(p*s+(p-1)*a), (s^q)'=q*s^(q-1).

For a!=0 their gcd is s^(p-2), so the common critical point is retained (the tuple conditions in particular force p>=4). The a=0 stratum has a larger gcd; it is retained rather than divided out.

#### Proof of the forcing formula without any nonzero-flux inverse

For a monic D of degree beta, ordinary polynomial division gives

    rem_((A0(D))_t)(A0(D)*(D^q)_t)
       =D_t * (rem_(A0')(A0(s)*q*s^(q-1)))|_(s=D).

The remainder degree is strictly less than deg((A0(D))_t)=n-1, so no extra hidden remainder occurs. In the inner division, factor s^(p-2). The remaining divisor is p*s+(p-1)*a and the remaining dividend is q*s^q*(s+a). Its exact remainder is the value at s=-(p-1)*a/p:

    q*(-(p-1)*a/p)^q*(a/p)=C.

Thus the inner remainder is C*s^(p-2), and formula (R) with sigma=0 gives T=-n*C*D^(p-2)*D_t. Its leading coefficient is -n*beta*C, proving its degree and S_beta=-beta*C by the perfect residue pairing. This proof involves only nonzero integers as denominators; it remains a polynomial identity at a=0 and at b=0.

The hatted transition D=z^(-beta*Delta)Rhat, D_t=z^(-(beta-1)*Delta)Rhat_w gives the displayed That. For a,b nonzero its lowest marked term has degree

    (q+1)*Delta+(p-2)*Delta+(Delta-1)=Lambda-1;

its highest total degree is

    (q+1)*Delta+beta*(p-2)+(beta-1)=N-alpha*(q+1).

Hence it has positive source-zero order and strict opposite degree loss, yet is nonzero with a positive w-degree. At b=0, its marked order increases and the same nonconstant numerator remains. At a=0, every forcing moment is zero, and the changed active gcd is accounted for. rho remains arbitrary in every case.

Finally a_(beta-1)=p*b*z^(-alpha) and a_beta=a; their exact logarithmic-derivative minor gives P4's nonzero value. This decisively refutes an attempt to derive common scaling from the marked conditions and the zero-flux canonical closure.

### Exact finite coefficient witness (p=4,q=6,alpha=1,beta=3)

At a=b=1,rho=0 the original pair is

    H=X*Y^3+Y, P=H^4+H^3, Q=H^6.

Equivalently Ahat=(w^3+xw)^4+x^2*(w^3+xw)^3 and Bhat=(w^3+xw)^6. All coefficients are given by these explicit polynomials. The complete Magnus list, in increasing r=-4,...,6, is

    (0, -160225/16777216, 1287/32768, -14421/131072,
     1/4, -1989/4096, 105/128, -77/64, 3/2, -3/2, 1).

Here S_3=-6561/8192 and deg_t T=8. Every coefficient condition in Increment 2 other than the nonzero-flux generator is satisfied, with eta=kappa=0, kappa0=0, and Ginf=v^6. For the active-gcd inverse equation choose its coefficient at r=5 as -2/3 and all others zero: (-2/3)*lambda_5=1. The flux-inverse equation is -1 for every nu. Consequently this is a finite exact witness against raw zero-flux closure containment, **not** a solution of I_actual and not the all-hypothesis counterexample requested in task (3).

## Increment 6: exact conclusion and ideal-theoretic boundary

Let I_raw denote the direct coefficient ideal of Increment 2 before adding kappa*nu-1, with p*Delta*eta-kappa still imposed, and with the stated source endpoint and active-gcd conditions included. This raw ideal is not asserted to define the Zariski closure of its nonzero-flux locus: it may have components entirely at zero flux. Let K be the ideal generated by all x-coefficients of Shat_j, 1<=j<=n-2 (equivalently by the coefficients of partial_w That).

The explicit P3 point proves

    K is not contained in radical(I_raw).

It therefore also refutes ordinary ideal containment into I_raw. The stronger uniform P4 proof shows that source rationality, both full marked ideals, both integral pure endpoints, a strict active gcd and a retained cusp coexist with nonzero forcing when flux vanishes. It supplies no finite point of

    I_actual=I_raw+(kappa*nu-1).

In an initial-fibre presentation P4 also has a vanishing derivative resultant, so it fails the justified H0-inverse equation. No regular actual source branch or legitimate M=T/c is assigned to it. The direct coefficient presentation did not impose that optional inverse independently; actual nonzero flux implies it.

**FIRST UNSUPPORTED INFERENCE, after the three requested attacks:**

    all coefficients of Shat_1,...,Shat_(n-2)
       belong to radical(I_actual),

or the stronger literal polynomial ideal membership certificate. Neither has been obtained. Equivalently, the nonzero-flux canonical coupling has not been shown to force the quadratic homothety minors in route (a), a t-degree bound <=0 in route (b), or the interior coefficient vanishings in route (c).

On accepting the quoted AUTHOR-PROOF scalar-multiplier boundary lemma, every complex point of I_actual would have partial_t T!=0. Thus the proposed vanishing on every actual point is equivalent to emptiness of I_actual, for each fixed tuple. Over C the latter is equivalent to I_actual being the unit ideal. This distinguishes set-theoretic implication (radical membership) from ordinary containment. The exact scalar-multiplier equation is a useful necessary target, but deriving it still requires a uniform actual-source emptiness argument; it is not supplied by the formal inverse or by either endpoint separately.

**Disposition of task (3).** No all-hypothesis nonzero-flux coefficient state was constructed, and no proof that all such states force zero forcing was obtained. P3/P4 are explicit global zero-flux controls with complete certificates, not a substitute for the requested all-hypothesis control. The conditional suffix of the scalar-multiplier lemma remains intact; G0 and unrestricted JC2 remain OPEN.

## Self-audit and verification scope

- Read-only source HEAD recorded during the lane: `e30a368e29617f057ea3329891cffb5f581e3088`, branch `chris`.
- All residue formulas use the perfect pairing and monic division, without root separation, discriminant inversion, a selected nonzero digit or saturation by a coefficient.
- The explicit nonzero-flux equation is compulsory for the actual problem. Its omission is exactly the raw-control failure, and is never used to claim a refutation of I_actual.
- B7 and the all-p nonzero-flux family remain on their nonrational coefficient cover and have g=gcd(p,q)=1; no actual marked acceptance is claimed. B9's degrees 4,3,1, its L=0 closure and actual-degree resultant are retained. B10 remains a tied-face control, not a full-window state. B14 has zero flux and no M normalization. A17 retains flux 3*kappa and its admissible cubic scalar term.
- P4's a=0, b=0, rho and repeated-root strata remain in the formulas. The strict-gcd stratum a!=0 is expressly separated from a=0, where the active gcd changes. No conclusion is transported from one stratum by division by a or b.
- The full polynomial scalar window is verified by an independent ordinary-Laurent recursion and by exact Euclidean residues. The universal P4 statement is supplied by the written formal-residue and polynomial-division proof, not by the finite replay count.
- One intermediate P3 check left an even symbolic power unsimplified. Rewriting the proved even sign before combining integer powers resolved the algebraic zero without changing the prediction or dividing by a. No mathematical failure was relabeled as a proof.
- No external geometry, web, other agent/model, repository edit, or state-changing git operation was used. All generated artifacts are confined to the designated scratch directory.

**Final mathematical replay:** `python3 -B check_candidate.py`, SymPy 1.14.0, **118 PASS / 0 FAIL**, exit 0. No additional finite tuple was sampled for the uniform P4 extension. The finite p=4,q=6 control tests the complete formulas against ordinary Laurent expansion, both hatted windows, plane support, endpoint integrality and Euclidean residues; the arbitrary-parameter result rests on the written proof.

One further exact scope check: the boundary parametrization in P4 is primitive, not merely an artificially ramified parametrization. Since C(s)/C(s^q) is the cyclic extension s->zeta*s, the subgroup fixing s^p+a*s^(p-1) for a!=0 satisfies zeta^p=zeta^(p-1)=1 and is trivial. Thus C(s^p+a*s^(p-1),s^q)=C(s). At s=0 the unique branch has vanishing derivative in both coordinates, so the stated cusp/common-critical-point control is literal. This is a boundary-curve statement; it does not imply the two-dimensional field identity C(R,P,Q)=C(X,Y), which the zero-Jacobian control does not have.

**Final artifact/provenance check, 20:08 UTC:** Python syntax, Markdown fences/whitespace and the 600-word report limit passed. The requested three deliverables exist; pre-existing harness prompt/log files in the scratch directory were left untouched. A first inventory assertion incorrectly assumed the directory contained only the deliverables; correcting that inventory assumption required no mathematical change. Concurrent external commits advanced `chris` after the recorded source HEAD. The forcing-multiplier, finite-reconstruction, residue-pairing, literal-front-end and horizontal-corner input files were unchanged across that advance; only PLAN/proof-graph entries for other concurrent lanes changed among those checked inputs. The repository working tree was clean at the final read-only status check. I made no repository changes. This lane ended within the 55-minute bound.
