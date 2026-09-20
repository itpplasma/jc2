# D0-13: finite normal maps, exact algebraic completion, and the native field defect

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: NOVELTY-UNRESOLVED; elementary integrality/degree arguments are not
claimed as historically new. No polynomial Keller counterexample is supplied.

## Checkpoint and construction contract

Pre-write live main: d98ef466c83b52e9cf5dd1ef390681ccaf93be5e, read twice.
The comparison from a33366bfbadf4702cc4ad25a535e3544552613f8 was inspected.
It includes D0/12 (author commit 5b3ade6a4c51750fed9e1cf408166b041890559a),
and new Luna reviews of D0/02, D0/06-reflection-odd, and D0/07. Their scope
and verdicts were read: the old balanced-family, reflection-odd family, and
monic-r results pass at scope. They do NOT review this note or D0/12.
Changed AGENTS and relevant workflow text were reread. No reviewed result
from another lane is used below, and no shared dashboard is modified.

CLAIM: construct an EXACT algebraic/formal bracket-one extension of arbitrary
immersed polynomial boundary data; then prove that the entire straight-normal
reconstruction mechanism cannot be rationally transported to any normal
constant-unit polynomial source. For the explicit nodal model, supply actual
original polynomial approximants with a full exact Jacobian defect and a
proof that the algebraic exact solution is not even in C(x,y).

This is not a finite-jet candidate accepted as a solution. Its rational/native
failure is part of the theorem. The materially changed next construction
must use a NONFINITE or genuinely curved outer map, not merely longer scalar
normal corrections or rational reparametrizations of the same finite map.

## 1. General finite-factor obstruction

Let R be a normal integral finitely generated C-algebra with R*=C*, equipped
with a Poisson bracket R x R -> R. Let Psi=(Psi_1,Psi_2) be a finite dominant
polynomial map A2 -> A2 whose polynomial Jacobian Delta is nonconstant.

THEOREM FF. There are no rational h,t in Frac(R) such that

    P=Psi_1(h,t), Q=Psi_2(h,t) belong to R,
    {P,Q}=kappa in C*.

Proof. The last identity implies algebraic independence of P,Q in
characteristic zero, hence of h,t. Finiteness says h,t are integral over
C[P,Q]. Consequently they are integral over R and belong to R by normality.
The FULL chain rule now holds in R:

    kappa=Delta(h,t) {h,t}.

Both factors are regular, so Delta(h,t) is a unit and therefore a scalar.
Algebraic independence makes C[H,T] -> R injective. A nonconstant Delta
cannot become a scalar. Contradiction.

This is an all-degree statement for arbitrary rational inner substitutions,
not a claim that every polynomial map or every failed constructor is finite.
It applies in particular to C[x,y] and to the smooth constant-unit ring R_n.
If source units are not constant, or if Psi is not finite, the proof does
not apply. These hypotheses will be explicitly changed in the next packet.

## 2. Every admissible polynomial straight-normal map is finite

Let f,g in C[t] have distinct degrees p,q>=2 and let a,b in C[t] satisfy

    a g'-b f'=1.                                           (1)

There is no bound on any of the four degrees. This is the exact boundary
immersion/normal-frame identity, not an assumed inverse of f or g.
Define

    Phi(h,t)=(f(t)+a(t)h, g(t)+b(t)h),
    c(t)=a(t)b'(t)-a'(t)b(t),
    D(t)=a(t)g(t)-b(t)f(t).                                (2)

THEOREM NF. Phi is finite dominant, has nonconstant Jacobian

    J_(h,t)(Phi)=1+c(t)h,                                  (3)

and no rational inner substitution can make both outputs regular with
constant nonzero bracket on a source R as in FF.

Proof of finiteness, with all leading cancellations retained. The polynomials
a,b are both nonzero: otherwise (1) would make f or g degree one. Write
A=deg a and B=deg b. Since p,q>=2, the top terms in a g' and b f' have
positive degree and must cancel. Therefore

    A+q=B+p=:M.

Their leading coefficients satisfy a_A q g_q=b_B p f_p. Hence the leading
coefficient of D is a_A g_q(1-q/p), which is nonzero because p!=q. Thus

    deg D=M>max(A,B).

If U=f(t)+a(t)h and V=g(t)+b(t)h, then

    D(t)-a(t)V+b(t)U=0.                                   (4)

The leading t-coefficient in (4) is a fixed nonzero complex number. After
dividing by that scalar this is MONIC over C[U,V], so t is integral. Also

    h=g'(t)(U-f(t))-f'(t)(V-g(t)),                          (5)

by (1). It follows that C[h,t] is finite over C[U,V]. Equation (3) shows
that U,V are algebraically independent, so this is a finite dominant map.

Finally c is not identically zero. If it were, b/a would be constant;
(1) then forces a,b to be constants. But two nonzero constant multiples of
f',g' of unequal positive degrees cannot differ by one. Thus (3) is
nonconstant. The last assertion is FF. QED.

