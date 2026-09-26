# Fresh independent review: same-normalizer node-meeting control

24 September 2026. Read-only audit of `m-node-isolation.md`; no author,
authority, index, commit, or push changes were made. The `proof-audit` skill
governed this review.

## Frozen inputs

- Checkout HEAD: `578b8dcd95a5a1691793f8d6edc6cd1216dbfb2c`.
- Candidate: `m-node-isolation.md`, SHA-256
  `5062c86c86b98d7fa38d069cd64897e330d8554584b1bebccfa8507d8b4d83f0`.
- Candidate packet manifest (relative filenames plus file hashes), SHA-256
  `18e3c75d4bd624df24c611d53823aace68a5bee36b7209b5adc2397fa0f42b5b`.
- The packet was untracked at this HEAD. The manifest freezes all six files
  present before this review, including the candidate's prior Luna output.

## Verdict

**VERDICT: PASS-WITH-SCOPE (INDEPENDENT-PASS-WITH-SCOPE).**

**REVIEWED SCOPE:** The explicit target family W_M,W_N, the connected Kummer
cover z^3=f0*f1 over the target plane, its generic primes over the two
curves, their projection degrees and node incidence, and the etale-open local
Keller-form identity. These data are sufficient as a control showing that
local same-normalizer e/f, projection, and full-J data do not force node
isolation.

**FIRST BAD BRIDGE:** none in that stated local-control scope. The first
unsupported broader use would be to infer that this cover realizes the
literal split E source chart, its boundary valuation a=1, a global
polynomial source X isomorphic to A^2, or a marked Q54 fibre. The packet
explicitly leaves those adapters open. The sentence "with a=1" is valid only
as conditional root-vector bookkeeping; the Kummer model itself has no
E-chart parameter from which a can be computed.

## Independent reconstruction

### 1. Curves and the R25 transform

Put

    f0 = Q^2 - P(P+1)^2,
    f1 = (i Q - c(P+1))^2 + P(P+1)^2.

The displayed substitutions give

    phi0(w) = (w^2, -w^3-w),
    phi1(w) = (w^2, -w^3-w-i c(w^2+1)),

and direct expansion gives f0(phi0)=f1(phi1)=0. The exact change from the
R25 control is X=-P, Y=iQ:

    d0(X,Y) = -f0(P,Q),
    dc(X,Y) =  f1(P,Q).

Thus this is the same target-side family, in the coordinates used by the
split face. The projective homogenizations are

    F0 = Z Q^2 - P(P+Z)^2,
    F1 = Z(i Q-c(P+Z))^2 + P(P+Z)^2.

At Z=0, both have P=0, so their unique point at infinity is [0:1:0]. Both
have degree three.

For either parametrization, P(w)=w^2. If P(w)=P(v), then v=w or v=-w;
in the second case

    Q(w)-Q(-w) = -2w(w^2+1),

which vanishes only at the finite node parameters (apart from the identical
parameter w=0). Hence each parametrization is generically one-to-one and the
function-field projection degrees are exactly (n_P,n_Q)=(2,3).

For W_M, w=+i and w=-i both map to (-1,0). The same is true for W_N, so
W_N passes through both normalization branches of W_M's node. The independent
restriction calculation is

    f1(phi0(w)) = c(w^2+1)^2(c+2iw).

For c != 0,+2,-2, the two node parameters are double zeros and the third
zero is separate. This also reproduces the R25 affine intersection pattern.
The tangent cone of f1 at (-1,0), with u=P+1 and v=Q, is

    ((c-1)u-i v)((c+1)u-i v),

whose two factors are distinct for every c. The parametrization is immersive
at finite points (P'=2w, and Q'(0)=-1); the projective point at infinity is
smooth since partial F1/partial Z at (0,1,0) equals -1. Thus, for
c != 0,+2,-2, both are distinct irreducible ordinary-nodal cubics. The
exclusions have the advertised roles: c=0 gives the same curve up to a unit,
and c=+/-2 merges the extra intersection with a node branch.

### 2. Connected cubic normalizer and prime identities

Let F=C(P,Q), g=f0*f1, and K=F(z) with z^3=g. The valuation of g at the
generic divisor W_M=(f0) is one: f0 and f1 are distinct irreducible
equations. Therefore g is not a cube in F, so T^3-g is irreducible (degree
three is prime and C contains the cubic roots of unity). The same conclusion
holds at W_N=(f1). Consequently K/F is a field extension of degree three,
and the normalization Y of A^2_(P,Q) in K is connected and finite over the
target.

