# Complement intersection ledger

20 September 2026. **EXACT THEOREM; bounded matrix replay in the companion
checker.** Frozen research base: `a0d1429d37be06d1a2841bc8a28efc0485c280ab`.
This note addresses only the rational rank identity for a compact complement;
it is not a source-to-target adapter and does not prove the C incompatibility
theorem.

## Frontier packet

**CLAIM.** Let (X) be a closed oriented smooth (4)-manifold, let (N) be
a compact oriented codimension-zero regular neighbourhood of an embedded SNC
union (E) of closed oriented surfaces, put

    Y = partial N = partial W,       W = X \ int(N),

and work over (k=\mathbf Q). Let

    Q_X : H_2(X;k) x H_2(X;k) -> k

be the nonsingular intersection form and

    V = im(H_2(N;k) -> H_2(X;k)).

For the canonical map

    iota_W : H_2(W;k) -> H_2(W,Y;k)

from absolute to relative homology,

    rank(iota_W)
      = b_2(X) - dim(V) - dim(V intersect V^perp).       (RD)

Here orthogonals are for (Q_X), and (V) may be degenerate. The same
statement holds for any compact oriented codimension-zero (N); SNC structure
is not needed after (N) has been chosen.

**ESTABLISHED.** Poincare duality makes (Q_X) nonsingular over (k), and
Poincare--Lefschetz duality plus the universal coefficient theorem make the
pairing

    H_2(W,Y;k) x H_2(W;k) -> k

perfect. The long exact sequence of the pair ((X,N)), followed by excision,
is the required bridge. No (H_1(X)), (H_1(N)), or (H_1(W)) vanishing is
used.

**FIRST GAP.** None for (RD). The separate global C step still has to show a
positive rank for every relevant nontrivial marked cover; this ledger only
identifies the rank once the compact complement is known.

**FALSIFIER.** An exact compact oriented decomposition for which the image of
(H_2(W)) in (H_2(X)) is not (V^\perp), or for which the relative pairing
used below is not perfect. Neither can occur over (\mathbf Q) under the
stated compactness/orientation hypotheses. Integral coefficients would require
a separate torsion/saturation analysis.

## Exact derivation

Write

    a : H_2(N;k) -> H_2(X;k),
    b : H_2(W;k) -> H_2(X;k),
    U = im(b),

and let

    rho : H_2(X;k) -> H_2(X,N;k) ~= H_2(W,Y;k)

be the map in the pair sequence, with the displayed isomorphism supplied by
excision. Exactness gives

    ker(rho) = im(a) = V.                                  (1)

For (x\in H_2(X;k)) and (z\in H_2(W;k)), naturality of the relative
intersection pairing gives

    <rho(x), z>_W = Q_X(x, b(z)).                           (2)

One way to see (2) is to represent (x) by a cycle transverse to (Y),
restrict it to (W) as a relative cycle, and use the same transverse
intersection points with a cycle (z) in the interior of (W). This is also
the standard excision/naturality square for the intersection pairing.

By PL duality (H_2(W,Y;k) ~= H^2(W;k)), and by UCT over a field

    H^2(W;k) ~= Hom_k(H_2(W;k), k).

Thus the pairing in (2) is perfect. It follows that

    rho(x)=0  <=>  Q_X(x,U)=0  <=>  x\in U^perp.         (3)

Comparing (1) and (3) proves

    V = U^perp.

Since (Q_X) is nonsingular in finite dimension,
((U^\perp)^\perp=U), and therefore

    U = V^perp.                                            (4)

