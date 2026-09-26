# The marked adjoint space has zero overlap with its Hamiltonian derivative

22 September 2026. Astra Low first checkpoint. AUTHOR-PROOF, not reviewed.
Base at intake: 28f19566fb3eeab8d2a34c99e74668c6b950328e.

## Exact implication and carrier

Let K be a characteristic-zero field, C/K a smooth projective geometrically
integral curve, v a nonconstant rational function, D its reduced pole divisor,
alpha=dv, and W={a in K(C): a dv in H0(C,omega_C(D))}. Let delta be the
K-derivation with delta(v)=1. Then

    {a in W: delta(a) in W} = 0.                       (1)

In particular delta is injective on W and delta(W) intersects W trivially.
This applies to the FULL marked space of every actual normalized plane
Keller source, with K=C(u), delta=Jac(u,-), and alpha=dv on its generic
curve. It does not assume a proposed noninvertible source exists. It says
that if its reviewed positive-rank W exists, derivative stability is
impossible. The consumer being tested was stability as a producer of a
horizontal section; the first checkpoint decisively fails at its full
geometric hypotheses. No source-unit-ideal hypothesis is removed.

Proof of (1). Work over an algebraic closure of K to check all places.
If a and delta(a) belong to W, then

    da=delta(a)dv

has at most simple poles in D and no other poles. A derivative of a rational
function has zero residues. More directly, a pole of a of order n>0 gives
a pole of da of order n+1>1, in characteristic zero. Therefore a has no
poles at all, and is constant. Geometric integrality descends that constant
to K. A nonzero constant times dv has a pole of order m+1 at every pole
of v of order m>=1, and is not logarithmic. Thus a=0. The same argument
proves ker(delta|W)=0, yielding the equivalent intersection assertion.

## Exact defect, including the actual missing locus

At a pole p of v with order m, ord_p(dv)=-m-1. Membership in W forces
ord_p(a)>=m. Consequently da is regular there, and delta(a)dv=da has
no polar defect at any mark. For a nonzero a of order n>=m,
ord_p(delta(a))=n+m, so differentiation improves this order by m.

At a finite-v point choose a geometric local parameter z with
v-v(p)=z^e. (A formal unit can be absorbed into z in characteristic zero.)
Then dv=e z^(e-1)dz, so ord_p(a)>=-(e-1). If a has a pole of order
1<=n<=e-1, its leading term c z^(-n) gives

    da = -n c z^(-n-1) dz + higher terms,
    delta(a) = -(n/e)c z^(-n-e) + higher terms.          (2)

Thus da has an impermissible pole of order n+1 at this unmarked point.
At unramified finite points e=1, a and da are regular. All defect lies
at the finite ramification divisor of v.

Equivalently, taking the polar parts of a at all finite ramification points
is an injective K-linear map from W into their principal-part spaces of
orders at most e-1. Its kernel has no poles anywhere (a vanishes at D),
hence is zero. Differentiation identifies these nonzero polar parts with
the defect of delta(a)dv modulo regular differentials. This is a precise
finite-dimensional defect carrier, not a proof of its vanishing.

For an ACTUAL Keller source, dv is nowhere zero on the retained affine
generic fibre: du wedge dv=dx wedge dy. Every finite ramification point
above is therefore a missing point of that fibre's completion. Polynomial
regularity of a and delta(a) on A2 does not control their valuations there.
The reviewed all-genus module and constant-adjoint theorem give
M=W intersect S=C[u]U0 and S M=S, but extend neither source derivation
regularly across these missing ramification points. Finite normalization
is not asserted etale. Formula (1) actually forces every nonzero member
of M to have some such missing-point defect. The source hypotheses do
not remove it; they locate it outside the source.

The reviewed constant residue theorem is consistent: da has zero residues.
Its higher-order poles at unmarked missing points survive that vanishing.
No contradiction follows by replacing higher polar parts with residues.

## Closest full-space rational-primitive control

Reuse the independently reviewed family in cas-rational-slice-full-space-low:

    g>=1, j=2g+1, z=x^(g+1)y-1,
    u=x z^2+x^j, v=z/(j u x^g),
    W=span_K{x^(g+1),...,x^(2g)}, delta=Jac(u,-).