The unequal-degree condition causes no loss for the intended surviving
boundary data after a suitable invertible linear target change: equal
leading degrees can be cancelled. If that operation produces a constant
or a degree-one component, D0/12 already gives injectivity on the source
line and excludes the R_n construction. No automorphism of a formal chart
is being substituted for that legal linear target operation.

NF removes arbitrary nonlinear scalar h and arbitrary rational t; it is
not just an affine ansatz in u or q. The restriction is that the two
components use ONE straight normal direction to the same polynomial curve.
There is no assertion that a general pair admits this rational factorization.

## 3. An exact algebraic completion exists, but in the wrong field

In independent variables q,t with {q,t}=1, solve

    h+(c(t)/2)h^2=q,  h=0 at q=0.                          (6)

There is a unique h in q C[t][[q]], obtained recursively since the h-derivative
at h=q=0 is one. Its explicit expansion is

    h=sum_(j>=1) (-1)^(j-1) Catalan_(j-1)
                         (c(t)/2)^(j-1) q^j.              (7)

Differentiating (6) at fixed t gives

    (1+c(t)h) partial_q h=1.

Thus the algebraic/formal pair

    Fhat=f(t)+a(t)h, Ghat=g(t)+b(t)h

satisfies its FULL bracket identity {Fhat,Ghat}=1, not just finitely many
rows. It has exactly the prescribed boundary (f(t),g(t)). Nevertheless it
is not a pair of rational functions in the original decoder field, and
passing to the native cyclic cover does not fix that defect.

### Exact source-field test for every n>=2

For R_n put w=1+ur and

    t=r/w=1/u-1/q^n.

These are identities in the specified fraction field, not polynomial
substitutions across w=0. Conversely

    u=q^n/(1+tq^n), r=t(1+tq^n), w=1+tq^n.

Therefore K=Frac(R_n)=C(q,t), and direct differentiation gives {q,t}=1.
The original field is the cyclic extension

    L=C(x,y)=K(D),  D^n=w=1+tq^n,
    x=q/D, y=(D-1)/u.

Its degree is n: w has a simple zero as a function of t over C(q), so it
is not a proper power giving a smaller Kummer degree.

The quadratic discriminant of (6) is

    d=1+2c(t)q.

It is not a square in K, since it has valuation one at the prime
q=-1/(2c(t)) in C(t)[q]. At that prime the Kummer element w has residue

    1+(-1)^n t/(2c(t))^n,

which is nonzero. Otherwise the polynomial identity
(2c(t))^n=(-1)^(n+1)t would hold, impossible for a nonzero polynomial c and
n>=2 by degrees. Thus v(w)=0 at this prime.

If n is odd, a cyclic extension of degree n has no quadratic subextension.
If n is even, its unique quadratic subextension is K(sqrt(w)). Were d a
square in L, K(sqrt(d)) would be this quadratic subextension, forcing d/w
to be a square in K. But v(d/w)=1. Both cases are impossible. Consequently

    sqrt(d) not in L,  h not in L.                         (8)

Both a and b are nonzero in K, so each of Fhat and Ghat separately would
recover h if it belonged to L. Neither output is even an original rational
function, let alone a polynomial. This is the exact source-algebraization
defect of the completed construction. There is no coefficient or support
cap in (8), and no finite-characteristic or numerical-root argument.

## 4. Explicit nodal instance with rational coefficients

Take

    f=t^2, g=t^3-t, a=-1, b=-3t/2, c=3/2.

Then (1) holds, and the boundary curve has the exact collision t=1,-1;
its tangent vectors there are (2,2),(-2,2). Its derivative never vanishes.
This passes the D0/12 first-normal-jet and nonembedding requirements.

The exact algebraic completion is

    h+(3/4)h^2=q,
    Fhat=t^2-h,
    Ghat=t^3-t-(3/2)t h,
    {Fhat,Ghat}=1.                                       (9)

The map Phi is finite of degree three: eliminating h gives

    t^3+(2-3U)t+2V=0,  h=t^2-U.                         (10)

Its Jacobian is 1+3h/2. Equation (8), here using d=1+3q, proves that (9)
does not lie in C(x,y) for ANY n>=2. It is explicitly NOT a Keller
counterexample despite its exact bracket and exact nodal collision.

## 5. Actual polynomial approximants and their WHOLE Jacobian defect

This produces a stronger negative control than the earlier line-embedded
jet controls. The approximants retain a nodal boundary and every fixed
native decoder collision, yet fail globally by an exact factor.

For arbitrary integers n>=2, m>=1, N>=1, put v=ur and define in R_n

    t_N=r sum_(j=0)^(N-1) (-v)^j,
    h_m(q)=sum_(j=1)^m (-1)^(j-1) Catalan_(j-1)
                                  (3/4)^(j-1) q^j,
    F_(m,N)=t_N^2-h_m,
    G_(m,N)=t_N^3-t_N-(3/2)t_N h_m.                    (11)

