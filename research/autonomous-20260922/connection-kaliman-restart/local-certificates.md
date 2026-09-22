# Exact local certificates for the remaining connection bound

22 September 2026. AUTHOR-PROOF; independent review pending.
Continuation of `connection-kaliman-restart/proof.md` at `8a19d05`.
The original source proofs and reviews remain pinned to `ac175fc`.

## Scope and precise benefit

The torsion-free restart leaves a positive generic orbit V of rank at most
2g. This note gives an exact local necessary-and-sufficient certificate
for its finiteness over C[u], and an all-orders test in an explicit Euler
frame. These statements do not construct the certificates from a Keller
source. They replace an unspecified uniform bound by precise matrix and
initial-section conditions, and prohibit several false shortcuts.

The local algebra is valid for rational differential modules in any
geometric origin; it is NOT an actual-plane source theorem. Its application
uses the separately stated Kaliman restart and the actual quotient map.
The Euler test is conditional on a supplied exact frame. No formal normal
form, finite jet truncation, global gauge or monodromy triviality is inferred.

## 1. Finite generic discovery versus integral generation

Let B=C[u], K=C(u), and let V be a finite-dimensional K-vector space with
connection nabla. Let s_1,...,s_m be vectors whose differential K-span is V.
Put

    N=sum_{i,n>=0} B nabla^n(s_i).

For the application, s_i=nabla[a_i] for a C-basis a_i of the new U_D.
The torsion-free source restart embeds this literal N into V.

There is a finite GENERIC span test: start with V_0=span_K(s_i) and
V_{j+1}=V_j+span_K(nabla(V_j)), using a basis of V_j. If two consecutive
spaces agree, V_j is connection-stable, so all later spaces agree.
Every strict increase raises rank. Hence a basis of the full generic hull
is found after at most dim_K V minus dim_K V_0 strict increases. This is
not finite generation over B. In the actual application the generic rank
is at most 2g; raw polynomial degree is irrelevant to this test.

Choose a rational basis of V and write nabla(a)=a'+C(u)a, with columns.
The initial s_i have rational coordinates. The finite set Sigma consisting
of poles of C and these coordinates contains the poles of all iterates.
The unknown is the ORDER at these fixed places.

## 2. Local lattice certificate theorem

For c in Sigma set z=u-c and O_c=C[u]_(u-c), a discrete valuation ring.
The following are equivalent:

(a) N is finite over B;
(b) for every c in Sigma there is G_c in GL_r(K) such that

    C_c=G_c^{-1} C G_c + G_c^{-1} G_c' in Mat_r(O_c),    (6)
    G_c^{-1}s_i in O_c^r for all i;                     (7)

(c) the coordinates of every orbit vector have uniformly bounded negative
    z-valuation at each c in Sigma.

Proof. A finite N is torsion-free because it is inside V. Its localization
N_c is a finite free O_c-module of full rank r. A basis consists of rational
vectors; use them as the columns of G_c. Connection stability and the
Leibniz rule give exactly (6), while the initial vectors give (7).
Conversely (6) makes the lattice G_c O_c^r stable under nabla, since
ordinary differentiation preserves O_c. By (7) it contains every orbit
vector. The finitely many entries of G_c give a fixed lower valuation
bound, proving (c). A product q=product z^{M_c} clears those finitely many
bounds. Then N is a B-submodule of q^{-1}B^r, hence is finite by
Noetherianity. This also proves the implications without assuming that
N was already finite. There are no other finite poles; no infinity degree
bound is needed. All statements are about the generated differential
subspace V, NOT an unnecessarily larger ambient cohomology module.

Thus an exact matrix identity at finitely many places is a valid final
certificate. A proposed matrix can be checked by rational operations and
polynomial divisibility. The theorem supplies no degree bound or universal
algorithm for FINDING the G_c from the unknown Keller pair.

Two independent obligations are visible in each certificate:

* the connection must be ordinary in the selected lattice, (6);
* the actual initial marked sections must belong to that lattice, (7).

Trivial monodromy, integer exponents or regular singularity cannot replace
both obligations. Nor does a pole in the original matrix refute existence
of a different ordinary lattice.

## 3. An exact all-orders Euler-frame test

Assume at one finite place that a supplied exact meromorphic frame puts
nabla in the form

    d/dz + R/z,                 R a constant complex matrix.          (8)

Initially take a rational vector a(z), or more generally a formal Laurent
vector with finite negative tail. For every eigenvalue lambda of R let
P_lambda be its generalized-eigenspace projection. All ordinary iterates
nabla^n a have a common lower Laurent-valuation bound IF AND ONLY IF:

    P_lambda a=0                              for lambda not in Z;
    (R-lambda I)P_lambda a=0                   for lambda in Z;
    ord_z(P_lambda a)>=-lambda                 for lambda in Z.      (9)

Here the second condition removes generalized Jordan directions, and the
valuation of a vector is the minimum of its nonzero coordinates. For a
rational vector these conditions are exact finite rational identities and
valuation tests once the constant matrix decomposition is supplied.

Proof. For every coefficient vector w_j of a(z)=sum z^j w_j,

    nabla^n(z^j w_j)
      =z^{j-n} product_{k=0}^{n-1}((j-k)I+R) w_j.       (10)