Its rational mate has delta(v)=1, but is not polynomial. Its full lattice
has proper source ideal (x^(g+1)); these failures forbid presenting it as
an actual Keller counterexample. Nevertheless it realizes the exact defect
on the entire geometric W, not a chosen subspace. For g+1<=n<=2g,

    delta(x^n)=-2n x^(n+g+1) z.                       (3)

At either infinity point put r=1/x and V=z/x^g. Then
V^2=u r^j-1 and v=V/(j u). Each infinity is an unmarked finite-v point,
and v-v(infinity) has order j in r. The coefficient x^n=r^(-n) has
an allowed pole n<=j-1, and its derivative differential is exactly
-n r^(-n-1)dr. This independently checks the defect orders in (2).
For g=1, W=K x^2 and delta(x^2)=-4x^4 z: it leaves W immediately.
The general quadratic full-canonical-joint-max theorem also has rational
primitive and the same curve-theoretic conclusion; its proper-ideal
obstruction is separate and supplies no repair of stability.

## Transverse derivative: the first unresolved map

Let epsilon=Jac(-v,-), so epsilon(u)=1 and epsilon(v)=0; on an actual
Keller source it preserves S and commutes with delta. It is not K-linear.
Near a finite moving ramification branch, after algebraic extension of the
base and with v=b(u)+z^e, its exact local expression is

    epsilon = partial_u - b'(u)/(e z^(e-1)) partial_z.

On a leading pole c(u)z^(-n), the displayed ramification term contributes
(n/e)b'(u)c(u)z^(-n-e); if b' is nonzero this is again beyond the allowed
order e-1. When b'=0 this leading obstruction vanishes. Higher regular
terms and variation of the coefficient must still be tracked. Thus the
transverse calculation is not a universal nonstability theorem: it names
the needed adapter, control of actual branch motion and principal parts.
Constant polar residues do not imply b'=0 at the nonpolar branch locus.
No assertion about epsilon-stability of the actual W is proved here.

A useful surviving map is the injective finite-ramification principal-part
map above, coupled with this transverse action. To use it one needs new
source restrictions on moving nonpolar branch jets; no further bound or
universal contradiction is claimed. This is a distinct next checkpoint
for strategy, not an invitation to assume those jets vanish.

## The conditional finite-dimensional suffix is valid

For completeness, if a nonzero finite-dimensional K-subspace V of K(C)
is delta-stable, then V intersects K nontrivially. Extend constants to an
algebraic closure Kbar. The induced endomorphism has an eigenvector f!=0
with delta(f)=lambda f, lambda in Kbar. At a pole of v of order m, write
v=z^(-m) times a unit. If ord(f)=n!=0, (df/f)/(dv) has positive order m;
if ord(f)=0, it has order at least m+1 (or is zero). It therefore cannot
be a nonzero constant lambda. Hence lambda=0 and delta|V has nonzero
kernel after extension, and thus before extension by matrix rank. The
constants of K(C) under delta are K: df=0 implies f algebraic over K,
and geometric integrality excludes additional algebraic constants.
This proves the suffix without importing an exponential heuristic.
For W, (1) refutes its required stability premise more strongly.

## Scope, provenance, and stopping point

Inputs read: current PLAN and compact frontier; exact proofs and scoped
reviews of adjoint-constancy-max, constant-adjoint-residues-low,
cas-rational-slice-full-space-low, and unrestricted-producer-next; the
full-canonical-joint-max proof; mathematical-contract source/computation
clauses. Unchanged reviews are reused, not reopened. All derivations here
are symbolic and valid for the stated arbitrary indices; no CAS execution
or new independent audit is claimed. Freeze records the proof and source
hashes. Only this owned directory is written; no authority, index, commit,
or push is changed.

This argument is specifically about rational functions and differentials
on complete curves. The C3 control has surface fibres; no asserted inverse
criterion applies to it. More fundamentally, the output obstructs a proof
mechanism rather than proving any map invertible.

MODE / RESULT: FALSIFY; exact full-hypothesis failure of delta-stability.
FIRST GAP: a useful source constraint on finite missing branch principal
parts, or the separate transverse-stability producer.
SURVIVING CONDITIONAL SUFFIX: finite differential stability supplies a
horizontal section, but its hypothesis is impossible for nonzero W.
NON-CLAIMS: no epsilon-stability verdict, new excluded Keller class,
unit-section producer, inverse identity, or counterexample to JC2.
STOP: first decisive checkpoint reached, returned to controller.
