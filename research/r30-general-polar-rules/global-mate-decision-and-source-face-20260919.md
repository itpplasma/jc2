# Actual source faces and a finite-dimensional, all-mate-degree test

19 September 2026. AUTHOR DERIVATION / CLASSICAL INTERFACE; review pending.
This note combines a source-faithful leading-face consequence with an explicit
completion of the existing R28 exactness/descent pipeline. It is NOT a new
universal JC2 obstruction or an implemented normalization algorithm.

## 1. Both actual rectangular faces are common powers

Suppose an actual polynomial Keller pair is supported respectively in
[0,ur] x [0,vr] and [0,us] x [0,vs], with positive u,v,r,s,
gcd(r,s)=1 and nonzero northeast corners. Let

    A(y)=[x^(ur)]P,       B(y)=[x^(us)]Q.

Their degrees are vr and vs. The coefficient of x^(u(r+s)-1) in the
constant Jacobian is zero, because u(r+s)-1>0. It is exactly

    u*r*A*B' - u*s*A'*B=0.                              (1)

Thus (A^s/B^r)'=0, so A^s=c B^r. Unique factorization gives

    A=alpha C_y^r,       B=beta C_y^s,
    deg C_y=v.                                         (2)

The constants can be chosen to match the original corner coefficients and
C_y monic. At every root alpha0, the multiplicities are r*m and s*m for the
SAME m. Repeating with the highest y coefficient gives a common polynomial
C_x of degree u, with exponents r and s.

This is a general version of reviewed q3 opposite-face note 79/81. It removes
the packet's artificial mate-parity ambiguity WHEN its mate scale really is
the original coprime RNS exponent s. For r=2, s is then odd and every
opposite P-face multiplicity is even. No hypothesis about squarefree C_y,
root positions or nonzero axis coefficients was added.

This does NOT supply a lower signed-weight inequality, a finite nonzero
root of the special primary face, the direct residual order, or canonical
jet-kernel membership. Those are different source statements; the existing
source controls still block inferring them from the rectangle. If r,s are
not coprime, (2) must instead use r/gcd(r,s),s/gcd(r,s).

Consumer: build the ACTUAL native P/Q jet module using the shared base
polynomial C_y and both original exponents before testing contact capacity.
Do not spend proof effort excluding arbitrary opposite-face partitions that
already violate this necessary source identity; retain their old calculations
as controls or historical conditional results.

## 2. A rigorous cutoff for rational mates on a fixed generic fiber

Let P be a supplied polynomial submersion over C whose generic fiber is
geometrically integral. Put K=C(P), L=C(x,y). Require these source hypotheses
explicitly, or construct them by the existing reviewed reduction; do not hide
them in a data structure. Let Cbar/K be the smooth projective curve with
function field L. The nonzero K-derivation delta=J(P,-) has the unique rational
one-form eta satisfying eta(delta)=1. In source coordinates

    eta=-dx/P_y=dy/P_x in Omega_(L/K).

Let D be the pole divisor of eta on Cbar and define

    E=sum_z max(poleOrder_z(eta)-1,0) [z].               (3)

Use closed points with residue-field degrees over K, or include every
geometric conjugate; never drop non-rational points or ramification.

**Finite-dimensional exactness criterion.**

    exists R in L with delta R=1
        iff eta belongs to d H^0(Cbar,O(E)).             (4)

Proof: at a pole of R of order m>0, characteristic zero gives ord(dR)=-m-1.
Hence a rational primitive of eta can have no poles outside E and cannot
exceed its multiplicities. Conversely an element of H^0(O(E)) differentiating
to eta is exactly the required primitive. In particular an actual simple pole
of eta is impossible for an exact differential; merely checking residues is
not sufficient when all poles have order at least two.

The derivative is K-linear, and its kernel is K because the generic curve
has constant field K. Therefore (4) needs at most dim_K H^0(O(E))-1 unknown
nonconstant coefficients. The principal-part injection

    H^0(O(E))/K -> H^0(O(E)/O)

