# Nonprimitive Hamiltonian: exact normalization and essential algebraic tail

MODE / RESULT: DISCOVER / FALSIFY -> lawful finite normalization, exact
residual obstruction, and scoped no-go for bare composite-root extraction.
2 October 2026. No terminal JC2 theorem; controller alone promotes evidence.

## Frozen frontier and scope

Base HEAD: c1c29825dff433d08cee155457c924f756b33006.
Read the reviewed general-hamiltonian.md (SHA256
3d7009f1f953e2bb23195a186ff38a2852fce0a4a8089556cb3987e224ee7d47)
and mathematical-contract.md (SHA256
9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5).
Inherited degree/coordinate and fixed-coordinate mate facts are identified
below; they are not claimed as newly proved project progress.
No repository edit, commit, push, protected-host or cluster access.

Retain ONE arbitrary actual polynomial Keller pair in S=C[x,y],
R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K], with

    d=r*g, e=s*g, 1<r<s, gcd(r,s)=1, g>=1,
    p>q>=2, gcd(p,q)=1, M=x^p*y^q, D=p+q,
    P_top=M^d, Q_top=beta*M^e, beta*kappa!=0,
    J(P,Q)=kappa.

Every other P monomial has i<dp,j<dq; similarly for Q. In the double
completion B=C[[X,Y]][X^-1,Y^-1], X=1/x,Y=1/y, use only the reviewed

    rho=P^(1/d)=M*(1+XY*f1)^(1/d),
    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta,
    Q=Phi(rho)-delta,
    delta=C*xy*M^-d*(1+XY*h1), C=-kappa/[d*(p-q)],
    H=F(rho)+bxy+c_*+tau, tau in (X,Y)*C[[X,Y]],
    F(T)=sum_(j<e) d*(j-e)*c_j*T^(d+j)/(d+j),
    b=-kappa*[(d+e)*p-1]/(p-q).

The first question is N=d+max{j<e:c_j!=0}>1. For this complement, H
approximates F(rho), not rho. No principal root W is assumed. No series is
evaluated on a missing branch; all original source coefficients remain.

## 1. Exact bounded target normalization, as a separate lemma

Use the inherited weighted-coordinate lemma in docs/target-coordinate-minimum.md
only on KNOWN target automorphisms. It gives deg A(P,Q)=gD*wt(A) for
coprime target weights (r,s). After ordering outputs, any automorphism
whose evaluated component degrees are bounded by (dD,eD) is exactly

    P'=alpha*P+b0,
    Q'=gamma*Q+f(P), alpha*gamma!=0, d*deg f<e.     (1)

Indeed the smaller weight bound forces P'=alpha P+b0. The constant
nonzero target determinant gives partial_Q Q'=gamma, and d not dividing
e makes the upper degree bound strict. These are actual invertible
polynomial changes. The complete bounded-orbit proof is frozen separately
in target-normalization.md. No known total-degree minimum is claimed anew.

## 2. A finite lawful reduction of N, and its exact stopping condition

For P'=P+t, rho=(rho'^d-t)^(1/d) formally with leading monomial M.
For every retained exponent j>=1-d,

    c'_j=sum_(k>=0,j+kd<=e)
          c_(j+kd)*binom((j+kd)/d,k)*(-t)^k.       (3)

Terms below the cutoff have exponent<=-d and merely alter the deeper
XY gap unit. In particular c'_(e-d)=c_(e-d)-(e/d)*beta*t. Set

    t=(d/e)*c_(e-d)/beta,                         (4)

