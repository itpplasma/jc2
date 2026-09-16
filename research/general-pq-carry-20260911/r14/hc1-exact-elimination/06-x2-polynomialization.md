# HC1 X2 polynomialization replay

The exact X2 seed is a rational plane map with constant Jacobian and a
three-sheet collision. The fresh sCluster checks report:

- the rational degree-three seed has `J=2/3`, three defined distinct source
  points, and the same exact image at all three points;
- its normalized rational version has `J=1` and the same collision;
- both rational versions fail the native polynomiality requirement;
- the known polynomialization is native polynomial but has
  `J=-8*Y*(Y-1)*(Y+2)^2/81`, so it is ramified and not Keller;
- the polynomial automorphism calibration has `J=1` but no collision.

The polynomialized pair is

    A(T,Y) = 4*(Y-1)*(Y+2)^2/27,
    B(T,Y) = 2*T*(Y-1)*(Y+2)/9,

with

    J(A,B) = -8*Y*(Y-1)*(Y+2)^2/81.

The exact fixed-A linear-mate attack then proves a reusable obstruction:
for every polynomial Q, `J(A,Q)=A_Y Q_T`, and the nonunit factor
`A_Y=4*Y*(Y+2)/9` cannot divide a nonzero constant. This closes the
fixed-A branch of the proposed correction search, not the branch where A is
also changed.

The run checked 31 seed identities, 28 construction identities and all
candidate classifications using Python `3.11.2` / SymPy `1.11.1`. The
source script hashes are recorded in the result payloads. No denominator was
silently cleared: rationality, chart-domain conditions, collision and
Jacobian were checked as separate predicates.

The first surviving gap is unchanged: a correction to A might alter
`A_Y` and could in principle avoid this fixed-A divisor. A bounded search
that merely fails is not a theorem about all such corrections, so HC1 hands
this precise obstruction and gap to X2/P1 rather than promoting it.
