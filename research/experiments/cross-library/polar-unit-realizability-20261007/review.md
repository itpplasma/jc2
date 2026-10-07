# Independent reconstruction of the frozen polar-realizability packet

VERDICT: PASS

REVIEWED SCOPE: The universal polar-identity equivalence over C; the explicit
non-Keller polynomial pair; its full finite normalization for the NEW target
coordinates; field degree eight; the actual missing unramified prime; and the
stated rational-function interpretation at polar infinity branches. This is
independent mathematical reconstruction, not author self-check or promotion.

FIRST BAD BRIDGE: none within that scope.

## Frozen inputs and evidence

Reviewed on 2026-10-07 at read base
`c9dcfb11dc3c7db1e3db028f6c02400ac98fe47f`. Before reconstruction I recomputed
every candidate and source SHA-256 in `freeze.json`; all matched. Concatenating
the three `git diff --no-index --binary /dev/null PATH` outputs in the frozen
order reproduced patch SHA-256
`f95b0d0ab164a88fa7ad72c09d2ea6df250d5f83e635cc3d628f3ac77140eaeb`.
The base commit exists. The target and weighted-pole source also match their
base-commit blobs. The two methodological PDFs are absent from that base tree;
their frozen byte hashes nevertheless match the local copies. Neither PDF is
used as a mathematical premise in this audit.

I read the target, the source/carrier and computation contracts, the frozen
candidate files, and the nearest weighted-pole calibration and polar-pivot
passage. The focused reservoir search returned no matches. I reran the frozen
verifier successfully, including its negative/mutated mates and independently
specified automorphism inverses. Its output agrees with `verification.json`.
The computations certify the displayed formulas; the universal and geometric
arguments below are independently reconstructed.

## Reconstruction in dependency order

1. **Universal equivalence.** Let `D=C[X,Y]`. If
   `A G_X+B G_Y=1`, coefficientwise integration in Y gives a polynomial H with
   `H_Y=A`. Hence `J(G,H)-1=-G_Y(B+H_X)`. Conversely,
   `J(G,H)-1=G_Y T` gives
   `G_X H_Y-G_Y(H_X+T)=1`, so the gradient ideal is D. This uses characteristic
   zero for polynomial integration. Over C the Nullstellensatz identifies a
   unit gradient ideal with absence of critical points. When `G_Y=0`, the unit
   ideal forces `G_X` to be a nonzero constant and the same argument applies.
   When `G_Y` is a nonzero constant, the quotient identity is vacuous and the
   gradient ideal is automatically a unit ideal. A constant G satisfies neither
   condition. No prescribed mate is being quantified over: existence of some H
   does not assert anything about the restrictions of a fixed Keller mate.

2. **Whole-source formulas.** With `s=X-Y^2`, differentiation gives

       G_X=1+2sY,  G_Y=s^2-2Y-4sY^2,
       H_X=-Y^2,   H_Y=1-2sY+8Y^3.

   Multiplying gives `G_X H_Y+4Y^2 G_Y=1`, and therefore
   `J=1-3Y^2 G_Y`. These are identities in the same polynomial source ring,
   rather than identities in unrelated local models. They prove global
   nonsingularity of G and the complete scheme-theoretic polar identity. At
   `(0,0)` and `(0,1)`, J is respectively 1 and -8. At Y=1 it is
   `-3X^2+18X-8`; its two roots give retained critical points, and at either
   root `G_Y=1/3`, so those points are off the polar curve. Thus this pair is
   demonstrably non-Keller even though its polar identity holds everywhere.

3. **Full normalization, reconstructed without borrowing the old target.**
   There is also a direct affine description of the candidate's two-chart
   surface. Put `u=sy` and

       T=C[g,y,u]/(u^2+u-gy),  g=s+s^2y.

   The relation is monic in u, so T is finite over `C[g,y]`. Localizing at y
   eliminates g and gives the domain `C[y,y^-1,u]`; monicity makes the
   localization injection faithful, hence T itself is a domain. Its fraction
   field is `C(s,y)` via `s=u/y`. It is smooth: simultaneous vanishing of
   the derivatives `-y,-g,2u+1` would give `y=g=0,u=-1/2`, which violates
   the defining relation. Thus T is normal and is the full integral closure
   of `C[g,y]` in that fraction field. This independently verifies the
   candidate's use of projective plus quasi-finite implies finite.

   The source is exactly the open complement of
   `E=V(y,u+1)`. On `D(y)` take `s=u/y`; on `D(u+1)` take `s=g/(u+1)`.
   The relation makes them agree, and each recovers `g=s+s^2y,u=sy`.
   These opens cover the complement of E and identify it with `Spec C[s,y]`.
   In the second candidate chart, `u=tz-1,y=t^2z-t,g=z`; consequently this
   E is precisely its omitted line `t=0`.

   The NEW polynomial output is already in T:

       h=y(1-u)+(3/2)y^4.

   Set `A=y+(3/2)y^4-h`. Then `A=uy=sy^2`, and
   `F=A^2+yA-gy^3=0`. Explicit expansion gives

       F=(9/4)y^8+(9/2)y^5-3hy^4-gy^3+2y^2-3hy+h^2.

   Its constant leading coefficient makes y integral over `R'=C[g,h]`.
   Next u is integral over `R'[y]` by `u^2+u-gy=0`, and
   `T=R'[y,u]`. Therefore T is finite over the NEW R'. Since it is normal
   with fraction field L, it is the full integral closure of R' in L:
   an element of L integral over R' is integral over T and belongs to T;
   conversely all of T is integral over R'. This proves the required new-pair
   finiteness, rather than merely retaining an old finite cover.