gives the bound dim H^0(O(E))-1 <= deg(E). This is also compatible with
Riemann-Roch. A rational mate need not have bounded polynomial x/y degree,
but its pole divisor on the generic curve is bounded by the SOURCE alone.

Construct an actual basis of this space and compute its derivatives in the
same field L. Clearing a common denominator turns (4) into a finite exact
K-linear system. An inconsistent system excludes all rational and polynomial
mates, not just a guessed-degree ansatz. A solution must be reconstructed in
C(x,y) and checked by the exact identity J(P,R)=1.

This is a theorem about a fixed source with an explicit smooth generic curve
and exact arithmetic. It is not a claim that every required basis/normalization
has already been implemented, nor a uniform complexity bound as deg P grows.
For a parameter family, normalization, pole orders and cohomology dimensions
can jump. A generic basis or rank is not valid on every exceptional stratum.

## 3. Complete the polynomial test using actual fiber components

A rational solution R of (4) is not the goal. Under the R28 hypotheses
(submersion and rational constant field C(P)), all its affine poles are
vertical. At every component of every exceptional finite fiber P=c, compute
its principal part in powers of w=P-c.

The existing R28 polynomial-descent theorem says:

    exists polynomial Q with J(P,Q)=1
        iff for each c and each pole order, all componentwise coefficients
            of the principal parts of R are equal.      (5)

If equal, subtract the finite sum of scalar multiples of (P-c)^(-j), which
is a rational function of P. The remainder has no affine prime-divisor pole
and belongs to C[x,y]. If unequal on some fiber, no invariant adjustment can
make R polynomial. The result is independent of which rational primitive was
chosen, since two differ by a member of K.

Equations (4) and (5) give a COMPLETE fixed-source mathematical decision
pipeline with no guessed bound on deg Q. They do not prove that (4) fails
or (5) fails for every noncoordinate source; that is the remaining uniform
obstruction. This distinction must remain visible in PLAN and Lean interfaces.

## 4. Calibration that tests both stages, not just the first

The two-parameter P_(n,b) family in
smooth-family-global-mate-obstruction-20260919.md does exactly this:

- if b is not an odd multiple of n, the anti-involution/Laurent calculation
  proves (4) inconsistent;
- if b=(2j+1)n, it constructs R_j with J(P,R_j)=1 exactly, but its pole
  vector is nonzero only on y=0 among the three components of P=0, so (5)
  fails.

These are solved family tests. An approach that silently identifies rational
and polynomial mates fails on the second group. An approach that insists all
noncoordinate submersions have a local terminal obstruction also fails there.
The local and global stages are genuinely complementary.

## 5. Precise next discovery task

For the surviving actual RNS data, use (2) to retain the common face before
building the generic fiber. Then obtain either an explicit nonzero class of
eta modulo d H^0(O(E)), or a non-diagonal principal-part vector of a constructed
rational primitive. Parameter-uniform nonvanishing, with all relevant source
strata included, remains the needed theorem. Adding abstract identities alone
will not supply it.

A source-to-canonical chart theorem is therefore NOT logically mandatory for
this alternative: the generic-fiber pipeline starts from the original P.
However its actual curve/pole computations still have to be carried out; this
note does not rename that mathematical obligation as solved.

Provenance: section 1 generalizes the elementary leading-face coupling already
reviewed in R30 notes 79/81; sections 2/3 sharpen the existing R28 rational-time
and full native-polar-torsion pipeline into a specific finite-dimensional
search. No novelty is claimed for rational integration or Riemann-Roch.
The Stacks Project, tag 0B5B, section 53.5, was read for the classical curve
Riemann-Roch interface. Chen--Du--Kauers, arXiv:2102.06538, was inspected at
abstract scope for algebraic Hermite reduction, not imported as a theorem
proving this source application. The pole-order proof above is explicit.

Independent Luna review, actual generic-curve implementation, and the full
repository gate are pending. The P_(n,b) exact tests are committed separately.
