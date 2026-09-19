# Exact target normal form after the general maximal-gap cancellation

20 September 2026. **AUTHOR-PROOF CANDIDATE; fresh independent review required.**
The concurrent `03-maximal-gap-and-two-nodal-fibres.md` was read on main
with blob `18b788fa1e3d9e29631bf41bd8c920315f7762eb`. It extends the
primitive 2:3 reduction to coprime r,s at the maximal semigroup gap.
This note extends the target-spectrum theorem in
`cancelled-multiplier-residue-quotient-and-cubic-spectrum.md` to exactly
that new setting, without re-proving or promoting the geometric theorem.

## 1. Conditional algebraic inputs

Use one algebraically independent polynomial pair P,Q in C[x,y] and one
fixed signed source weight. Assume

    P_top=H^r, Q_top=beta H^s,
    wt(H)=D>0, gcd(r,s)=1, r,s>1, beta!=0.

Let W(U,V) be a polynomial MONIC of degree r in V, and suppose

    T=W(P,Q), wt(T)=0,
    T_top=S,

where S is a nonconstant polynomial of source weight zero. These are
algebraic premises. The statement below does not require a constant
Jacobian, the maximal-gap equality, or a normalizer/boundary theorem.
It therefore applies conditionally to note03's output without certifying
note03's proof of existence or its coverage of a hypothetical Keller pair.

## 2. An exact basis, not an approximate-root expansion

**Theorem.** Every R in C[P,Q] has a unique finite expansion

    R=sum_(j=0)^(r-1) sum_(i>=0) a_ij(T) P^i Q^j,
    a_ij in C[Z].                                         (1)

For R!=0 its EXACT signed source weight is

    wt(R)=D max{ri+sj : a_ij!=0}.                          (2)

Consequently

    {wt(R):0!=R in C[P,Q]}=D*<r,s>,                       (3)

and the entire weight-zero subalgebra is C[T]. No gap of the semigroup
<r,s> can be filled by a polynomial target multiplier of any degree,
including ones with arbitrarily many leading cancellations.

**Proof.** Introduce a formal variable Z for T. The ring

    C[U,Z,V]/(W(U,V)-Z)

is isomorphic to C[U,V] by eliminating Z. Since W is monic of degree r
in V, polynomial division makes it a FREE C[U,Z]-module with basis
1,V,...,V^(r-1). Algebraic independence of P,Q identifies this ring with
C[P,Q], proving the existence and uniqueness in (1). No field extension,
negative powers, denominator clearing, or source coordinate change is used.

Every nonzero a_ij has a_ij(S)!=0 because S is nonconstant. Thus the
summand in (1) has nonzero highest part

    beta^j a_ij(S) H^(ri+sj)

of weight (ri+sj)D. These weights are distinct for distinct pairs (i,j):
if ri+sj=ri'+sj', then r divides j-j', and 0<=j,j'<r implies j=j',
then i=i'. Hence the largest weight cannot cancel. This proves (2).
Each nonnegative integer in <r,s> has a representation with i>=0 and
0<=j<r, obtained by moving every r copies of s into i. The monomial
P^iQ^j realizes that weight, proving (3). The only pair of weight zero
is (i,j)=(0,0), proving the last subalgebra assertion. QED.

The corresponding associated graded algebra is exactly

    gr_wt C[P,Q]=C[S,H^r,beta H^s]
        ~= C[Z,U,V]/(V^r-beta^r U^s).                    (4)

To check that there are no additional relations, H and S are algebraically
independent: in a purported relation, nonzero coefficients in C[S] have
weight zero and distinct powers of H have distinct weights. The usual
coprime monomial-curve kernel is therefore the only relation. Formula (4)
describes an INITIAL algebra; it does not assert that the original target
polynomial algebra is singular or nonnormal.

## 3. Consequence for the exact frontier task

For note03 put F=rs-r-s and suppose its source hypotheses c=b-a=FD
have produced the displayed T. Equation (3) now proves

    there is NO Psi(P,Q) of weight FD,

and indeed none of any other semigroup-gap weight. This is the general
version of the cubic no-weight-D result. An unbounded target-polynomial
search is not an unfinished computation here: its proposed output is
mathematically impossible under the conditional inputs.

This does not undo the successful finite cancellations in note03. Before
T has weight zero, intermediate remainders can have gap weights and the
all-branch residue argument excludes them. AFTER that exclusion produces
T, equations (1)--(4) explain why repeating the same search cannot close
the remaining source-extension problem.

The valid next discovery target is the actual original-source realization
of the two maximally nodal target fibres, together with the original face,
source-line immersion, all retained/missing components and J(P,Q)=kappa.
A different source direction or a distinct global invariant could still
exclude it; the theorem does not preclude those approaches. It also does
not assert that arbitrary positive jets reduce to this class.

## 4. Scope controls and review

For an elementary non-Keller example of the algebraic hypotheses, take
source weights wt(x)=1, wt(y)=-s(r-1) and

    H=x, P=x^r, Q=x^s+y, W(U,V)=V^r-U^s.

Then T has weight zero and nonconstant highest part r*x^(s(r-1))*y.
The Jacobian is r*x^(r-1), not a nonzero constant. This example validates
the algebraic setting, not note03's nonmonomial/maximal-gap Keller premises.
The nonmonomial cubic control in the preceding note remains available.
Thus neither the missing weights nor the singular initial monomial curve
is itself a Keller contradiction.

Fresh review should check the free polynomial-module presentation, the
range 0<=j<r, algebraic independence of H,S, and the exact no-cancellation
argument. Theorems that only compute a nominal target weight are weaker
than (2); every a_ij(T) is evaluated in the original source before its
leading part is used. No independent review or repository gate was run
for this author note, and no canonical final proof node is promoted.
