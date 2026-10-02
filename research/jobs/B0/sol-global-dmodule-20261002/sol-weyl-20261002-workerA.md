# Weyl worker A: exact normalizer and adjoint-growth obstruction

RESULT: two exact full-source operator no-go statements and a filtration
threshold. No constructed terminal finite module, no JC proof.
Frozen base a85f42fba21617d29fa86724766b9cb65f26665a; task-start full
tracked HEAD patch SHA-256
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
No children, shared-state edits, scripts, commits/push, hosts, or clusters.

## 1. Literal carrier and PBW

For any actual Keller pair J(P,Q)=kappa!=0, put S=C[x,y], R=C[P,Q],
K=Frac(R), L=Frac(S), mu=[L:K]. The polynomial inverse-Jacobian frame
D_P,D_Q commutes and freely spans Der_C(S) over S.
Let D=D(S) and B=R<D_P,D_Q>, the embedded second Weyl algebra.

PBW gives unique normal forms

D=direct_sum_(a,b>=0) S D_P^a D_Q^b,
B=direct_sum_(a,b>=0) R D_P^a D_Q^b.

The operator quotient C=D/B is a B-bimodule, not a D-module or an algebra.
Put M=S/R. As vector spaces, C=M[u,v]. With commutator convention [g,T],
the four generator adjoints on C are EXACTLY

adP=-partial_u, adQ=-partial_v,
adD_P=D_P on coefficient M, adD_Q=D_Q on coefficient M.

All four commute, because the Weyl brackets of their generators are central.
The first two lower literal operator order and are locally nilpotent.

## 2. Exact self-normalizer and commutant

Claim: {T in D:[T,B] subset B}=B; the commutant of B in D is C constants.

Write T=sum s_ab D_P^a D_Q^b. The exact formulas
[T,P]=sum a s_ab D_P^(a-1)D_Q^b and
[T,Q]=sum b s_ab D_P^a D_Q^(b-1)
show that membership of both commutators in B places every coefficient
with a+b>0 in R. Subtract the resulting B operator, leaving s=s_00.
Then [s,D_P],[s,D_Q] in B says D_Ps,D_Qs are in R.
Their target one-form (D_Ps)dP+(D_Qs)dQ is closed, because the frame
commutes. Polynomial Poincare integration in R gives r in R with these
two derivatives. The difference s-r has both derivatives zero, hence is
a constant in C, because the frame spans ordinary x,y derivations.
Thus s is in R and T is in B.

If all commutators are zero, the first two force T=s and the last two
force s constant. Equivalently C has no nonzero central bimodule class.
This proof uses the literal actual coefficients and primitive outputs,
not completeness, trace regularity, or a finite normalization assumption.

## 3. No finite adjoint orbit, and a quantitative lower bound

Claim: C has no nonzero finite-dimensional C-vector subspace stable under
the four generator adjoints. This concerns SUBSPACES, not finite quotients.

Suppose W is such a finite subspace. The commuting four operators have a
common eigenvector. Order-lowering makes adP and adQ nilpotent on W, so
their eigenvalues are zero. By the PBW extraction above the eigenclass is
represented by s in S/R, with

D_Ps-a_P s in R, D_Qs-a_Q s in R

for constants a_P,a_Q in C. If both constants are zero, the integration
argument in Section 2 makes its class zero.

If a_P!=0, the operator partial_P-a_P is invertible on the polynomial
ring R, with inverse given on each polynomial by the finite geometric
series -(1/a_P)sum_(j>=0)(partial_P/a_P)^j. Subtract an r in R to obtain
u=s-r in S with D_Pu=a_Pu. If the original class is nonzero, u!=0.
The field norm N=Norm_(L/K)(u) is a nonzero rational function in K, and
uniqueness of extension of derivations in characteristic zero gives

partial_P N/N=mu a_P.

A rational function of P over C(Q) cannot have a nonzero constant
logarithmic derivative: at P infinity its logarithmic derivative tends
to zero. Contradiction. The case a_Q!=0 is identical. Thus W=0.

For any nonzero defect t in C, let W_n be the span of all products of
at most n of these four adjoints applied to t. Each W_n is finite. If
W_n=W_(n+1), it is stable under all four operators, contradicting the
claim. Therefore

dim_C W_n >= n+1 for EVERY n>=0.

