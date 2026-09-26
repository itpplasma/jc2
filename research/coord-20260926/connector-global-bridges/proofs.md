# Global bridge handoff: a larger constant-field theorem and a retention countercontrol

26 September 2026. Author mathematics from the connector session requested by the user.
Read base: `90750cb369d9e131233f9229550251d90884e213`.
**Fresh independent review required. No authoritative graph promotion.**
These are explicit proofs, not claims that all W16 sources meet their hypotheses.
Novelty is not asserted. The accompanying exact checker corroborates identities and
boundary controls; it is not a replacement for the universal arguments below.

## 1. Rational-slice criterion

Let K be a characteristic-zero differential field with constants C, and extend
its derivation delta to K(T) by D(T)=1. Then

    K(T)^D = C  iff  there is no u in K with delta(u)=1.                 (RS)

Proof. A slice u makes T-u a nonconstant first integral. Conversely suppose
D(A/B)=0, with A,B coprime nonzero polynomials in K[T]. Then A divides D(A)
and B divides D(B). Since differentiation does not increase T-degree, their
common logarithmic derivative is in K. If A has leading coefficient a_m,
this logarithmic derivative is delta(a_m)/a_m. Thus the monic polynomial
A/a_m is D-constant; the same holds for the monic denominator. If either
has positive degree m, its coefficient a of T^(m-1) satisfies delta(a)=-m.
Then -a/m is a slice. Otherwise A/B is in K and hence in C. This proves (RS).
No polynomial degree cutoff, UFD hypothesis on an auxiliary native surface,
or classification of its Darboux cofactors is used.

### Geometric no-slice test

Let K=C(Cbar) for a smooth connected projective complex curve and let delta
be a nonzero rational derivation. Its dual rational differential omega is
characterized by df=delta(f)*omega. If omega is a nonzero holomorphic
differential on ALL of Cbar, there is no rational slice. Indeed delta(u)=1
would give du=omega. A pole of u of order n>0 gives a pole of du of order
n+1 in characteristic zero. Thus u has no poles, is constant on the projective
curve, and cannot satisfy this identity. The constants of a nonzero derivation
of a one-variable complex function field are C: a nonconstant constant f
would make K finite separable over C(f), forcing the derivation to vanish.

The holomorphic test is sufficient, not necessary. If omega has poles, test
rational exactness rather than assume a slice exists. A nonzero residue at
any place is another sufficient obstruction to exactness. Genus by itself
is not the test: the actual dual differential must be computed.

### Finite-extension and time-change lemma

If a differential field K has algebraically closed constants C and M/K is
finite algebraic, with the extended derivation, then M has constants C.
For a constant z in M, differentiate its monic minimal polynomial over K.
The resulting polynomial relation has degree below the minimal degree, so
all differentiated coefficients vanish. They belong to C; algebraic closedness
then gives z in C. Characteristic zero ensures the unique extension exists.
Multiplication of a derivation by a nonzero field element preserves its
constant field, but NOT its eigenvalues, divergence or equilibrium spectra.

## 2. An unbounded exact Hamiltonian family

Let a,b>=2 be integers with

    epsilon = ab-a-b > 0,       N=ab,
    H=y^a-x^b,
    E=a*x*d/dx+b*y*d/dy,
    delta=a*y^(a-1)*d/dx+b*x^(b-1)*d/dy,
    D=lambda*E+c*delta,         lambda,c in C*.

**Theorem.** C(x,y)^D=C. The same is true in every finite algebraic extension.
Consequently two nonzero rational eigenfunctions of positive integer weights
h,k cannot be algebraically independent: their ratio P^k/Q^h is constant.
In particular they cannot form a nonzero-Jacobian polynomial pair.

This includes (a,b)=(2,3), but also (2,4), (3,3), (2,5), (3,4), and every
other pair with epsilon>0. It does not require epsilon<min(a,b). It does NOT
remove that hypothesis from the previous general kernel/image lemma: this
is a different proof with an additional exact Hamiltonian structure.

### Proof of the theorem

We have delta(H)=0 and D(H)=lambda*N*H. Adjoin t with t^N=H to C(x,y)
and put u=x/t^a, v=y/t^b. Then

    v^a-u^b=1,      D(t)=lambda*t,
    D(u)=c*t^epsilon*a*v^(a-1),
    D(v)=c*t^epsilon*b*u^(b-1).

