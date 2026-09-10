# Scalar-tail resultant and exact-degree descent follow-through

10 September 2026. Initial main 2af76efc2afc0b57ccb71775ba80d6bea960f0f4;
concurrent signed-weight packet read at 78cac8e939675ebc83ac45d0fee884cc9bf1c7d6;
residual-sector audit and live dashboard incorporated at
2e0eb16f08c48c06c890e4836a90e7fff9a6024f.

Status: AUTHOR DERIVATIONS, independent review pending. Original unrestricted
JC2 and the arbitrary-degree inverse-residual radical identity are NOT proved.

## Results

[theorems.md](theorems.md) proves an explicit determinant/cofactor identity
for the full normalized tail Jacobian in terms of Res(A_t,B_t). It gives a
closed rational coefficient differential system and a finite-etale generic
solution algebra for all n,m after the scalar equation is imposed. The
finiteness mechanism is credited to GGV, not claimed as historically new.
On actual Laurent branches the resultant must itself be a Laurent monomial.
This does not give an integral model or remove poles over the coefficient ring.

For the actual ramified chart with L=beta-alpha, the marked field must be
exactly C(z) over C(s), s=eta*z^L: a smaller field would force an original
polynomial cyclic symmetry killing the Jacobian at the origin. Combining
with the concurrent signed strip, k=kappa*z^-L belongs to C(s), so the
UNMARKED tail field also has cyclic degree exactly L. The latter combination
retains the signed packet's author-proof review boundary.

A uniform leading-exponent argument excludes the balanced infinity regime.
Any remaining Laurent branch in the nondividing sector must therefore have
proper-power degenerations at BOTH zero and infinity. These are necessary
constraints, not an exclusion of all such branches.

Exact all-parameter reductions in vertical degrees (4,6) and (6,9) demonstrate
valuation and Laurent-unit contradictions. They keep every permitted Magnus
constant and separate zero strata before division. They are classical-sector
calibrations, not a replacement for the all-degree task.

[arithmetic-intake.md](arithmetic-intake.md) checks Moskowicz's exact invariant
hypotheses. In our chart the remaining component powers must have gcd at
least three, and neither power may be one, four, or prime. This corrects the
broader allocation that treated all noncoprime vertical degrees as equally
unresolved. No claim that every pair passing these filters is unknown is made.

The concurrent residual-sector audit is preserved: forcing all resonance
parameters regular is a restatement of sector emptiness, not a small lemma
whose difficulty is known to be less than JC2. The deductions here do not
change that logical boundary.

## The exact remaining task

Uniformly rule out the degree-L cyclic factors of the full scalar-tail
algebra which are Laurent in z, have the required cyclic descent characters,
meet ALL original polynomial-support/descent jets, and escape along resonant
composition loci at both ends; or turn any such factor into an admissible
polynomial degree reduction. The resultant being nonzero over C(z) does not
prevent an escaping branch at zero or infinity. We have not proved this last
step or a substitute universal original-ideal certificate.

## Evidence

Run `python check.py` with Python 3 and SymPy. Two fresh processes produced
byte-identical JSON: 1374 exact assertions. The checker SHA-256 is
cd606a1b75fd4740321c0207c7e79e4c6ad5b74215b66ac4dfeca583c39a7421.
[evidence.json](evidence.json) identifies bounded regression scope, including
30 full-parameter determinant/cofactor instances and symbolic identities for
the small-chart reductions. The marked-field lemma is a paper proof, not an
additional checker group. No independent review, Lean build, cluster job,
external code reuse, or new arbitrary-degree radical certificate is claimed.
The concurrent signed-weight checker has not been rerun by this packet.
