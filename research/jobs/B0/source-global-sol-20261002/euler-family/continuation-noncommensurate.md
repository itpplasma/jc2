# Noncommensurate weights: exact valuation selector and compatible obstruction

2 October 2026. Actual-source family continuation, Sol-only.
Outcome: irrational weights select transverse poles at every ramified
missing prime over the target torus; one simultaneous algebraic family
shows monodromy compatibility is no contradiction. The source-to-finite
torus-cover bridge remains missing. No B0 sign or inverse producer.

## Frozen inputs and arbitrary source

HEAD: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full tracked `git diff --binary HEAD` SHA-256, staged and unstaged:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Input hashes recorded before writing:

* Mathematical contract:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
* Untracked preceding primitive audit:
  `33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf`.
* Reviewed weighted-Euler Laurent-control packet:
  `3c4535b370b39bb371d4a110cdd995cf90ec137369e1a572e5d140eac16f3928`.

Let P,Q in S=C[x,y] be ANY pair with J(P,Q)=kappa!=0. Put R=C[P,Q],
K=Frac(R), L=Frac(S), mu=[L:K], A=the integral closure of R in L.
Use C_P=P D_P and C_Q=Q D_Q for the commuting scaling fields, avoiding
the contract's A notation for normalization. Then

    [C_P,C_Q]=0, div(C_P)=div(C_Q)=1,
    E_(r,s)=r C_P+s C_Q.

Both dual translations and all these fields are polynomial on X=Spec S.
The actual map X->Y=Spec A is an open immersion by normal quasi-finite
factorization; pi:Y->Spec R is finite. Missing primes belong to Y\X.
Regularity of a derivation on X says nothing yet about its extension to A.

## 1. One two-parameter algebraic formal family already covers all weights

At the generic source point there is a unique formal branch near
(lambda,nu)=(1,1) solving

    P(x_(lambda,nu),y_(lambda,nu))=lambda P(x,y),
    Q(x_(lambda,nu),y_(lambda,nu))=nu Q(x,y).

Constant nonzero Jacobian gives its formal coefficients in S. Generic
finite base change makes the coordinates algebraic over L(lambda,nu),
with degree at most mu. Uniqueness gives the formal multiplicative
group law in TWO parameters. For any r,s, including irrational ratio,
lambda=exp(rt), nu=exp(st) yields the formal E_(r,s) flow.

Thus compatibility of every rational direction and an irrational
direction is automatic locally. Distinct directions do not give distinct
independent global actions; they are restrictions of this same branched
algebraic family. A formal group law does not extend across its finite
parameter discriminant or across source points at infinity.

At an actual retained center-zero, if r/s is irrational, every meromorphic
invariant germ of E_(r,s) is constant. The common-cofactor argument of the
primitive audit works formally: invert the nonzero weights ri+sj to
remove the common nonconstant cofactor. Same-weight monomials are unique
when r/s is irrational, so the numerator and denominator become constant
multiples of the same monomial. Hence the global rational invariant
field is C. More generally rational eigenfunctions are constant multiples
of P^i Q^j with integers i,j. This removes a scalar rational-first-integral
route; it does not certify completeness of the two-parameter family.

## 2. Irrational weights are transverse to every noncoordinate divisor

Let D=(f=0) be an irreducible target divisor meeting T={PQ!=0}, with
f in C[P,Q] irreducible and nonconstant. Take nonzero r,s with r/s
irrational. Then V=rP partial_P+sQ partial_Q is NOT tangent to D.

Proof: tangency would imply f divides V(f). Ordinary polynomial degree
gives V(f)=a f for a constant a. Distinct monomials have distinct V
weights when r/s is irrational; thus an eigenpolynomial is one monomial.
An irreducible monomial divisor is P=0 or Q=0, contrary to D meeting T.
This proof is global in the target polynomial ring, with no genericity
selection among a finite list of divisors.

For arbitrary weights, the tangent directions at D lie in the linear
kernel of

    (r,s) |-> r P f_P+s Q f_Q modulo f,

a map C^2->C(D). At most a one-dimensional subspace is tangent. No
noncoordinate D is tangent to both independent scaling directions.