Now the absolute intersection form of (W) is the pullback of the global
form:

    q_W(z,z') = <iota_W(z),z'>_W
              = Q_X(b(z),b(z')).                          (5)

The PL pairing identifies (H_2(W,Y;k)) with (H_2(W;k)^*), so the rank of
(iota_W) is the rank of (q_W). Because (b:H_2(W;k)\twoheadrightarrow U)
is surjective, (5) says that (q_W) is a pullback of (Q_X|_U), with an
extra zero kernel only; hence

    rank(iota_W) = rank(Q_X|_U) = rank(Q_X|_{V^perp}).       (6)

Let (n=b_2(X)), (d=dim V), and (e=dim(V\cap V^\perp)). Then

    dim(V^perp)=n-d,
    rad(Q_X|_{V^perp})
       = V^perp \cap (V^perp)^perp
       = V^perp \cap V
       = V\cap V^perp.

Taking dimension minus radical dimension in (6) proves (RD):

    rank(iota_W) = n-d-e.

The argument permits (V\cap V^\perp\ne0); no nondegeneracy of the
intersection form restricted to (V) is being assumed.

## What hypotheses are actually present

The proof uses only:

1. (X) is a compact closed oriented (4)-manifold, so (Q_X) is
   nonsingular over (\mathbf Q);
2. (N) is a compact oriented codimension-zero submanifold with boundary,
   and (W=X\setminus int(N)) (round corners if the regular neighbourhood
   initially has corners);
3. coefficients are a field, here (\mathbf Q).

Neither (H_1(X;k)=0) nor any condition on the first homology of (N,W,Y)
is required. Those groups affect other exact-sequence ranks and integral
torsion, but not this rational identity. The embedded-SNC description of (E)
is useful for constructing (N) and its boundary plumbing, not for (RD).

Over (\mathbf Z), the assertion with ordinary ranks after tensoring with
\(\mathbf Q\) remains true, but a statement about integral maps or integral
intersection lattices needs torsion and primitive-image data. The checker below
does not make an integral claim.

## Matrix oracle and topological calibrations

For a nonsingular symmetric (n\times n) matrix (Q) and a full-column-rank
matrix (S) spanning (V\subset k^n), the exact matrix form of (RD) is

    rank(iota_W) = rank(Q|_{V^perp})
                  = n - rank(S) - (rank(S)-rank(S^T Q S)).

The second equality uses

    dim(V\cap V^perp) = dim ker(S^T Q S)

for a basis matrix (S). The companion Python checker computes the left-hand
side independently by taking an exact nullspace basis (P) of
(S^TQ) (so its columns span (V^\perp)) and ranking (P^TQP). It exercises
arbitrary exact symmetric nonsingular integer forms and subspaces, including
isotropic/degenerate restrictions, rather than checking only the closed form.

The named calibrations are:

* (X=\mathbf {CP}^2), (N) a (+1) tubular neighbourhood of a projective
  line: (Q=[1]), (V=\langle1\rangle), and (W\cong B^4), so the rank is 0.
* (X=S^2\times S^2), (N=S^2\times D^2) around a factor: in the basis
  of the two factors (Q=\left[\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right]),
  (V=\langle(1,0)\rangle=V^\perp), and (W\cong D^2\times S^2) has rank 0.
  This is the essential degenerate-(V) control.
* For (N=B^4) (the empty-divisor/ball calibration), (V=0) and the
  punctured (X) has rank (b_2(X)). Taking
  (X=(S^1\times S^3)\#\mathbf {CP}^2) gives (H_1(X;\mathbf Q)\ne0) and
  rank 1, directly checking that simple connectivity is irrelevant.
* In the same (H_1\ne0) manifold, a (+1) sphere in the
  \(\mathbf {CP}^2\)-summand gives (Q=[1]), (V=k), and rank 0 for its
  complement, again matching the formula.

These are calibrations of the rational intersection calculation, not claims
about the unresolved source-labelled cover or about positivity. In particular,
(RD) says only that a positive rank is incompatible with a plane complement
when an independent plane-source argument proves the corresponding rank-zero
condition.

## Scope guard for the boundary-rank shortcut

The identity (RD) must not be conflated with the separate formula used in the
C cover tables. For a connected compact (4)-manifold (M) with connected
boundary, and with (H^3(M;k)=0) (for example a finite (2)-complex), the pair
sequence and PL duality give

    b_1(partial M) = b_1(M) + b_2(M) - rank(iota_M).       (7)

For a transitive finite cover (M=\widetilde W\) this can be rewritten as a
boundary-rank deficit only after all of the following are established
separately:

* (b_1(\widetilde W)=c) (the source-labelled C3 condition);
* (\chi(\widetilde W)=\mu\chi(W)), from the actual unbranched finite cover;
* the plane/source Euler calibration
  (\chi(M)=1-\chi(\Sigma)) for the source core (M=\widetilde W),
  equivalently (\chi(\Sigma)=1-\mu\chi(W)) for the target core (W);
* connectedness and the vanishing needed for the displayed pair-sequence
  reduction.

Under those inputs, (b_2(\widetilde W)=\chi(\widetilde W)-1+c) and the
usual expression

    2c - chi(\Sigma) - b_1(partial \widetilde W)
      = rank(iota_\widetilde W)

follows. C3 by itself supplies only (b_1(\widetilde W)); it does not supply
the Euler identity or (b_2(\widetilde W)), and therefore cannot justify that
deficit formula. This is an application-level obligation, not a hypothesis
hidden in (RD).

As a concrete scope control, the Kulikov affine surface obtained from
\(\operatorname{Bl}_P(\mathbf P^2)\) after deleting the strict nodal cubic
\(3H-2E\) and conic \(2H-E\) has those two divisor classes spanning
\(H_2\). The present formula therefore correctly gives rank zero for that
complement. A nontrivial degree-three etale map on this affine surface does
not turn this into a plane-source conclusion: its source Euler characteristic
is (4), not (1), and the generic target branch quartic has four places at
infinity. This is a warning against a generalized positive-rank shortcut,
not a counterexample to (RD) and not a refutation of the actual
Chau/Euler-restricted frontier.

## Cycle output

**MODE / RESULT:** FALSIFY/REPAIR completed: the proposed identity is true at
the stated rational topological scope; no (H_1(X)=0) hypothesis is needed.

**CLAIM AND SCOPE:** (RD) for every compact oriented codimension-zero split
of a closed oriented (4)-manifold over (\mathbf Q).

**EVIDENCE:** exact pair sequence, excision, PL/UCT perfect pairing, and the
companion exact matrix replay with positive/negative and degenerate controls.

**FIRST GAP:** none in the identity; uniform positivity for the actual C cover
remains open.

**SURVIVING CONDITIONAL SUFFIX:** positive rank would obstruct a plane source
only after the source-labelled complement identification, the plane Euler
identity, and the boundary-rank hypotheses are supplied.

**NON-CLAIMS:** no universal C incompatibility, no assertion that covers force
positive rank, no integral torsion conclusion, and no Hodge-theoretic input.

**NEXT DISTINCT ACTION:** apply this exact ledger to a fully marked source
cover, with its (b_1)/Euler and boundary-rank data independently established.
