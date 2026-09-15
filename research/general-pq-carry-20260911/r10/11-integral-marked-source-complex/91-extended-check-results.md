# Extended exact execution record

2026-09-15. AUTHOR execution record; independent review pending.
The first 500 checks are recorded in 90-first-check-results.md.

## Horizontal idempotents and principal-parts dual

Command actually executed:

    python3 check_horizontal_idempotents.py

Result: PASS 129, FAIL 0, SymPy 1.14.0. First mathematical execution passed.

    commit: 2fc2ec46204875a37f49098d499a8f7d5f37c8cb
    blob: 4f59a26f4a03929c112fe7a2646a300fab4d9b14
    bytes: 3078
    sha256: 118e045e1d122f4c45ad5a5cf39dee5698b243f2907859a1643243412a79711f

The checker verifies the exact polynomial idempotent-lifting identities,
polynomial divisibility by P_b^k, horizontal jets, compatibility across
orders, both component values, the exact source coordinate, and finite
principal-part residue duals. Polynomiality is verified by polynomial
division with zero remainder, not presumed after rational cancellation.

## Complete homogeneous kernel and marked rank

Command actually executed:

    python3 check_complete_kernel.py

Result: PASS 48, FAIL 0, SymPy 1.14.0. First mathematical execution passed.

    commit: 3ca1b223dcc59e7eda5a096125237617d7785107
    blob: 94075f669d5ff8b16ef06aa7625f8853ef9adfe7
    bytes: 2513
    sha256: 02f3836c379990832081df5aaf38fab2e7c0db6f7d09e70a5220a2b40ffff7a1

Six explicit smooth examples P=x+x^a y^b verify the complete raw-kernel
basis 1,P,...,P^floor(n/m), exact nullity, the small marked-kernel matrix,
and the marked rank formula. Every rank computation is over rational
numbers for that fully specified polynomial, not a generic coefficient
fraction field. The all-degree statement is the written proof in 07.

## Byte identity and scope

Both local executable files were checked against their connector-returned
Git blob hashes using SHA1('blob '+length+NUL+bytes). Their shared compiler
was independently verified as blob bde4a69739bcb105d4b8acba2b97c94f62005eb7,
sha256 47d0cee4543314999cff11d782189ee544ae6aac7035f4cafd1aba1f696b1d15.
All repository reads/writes were through the GitHub connector. Local
execution and hashing performed no GitHub networking.

Combined result: 500+129+48=677 exact checks, zero failures. No finite test
is extrapolated to universal H9/H10/JC2. No repository-wide gate, Lean check,
independent review, registry update, main or sibling modification occurred.
