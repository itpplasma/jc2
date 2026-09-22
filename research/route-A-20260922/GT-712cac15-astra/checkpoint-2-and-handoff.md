# GT checkpoint 2 and exact failure handoff

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Initial main: `712cac157cef9397eb4439c141eb3b1bd7db293c`.
First published checkpoint: `18a3e6c916655ad1408047f18eb9412bc0144e0e`.
Continuation refreshes: `2502d3cb33aeb71ba49df2e5f02f315bb0e4e913`,
`658d02b60004203f36771d47f662cea0d09f02da`,
`c5eed1bc67e1af1e04afcd3d422cc601fa07a3bc`.
The last diff and canonical changes were read: they integrate the scoped
SI nine-sheet full-complement obstruction, not this Route-A producer.
All concurrent files and canonical updates are preserved. The exact
Route-A inputs of this packet are unchanged.

## Exact result obtained

The complete degree-three Kulikov control now has two globally regular
functions h,g, both with zero first trace, with full quadratic trace matrix

    (1/(12D))*[2V(U+2V-1), W; W, 2U(U+2V-1)],
    W=U^2+7UV-U+2V^2-V,
    det=-1/(144D).

The three forms h^2 Omega, hg Omega, g^2 Omega form a basis of the actual
H2_dR(X), with residues -t^j dt/(12H(t)), j=0,1,2. Compact tube periods and
an exact Vandermonde determinant prove non-exactness. The pair h,g is NOT a
source coordinate chart: its relative Jacobian is
12(g^4-2g^3h+7g^2h^2-4gh^3+2h^4), and it contracts four retained A1 fibres.
The original U,V coframe is everywhere etale on the entire source.

Hypotheses used: the exact smooth rational affine factorial X of 01,
constant units, H1_dR=0, one actual missing f=1 prime of normal index 2,
and its actual complete finite normalization. Lost hypotheses are literal
X=A2, vanishing H2, and generation by the proposed source pair.
The construction is classical; novelty of the explicit normalizer/trace/
period adapter is unresolved. The existing literature intake applies.

## Explicit surviving configuration for the period attempt

This is a conditional collar, not an actual asserted Keller map or a claim
of coverage. Already at the simple-coordinate-pole collar scope used by the
existing SF/WM notes, consider

    x=t^(-1), y=c(t)+t^(a+1)z,
    c(t)=sum_(j=2)^a c_j t^j,
    dP wedge dQ=kappa dx wedge dy
                 =-kappa t^(a-1) dt wedge dz.

If realized by the literal one-prime f=1 source, the reviewed CA detector
forces ord_D Tr(x^a)=-1. But

    x^a dP wedge dQ=-kappa dt/t wedge dz
                  =d(kappa z dt/t)

has the nonzero exact residue -kappa dz. The displayed primitive is only a
collar primitive. On a literal polynomial plane the weighted form also has
the polynomial primitive kappa*x^(a+1)*dy/(a+1). Thus global source
exactness does not contradict this nonzero local residue density.

This is the simplest pole-order configuration surviving the attempted
period inference, not a new hostile source or a reason to repeat weighted
collar work. The new Kulikov forms have nonzero periods around four deleted
points; the exact residue above need not have any period at all.

## First unsupported implication and decision

No proof was obtained that a prescribed coordinate trace pole on the
literal whole plane produces a nonzero source period. More fundamentally,
the following simultaneous coordinate-generation implication remains
unproved:

    R=C[P,Q] with finite normalizer A,
    X=Spec C[x,y] open in Y=Spec A with one missing prime M and f_M=1,
    dP wedge dQ=kappa dx wedge dy, kappa != 0
        ==> v_M(x)>=0 and v_M(y)>=0.

This is the actual producer still needed, not a claimed new reduction.
The new control forbids weakening the source to an arbitrary unit-free
factorial etale surface. The paired calculation forbids silently replacing
polynomial source generators by global regular h,g. Neither additive trace
closure, scalar Euler, fixed moments, linear-bracket tables nor a finite
Pluecker cutoff supplies this missing coordinate-generation compatibility.

Proposed author-level graph delta: extend
A_20260922_GLOBAL_ETALE_KULIKOV_TRACE_CONTROL by the paired trace matrix,
source-period basis and explicit non-coordinate-pair obstruction. Fresh
review is needed before any scoped promotion. No terminal source class is
closed; keep A_20260921_SINGLE_MISSING_TRACE_REGULARITY OPEN and the reviewed
CA_TWO_TRACE_ENDPOINT unchanged. Chart entrance, nondividing gcd>1 and
nonconstant-leading cases are neither proved nor bypassed by this packet;
their other owners are undisturbed. SUCCESS A, B, C and unrestricted JC2
are NOT claimed.

Retire only the weakened-source global-coframe implication. Keep the
literal plane producer open. Park this explicit control after review;
enumerating more Kulikov examples is not the next task. The period basis
is a discriminator, not a universal period-production theorem.

Both exact checkers were actually run; receipts pin executed bytes and
include all retained sheets. The paired checker Git blob is
35fd4bf2a38241b98cf161c1f03e667862f1e6ff. Author computations are not
independent mathematical review. Full repository gate and Lean were NOT RUN.