Every expression in (11) is a finite polynomial with rational coefficients.
No division by w, u or q is used in these actual candidate lists.

The exact identities, at all orders and all points, are

    {q,t_N}=1+(-1)^(N-1)(N+1)v^N,
    {F_(m,N),G_(m,N)}
      =(1+(3/2)h_m(q)) h_m'(q)
                     [1+(-1)^(N-1)(N+1)v^N].             (12)

For the first identity write S_N(v)=sum_(j=0)^(N-1)(-v)^j. Then
{q,v}=u(1+v), so the bracket is
(1+2v)S_N+v(1+v)S_N', which is the derivative of
v(1+v)S_N=v[1-(-v)^N]. The second identity is the ordinary full chain rule
for (9)'s polynomial outer map. No truncated bracket is substituted for it.

For the ORIGINAL polynomials

    P_(m,N)=F_(m,N)(phi_n)/n, Q_(m,N)=G_(m,N)(phi_n),

(12) is exactly their full Jacobian. Its difference from one is divisible
by x^min(m,nN), since q=x+O(x^(n+1)), v=x^n r, and
(1+(3/2)h_m)h_m'=1 modulo q^m. Hence arbitrarily deep true polynomial
source jets pass.

They are NEVER Keller pairs. The factor 1+3h_m/2 is nonconstant for every
m>=1, and the remaining factors are polynomials. On any value q_0 solving
1+3h_m(q_0)/2=0 the full Jacobian vanishes. Such a complex root exists;
q=q_0 is realized in the original plane by x=1,y=q_0-1. These are exact
algebraic critical certificates, not selected-point Jacobian tests.

At x=0 the source pair equals

    (n y^2, n^3 y^3-n y),

so the two distinct points (0,1/n),(0,-1/n) both map to (1/n,0), with
nonzero independent tangent directions after the harmless rescaling.
The separate decoder collision (1,0),(epsilon,epsilon^(-1)-1) is also
preserved. Neither collision compensates for (12)'s nonconstant Jacobian.

## 6. The exact normal-root obstruction for a hypothetical actual pair

Let an actual bracket-one pair on a normal constant-unit source have the
boundary values f,g and choose a,b satisfying (1). Its formal normal
parameter T near that boundary is a root of

    D(T)-a(T)G+b(T)F=0.                                  (13)

On the boundary T=t, the T-derivative of (13) is -1, so a unique formal
root exists with the prescribed boundary parameter. But (13) has NO root
in the source fraction field: a rational root would be integral by (4),
and (5) would reconstruct a rational straight-normal factorization, which
NF forbids. Thus source formal solvability here forces an algebraic, not
rational, normal coordinate. Do not use this as a contradiction: a general
source need not contain that algebraic root.

In the nodal example (13) is the cubic (10), so it has no linear factor
and is irreducible over that fraction field. This is a concrete warning
against transporting the apparent formal normal coordinate back to the
original ring merely because every finite normal jet exists.

## 7. Controls, dependencies and remaining gap

The NF/FF proofs are independent of the monic-r and nonmonic multiplicity
exclusions in D0/07--09, and do not use E's symmetry theorem. R_n's regular
bracket and constant units are its stated source properties; the native
polynomials and cyclic field dictionary have been explicitly displayed.
No full source coverage by a finite normal map is asserted.

Positive hypothesis-drop control: on
C[h,t,(1+(3/2)h)^(-1)] define {h,t}=1/(1+(3/2)h). The nodal polynomial
outer functions have bracket one. This is a LOCALIZED source with a
nonconstant unit, not an original plane counterexample, and it shows why
FF's unit hypothesis cannot be removed.

The construction has now failed in three exact, distinct senses: every
rational finite-normal repair is excluded by integrality; the exact
algebraic completion lies outside the original field; finite polynomial
approximants have the full nonconstant defect (12). The next mechanism
must genuinely change the finite outer map or introduce curved transverse
data; increasing m,N cannot solve this family.

Finite Luna obligations: reconstruct the degree cancellation proving
finiteness (4), the recovery formula (5), the determinant (3), the Kummer
field/parity argument at d=0 including even n, and BOTH factors of (12).
Check the true native collision, line collision and x-adic order separately.
Mutation controls: c=0, a degree-one boundary coordinate, nonconstant source
units, and a nonfinite outer map must not be excluded by an unchanged FF/NF
argument. These are exact specifications for fresh review, not run receipts.

Executed: written algebra, live connector synchronization and remote
verification of the prior checkpoint, and relevant instruction/review reads.
NOT executed: CAS, repository gate, Lean, fresh independent review or a
publication-level novelty audit. All new results remain AUTHOR-PROOF.