then remove all nonnegative multiples of d by an actual Q shear f(P').
There is no negative multiple of d in the retained interval [1-d,e-1].
The canonical finite Phi now has

    c_(e-d)=0, c_j=0 for 0<=j<e and d dividing j.   (5)

These moves keep component degrees, R,S,K,L, and the Keller condition;
a chosen generic target center may change, so old marked consumers are
not transported. Actual Hamiltonian adapters make the reduction concrete:

    Q'=Q+f(P): H'=H+G(P), G'(Z)=dZ*f'(Z)-e*f(Z),
    P'=P+t:   H'=H+d*t*Q,                        (6)

up to constants. Thus top N divisible by d is removable by Q shear,
and top N=e is removable by (4). Each such top removal strictly lowers N.

Among canonical bounded-degree frames, the translation parameter is zero:
a nonzero b0 in (1) reintroduces c_(e-d). Q shears are zero as well because
canonical residue class zero is empty. Only scalings remain,

    c'_j=gamma*alpha^(-j/d)*c_j.                  (7)

Therefore nonzero canonical coefficients cannot be eliminated. The
canonical largest lower exponent minimizes N throughout this bounded
orbit. It satisfies

    1<=N<=d+e-1, d does not divide N, N!=e.         (8)

For example d=2,e=5 has a formal already-canonical Phi=beta*T^5+a*T,
a!=0, with N=3. This is a transformation-algebra control, not an actual
Keller source. It shows why these legal operations do not force N=1.

The divisor h_Phi=gcd(d,{j:c_j!=0}, including e) is invariant under (1):
translation shifts exponents only by d, Q shears affect residue zero,
and both directions are invertible. It divides g and N. In particular
h_Phi>1 forbids primitive N=1 in this orbit, without proving such a source
exists. This divisor is not mu or the Hamiltonian-tail divisor below.

## 3. Actual source-root carrier with coherent fields and unchanged mu

Fix Omega=Frac(C[[X,Y]]), which contains L and the chosen formal root.
Inside ONE field Omega put

    U=L(rho), V=K(rho), K subset L subset U,
    K subset V subset U.                         (9)

The actual Keller P cannot be a proper power in S: P=A^n,n>1 would make
J(P,Q)=n*A^(n-1)*J(A,Q) nonconstant or zero. U contains all roots
zeta*rho of T^d-P, so U/L is Galois with cyclic group of some order
m_root dividing d. If m_root<d, rho^(m_root) is fixed and belongs to L.
It is integral over normal S, since its (d/m_root)-th power is P, and
would give a prohibited proper power in S. Thus

    [U:L]=d.                                    (10)

The Jacobian makes P,Q algebraically independent, hence R=C[P,Q] is a
polynomial ring and K=C(P,Q). T^d-P is Eisenstein at prime P in R, so
it is irreducible over K and

    [V:K]=d,
    L tensor_K V = L[T]/(T^d-P) = U,
    [U:V]=[U:L]*[L:K]/[V:K]=mu.                  (11)

All d symbols in (10)-(11) concern auxiliary root extensions; none is an
identification with mu. Set

    R'=C[rho,Q] isomorphic to C[T,q],
    S'=S[T]/(T^d-P) = S tensor_R R'.             (12)

The algebraic independence of rho,Q follows from trdeg V=2. The chosen
embedding T->rho identifies S' with a subring of U; irreducibility over
L proves it is a domain. Monicity gives a finite free degree-d cover
sigma:Z=Spec S' -> X=Spec S. The hypersurface is smooth: its gradient is
(-P_x,-P_y,dT^(d-1)), and P_x,P_y never vanish simultaneously because
J(P,Q)=kappa. Consequently S' is normal and is the integral closure of
S in U. This is an ACTUAL smooth finite cyclic source-root surface.

The square with source map F:X->Spec R and target root map
pi:Spec R'->Spec R, (T,q)->(T^d,q), is Cartesian. The induced map
F':Z->Spec R' is etale, being the base change of the actual Keller map.
Its generic degree is exactly mu by (11). F' is finite IF AND ONLY IF F
is finite: one direction is base change; in the other, R' is finite over R
and S is an R-module direct summand of S' by the monic coefficient basis.
Thus this carrier does not by itself solve finiteness or invertibility. Both sigma and pi have mu_d deck action
T->zeta*T. F' is deck-equivariant; the deck action on S' fixes S, and
(S')^(mu_d)=S by the free basis 1,T,...,T^(d-1).

The original E=dP*X_Q-eQ*X_P has a well-defined regular lift

    E' restricted to S=E, E'(T)=kappa*T,
    E' restricted to R'=kappa*(T*partial_T+e*q*partial_q). (13)

The relation is preserved since E'(T^d-P)=d*kappa*(T^d-P). This lift
commutes with every deck transformation. No local-finiteness or
completeness assertion about E' on S' is made.

## 4. The tail is a genuine integral, nonrational source-root function

In S' define the ACTUAL element

    tau_alg=H-bxy-c_*-F(T),
    h_F=gcd(d,{k:[T^k]F!=0}).                    (14)

On the chosen embedding T->rho, tau_alg is exactly the reviewed formal
tau in (X,Y)*C[[X,Y]]. Thus it is integral over S, not an anonymous
formal remainder. Since rho is transcendental over C, the equality
F(zeta*rho)=F(rho) holds exactly for zeta in mu_(h_F). Subtracting the
actual polynomial H-bxy-c_* does not change the stabilizer. Galois
correspondence in U/L gives

    L(tau_alg)=L(rho^(h_F)),
    [L(tau_alg):L]=d/h_F.                        (15)

Moreover h_F<d for EVERY actual common-gap frame, before canonicalization.
If h_F=d, then F(rho)=f(P) is polynomial, so tau is a polynomial in S
and lies in the strictly negative quadrant; therefore tau=0. The field
identity then is E=X_f(P)+L0. EP=d*kappa*P gives L0(P)=d*kappa*P.
The diagonal ratios eta_x/kappa<0 and eta_y/kappa>d+e exclude constant
and linear P terms, contradicting nonzero J at the unchanged origin.
Thus uniformly

    h_F<d, [L(tau_alg):L]>=2, tau_alg not in L.    (16)

It cannot vanish or be a finite Laurent polynomial, and cannot be
rationalized on the original source. No h_F dividing g is inferred; h_F is not
h_Phi or mu. The normalization of S[tau_alg] is the smooth finite ring
S[rho^(h_F)]: it has the same field by (15), is integral over S[tau_alg],
and is normal by the hypersurface gradient argument with exponent d/h_F.
This names an honest normal carrier for the residual tail. E' preserves
this smaller ring since E'(rho^(h_F))=h_F*kappa*rho^(h_F). Its target
root ring C[rho^(h_F),Q] likewise gives an etale base change of unchanged
generic degree mu, by the same tower argument with d replaced by d/h_F.

No assertion that Z is A2, that T,Q are source polynomial coordinates,
or that tau is regular at every projective infinity point follows. Its
negative-quadrant expansion describes only the chosen double-infinity
branch, not the complete boundary of Z.

## 5. Exact failure of bare coprime-composite extraction

Take d=3,p=3,q=2, M=x^3*y^2,z=X^2*Y^3, and

    P=M^3*(1+z+z^2/6)=x^9*y^6+x^7*y^3+x^5/6,
    rho=M*(1+z+z^2/6)^(1/3), F(T)=T^2.

Then gcd(d,support F)=1 and the first southwest coefficient is zero, but

    rho=M+x/(3y)+(quadrant-negative tail),
    F(rho)=x^6*y^4+(2/3)*x^4*y+(quadrant-negative tail).

The exact z^2 coefficient of the 2/3 power is zero. Hence F(rho) has the
required polynomial approximation while rho cannot: no polynomial can
absorb x/y. This is a NON-Keller control, deliberately retaining the
bare composite hypothesis only. For the compatible slot e=4,c_(-1)=-2/15,
the actual required Phi would have leading beta*rho^4. Its uncancellable
term 2*beta*x^6/(81y) rules out polynomial Q. Lower powers cannot cancel
it because the exponent map (j,k)->(3j-2k,2j-3k) is injective; delta is
strictly deeper in both coordinates. Thus full joint Q polynomiality is
exactly the omitted source adapter. No synthetic Keller pair is claimed.

## 6. First remaining gap and disposition

For fixed actual P, the inherited Keller centralizer theorem gives
ker J(P,-)=C[P]. Any repaired polynomial mate of P must therefore be
Q+f(P), already covered by (1); correcting H into a new fixed-P mate
cannot supply a degree-lowering output. Bare H itself has

    J(P,H)=d*kappa*P-(d+e)*kappa*x*P_x,

so it is not a Keller output. The centralizer statement is inherited from
reviewed source-end-pole-removal-20260926.md and its fresh 20260930 review;
no new claim about irreducibility of every special fiber is used.

The first unresolved implication is to use FULL polynomial P,Q on the
actual source or its finite cyclic carrier to eliminate residual canonical
N>1 with (16), or produce a different lawful source replacement. The autonomous polynomial source/
target normalization above stops exactly at (8); the isolated composite
gcd/subresultant extraction bridge is falsified even when h_F=1.
No cofactor renormalization, Stafford simplicity, coordinate W, inverse,
conductor allocation, properness, or JC2 conclusion follows from this packet.
The q=1/resonant and symmetric complements remain outside the input scope.
Independent bounded children reconstructed target equality, coefficients,
counterexample, Kummer fields, and source-root base change. The Kummer/tail
subproof has an additional fresh Luna audit; the combined candidate and
base-change adapter still require controller review. Exact controls are
recorded separately. No repository mathematical status is promoted.
