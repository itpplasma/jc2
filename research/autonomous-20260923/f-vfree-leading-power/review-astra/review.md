# Independent review: two-axis leading equations

23 September 2026. Fresh independent Astra review using the proof-audit skill.
Only this review is written; no authoritative status is promoted.

VERDICT: PASS

REVIEWED SCOPE: Every regular bracket-one pair on the literal complex surface
S: x²w=v(v−1) whose first member F lies in C[x,w] with positive w-degree
satisfies (1), (1a), (1b), and (9) of the frozen proof. Both displayed
example classes are excluded as regular first members. No submersion
classification or arbitrary-pair exclusion follows.

FIRST BAD BRIDGE: none.

## Frozen evidence

Base commit: fd30339722cd4d58ae066729ee6525f19fec1655.
Frozen patch SHA-256:
ed6ffdb0aae9c17622526d77d3332e3658feb7f4e9fde94c18fd4afebb39318f.
Proof SHA-256:
890a1f3312a58c7e26e5955da5fbedc50d2cf24735693adb17c63da5a5b27d92.
Checker SHA-256:
51dc3c7cc2175a5aa43380177c277da25a52a88937a6f7cb2f4202141c4746dd.
All three digests were verified against freeze.json. Fetch advanced origin/main
to c8dd0e09; it did not alter these frozen inputs. Startup frontier/context,
PLAN, registry entries, mathematical carrier/computation contract, the
three named closest proofs and scoped reviews, and the C3 control were read.

## Independent reconstruction

The defining equation is monic in z=2v−1, so the regular ring is the free
C[x,w]-module with basis 1,z. Its actual bracket has {x,z}=2x²,
{x,w}=z, {z,w}=4xw. These formulas follow independently in the function
field chart w=(z²−1)/(4x²) with {x,z}=2x². Applying Leibniz to C+zD
gives exactly (2). Equality to 1 separates into the odd equation J(F,C)=0
and the even equation (3); D cannot vanish. There is no centralizer or
normalization assumption.

For f=f_M and d=d_N the coefficient of w^(M+N) in (3) is
2x²(2N+1)f'd−4Mx²fd'−4Mxfd. The unmultiplied Jacobian term has
w-degree at most M+N−1, so it contributes nothing here, including N=0.
Since M+N>0, this coefficient vanishes. Thus
(2N+1)f'/f=2M(d'/d+1/x).
A rational function with zero logarithmic derivative is constant over C;
therefore f^(2N+1)=c(xd)^(2M). At each finite prime, if g=gcd(2M,2N+1),
its multiplicities on the two sides force f=c1 H^(2M/g) and
xd=c2 H^((2N+1)/g). The latter polynomial has positive order at zero,
so H(0)=0. The oddness of g leaves the complete 2-adic factor
2^(1+nu_2(M)) in 2M/g. This proves (1) and (1a), including every root,
constant factors, arbitrary lower layers, and unbounded mate degree.

For the opposite filtration put a=a_L, b=b_J. The coefficient of
x^(L+J+1) is 4Lwab'−4(J+1)wa'b+2Lab. The unmultiplied Jacobian
has x-degree at most L+J−1. Since (1) already implies L≥2, the
coefficient under consideration cannot be the constant right side.
Its vanishing says
2(J+1)a'/a=L(1/w+2b'/b).
Consequently a^(2(J+1))=c(wb²)^L. Taking order at zero gives (9).
Because L>0 and ord_0(b)≥0, ord_0(a)>0; parity gives L even, and
more precisely nu_2(L)≥1+nu_2(J+1). No common leading corner of
F and D has been assumed. The two filtrations concern the same D.

## Examples and computation

For (10), every even r≥4 has leading w-term 4x²w⁴ and leading
x-term 4w³x^(r+2). The first violates the required eighth-power order
at zero. The second is compatible with (1b) using J=r/2, b=w:
both sides have w-exponent 3(r+2), with a harmless nonzero scalar.
Boundary restriction is w³, transverse derivative is 1, and branch
restriction is x³ with derivative 3x² nonzero on C*. Thus the claimed
boundary and branch tests do pass.

For (11), the corresponding data are M=3, f=4x², L=5, a=w.
The proposed N=1, H=2x, d=2 satisfies (1a) exactly, but odd L violates
(1b). Boundary restriction is w² with transverse derivative 1; branch
restriction is −x³/4, again with nonvanishing derivative on C*.
Neither example is asserted to have no interior critical points.

The author checker replayed with exit 0 under SymPy 1.14.0. Its ordinary
plane Jacobian is a legitimate behavioral oracle for the bracket formula,
not a check that repository text matches a patch. The positive cancellation
fixture and deliberate mutation behave as stated. A small independent
exact run additionally checked (2) in the different rational (x,z) chart
and checked the leading data and branch restriction for r=4,6,10; it
exited 0. No finite computation is used to prove the unbounded theorem.
Minor coverage note: the author checker's first fixture uses r=5, whereas
the written compatible-highest-x family takes even r. The symbolic proof
and the independent even-r checks settle the stated family; this is not
a mathematical defect or a blocker.

## Actual-source applicability and overlap

This is a regular-ring obstruction on exactly the F surface, not merely
on an abstract isomorphic curve or localized mate space. Any decoder or
plane-chart consumer must retain regularity of both surface elements.
No trace argument upgrades this result to exclusion of rational mates,
and no reduction of all hypothetical plane Keller maps to these outputs
has been supplied. The C3 control is not a pair on this quadratic
symplectic surface; none of its hypotheses is silently inferred from
smoothness, freeness, or normalization.

The named reviewed variable-leading corollary VL-B requires the actual
highest normal-form coefficient to be nonzero at x=0. Both examples have
leading coefficient 4x², so they lie outside that literal entrance. The
general VL theorem after minimal clearing also does not silently cover
them: clearing leaves positive order at zero in the highest coefficient
(the constant part of the numerator prevents removal of that full order).
The retained-line theorem cannot reject restriction degree 3 or 2 by its
degree-at-most-one test. The quadratic-in-x theorem does not cover degrees
r+2≥6 or 5. The branch criterion alone also passes as shown above.
These establish a scope increment over the specified closest entrances,
not priority in the entire literature or proof that no other reviewed
critical-point theorem can exclude an individual example. The leading
power mechanism uses mate regularity rather than only submersion.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: The reviewed decoder/actual-chart
consumers may use this obstruction when their first regular surface
output is literally deck-even and fails one of these necessary conditions.

UNNECESSARY DEPENDENCIES: Neither the time-form theorem, retained-line
injectivity theorem, cubic decoder, nor a classification of submersions is
needed to prove the leading equations. They delimit applicability only.

NON-CLAIMS: No rational-mate exclusion, classification of deck-even
submersions, normalization of mixed outputs, universal F-pair exclusion,
JC2 solution, or external novelty certification.

REOPENING CONDITION: A changed bracket/carrier, rational mate allowance,
or claimed extension to deck-mixed F requires a new argument and review.