Let w be an actual normalization prime over D with normal ramification
a>1. In the tame completed DVR, after an unramified coefficient extension
and absorption of a unit, choose tau with pi^*f=tau^a. At its generic
point, a transverse target derivation has w(Vf)=0. Its unique field lift
therefore satisfies

    E(tau)=pi^*(Vf)/(a tau^(a-1)),
    ord_tau E(tau)=1-a.

This is a time-parametrized pole of order a-1, not a statement about the
saturated foliation. Irrational E_(r,s) has that pole at EVERY ramified
missing prime over a noncoordinate target divisor. At an unramified
missing prime it can instead be regular and transverse on Y, while its
orbit still exits X by hitting the omitted divisor at finite time.

The selector exposes the obstruction; it does not contradict source
polynomiality. All such primes lie outside X, where x,y or other source
functions may have poles. Showing that the dual derivations preserve A,
or showing that X contains every encountered prime, is still missing.

## 3. Same-source control: all directions have compatible monodromy

Use the ONE existing Laurent source, n>=2,

    S_laur=C[x,y,1/x], P=1+x^-n, Q=-x^(n+1)y/n,
    J(P,Q)=1.

Its scaling fields extend polynomially to the entire plane and satisfy
the same commutator and divergence identities:

    C_P=-(x^(n+1)+x)/n partial_x
        +(n+1)(x^n+1)y/n partial_y,
    C_Q=y partial_y,
    [C_P,C_Q]=0, div(C_P)=div(C_Q)=1.

Every E_(r,s), rational or irrational, is polynomial with divergence r+s.
Its SINGLE simultaneous algebraic formal scaling branch is

    D=lambda+(lambda-1)x^n,
    x_(lambda,nu)=x D^(-1/n),
    y_(lambda,nu)=nu y D^((n+1)/n).

The branch divisor D=0 is independent of nu. Substitution
(lambda,nu)=(exp(rt),exp(st)) produces compatible finite-time branch
points for every r!=0, regardless of s/r. Noncommensurateness does not
cancel them or impose inconsistent deck transformations.

In normalizer coordinates t=1/x, the same actual cover is

    P=1+t^n, Q=Q,
    Y=Spec C[t,Q], X_laur={t!=0}.

The missing prime t=0 lies over the torus divisor P=1, with ramification
a=n. The irrational-weight lift obeys

    E(t)=(r/n)(t^(1-n)+t), E(Q)=sQ.

This exactly matches the valuation pole theorem. The monodromy t->zeta t,
zeta^n=1, is shared by all directions of the same two-parameter family.

Precise dropped actual-source row: D_Q=-n x^(-n-1)partial_y is not
polynomial on the whole plane, and nu_(x=0)(P)=-n. D_P is polynomial.
The control also has an extra whole-plane saddle. It is not a Keller
counterexample retaining the full source; it refutes the proposed
monodromy-incompatibility shortcut using scaling fields alone.

## 4. Scoped finite-etale torus suffix and the exact missing premise

If the actual source over T were a finite connected etale cover, it
would correspond to a finite-index lattice Lambda in pi1(T)=Z^2. The
pullback of a cocharacter (r,s) is connected exactly when its image
generates Z^2/Lambda. Actual pencil primitivity for every coprime positive
1<r<s would then force that finite quotient to be trivial.

For completeness: a noncyclic quotient cannot be generated by one
cocharacter. For a nontrivial cyclic quotient, choose a quotient F_p
and its nonzero character (a,b). There is a primitive positive vector
(r,s), 1<r<s, killed by that character. If b=0, use (p,pk+1). If b!=0,
choose r=p+1 and s>r, s=-a/b modulo p, and s coprime to r;
the last condition is achievable by the Chinese remainder theorem.
That vector cannot generate the finite quotient. This proves the scoped
degree-one suffix without a rank or numerical budget heuristic.

The actual source is only quasi-finite over T. Its finite normal
completion may ramify along a nonproper divisor inside T, and it may
contain omitted unramified primes. The Laurent control exhibits exactly
the first failure. Applying the lattice consumer before excluding BOTH
failures would assume the missing global producer.

Terminal gain: irrational weights give an exact all-divisor transversality
selector and expose ramified time poles. Exact no-go: compatible rational
and irrational algebraic formal directions alone do not remove them.
Residual obligation: use full polynomial dual translations on the actual
plane to prove extension/retention at every finite-unit normalization
prime, or supply a different source-global obstruction. No local-finiteness,
algebraic-action, finite-integral, or marked-sign premise is supplied here.
