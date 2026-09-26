# Joint Hamiltonian local finiteness: exact threshold and growth control

22 September 2026. AUTHOR-PROOF, not independently reviewed. Author
hamiltonian_joint_lnd_low. Base read: c0543bc10febd93180a422ae7bdc968cfc4346c0.
No authority files changed. Math-frontier DISCOVER/FALSIFY first attempt.

## Exact actual-source lemma

Let R=C[F_1,...,F_n] inside S=C[x_1,...,x_n] be any polynomial
constant-nonzero-Jacobian map. Let D_i be the inverse-Jacobian derivations,
so D_i(F_j)=delta_ij. Then the jointly locally finite part of S is exactly R:

    {f in S : dim_C C[D_1,...,D_n] f < infinity} = R.

Here joint finiteness is for each individual vector, not a finite module
hypothesis over R. This lemma is dimension-independent and is a threshold,
not a universal producer.

Proof. Put K=Frac(R), L=Frac(S), m=[L:K]. For any i there is no nonzero
g in L satisfying D_i g=lambda g for a nonzero constant lambda. Indeed
N=N_{L/K}(g) obeys partial_i N=m lambda N. A nonzero rational function of
F_i over C(F_j:j != i) cannot have a nonzero constant logarithmic derivative:
at infinity its logarithmic derivative has order at most F_i^{-1}.
The norm identity follows by extending the unique characteristic-zero
extension of the derivation to a normal closure and differentiating the
product of conjugates.

On a finite-dimensional joint invariant space W=C[D_1,...,D_n]f, therefore,
every D_i has only eigenvalue zero and is nilpotent. Define finite Taylor
projections E_i=sum_{k>=0} (-F_i)^k D_i^k/k! on locally nilpotent vectors.
The usual cancellation gives D_i E_i=0; E_i commutes with D_j for j!=i.
The finite Taylor identity gives

    f=sum_alpha F^alpha/alpha! (E_1...E_n)(D^alpha f).

Each coefficient is annihilated by every D_i. The inverse Jacobian is a
frame of Der_C S, so these coefficients are constants. Hence f belongs to
R. The reverse inclusion is immediate from ordinary target differentiation.

Equivalently, bounded source total degree of all mixed iterates of f is
exactly f in R. Thus the only missing implication in the proposed joint
finite-orbit proof is that x and y have bounded mixed derivative degree.
No estimate proving that is obtained here.

A related automatic fact is that no nonzero proper ideal of S is stable
under all D_i. Such an ideal would be stable under the source partials,
because they are S-linear combinations of the D_i; a nonzero member of
least total degree then forces a nonzero constant. Consequently absence
of common invariant curves is already automatic in every dimension and
cannot by itself produce finite orbits.

## Actual C3 orbit-growth certificate

Use exactly a,b,c from docs/control-normalization.md. Let D_a be the
polynomial lift of partial_a. The closed curve in the original C3 source

    gamma(t)=(t,-3/(2t),13/(2t^2)),    t in C*,

has image (-1/(4t^2),0,0). It is closed, with equations
2xy+3=0 and 2x^2 z-13=0. Along it,

    D_a|gamma = 2t^3 d/dt,
    D_a(x)|gamma=2t^3,
    D_a(y)|gamma=3t,
    D_a(z)|gamma=-26.

These formulas follow without inversion expansion: differentiate
(a,b,c) composed with gamma, obtaining (1/(2t^3),0,0); the invertible
Jacobian uniquely gives D_a gamma=2t^3 gamma'. Hence gamma is invariant
under D_a and for every integer k>=0,

    (D_a^k x)|gamma = 2^k (2k-1)!! t^(2k+1),

where (-1)!!=1. The proof is induction by applying 2t^3 d/dt. Distinct
Laurent powers are linearly independent, so x has an infinite-dimensional
D_a orbit, with every iterate nonzero. In particular the commuting frame,
polynomial slices, preservation of the entire polynomial source, and
absence of a common invariant ideal do not force local finiteness.

The normalized base map M=(c/2,b,a) has determinant one. Its polynomial
cotangent lift (q,p) -> (M(q), DM(q)^(-T)p) preserves the symplectic form.
Its target-coordinate derivative along the a coordinate restricts on
base-only functions to D_a. That derivative is Hamiltonian for a target
momentum (up to the chosen sign convention), has a polynomial slice a,
and has exactly the same nonzero iterates on x. Thus the explicit growth
certificate also survives the actual polynomial symplectic control; no
completeness hypothesis is used. This does not address dimension two.

Independent behavioral check performed with exact SymPy arithmetic:
the source determinant is -2, curve image is [-1/(4t^2),0,0], the first
column of the directly inverted Jacobian restricts to [2t^3,3t,-26], and
2t^3 gamma' independently gives that same vector. Universal growth is
proved by induction above, not extrapolated from finitely many iterates.

## Scope, closest controls, and unresolved bridge

The reviewed frozen plane automorphism in hamiltonian-global-producer
has both target derivatives locally nilpotent despite incomplete frozen
variable-coefficient transport. It therefore rejects an attempt to deduce
joint local finiteness from completeness of arbitrary frame combinations,
but it is not a counterexample to local finiteness of target derivatives.

Li, A note on Poisson derivations, Proposition 2.3, printed p.660,
[primary PDF](https://dml.cz/bitstream/handle/10338.dmlcz/147359/CzechMathJ_68-2018-3_6.pdf),
was read with proof. Its plane slice-to-LND assertion is equivalent to
JC2; it is not an established producer. No Friedland finiteness or Stein
surjectivity hypothesis has been imported.

The full-frame interaction removes simultaneous invariant ideals and
nonzero constant eigenvalues but permits infinite derivative growth in
an actual polynomial source. The decisive plane-only claim still needed
is bounded mixed-derivative degree for each source generator, or a stronger
plane-specific substitute implying one Hamiltonian is locally nilpotent.
Low produced no such implication and no residual source-class exclusion.
A Max continuation must supply that plane-only bridge, not reprove the
finite-orbit threshold. This record makes no novelty claim.
