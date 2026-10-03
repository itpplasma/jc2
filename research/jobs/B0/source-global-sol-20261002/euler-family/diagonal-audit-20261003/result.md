# Unrestricted diagonal-algebra and residue closure audit

Date: 2026-10-03. Read base: `5c3bb93b93607e140cfd01f085c54f2943ba8b15`.
Repository: `itpplasma/jc2`. Consumer: `B0_NEW_GLOBAL_INPUT`.
Status: **UNSUCCESSFUL UNIVERSAL-CLOSURE ATTEMPT; NOT A JC2 PROOF.**
Independent mathematical review and repository-wide gate: **NOT RUN**.
No canonical graph/queue changes. The main Bezoutian criterion is established
literature, not a claimed new theorem. This packet reconstructs its relevant
algebra and identifies the unsupported step in a proposed application of the
repository's radial local-finiteness argument.

## 1. Unchanged source; no selected degree, chart or root

Fix arbitrary P,Q in S=C[x,y] with P_x Q_y-P_y Q_x=kappa in C*, and
R=C[P,Q]. The two copies of the *same* source define the finitely presented
algebra

    C_source = S tensor_R S
             = C[x,y,u,v]/I,
    I=(P(x,y)-P(u,v), Q(x,y)-Q(u,v)).

This algebra is not asserted finite as an S-module. At a target point c,
the fibre algebra B_c=S/(P-c_1,Q-c_2) really is finite dimensional and
reduced, because the full Jacobian is invertible. At a centre in a
finite-etale open it has dimension mu=[C(x,y):C(P,Q)]. This choice never
changes a previously assigned Laurent parameter N; no such parameter is
used anywhere in the present argument.

Define a=x-u, b=y-v and polynomial divided differences

    p1=(P(x,y)-P(u,y))/(x-u),
    p2=(P(u,y)-P(u,v))/(y-v),
    q1=(Q(x,y)-Q(u,y))/(x-u),
    q2=(Q(u,y)-Q(u,v))/(y-v),
    B=p1*q2-p2*q1.

All four divided differences are polynomials of finite degree; there is
no localization at a or b. Write f=P(x,y)-P(u,v), g=Q(x,y)-Q(u,v).

## 2. Explicit all-degree polynomial certificates

Direct multiplication and the adjugate identity give

    f=p1*a+p2*b, g=q1*a+q2*b,
    B*a=q2*f-p2*g,
    B*b=-q1*f+p1*g.                                      (1)

On the diagonal u=x,v=y the matrix specializes to the actual source
Jacobian matrix. Consequently B specializes to kappa, and there are
explicit polynomials C,D with

    B-kappa=a*C+b*D.                                     (2)

For example take C=(B-B|_{u=x})/(x-u), and
D=(B|_{u=x}-kappa)/(y-v). Substitution into (1) proves the universal
certificate

    B*(B-kappa)=(C*q2-D*q1)*f+(-C*p2+D*p1)*g.              (3)

Thus e=B/kappa is an idempotent in C_source. It is the *diagonal*
idempotent, not necessarily the unit of the whole ring.

For completeness let J=(a,b) in C_source. Equations (1)-(2) give

    e*J=0, 1-e in J, J=(1-e)*C_source.

The diagonal evaluation C_source -> S has kernel J, and hence

    C_source = e*C_source x (1-e)*C_source,
    e*C_source is isomorphic to S.                       (4)

Every off-diagonal point (z,w) with F(z)=F(w), z!=w, has e(z,w)=0;
on a diagonal point it has value one. The desired additional statement is

    1-e=0 in C_source,
    equivalently B-kappa belongs to I.                   (5)

Equation (3) does NOT establish (5). It establishes only idempotency.
If (5) is established on the actual characteristic-zero polynomial
source, (1) forces a=b=0 in the quotient, so no distinct source points
have the same image. The standard injective-polynomial-endomorphism
terminal theorem then gives a polynomial inverse. Conversely a polynomial
inverse expresses a and b as I-combinations and implies (5).

This is a full-source equivalent criterion, not a new sufficient premise
that has been proved to hold. McKean's published Bezoutian/injectivity
results explicitly recognize the corresponding reduced-fibre criterion.
The certificate above is supplied directly and does not depend on an
unread theorem proof.

## 3. What the genuinely finite fibre object says

At a full retained target centre c, B_c is the product of mu copies of C.
The induced algebra on two copies of the fibre is therefore

    B_c tensor_C B_c = C^(mu^2).

Its e values are the mu diagonal entries one and all off-diagonal entries
zero. Thus multiplication by e has rank mu, while multiplication by
1-e has rank mu*(mu-1). The algebra and the idempotent are already finite;
the missing conclusion is that the latter rank is zero, not the existence
of a finite object.

Over a finite-etale target open, regarding the two-source algebra as a
module over the *first source*, its rank is mu, the diagonal factor has
rank one, and the complementary factor has rank mu-1. These are different
rank conventions and are not interchangeable.

## 4. Why the radial local-finiteness theorem does not close this

The actual commuting dual derivations D_P,D_Q have diagonal lifts to
C_source, acting on a pure tensor by

    delta_P(s tensor t)=D_P(s) tensor t+s tensor D_P(t)

and similarly for Q. The lifts respect the relations since they
annihilate f and g. The centred radial lift also descends.

Every derivation delta of *any* commutative ring kills every idempotent:
from delta(e)=2e delta(e), first multiply by e, then substitute back, to
obtain delta(e)=0. Thus

    delta_P(e)=delta_Q(e)=E_c(e)=0                        (6)