The curve v^a-u^b=1 is smooth affine and irreducible. For irreducibility,
view v^a-(u^b+1) over C[u]; Eisenstein at any simple root of u^b+1 applies.
Writing K=C(u,v), the enlarged field is K(t), with t transcendental over K:
x,y are reconstructed and the transcendence degree is two.

Rescale the derivation to Dtilde=D/(c*t^epsilon), and put

    T=c*t^epsilon/(lambda*epsilon).

Then Dtilde restricted to K is

    delta0=a*v^(a-1)*d/du+b*u^(b-1)*d/dv,

and Dtilde(T)=1. The extension K(t)/K(T) is finite of degree epsilon.
Its constant field will therefore be C if delta0 has no rational slice.

The dual differential on v^a-u^b=1 is

    omega=du/(a*v^(a-1))=dv/(b*u^(b-1)).

It is regular at every affine point: if either denominator vanishes, the
other is nonzero, since u=v=0 does not lie on the curve. Check ALL infinity
places as well. Put g=gcd(a,b). There are g such places, with

    ord(u)=-a/g,      ord(v)=-b/g.

These orders follow directly by normalizing v^a=u^b+1 at u=infinity:
the unit (1+u^(-b)) has an a-th root in the formal power-series ring,
and the remaining tame monomial cover has g branches of index a/g.
In a local parameter z, the leading term of u is a nonzero multiple of
z^(-a/g), so

    ord(omega) = -(a/g)-1+(a-1)*(b/g) = epsilon/g-1 >= 0.

The last inequality holds since g divides epsilon and epsilon>0. Thus omega
is a nonzero holomorphic differential on the smooth projective model.
The no-slice test and (RS) give K(T)^Dtilde=C. The finite-extension lemma
gives K(t)^Dtilde=C. Restriction to C(x,y), and invariance under the nonzero
time multiplier, prove the theorem. This treats the full fields, not only
a punctured analytic chart or a bounded polynomial ansatz.

### Essential hypothesis controls

* If c=0, x^b/y^a is a rational first integral of E.
* If lambda=0, H is a polynomial first integral of delta.
* At a=b=2, epsilon=0. For D=E+2*delta, (x+y)*(x-y)^3 is a
  nonconstant polynomial first integral. The positive-shift condition cannot
  simply be discarded.
* On C(u) with delta=d/du the dual differential du has a pole at infinity
  and is exact; T-u is a first integral of delta+d/dT. Checking only affine
  places would give the wrong answer.

## 3. Exact W16 transfer interface: what Luna need not reinvent

An actual polynomial Keller pair P,Q defines a polynomial weighted Euler
field V with V(P)=hP, V(Q)=kQ, for the prescribed integer weights. The rational
function I=P^k/Q^h is V-constant and nonconstant if J(P,Q)!=0.

A sufficient NEW-PROFILE adapter is therefore the following concrete data:

1. An injective inclusion of the ORIGINAL source field into one common field M.
2. A stable subfield K(T) in M, with M finite algebraic over K(T).
3. A nonzero multiplier rho in M for which rho*V restricts to delta+d/dT
   on K(T), with the equality checked on field generators.
4. Proof that the ACTUAL delta on K has constants C and no rational slice.
   The complete dual-differential test in section 1, or the exact family in
   section 2, is one explicit way to provide that proof.

Then I is constant in M, hence in C, contradiction. This is a full conditional
suffix for that profile. A Kummer cover is allowed, even when its native ring
is not polynomial, because the original source embeds and finiteness is explicit.
No inverse on the cover is being substituted for an inverse on the source.
Rational denominators in the adapter do not discard polynomial information:
only injective field equalities and the actual source ratio are used. They DO
need to be shown nonzero; degenerations require separate cases.

For the already-reviewed sextic/Fisher field this supplies a second proof
through its known exact (2,3) adapter, not a new source exclusion. The real
payoff is to test OTHER surviving same-pair fields against this interface.
Start with the complete [3,1], [4,1,1], delta>=2 and q>1 owners, and keep
their exact source/endpoints. A highest-weight resemblance alone supplies
none of items 1-4. A perturbed field must have its full additional terms
removed lawfully or incorporated in a new no-slice proof.

