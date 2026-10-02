# Weyl independent reconstruction review

Date: 2026-10-02. Scope: self-contained mathematical operator statements.
Verdict: PASS at the precise scopes below; no terminal inverse promotion.

## Freeze and carrier

Verified base a85f42fba21617d29fa86724766b9cb65f26665a.
Author A hash verified:
812a693d3019814553fab698adfbf0e1c26d9b89306022ba478ddd48c03f6f04.
The author-start HEAD patch was empty, SHA256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
At this review, the concurrent root tracked patch hash is
3e83d68e0edc8d92cd6553262d02869cc236a2cc880f6895e87c01e9f9c4ce68.
That patch is outside this independently hashed mathematical scope.
Subsequently the controller reported HEAD
71ee03fef92c6170a1cfb046ac8cf2dbf0798586 with an empty tracked patch.
Neither concurrent shared-state revision is an input to these proofs.

Further frozen inputs verified before reading:

- Author B: 182fd1ab795be932e80cbfce335edcb2f721631cbeb4bd81f95dcd52488f028e.
- Bounded no-finite-defect theorem:
  8bc03df3fe28656f8bddeaad11f54fac771bd8bcaa63e12cc0d89847b25d1f4d.

The controller subsequently repaired only the bounded theorem's category
qualification, giving the newly verified current hash
c075af5f7cb599a218b3576e363f3fd5f6578c9a8d0044bbca4485d8c058c36c.
Replacing that one repaired sentence by its old text reproduces exactly
the historical 8bc03... hash. Thus all remaining theorem bytes are the
same frozen mathematics. The final PASS applies to the current c075...
bounded statement; 8bc03... is historical review evidence only.

Use the actual arbitrary Keller inclusion R=C[P,Q] in S=C[x,y], fields
K,L, and finite generic degree mu. Set D=D(S), B=R<D_P,D_Q>, C=D/B,
and M=S/R. Here C denotes the quotient; scalar constants are written
mathbb C when confusion is possible. The quotient is a B-bimodule only.
Because 1 belongs to B, B cannot be a proper left or right D-ideal.
Thus a nonzero quotient C is neither a D-module nor an algebra quotient.

## 1. PBW and the exact adjoint action: PASS

The inverse-Jacobian frame is a commuting polynomial S-basis of
Der_mathbbC(S). Its symbols give an invertible S-linear change from
the ordinary differential symbols. Operator-order induction therefore
gives unique expansions

    D=direct_sum S D_P^a D_Q^b,
    B=direct_sum R D_P^a D_Q^b.

Consequently C=M[u,v] as a vector space. With ad(g)(T)=[g,T],

    ad(P)=-partial_u, ad(Q)=-partial_v,
    ad(D_P)=D_P on M, ad(D_Q)=D_Q on M.

For example [P,s D_P^a D_Q^b]=-a s D_P^(a-1)D_Q^b; coefficient
operators commute with P. The derivative adjoints act only on coefficients
because the frame commutes. The four resulting actions commute: their
generator brackets in B are central, so their adjoint brackets vanish.

## 2. Finite invariant SUBSPACE no-go: independently reconstructed PASS

Suppose a nonzero finite-dimensional W inside C is stable under all four
adjoints. Commuting endomorphisms over mathbb C have a common eigenvector.
The first two are locally nilpotent globally and therefore nilpotent on
finite W. Their eigenvalues on that vector are zero. The PBW derivative
formulas imply the common eigenvector is a nonzero coefficient class
s mod R, with

    D_Ps-a s in R, D_Qs-b s in R.

If a=b=0, write p=D_Ps,q=D_Qs. Commutativity gives partial_Q p=partial_P q
in R. Termwise polynomial integration gives r in R with both derivatives
p,q. The source frame then kills s-r, so s-r is a scalar constant; its
class in M is zero, a contradiction.

If a!=0, the operator partial_P-a on R is bijective: on each polynomial
its inverse is the finite sum -a^-1 sum_j (partial_P/a)^j. Subtract an
r in R solving (partial_P-a)r=(D_P-a)s. Then w=s-r is a nonzero source
polynomial satisfying D_Pw=a w.