Induct using the Leibniz rule; all factors commute. On the generalized
lambda-eigenspace, if j+lambda is not a nonnegative integer, every factor
is invertible, so a nonzero coefficient survives for arbitrary n and
occurs at exponent j-n. If j+lambda=m is a nonnegative integer, for n>m
exactly one factor is the nilpotent operator R-lambda I; all other factors
are invertible. Therefore the coefficient is eventually killed precisely
when it belongs to the actual eigenspace, not merely the generalized one.
Different original exponents j give different output exponents j-n, and
different generalized eigenspaces are in direct sum, so these offending
terms cannot cancel.

Conversely, under (9) a term in the lambda-eigenspace can survive only
while n<=j+lambda. Its output exponent then obeys j-n>=-lambda. The finite
spectrum gives one lower bound for all terms and all n, proving the claim.
The corresponding ordinary lattice on the active eigenspaces has basis
z^{-lambda}e_lambda. Condition (9) says the actual initial sections belong
to that lattice. This proves a universal all-orders statement, not an
extrapolation from the finite replay below.

## 4. Sharp controls and limits

Fractional mode: nabla e=(1/2)z^{-1}e, a=e. Every iterate has a nonzero
coefficient of valuation -n. Finite rank and regular singularity are not
a denominator bound.

Integer but wrong initial section: nabla e=z^{-1}e and a=z^{-2}e.
The horizontal basis is h=z^{-1}e, but a=z^{-1}h is polar in that basis.
Every iterate has valuation -2-n. Even trivial local monodromy does not
make a given orbit finite.

Nilpotent mode: R=[[0,1],[0,0]], a=e_2. Then for n>=1,

    nabla^n a=(-1)^{n-1}(n-1)!z^{-n}e_1.

All exponents are zero, but the Jordan component causes unbounded poles.

Good integral shift: nabla e=-2z^{-1}e and a=z^3 e. The first derivative
is z^2 e and the next is zero. G=z^2 gives C_c=0 and initial coordinate z.
Thus a singular-looking original matrix is not itself an obstruction.

Irrelevant ambient mode: for R=diag(0,1/2) and a=e_1, the orbit is constant.
One must restrict to its rank-one differential hull; rejecting it because
the unused ambient eigenvalue is fractional would be wrong.

None of these is offered as a complete Keller-source control. The first
three explain exactly what the actual source argument must prevent in a
lawfully reconstructed local period connection. Formal gauges have to be
applied to BOTH the connection and the marked initial sections.

## 5. Consumer and current unresolved source step

Apply Section 2 to the positive compact-period orbit after the source
reselection. Any construction of certificates (6)-(7) at its finitely many
finite places proves literal orbit finiteness, because torsion has already
been removed on the new source. The reviewed finite-stable-module theorem
then contradicts the nonzero orbit. This would complete the universal
connection route with the original inverse identities transported.

What is NOT proved here is the decisive implication

    actual polynomial mate + complete source-unit adjoints
             => certificates (6)-(7) at every finite place.

In an Euler frame, the missing source assertion is exactly the simultaneous
absence of fractional/Jordan components AND the required integral orders
of the actual sections in (9). Neither constant marked residues nor a
rank bound proves those compact-period conditions. The mathematical
frontier remains red, not a pending mechanical matrix calculation.

## 6. Concurrent compact-orbit control

Before publication, main advanced to `3cde172f4439a4173be68883776205a3f7114d8c`.
Its `connection-lattice-producer-max/local-compact-orbit-low/proof.md`
constructs the exact punctured-plane control u=y^2-x^3, v=x on
C[x,y,y^{-1}], with volume -2y dx wedge dy. Its full marked generator
1/y has compact class e satisfying nabla(e)=-e/(6u); the literal orbit is
C[u,u^{-1}]e. This is precisely a fractional Euler mode in Section 3.
The control has connected affine fibres, no B-torsion, a regular primitive
and source-unit-ideal generation, but is not the original polynomial plane
with constant Jacobian volume. It therefore reinforces the remaining
whole-plane obligation and does not refute the lawful restart.

In particular neither u-adic vanishing nor an ordinary-looking completed
quotient can replace (6)-(7): the displayed nonzero orbit has zero u-adic
completion. This note reuses that separate reviewed calculation as a scope
warning; it does not present it as a new author result or independently
rerun its geometric review. The first note removes torsion, not infinite
base divisibility. The actual-source denominator theorem is still absent.

## 7. Exact replay

`check_local_connection.py` compares direct rational differentiation with
(10), tests all three bad modes and both good controls, checks a
non-diagonal rational gauge by differentiating its explicit solution,
rejects the wrong gauge sign, and checks polynomial-coframe signs on an
actual plane automorphism. A separate Broughton calculation checks
Jac(x+x^2 y,xy)=x+x^2 y and the rational slice 1/x.

The first author run caught an incorrect sign in that last calibration:
with delta=Jac(u,-), the slice is +1/x, not -1/x. The corrected final run
passed 126 exact assertions over Q(z) and Q(x,y). This is an author-run
identity oracle with positive and mutated controls, not a fresh independent
mathematical review or a computation on a hypothetical counterexample.
Checker SHA-256:
`b5521c1caf3e555a00b31ae228c3ff2e1b401b1a09e6e8d2e21a1159f47792f8`.

No primary theorem is imported for the local lattice algebra or (10).
Deligne regularity belongs to the separately reviewed terminal consumer;
it is not used here to assert that a local G_c exists. No claimed new
literature priority, source finiteness, graph promotion or JC2 closure.