A successful adapter on one selected chart excludes only that chart/profile.
Universal W16 still requires every hypothetical noninverse source to produce
an excluded actual chart, or another source-complete contradiction. Neither
this theorem nor its finite-cover lemma proves that global producer.

## 4. An exact falsifier for disjointness-only finite retention

The covering audit requests a finite normal cover with an etale open of
Euler characteristic one, disjoint missing primes, even generic retained
counts, and an odd complete exceptional retained count. The following
example meets that stated weaker test, with ONE irreducible missing prime.
It is not an original-plane Keller source and not a smooth-A1-boundary model.

Set

    pi(x,y)=(x, Q(x,y)),
    Q=y^4-(4/3)*y^3+4*x^2*y,
    R=x^2+y^3-y^2,      M=V(R),      U=A2 minus M.

The map pi is finite of degree four (Q is monic of degree four in y), and
its Jacobian is 4R. Thus pi|U is etale. The finite normal carrier Y is A2;
it is the normalization of the target in this degree-four function field.
The sole missing prime M is irreducible, so pairwise disjointness holds.

The normalization of M is

    x=t*(1-t^2),      y=1-t^2.

It is finite and bijective away from the ordinary node (0,0); t=1 and t=-1
are the only identified points. Consequently chi(M)=1-1=0 and chi(U)=1.
Irreducibility also follows since x^2=y^2*(1-y) is not a square over C(y).
The partial derivatives of R show that the node is its only affine singularity.

Let D=pi(M). On the normalization, x has polynomial degree three and Q has
degree eight:

    Q(t)=(1-t^2)^3*(9*t^2-1)/3.

The residue extension degree divides both 3 and 8, hence is one. At a generic
point of M the ramification index is two, since R is reduced and Q_y=4R;
the exceptional points with Q_yy=0 are finite. Therefore over a generic
point of D there is one omitted double point and TWO retained simple points.
So mu=4 and the generic retained count is d_D=2, both divisible by ell=2.

But at the target origin

    Q(0,y)=y^3*(y-4/3).

The source point (0,0) lies in M. The other point (0,4/3) does not:
R(0,4/3)=16/27, and the Jacobian there is 64/27. Hence the COMPLETE retained
fibre over the target origin has exactly ONE point. Thus 2 does not divide n_0.
There are no other points of that fibre. The point (0,1) of M maps instead
to (0,-1/3), so it must not be spuriously included in this fibre.

This refutes the implication

    disjoint missing primes + etale open + chi(U)=1
    + even degree/generic retained counts => even every retained fibre.

It does not refute a theorem using U=A2, constant ambient Jacobian, smooth
A1 omitted primes, or an explicitly r>=2 source class. Here U is NOT A2:
R is a nonconstant invertible regular function on U. M is nodal, not A1.
For r>=2 this is a singleton control only. These failed source hypotheses
are the required discriminators for a genuine repair; do not turn this
countercontrol into a fictional Keller source or a universal covering no-go.

Existing owner: COVERING_GLOBAL/disjoint-boundary-retention/disjoint-defect-countercontrol.
After independent review, stop the disjointness-only repair at this scope.
Any next attempt must name the ORIGINAL-plane or smooth-boundary step that
fails on this exact cover, and keep every finite retention-jump stratum.

## 5. Review and execution boundaries

Review the rational-slice criterion, all infinity branches, finite-extension
constants, and the same-source transfer independently. Audit the retention
example separately, including birationality onto D and the complete fibre.
No counterexample search or generic eigenfunction degree scan is needed for
these exact statements. The symbolic checks are deliberately finite identity
checks and do not certify the all-degree theorem or topological claims.

The whole-source upper degree bound discussed in `proof-paths/w16-assembly.md`
remains unproved. Its difference from the existing strict infinity lower bound
must be produced by a new actual-source argument, not by rearranging that lower
bound. Do not promote it merely because its conditional suffix is short.

Primary background checked in HTML (26 September 2026): Stacks Project
Theorem 53.2.6 / tag 0BXX and Remark 33.43.9 / tag 0H1F for smooth projective
models of complex curve function fields. The pole-of-du and all differential-
field arguments used here are proved above. No claim of a literature novelty
audit or external certification is made.

https://stacks.math.columbia.edu/tag/0BXX
https://stacks.math.columbia.edu/tag/0H1F
