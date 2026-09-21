# Exact-check specification and trust boundary

21 September 2026. Author verification only; not independent review.
The mathematical specification is proof.md sections 3--4 and the scalar
Euler identity in section 6. The checker does not import an author theorem
as code and does not compute an abstract action as a substitute for geometry.

## Inputs and outputs

The exact inputs are the rational polynomials P0,Q0,P,H,U,V and the two
literal signed Sturm chains displayed in proof.md. All arithmetic is over
Q, Q(t), or Q(i); exact algebraic endpoint signs use rational remainders.
No numerical roots, random coefficients, finite fields or degree enumeration
are used by the frozen checker.

The 13 unittest methods verify: the lawful t=i*s/target scaling; the positive
Laurent-part identity and first discarded coefficient; all derivative/common
critical factors and cusp jets; the entire two critical projection fibres;
the nonzero divided-difference resultant, squarefree node parameters and
exceptional-fibre nonvanishing; both signed Euclidean Sturm chains and their
endpoint variations; the imaginary-axis separation identities; the exact
reference fibre x=1/8; and symbolic node cancellation in the source Euler
ledger. Resultant squarefreeness implies eight ordinary nodes only through
the local-product argument supplied separately in proof.md, not by an
unexplained script output.

Six negative/mutation assertions are exercised: the insufficient five-sheet
one-cusp count; replacing N=6 by r=2; adding s destroys the cusp gcd; reversing
a Sturm remainder sign is rejected by positive-ratio verification; C/277's
nonbirational p=t^4+t^2 control has generic gcd u^2-t^2; and the endpoint-jet
preserving target-only mutation

    H_new=H+(135/968)*s*(s^2-2/3)^2

has the nonreal conjugate node at s=+/-i/2, P=5/64, H_new=0, with tangent
determinant -345*i/1024. This last mutation is NOT asserted deepest. It
refutes automatic imaginary separation from the endpoint derivative zeros,
not Theorem B's weaker strict real-strip condition and not a Keller claim.

## Actual execution

    python3 /mnt/data/jc2-infinity-core/check_six_sheet_core.py
    python3 -m py_compile /mnt/data/jc2-infinity-core/check_six_sheet_core.py

Both exited zero. Python 3.13.5, SymPy 1.14.0. The recorded final unittest
execution has 13/13 passes; stdout/stderr are committed unchanged as
check_six_sheet_core.receipt.txt. Checker SHA256:
94d173efecfb87144aa07a12ddee3de420d5ac6ef25715d0e61838aa62399e63.
Receipt SHA256:
8ffb217bd1d7c47e2402b5bc3b92503e0bcad65b3d403bf9df38305dd2185ee7.

One development run failed because a test compared factored and expanded
SymPy expressions structurally. It was repaired to exact polynomial equality
before the successful recorded run. This was a checker implementation issue,
not contrary mathematical evidence. The final six negative controls are
explicit assertion paths, not a claim that six separate mutated source files
were externally executed.

## What remains outside the executable certificate

The cyclic-region van Kampen argument, embedded disks, normal-tube paths,
retained-set comparison, actual finite-normalizer applicability and source
Euler consumer are paper proofs with independently reviewed repository
inputs. Fresh independent review must inspect the specification-to-code map
and these geometric steps. The checker is not independent of its author.
No whole-repository gate, Lean execution, Sage, SIROCCO, remote execution or
fresh Luna review was performed. Novelty remains UNRESOLVED.
