# Exact downstream implications and the local-nilpotence fallback

Decision: FOLLOW THROUGH. Status: AUTHOR PROOF of conditional implications;
none of their universal missing hypotheses is promoted.

## 1. Interface to the current assembly

`docs/jc2-assembly.md` at the pinned main
2eee20e8262c66033c8242ba76061f175d71436d defines U_tr(c;m,n) to include all
inverse binomial source marks, both endpoints, all coefficient/root strata,
and every middle row. Its H9 is the universal adapted-collapse alternative;
its H10 is emptiness with kappa!=0 under that alternative. The assembly is
conditional on its reviewed/quoted foundations and those two open inputs.

There are three exact ways to use the present packet:

A. Prove the saturated source class of file 05 nonzero for EVERY U_tr label
and permitted F specialization, retaining all nonlinear graph conditions
when the additive relaxation has a solution. Then U_tr is empty for any
nontrivial normalized counterexample, and H9/H10 can both be bypassed in
the assembly. The normalization/coverage imports remain explicit.

B. Prove that same exclusion only on the EXACT H9 adapted-collapse locus.
Then it supplies H10, but H9 remains an input. An arbitrary positive-contact
normal form is not permission to assume that all points lie on that locus.

C. Prove local nilpotence of D=J(P,-)/kappa for EVERY polynomial Keller pair.
The theorem below then yields all four inverse identities directly, without
using the H6 normalization or H9/H10. Ordinary exactness [dQ]=0 does NOT
establish the local-nilpotence input.

The boundary-ramification invariant in 06a gives a fourth precise option:
prove its finite-value boundary contribution vanishes, with generic-fibre
component/constant-field control, and use the elementary birational bridge.
No single-chart coverage or exact-differential genus claim is substituted
for those missing statements.

## 2. Commuting derivations, proved without assuming an inverse

Put B=C[x,y] and

    D=(-P_y partial_x+P_x partial_y)/kappa,
    E=(Q_y partial_x-Q_x partial_y)/kappa.

Then DP=0,DQ=1,EP=1,EQ=0. Their commutator annihilates P and Q. Writing
[E,D]=a partial_x+b partial_y and applying it to P,Q gives an invertible
2-by-2 linear system with determinant kappa; hence a=b=0. Thus

    [E,D]=0.                                            (1)

This establishes commutation already on B. It does not imply that either
derivation is locally nilpotent.

## 3. Slice theorem with the actual kernel identified

Assume D is locally nilpotent on B. For f in B define the finite sum

    pi(f)=sum_(n>=0) (-Q)^n D^n(f)/n!.

The Leibniz rule makes pi multiplicative. Differentiating the sum telescopes,
so D pi(f)=0. Also pi(Q)=0 and pi(r)=r for r in R=ker D. The finite Taylor
identity, by cancellation of the inner binomial sum, is

    f=sum_(n>=0) Q^n pi(D^n f)/n!.                       (2)

Consequently B=R[Q]. Q is algebraically independent over R: a polynomial
relation of minimal positive degree, differentiated by D, would give a
nonzero relation of smaller degree in characteristic zero.

The ring R is finitely generated, since R=pi(B)=C[pi(x),pi(y)], and has
transcendence degree one. It is normal: an element of Frac(R) integral over
R is integral over B, hence in B by normality, and its derivative is zero,
hence it is in R. Thus C0=Spec R is a smooth affine curve over C.

Here is a direct way to identify this curve, rather than silently invoking
polynomial-ring cancellation. Choose an affine line in A^2 on which a
nonconstant r in R restricts nonconstantly. Restriction R -> C[t] is
injective: a nonzero prime kernel on the affine integral curve would make
the image zero-dimensional and hence constant over C. It gives a dominant
morphism A^1 -> C0. Extend it to a nonconstant morphism P^1 -> X0, where
X0 is the smooth projective completion of C0. Such extension and finiteness
follow from the proper-curve/function-field correspondence.

Riemann-Hurwitz gives g(X0)=0: a finite map from P^1 to a positive-genus
curve in characteristic zero would have -2 equal to a nonnegative number.
Every boundary point of X0\C0 has a preimage, and all such preimages must
lie at the single point infinity of P^1. Thus X0\C0 has at most one point.
It has at least one, because a positive-dimensional affine curve with
nonconstant functions cannot itself be projective. Therefore C0 is P^1
minus one point, so

    R=C[z]                                              (3)

for some z in B. The curve facts used here are verified in Stacks tags
0BXX, 0C1B and 0C6L; the ring and Taylor arguments are written out above.

Since P belongs to R, write P=h(z). By (1), E preserves R, so Ez is also
in C[z]. The identity EP=1 becomes

    h'(z)*Ez=1.

Both factors are units in C[z], and hence h has degree one. Consequently
R=C[P], and (2) proves

    C[x,y]=C[P,Q].                                      (4)

No genus assumption about the ORIGINAL P-generic fibre was used here;
X0 was the curve of invariants obtained only AFTER local nilpotence.

## 4. Explicit finite formulas for the inverse

Write uniquely

    pi(D^n x)=a_n(P), pi(D^n y)=b_n(P),

with a_n,b_n in C[T]. Only finitely many are nonzero by local nilpotence.
Define

    g1(U,V)=sum_n a_n(U) V^n/n!,
    g2(U,V)=sum_n b_n(U) V^n/n!.

Equation (2) gives the first two identities:

    g1(P(x,y),Q(x,y))=x,
    g2(P(x,y),Q(x,y))=y.

Algebraic independence of P,Q makes substitution C[U,V] -> C[x,y]
injective. Composing the preceding equalities with P and Q therefore gives

    P(g1(U,V),g2(U,V))=U,
    Q(g1(U,V),g2(U,V))=V.

These are all four terminal identities. This is a constructive conditional
consumer: it does not provide a bound for the D-nilpotence indices without
a proof of the local-nilpotence hypothesis.

## 5. Exact gap left by this packet

The main additive route is missing a separating dual for the complete
marked source in every relevant fibre, after the correct torus saturation,
or a proof of nonlinear character/descent impossibility when that class
vanishes. H5 supplies one scoped dual; the bottom moment does not annihilate
the full completion image; B16 supplies a square-descent condition but no
universal proof that it fails.

The geometric route is missing the all-place identification and vanishing
of B_fin, including generic-fibre component control. The derivation route
is missing local nilpotence on B. These are precisely stated proof targets,
not consequences asserted from the exact sequences or finite replays.

The ordinary H^1(O)/de Rham interpretation has been falsified at its stated
unmarked/source-only scopes. The stronger fully marked global-invariant
hypothesis remains viable and unresolved; this packet develops a faithful
replacement and its exact consumers rather than declaring that hypothesis
false on relaxed controls.