4. **Degree eight and irreducibility.** The nonzero Jacobian makes g,h
   algebraically independent. Work over `k=C(h)`. The coefficients of F as a
   linear polynomial in g over `k[y]` are `-y^3` and `A^2+yA`; they are
   coprime because the latter has value `h^2`, a nonzero element of k, at y=0.
   The primitive linear polynomial is irreducible over `k(y)[g]`; Gauss's
   lemma therefore makes F irreducible in `k[y,g]`. Viewed next as a polynomial
   in y over `k[g]`, F is primitive because its leading coefficient is 9/4.
   Gauss's lemma makes it irreducible over `C(g,h)[y]`. Finally `s=A/y^2`
   in L. Thus `L=C(g,h)(y)` and `[L:C(g,h)]=8`. Neither generic dominance
   nor merely displaying a degree-eight annihilator is being mistaken for this
   degree calculation.

5. **Actual missing unramified prime and local orders.** In T, E has residue
   ring `C[g]`. At its generic point u is a unit and the relation gives
   `u+1=gy/u`, so y is a uniformizer. The output satisfies

       h/y=1-u+(3/2)y^3 = 2 mod E.

   Hence E lies over the target prime `(h)`, has ramification index one and
   residue degree one, and maps isomorphically to that target line. In
   characteristic zero this is an unramified prime of the actual finite
   normalization. It is missing because it is exactly outside the source open.
   Moreover `v_E(Y)=1`, `v_E(s)=-1`, and `v_E(X)=v_E(s+y^2)=-1`.
   The second chart gives `ds wedge dy=-dt wedge dg`, so the source volume has
   order zero; differentiating the transported h gives `h/t=-2 mod t` and
   `J=-2 mod t`, hence `v_E(J)=0`. These facts agree with the source-to-target
   differential identity and do not silently require ramification index >1.

6. **Full polar scheme and infinity scope.** In `D/(G_Y)`, the classes of
   `G_X` and `H_Y` are mutually inverse. This retains all scheme multiplicities.
   Pullback to the normalization of each reduced component preserves the
   identity. On any smooth complete model of that component, it is an identity
   of rational functions. Both functions are units on the affine normalization,
   so their divisors are supported at infinity, and their orders sum to zero at
   every infinity branch. This is exactly the asserted complete unit-divisor
   control. It does not say either function is regular or nonvanishing at
   infinity, assign a sign to its individual orders, or supply a global
   incompatibility. Scheme multiplicity and valuations on reduced normalized
   components are distinct assertions; neither is discarded here.

REPLACEMENT ARGUMENT: none needed. The affine normalizer reconstruction above
is an independent shorter certificate of the same object, not a change of
hypotheses or a repair of a failed claim.

CONDITIONAL SUFFIX THAT SURVIVES: All claims in the declared packet scope
survive unconditionally for this explicit non-Keller pair. For a hypothetical
Keller source, the quotient identity remains automatic; turning it into an
obstruction still requires a new argument using the globally constant Jacobian
or another independently proved distinguishing Keller consequence.

UNNECESSARY DEPENDENCIES: The universal equivalence needs only a characteristic
zero polynomial ring and a unit gradient ideal; algebraic closedness is used
only to equate this with absence of critical points. No external conjecture
conclusion, weighted descent theorem, degree cutoff, or numerical search is
needed. The direct smooth affine presentation can replace the projective-fiber
argument without changing the normalization.

NON-CLAIMS: This packet does not refute any full Keller assertion, exclude a
class of hypothetical Keller counterexamples, prove that the fixed G has no
Keller mate, or settle JC2. It refutes sufficiency of the listed weakened polar
premises for an obstruction. The external papers supply provenance for a
methodological prompt only; their mathematical results were not reconstructed
or imported. Correctness of the packet does not establish literature novelty
or promote authoritative project state.

REOPENING CONDITION: A future polar obstruction must state and prove a first
step that uses `J(G,H)-1=0` in the entire source, or a proved Keller consequence
not possessed by this same-source control. Repeating the polar identity,
polynomial partial-derivative compatibility, total divisor degree zero, or the
index-one missing-prime volume calculation is insufficient.