At the generic point of W_M, f0 is a DVR uniformizer and f1 is a unit. The
local equation z^3=f0*(unit) is Eisenstein, so the normalization has exactly
one prime M above W_M, with (e_M,f_M)=(3,1). The identical argument at W_N
gives one prime N with (e_N,f_N)=(3,1). They are distinct: v_M(f0)>0 and
v_M(f1)=0, while v_N(f1)>0 and v_N(f0)=0. Their image curves have the
verified (2,3) projection vectors.

If one externally supplies the split-face a_M=a_N=1 bookkeeping, their
RM/VRM summands are indeed

    1*1*(2,3) = (2,3)

each. The cover itself does not supply those a-values, because no source
boundary parameter or E-chart is part of this construction.

### 3. Etale open and exact local Jacobian

Set U=A^2 minus (W_M union W_N)=D(g). On U, z is a unit and the derivative
of T^3-g is 3z^2, also a unit. Hence the normalization restricts to the
finite etale algebra over O_U

    O_U -> O_U[z]/(z^3-g).

The pulled-back form omega=pi^*(dP ^ dQ) is nowhere zero on
X=pi^(-1)(U). At every point of X, one may use etale local coordinates
x=P, y=Q (or analytic volume-form coordinates with dx ^ dy=omega); therefore

    J_(x,y)(P,Q) = 1

exactly on those local source charts. At a generic point of M, choose target
coordinates t=f0 and v. In the normalized local chart t=z^3/(unit), so

    ord_M pi^*(dP ^ dQ) = e_M-1 = 2,

and similarly for N. This is the asserted index-three volume order; it does
not claim an etale/J=1 chart on the ramification divisor itself.

## Controls and limitations

- The R25 control is exactly the same two-cubic target family after the
  affine linear change above. It already refutes a curve-only
  Bezout/conductor isolation implication. This packet adds a connected finite
  Kummer normalizer with both distinct (3,1) primes and local Keller charts,
  so the old target-only objection cannot be repaired merely by saying
  "same normalizer" or "full local J".
- The reviewed `C_20260923_ROW8C_NODAL_E3_PERIPHERAL_ACTION` applies only
  when the node is isolated from every other complete nonproper component and
  the component's own positive weighted knot-peripheral fibre is the marked
  fibre. This model deliberately violates the isolation premise. It supplies
  no Q54 marking and cannot invoke or refute that transport theorem.
- The packet does not construct a global polynomial Keller pair on A^2. The
  supplied source X is an etale three-sheet cover only over the complement of
  two target curves; no global polynomial coordinates (x,y), source
  identification X isomorphic to A^2, original E chart, common source
  divisor, or two prescribed source centres are constructed. It is therefore
  not a characteristic-zero polynomial counterexample and gives no JC2
  conclusion.
- The local model also does not identify either algebraic prime with a Q54
  cap, and it does not realize a complete marked covering extension. The
  packet's stated remaining source-level implication and fibre-marking gap
  are real.

## Evidence and surviving suffix

An independent SymPy replay checked the two parametrizations, the exact R25
coordinate transform, both restriction factors, node tangents, tangent-cone
nondegeneracy, and the common projective infinity point. The valuation and
etale conclusions above are direct DVR/Kummer calculations, not inferred
from repository status or from the prior Luna output.

**CONDITIONAL SUFFIX THAT SURVIVES:** local same-normalizer non-isolation is
compatible with all verified (e,f,n_P,n_Q) and etale/full-J data. To use this
as a source-level row-8c conclusion, one must additionally construct the
global polynomial/E-chart adapter or prove a source-specific exclusion of
the displayed Kummer-compatible incidence. The reviewed nodal transport can
only be consumed after node isolation and exact fibre marking are supplied.

**UNNECESSARY DEPENDENCIES:** Q54 cap arithmetic, the split-face GI repairs,
and the prior Luna placement output are not needed to verify the displayed
curves, Kummer primes, or local Jacobian identity; they only explain the
downstream open consumer.

**NON-CLAIMS:** no global Keller example, no literal E-face realization, no
Q54 completion, no nodal transport application, and no unrestricted JC2 proof
or counterexample.

**REOPENING CONDITION:** supply a source-preserving global polynomial/E-chart
realization (including the a=1 valuations and marked fibre), or a theorem
that excludes this incidence for every actual original-plane Keller
normalizer.