This is a genuine full-source unbounded-growth lower bound. It cannot
provide a terminal finite obstruction by finite adjoint-subspace extraction:
any such extracted finite subspace would have to be zero. No analogous
claim about arbitrary finite adjoint quotients is made.

A separate elementary point: a nonzero finite-dimensional LEFT or RIGHT
B-module cannot exist at all, since trace([D_P,P])=trace(1) would force its
dimension to be zero. That statement does not apply to the commuting
adjoint operators, whose Weyl commutator acts trivially.

## 4. The literal order filtration has the missing finiteness built in

The actual order-associated graded objects are

gr D=S[zeta_P,zeta_Q], gr B=R[zeta_P,zeta_Q],
gr C=M[zeta_P,zeta_Q].

If this literal gr C is a finitely generated graded module over gr B,
its degree-zero component M is a finite R-module: only degree-zero
homogeneous generators contribute in degree zero. Hence S is finite over
R by 0->R->S->M->0. A finite Keller map is finite etale; connectedness
and triviality of finite etale covers of A2 give degree one and S=R.
Conversely S=R makes C=0. Thus literal order-filtration finite generation
is already equivalent to the terminal inverse assertion in this setting.
PBW or finite generic field degree does not establish that condition.

The usual abstract Bernstein filtration on B gives growth exponent four.
Embedding its generators in D only supplies a source Bernstein-degree
upper bound by a constant times word length, depending on the actual
polynomial coefficients. D also has exponent four. Equal growth exponents
alone give no finite codimension or zero quotient; no uniform coefficient
or multiplicity comparison has been proved here.

## 5. Independent check of the full commutator-Koszul no-go

The lead proposed all Hochschild classes vanish. This also checks exactly.
The Weyl algebra B has the bimodule Koszul resolution on P,Q,D_P,D_Q:
the differential uses left-minus-right generators. Its square is zero
because Weyl commutators are constants and their left/right differences
cancel. With the abstract Bernstein filtration, its associated graded is
the ordinary polynomial diagonal Koszul resolution on four differences,
which is exact. The bounded-below filtered argument proves this is a
free B-bimodule resolution, not a presumed commutative replacement.

Tensoring with C therefore computes HH_*(B,C) by the Koszul CHAIN complex
of the four commuting adjoints in Section 1. The polynomial chain complex
for partial_u,partial_v has homology C in degree 2 and zero otherwise:
in one variable differentiation is onto and its kernel consists of constants.
The coefficient chain complex for D_P,D_Q on M is the degree-reversed
unshifted DR(M); all its homology is zero. Indeed the actual source
DR(S) and target DR(R) both have only constants, identified by inclusion,
so their quotient DR(M) is acyclic. Tensoring over C gives

HH_i(B,C)=0 for EVERY i.

In particular HH_0 vanishes even without the coefficient DR argument:
every PBW defect m u^a v^b is the commutator
[P,-s D_P^(a+1)D_Q^b/(a+1)] modulo B, where s represents m.
This is an explicit commutator primitive, not a putative operator trace.
Thus the natural full commutator-homology finite-class route is empty even
for a hypothetical nonzero operator quotient. It does not prove C=0.

## 6. Scoped reviewed key-module input and first gap

Read the independent full-Phi algebra/support reviews before considering
that route. Their accepted theorem supplies a finite canonical TARGET
key algebra for its stated common-Phi source gap, including arbitrary N,
but does not cover q=1 and does not make S finite over R. Its finite
C[P,Z]-basis is a basis of R, not of S or D. No transfer to the arbitrary
Keller carrier in this task is admitted without that missing source adapter.

FIRST GAP: a new coefficient-growth theorem or actual finite lattice that
controls S over R. Literal order-goodness already assumes that theorem;
finite adjoint-subspace extraction is impossible; all natural Hochschild
classes of D/B vanish. The exact quantitative narrowing is that every
nonzero operator defect has strictly growing adjoint spans of dimension
at least n+1, while its full commutator homology remains zero.

Author-freeze context: observed HEAD still equals the base above. Concurrent
shared tracked edits now have full HEAD patch SHA-256
e5de5a6a42819fb57ba2a667b210a5913abbb87c391ff2d64f28d3eb3c8050c1.
The mathematical candidate is this separately hashed untracked author file;
the task-start empty patch is not asserted to describe current shared state.
