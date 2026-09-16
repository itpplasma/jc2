# Continuation validation and exact remaining implication

2026-09-15. Decision: FOLLOW THROUGH with the integral different and
logarithmic source trace; the attempted universal regularity proof has
not been obtained. Status: AUTHOR PROOF, independent review pending.
Unrestricted JC2, universal H9 and universal H10 remain unproved here.
This is a research delivery record, not a replacement for PLAN.md.

## 1. Exact new mathematical deliverables

10-placewise-source-sign-and-contact-coverage.md:
For an actual normalized F=p branch, ord_s(t)=-b and
J(F,G)=C*t^(T-1), the signed integer

    j_s=-ord_s(F_u)-b*T

satisfies ord_s(dG)=j_s-1. It is positive precisely for finite G and
negative precisely for a pole. It transports through a radial adapter
when measured on the SAME place; a chart cover multiplies it by the
ramification index. At a terminal positive contact, the branches with
finite angular coordinate have j_s=-nD: they are poles of G. Consequently
R10-03's root-switching existential path is not an enumeration of the
finite-value ramification places in B_fin. This limits an attempted use
of R10-03, not its stated theorem.

11-integral-different-and-logarithmic-source-trace.md:
Let N be the integral closure of C[P,Q] in C(x,y), K=C(P), q=Q and
delta=J(P,-)/kappa. The finite integral derivative-defect module

    Pcal=(N+N*delta(N))/N subset C[x,y]/N

has generic realization Omega_(N_K/K[q]), whose K-dimension is B_fin.
For an INTEGRAL K[q]-basis of N_K, with trace Gram discriminant Delta_N
and connection matrix A,

    H'=A^t H+H A,
    tr A=(1/2)*Delta_N'/Delta_N,
    Theta=(kappa/2)*d log Delta_N,
    sum_(finite q values) Res Theta=(kappa/2)*B_fin.

All places are included. A hypothetical nonautomorphic polynomial Keller
pair forces a genuinely nonzero logarithmic class, with positive integer
ramification weights and no cancellation among the finite residues.
The residue at infinity balances their sum; it is not suppressed.
The class is not the already exact literal source differential of 09.

12-exact-orbit-growth-and-stable-lattice-criterion.md:
At a finite-value place of q with index e, a pole of f of order a>0 gives

    ord_s(delta^n f)=-a-ne for all n>=0.

For the pair (delta^n x,delta^n y), the pole divisor is eventually EXACTLY

    D_n=sum_(s in S_fin)(a_s+n*e_s)[s],
    deg D_(n+1)-deg D_n=B_fin+|S_fin|.

Thus the unramified missing points, invisible to the different, remain
visible to polynomial-orbit growth. Either a sublinear coordinate-orbit
degree bound, or a finite FULL-RANK delta-stable K[q]-lattice spanning
C(x,y), would force all four inverse identities. Neither producer is
constructed universally by these results.

## 2. The closing attempt and its first unsupported inference

The following are proved equivalent for an actual polynomial Keller pair:

    all four polynomial inverse identities;
    B_fin=0;
    Delta_N in K^*;
    Theta has no finite pole in the integral frame;
    delta(N_K) subset N_K;
    Pcal=0.

Nonautomorphy would give the NONZERO side of the global invariant.
The remaining task is to derive its ZERO side from the complete source
constraints, without assuming automorphy. The attempted inference

    delta(C[x,y]) subset C[x,y]
      => delta(N_K) subset N_K

has not been proved. Regularity on the original affine generic fibre
omits exactly the boundary places restored by Spec N_K. Likewise,
finite U1 coefficient support does not yet produce a finite full-rank
stable K[q]-lattice. K[q] itself is stable but has rank one, and a
rational change of frame can erase tr A while leaving ramification.
These are the precise missing constructions, not omitted inverse
identities or a generic-fibre component hypothesis.

No theorem equating this determinant-line class with the H5 covector,
the bottom moment, or the B16 nonlinear square obstruction in all
parameters is asserted. Their previous scoped calibrations are preserved.
R10-11's vertical component-torsion classification is a complementary
layer, not identified with horizontal ramification by an unsupported
universal equality.

Coordinate convention: ordinary relabeling of the q-line transports
(1/2)d log Delta_N as a differential; kappa is then a fixed source scalar.
Changing the ACTUAL polynomial pair also changes its Jacobian scalar and
requires the corresponding scaling. An affine q substitution over K is
not declared a polynomial target automorphism over C. No denominator of
P is thereby admitted into an allowed source primitive.

## 3. Pinned executable validation

Both programs were executed locally, with exit status 0, Python 3.13.5,
SymPy 1.14.0. All GitHub reads and writes used the connector. No network
access is used by either program. Source bytes were checked against the
Git blob hashes returned by the connector at commit
9b95ca6b9ed299edf2c1646912b1ddeda93ef1b9.

| Repository file | Bytes | Git blob | SHA256 | Outcome |
|---|---:|---|---|---|
| check_boundary_different.py | 12570 | 41201b60f4638b3636e9833c279f62f64dd11fd1 | 9cfb82d5626f9a8eb5d23fbc86e67356a0e38c58a48341825edfd31e530aa907 | 701 exact checks PASS |
| check_calibrations.py | 5068 | 968527ebe455e7b220f3132b8621e6b466d709f8 | b271e83807070987c5ca6eed7552556d487e116a3b727d77df97704582a42fc4 | 47 exact checks PASS |

Replay from this directory:

    python check_boundary_different.py
    python check_calibrations.py

The new check groups are:

    adapter 18; auto 21; contact 9; cubic 7; different 69;
    divisor 105; elliptic 9; frame 4; orbit 175; order 4;
    plane-orbit 70; pole-q 175; rational 35.

Their sum is 701. Including the retained 47 gives 748 exact controls,
not 748 independent theorems or a universal search. The multiplication
trace matrix and the differential connection are constructed separately
and compared with a resultant discriminant. This is computational
cross-checking, not a review by an independent researcher/model.

The uploaded copy of the old checker contained six additional explanatory
comments. Removing those comments in a separate local pinned copy
reproduced the committed Git blob EXACTLY; that pinned version was rerun.
The repository's old checker was not modified. Its 47-check output agrees
with the uploaded copy.

Local complete-output SHA256 digests:

    boundary_different_replay.log:
      3764450368da1e24cb7ece1a9c0dc50182e5e83d872ff8e7518f78ebea501de6
    calibrations_pinned_replay.log:
      f81bc15ea4c0afe0d02ef2adf703cd2340cc98932de0cc6665c01582688d964d

These are observed replay digests, not advance predictions. Predictions
are in notes 10--12 and the checker docstrings. The logs are reproducible
stdout records; no claim is made that local log files are repository
artifacts. No repository-wide gate, Lean check, independent referee or
PROVED HERE promotion was performed.

## 4. Commits and scope

Continuation base: 100fd46da259374ca5e403d0715490b5dd5f6b88.
Main read: 2eee20e8262c66033c8242ba76061f175d71436d.

- dbfdc0b45acef84439e666a7ccc4d8627b283c1e: note 10.
- d7e272066054f512b5d849630c7dfd30cc2dde46: note 11.
- 48c4d60e59512e0eae56bf0047cdc4809c818101: note 12.
- 9b95ca6b9ed299edf2c1646912b1ddeda93ef1b9: new checker.

Only worker/r10-05-global-source-class-20260915 is written. The final
readback and compare should show only files inside the requested R10-05
directory. Main, max, other workers, proof graph and frozen gate files
are untouched. Integration and promotion require independent review.