is automatic. It cannot establish e=1.

The prior radial result S_locally-finite(E_c)=R relies on S being embedded
injectively in its completed local ring at one retained source point.
The proposed extension to C_source has no such injectivity. Completion at
one point of the diagonal kills the entire (1-e) factor. Hence e looks
identically one in that completion whether or not the complementary
component exists. Local data there cannot distinguish the two situations.

Even more basically, on the reduced finite fibre algebra all derivations
vanish. The existence of a finite-dimensional invariant span of e there
is not the prohibited finite subspace of the different S/R or Weyl defect
modules used in previous no-go results. The rings, actions and denominators
must not be silently changed.

**The attempted implication finite + horizontal + diagonal value one ->
globally one is unsupported.** Assuming connectedness of C_source would
make the idempotent trivial, but that connectedness is already an equivalent
form of the missing injectivity statement in this setup.

## 5. Exact controls delimiting the conclusion

### 5.1 A real polynomial automorphism can have nonconstant raw B

For P=x+y^2, Q=y+(x+y^2)^2, both inverse compositions are polynomial, yet

    B=1-(y+v)*(P(x,y)-P(u,v)).

Thus B is not constant as a polynomial in four variables. It is one only
in the correct quotient. Raw Bezoutian constancy is too strong, even on a
genuine entire-plane source. The verifier checks direct ideal-membership
certificates on more triangular compositions as well.

### 5.2 A characteristic-zero punctured-plane control has nontrivial e

On X=C* x C, for every n>=2 let

    P=x^n, Q=y/(n*x^(n-1)).

The Jacobian is identically one. The map is a connected degree-n finite
etale cover of C* x C; Q is not polynomial on the whole plane. Over (1,0)
the first and second source coordinates satisfy x^n=u^n=1, y=v=0, and

    e=(1/n)*sum_{j=0}^{n-1}(x/u)^j.

This is a nonzero idempotent not equal to one, though it is one on the
diagonal and killed by the descended derivations. It disproves the weaker
algebraic implication in Section 4, NOT the characteristic-zero plane
Jacobian conjecture. The missing whole-plane hypothesis is explicit.

### 5.3 The characteristic-free algebra cannot be the entire proof

In characteristic ell>0, F=(x-x^ell,y) is a polynomial plane Keller map
with ell points over a general target point. Its idempotent is

    e=1-(x-u)^(ell-1).

It has the asserted diagonal/off-diagonal values. In characteristic zero
the same formula has nonconstant Jacobian and is not a Keller map. These
are mutation controls, not characteristic-zero source witnesses.

## 6. Separate global residue attempt

For the normalized positive weighted Euler lift E=alpha(P-c1)D_P+
 beta(Q-c2)D_Q, the equilibrium ideal is (P-c1,Q-c2), since the source
Jacobian matrix is invertible. At each retained equilibrium its linearized
matrix is conjugate to diag(alpha,beta). Therefore the sum of finite
local residues of dx dy/(E_x E_y) is

    #F^{-1}(c)/(alpha*beta),

and equals mu/(alpha*beta) only at a full retained centre. This formula
counts all the retained points but supplies no global upper bound.

Dropping infinity terms fails even on the all-degree polynomial
automorphism family F=(x+y^m,y), m>=2. At c=0 and alpha=beta=1,

    E=(x+(1-m)y^m) partial_x+y partial_y.

It has exactly one equilibrium and determinant one, so its finite residue
sum is one. The two component leading forms share the projective point
[1:0]. Thus the no-common-zero-at-infinity hypothesis of a direct
Euler-Jacobi vanishing argument is absent. The degree inequality alone
would wrongly predict residue zero for every m>=2. No conclusion about
a correctly retained and normalized infinity correction is claimed.

## 7. External all-degree approximation screen

The published 2026 Bisi--Dyszewski--Gantert--Johnston--Prochno--Schmid
paper gives exact coefficient bounds for homogeneous nilpotent-Jacobian
reductions and an exponentially improving factor from shuffle relations.
Its Theorem 5.4, equations (5.7)-(5.9), explicitly retains an exponentially
growing majorant. The authors explicitly distinguish approximation from
exact coefficient vanishing.

I considered combining this with the algebraicity of a formal polynomial
inverse. Exponential coefficient smallness does not imply polynomiality:
the inverse of t-t^2/16 has coefficients Catalan(k)/16^k, nonzero for every
k and bounded by 4^(-k). That example is not Keller; it refutes only the
proposed analytic inference from algebraicity and exponential decay.

A bound relative to an arbitrary coefficient-norm majorant is not a bound
relative to the series' actual singularity radius. No bootstrap replacing
one by the other, no exact shuffle identity, and no legitimate reduction
of all plane sources to a proved finite nilpotency class was obtained.
The higher-dimensional homogeneous reduction is not a plane source change.

## 8. Quantified before/after and disposition

Before: unrestricted JC2 and the all-source boundary/sign obstruction
are open at the pinned repository state.

After: they are still open. The new check identifies the missing step in
an attempted tensor application of the radial theorem and documents an
explicit all-degree certificate for a known diagonal idempotent. It does
not prove that the idempotent is one, that all boundary modules vanish,
or that the marked finite-ramification upper allocation holds.

This is **NO NEW GLOBAL CONTRADICTION**, not a green-node promotion, a
selected q,N exclusion, a proof-percentage increase or an unverified
claim that only routine assembly remains. The finite tests establish
identities and controls, not the unrestricted vanishing theorem.
