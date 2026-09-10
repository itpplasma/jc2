# Independent audit of the interior-collapse correction

VERDICT: PASS for `interior-correction.md`; FAIL WITH SCOPE for the
claimed exhaustive classification in the reviewed `interior-collapse.md`.

Frozen inputs:

- `counterexample-attack/interior-correction.md`, SHA256
  `fe8fd76d14289bce4493e0f4fe214818c10262a85e5a9cef248033a9d037eeb3`.
- `research/counterexample-target-20260910/interior-collapse.md`, identified
  by the controller with main `5bdc306`, SHA256
  `7c32bb15001ab70b102256248631542052a0afc329912b71dc798c5955fa39ad`.

FIRST BAD BRIDGE: The assertion in Section 2 that avoiding a critical
point on y=0 requires c10 nonzero. In its own normal form the two
derivatives on that line are P_x=c10 and P_y=c01+c11*x. Therefore
c10=0, c11=0, c01 nonzero avoids a critical point on the entire line.
Both gradient components must be retained.

The concrete control P=x^2*y^4+y has derivatives 2*x*y^4 and
4*x^2*y^3+1. A zero of the first derivative has x=0 or y=0, and the
second derivative is then one. This proves the gradient is nowhere zero
and directly refutes the claimed exhaustive two-parameter shape. The
corner coefficient, pure top row, pure right column and signed strip are
all exactly those specified in the original packet.

The general control P=x^A*y^B+y works for every A,B>=2 by the same
argument. Its two support points are inside the required rectangle, its
extreme rows are pure, and the lower point satisfies j-i=1. In a stated
sector the strip width is (beta-alpha)p>=1, so the control applies
uniformly. In particular P=x^3*y^6+y settles existence for the next
displayed gradient-only system. These systems cannot become inconsistent
solely by increasing the rectangle parameters while retaining these
constraints and allowing this control.

The assertion that these controls have no polynomial Keller mate also
passes: exchange the source coordinates and apply the independently
audited diagonal theorem with a=B,b=A,F(h)=h. Coordinate exchange changes
only the sign of the Jacobian. Thus they refute sufficiency of the
gradient-only condition; they are not Keller counterexamples.

REPLACEMENT ARGUMENT: The exact local replacement for the failed axis
test is: no critical point on y=0 holds when c10 is nonzero, or when
c10=0,c11=0,c01 is nonzero. A full submersion classification must examine
the second branch as well. This audit does not supply that classification.

CONDITIONAL SUFFIX THAT SURVIVES: The original cascade within its
explicit c10 nonzero branch is not contradicted by these controls.
Its promotion to an exhaustive classification is the failed step.

NON-CLAIMS: These controls need not satisfy full scalar-tail equations,
two proper-power endpoints, or a constant Jacobian with some mate.
They refute the claimed gradient-only collapse and proposed gradient-only
inconsistency, not further restrictions from the full coupled equations.

REOPENING CONDITION: A revised classification must retain c10=0 and
use both derivatives; a JC2 exclusion needs additional constraints that
actually eliminate these nonsingular but non-coordinate examples.
