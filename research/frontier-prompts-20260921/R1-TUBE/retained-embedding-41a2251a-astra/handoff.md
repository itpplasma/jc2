# Retained-embedding checkpoint

21 September 2026. AUTHOR-CANDIDATE only; returned to the coordinator for
fresh independent review. No authoritative status, index, commit or push
was changed by this worker.

## Mathematical result

`proof.md` proves a necessary condition on the literal affine source:
every embedded source affine line remains closed in the same affine `Y`.
For a single missing prime `M`, every polynomial source coordinate extends
to `Y -> P1` and is constant on `M`. If its local coordinate at that
constant has order `d>0` along `M`, its restriction to every branch of
`E` has order exactly `d I(E,M)`.

At the reviewed R1 retained boundary this forces one common coordinate
value and orders `d` at all node ends and `2d` at all missing-cusp ends.
The signed order of a pole is negative; a finite limiting value requires
subtracting that value first. This is an embedding test, not a new source
Euler identity or an exclusion of all H_A.

`controls.md` supplies explicit plane curves and maps for every odd `e>=3`:

    t=s A(s^2)/B(s^2),
    R_rho: y^2[(x-1)A(x)^rho B(x)]^2=x^(2e-1), rho=1,2.

They have the specified degree-e cyclic normalized cover, `N=1`,
`g=0,b=e`, exactly one retained `(2,2e-1)` cusp, the correct punctures and
Euler characteristic, and a displayed locally analytic-isomorphic map
to the rational one-node/one-cusp target curve. For `e=3 mod 4`, the
inverse node cycles also pass the stated odd-index class necessary test.
They do not carry a full original-source action or a finite ambient map.
Neither plane embedding can be put into the required same `Y`: `x` has
limit one at node ends and a different value at each missing cusp end.
For `rho=2`, the other coordinate already has the required contact-order
ratio, so that single ratio alone is insufficient.

The affine adjunction test is separately shown to be saturated by the
existing census, including the conductor contributions. No infinity
divisor was assigned an unjustified degree.

## First remaining implication and review request

For an arbitrary actual embedding, force a failure of this coordinate
condition, or use the remaining original finite-map/infinity data to
exclude embeddings which satisfy it. This remains OPEN for even and odd
`e`; the displayed controls cover only odd `e`. The result supplies an
actual-source rejection test, not a bound on all possible source degrees.

Review the closure-of-A1 lemma, the normality/principal-divisor argument,
the exact contact pullback, and all control premises. The finite checker
does not certify any of those global geometric implications. Novelty is
unresolved; no external classification theorem has been imported.

## Freeze and execution

Base for the frozen uncommitted packet:
`6987fe52250e64ffaf4a8e9336d24d13b1dc98cb`. The source dependencies were
unchanged from the assignment and their hashes are in `proof.md`.

SHA-256 of the ordered concatenation of the three `git diff --no-index`
patches from `/dev/null` to `proof.md`, `controls.md`, and
`check_controls.py`, in that order and with repository-relative paths:

    735dd5d1ae4ee1d84a26169fd9c9c9ce3eae75c844f786ced71aedecee5bd4af

Individual SHA-256 hashes:

    proof.md
    19962f5e07ac849390aefac5c8e490cc25f8f4ebc130fc9108b4418e20f19fee
    controls.md
    c554374854a182b1edc0b145bfa31b9005732bef176f83619f313d4ebcba6cea
    check_controls.py
    6d49d84bcb419575a40da1cbb3e7afff36f6dfdca01b22f0c4fad1495cb3f1cd

Executed in the shared checkout:

    python3 -B research/frontier-prompts-20260921/R1-TUBE/retained-embedding-41a2251a-astra/check_controls.py

Result: **279 exact checks passed**, for odd `e=3,5,...,15`, both
`rho=1,2`, and the existing positive chart controls `k=2,...,6`.
Environment: Python 3.14.6, SymPy 1.14.0. Differentiation gives the
ramification oracle, polynomial factor multiplicity gives the independent
contact-order oracle, and explicit Bezout identities check the inverted
curve functions. The suite includes seven deliberately false sign
identities and both allowed/rejected coordinate-order controls. The
all-index statements are paper arguments, not a conclusion from this range.

The three new files produced no whitespace diagnostics under
`git diff --no-index --check`. Those commands report exit 1 because each
file is new. The full repository gate, Lean and an independent proof audit
were not run by this worker.
