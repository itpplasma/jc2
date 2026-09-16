# Compiler scope and cost

The native raw system is EXACT for its displayed supports. Its variables
are every native coefficient, four source-point coordinates, two witnesses
for non-diagonality, and optionally one inverse of the product of the two
corner coefficients. No coefficient outside a support exists as a variable;
inside it no unprescribed zero stratum is discarded. No affine normalization
of collision points is used. Every nonzero determinant coefficient is emitted;
the affine constant row is retained even when there is no homogeneous term.

| System | P,Q coefficients | Variables | J rows | All equations | Bilinear terms |
|---|---:|---:|---:|---:|---:|
| Rectangle (16,56)/(24,84), both corners nonzero | 969,2125 | 3101 | 5599 | 5603 | 2046375 |
| Total-degree caps 72/108 | 2701,5995 | 8702 | 16110 | 16113 | 16153240 |

Jacobian equations have coefficient degree 2; collision equations have
maximum degrees 73,109,2; the optional leading-unit equation has degree 3.
Only structural counting was run for these large systems. This is not a
Groebner emptiness result. Native coefficients after chart-graph elimination
are respectively 3094 and 8696. The complete R12 elimination count is unknown.

`Chart.inverse_image` uses the entire finite inverse substitution, including
positive t powers, nontrivial H-deck characters, and support residuals. Any
number of endpoint charts can be applied to the SAME native pair. This does
not invent the actual H6 endpoint/face data. `response.py` implements Theorem
9's Toeplitz identity and Theorem 10's fixed-rational-pivot graph transport
for a caller-supplied COMPLETE generator list. It refuses an unknown pivot,
a zero pivot, or a pivot equation absent from that list.

## Literature audit, 2026-09-16

Both specified arXiv pages currently show only v1. In 1708.07936v1 the
standard rectangle convention is deg(P)=m(a+b), deg(Q)=n(a+b), with coprime
m,n>1. Its section 2 defines B by the MINIMUM DEGREE GCD, not degree sum.
The algorithm lists admissible candidates under imposed finite cutoffs; it
is not a theorem bounding every counterexample's degree.

2204.14178v1 Theorem 2.1 states the remaining alternative below max degree
125 is (72,108) or its transpose. The surviving corner is (8,28) with the
paper's orientation (m,n)=(3,2); the (9,27) sector is excluded later in that
paper. Here the two degree labels are ordered increasingly, yielding
P rectangle (16,56) and Q rectangle (24,84). This chooses a raw support to
measure; it does not prove all of that support is an admissible H6 record.
The external chains/exclusions have not been independently re-proved in this
run and are NOT promoted to reviewed project exclusions. No newer claimed
exclusion has been used to suppress a sector. See arXiv:1708.07936v1,
Introduction/section 2, and arXiv:2204.14178v1, Theorem 2.1/sections 2 and 5.