Take its nonzero field norm N=Norm_(L/K)(w). Uniqueness of extension
of a derivation to a finite separable extension gives

    partial_P N/N=Tr_(L/K)(D_Pw/w)=mu a.

But a nonzero rational function of P over mathbb C(Q) has logarithmic
derivative tending to zero at P infinity, and cannot have a nonzero
constant logarithmic derivative. Contradiction. If b!=0 use Q instead.
This proves W=0 without assuming polynomial trace regularity, properness,
local nilpotence of D_P on S, or finiteness of S over R.

## 3. Finite QUOTIENT of the WHOLE adjoint carrier: reconstructed PASS

Independently of the norm argument, ad(P) on C=M[u,v] is surjective:
termwise polynomial integration in u gives an antecedent of every class.
It is also locally nilpotent on every class, by finite u degree.

Let C->V be a finite-dimensional quotient whose kernel is ad(P)-stable
(in particular, any quotient compatible with all four adjoints). Both
properties descend: every vector has an antecedent by global surjectivity,
and every vector is killed by some power by global local nilpotence.
On finite-dimensional V, local nilpotence implies a uniform nilpotence
bound by taking a basis. A surjective nilpotent endomorphism forces V=0.

This theorem concerns quotients of the WHOLE C. It does not automatically
exclude a finite quotient of a proper invariant subspace, or a general
finite subquotient: surjectivity need not survive restriction to a
subspace. Such an extraction would require its own source construction.

## 4. Normalizer, centralizer, growth: PASS

For T=sum s_ab D_P^a D_Q^b, requiring [T,P],[T,Q] in B forces every
coefficient of positive operator order into R. Subtract that B operator.
The remaining multiplication s satisfies D_Ps,D_Qs in R if it normalizes
B. The same exact polynomial integration as above puts s in R. Therefore

    {T in D:[T,B] subset B}=B.

Vanishing of the first two commutators forces T to have order zero;
vanishing of the remaining two makes its coefficient a scalar. Thus the
centralizer of B in D is mathbb C. In particular C has no nonzero class
annihilated by all four adjoints.

For t!=0 in C, let W_n be its adjoint-word span of length at most n.
Each W_n is finite-dimensional. If W_n=W_(n+1), applying any generator
to any word in W_n stays in W_n, so it is a forbidden invariant finite
subspace. Hence every inclusion is strict and dim W_n>=n+1. No finite
adjoint cutoff closes for a nonzero defect.

## 5. Full Hochschild calculation: PASS

In B^e the four differences g_left-g_right commute: right multiplication
has the opposite bracket, so the Weyl constants cancel. Their Koszul
complex is a free B-bimodule resolution of B. To check exactness, filter
by abstract Bernstein degree and shift the exterior generators by one.
The associated graded complex is the ordinary polynomial diagonal Koszul
resolution on four differences; its sequence is regular. The filtered
objects are bounded below and every individual element has finite degree,
so associated-graded exactness lifts. This is a noncommutative resolution,
not a declaration that the original Weyl algebra is commutative.

Tensoring with C produces the chain Koszul complex of the four adjoints,
up to the harmless conventional signs for a right B^e action. The chain
complex of partial_u,partial_v on mathbb C[u,v] has only degree-two
homology mathbb C: each one-variable derivative is onto and has constant
kernel. The chain complex of D_P,D_Q on M is the degree reversal of the
cochain de Rham complex of M. The actual source and target de Rham
complexes both have only constants, and their inclusion identifies those
constants; thus DR(M) is acyclic. Tensoring these finite complexes over
the field gives

    HH_i(B,C)=0 for every i.

The degree-zero claim already has a literal primitive: for m represented
by s, the class m u^a v^b is ad(P) of
-s D_P^(a+1)D_Q^b/(a+1). Hochschild acyclicity supplies no theorem that
C=0. Its exact complex is a computation on the potentially nonzero
carrier, not a faithfulness or detection theorem.

## 6. Filtrations and the remaining producer

The literal order-associated graded left gr(B)-module is M[zeta_P,zeta_Q].
It is finitely generated over R[zeta_P,zeta_Q] if and only if M is finite
over R: necessity follows from degree zero and nonnegative grading;
sufficiency follows by adjoining the polynomial variables to finite
R-generators. Since 0->R->S->M->0 is exact, this is equivalent to S
finite over R. Thus good behavior of this specified filtration is exactly
the missing integrality producer, not a consequence of PBW or equal
abstract growth exponents. No alternative filtration has been constructed
and proved adequate to recover coefficient finiteness.

A finite-dimensional left or right B-module is impossible by the trace
of [D_P,P]=1. This trace obstruction cannot be applied to the four
commuting adjoint actions: their bracket is ad(1)=0. Nor does it supply
the finite module that a terminal contradiction would require.

FIRST GAP: construct an actual source-faithful finite carrier with the
claimed action, or prove coefficient finiteness without assuming it.
The exact no-go results eliminate finite whole-adjoint subspace/quotient
and natural Hochschild extraction mechanisms; they do not prove C=0.

## 7. Author B cutoffs and bounded theorem: PASS with wording repair

The finite-quotient proof in section 3 above was reconstructed before
reading author B, and verifies its exact theorem. It also applies to all
D as an adjoint B-module, with S in place of M. This is a theorem about
the whole carrier, not about a quotient of a proper invariant subspace.

The order-bounded subspace F_N C=M tensor polynomials of total u,v degree
at most N is stable under all adjoints. It need not be finite-dimensional:
M itself remains the unbounded coefficient carrier. Killing the opposite
tail does not produce an adjoint quotient. If m!=0, the tail element
m u^(N+1) has ad(P) image -(N+1)m u^N outside the tail. This supplies an
exact witness for every N and every actual nonzero M, not a cutoff test
requiring an exhibited noninverse Keller pair.

At every source point a, the polynomial P-P(a) has order one since its
gradient is nonzero by the Keller determinant. The element
(P-P(a))^(N+1) lies in the maximal-ideal power of order N+1, whereas
its D_P derivative (N+1)(P-P(a))^N does not. Thus no such finite jet
ideal is D_P-stable, for every N>=0. The finite reduced fiber likewise
has D_P(P-P(a))=1. This proves the jet obstruction on the actual source.

The actual automorphism P=x,Q=y+x^m, m>2, has
D_P=partial_x-mx^(m-1)partial_y. Acting on y^N, N>0, produces degree
N+m-2>N. Therefore ordinary source-degree cutoffs fail even when S=R
and C=0. This is an independent full-hypothesis negative control for the
cutoff producer, not a counterexample to vanishing of C.

Author B's cohomological Hochschild statement also passes: apply Hom
instead of tensor to the same B-bimodule Koszul resolution. The u,v
derivative COCHAIN complex has only degree-zero constants, and the
coefficient cochain complex is DR(M), hence acyclic. Thus both
HH^i(B,C)=0 and the previously checked HH_i(B,C)=0 hold. Neither is a
faithfulness theorem for this coefficient bimodule.

The bounded theorem has the exact same subspace, whole-quotient, and
strict-growth quantifiers proved in sections 2-4, including arbitrary
mu and polynomial degrees. These statements PASS. It correctly excludes
arbitrary subquotients of proper infinite subspaces from its scope.

There is one literal wording repair in its opening category sentence:
"B is a subalgebra, not an ideal" and "C_op ... is NOT a quotient
D(S)-module" must be qualified by B proper, equivalently C_op!=0.
If S=R, then B=D and C_op=0 is a quotient D-module. The automorphism
control already demonstrates this exceptional zero case. Author B uses
the correct nonzero qualification. This repair changes none of the three
no-finite conclusions; all are vacuously true for the zero carrier.

No frozen author or bounded-theorem file was modified by this reviewer.
The controller applied the category qualification in the current bounded
theorem; its exact change and new hash were independently verified above.
Final verdict: PASS the corrected current mathematical no-finite theorem;
no terminal C=0 conclusion and no restriction on general subquotients.
