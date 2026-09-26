# Torus-cusp residue constraints beyond the residue-one entrance

23 September 2026. **AUTHOR-PROOFS; fresh independent source/topology review required.** No authoritative status is promoted here. General R4/R5/R6/R7, row 8c and JC2 remain open.

## Results and scope

`proof.md` gives a necessary local signature for a finite smooth surface germ with ONE smooth ramification curve of index e, image branch with one Puiseux pair (p,q), and arbitrary local residue degree k:

    N = p*q*e*k^2 / ((p+q)*k-1).

The accompanying alpha/beta divisibility conditions retain the marked ramification core and are essential. This extends the reviewed ordinary-cusp LC argument from one meridian e-cycle to k such cycles. The topological step uses the smooth ramification curve's UNKNOT core inside S3, not merely H1=0. An arithmetic signature does not imply existence.

`source-applications.md` uses the SAME actual finite normalizer and its exact ADM cyclic-quotient contract. It proves:

1. At most one torus-cusp normalization value incompatible with unramified residue transport for a fixed e. For branches (2,2s+1), incompatibility means (s+1) does not divide e. Polynomial Riemann-Hurwitz and the at-most-one singular point on the source boundary prove this independently of f and the other missing primes.
2. Index four plus only smooth/ordinary-cusp individual image branches forces entire residue degree f=1 and smoothness of Y along M. Contacts with other branches and infinity type are unrestricted by this corollary.
3. Uniform odd-prime residue passports under the same branch-profile hypothesis. For example e=7 with a cusp forces f=1 or 3, not 2; f=3 has entire boundary cost 27 and requires mu>=28. These are necessary passports, not existence assertions. The e=3 case is known calibration.

The branch restriction in item 2 matters: an explicit e=4,k=3 germ over a (2,5) branch passes the formula. A separate smooth finite germ has e=7,k=3,N=27 over an ordinary cusp, preventing extension of the index-three f<=2 theorem to every index from local geometry alone. Neither finite germ is Keller.

## Executed checks

    python3 check.py

Requires SymPy. `check.log` records 33,506 exact assertions, 36 explicit positive-weight finite polynomial germs, three invariant-quotient local-length tests, 1,992 arithmetic signatures with separate raw linking/orbifold equations, finite partition tests of the Riemann-Hurwitz bound, and Chebyshev sharpness controls. Repeated complete runs reproduced the log byte-for-byte. The local-degree oracle counts Groebner standard monomials independently of the proposed formula.

Tested/uploaded hashes:

- check.py Git blob: 3d182403aa0722e05e08e5e8d4b7aae8aab82dd3
- check.py SHA-256: c023eee11677ccdac8415e8470e04cd6fcd46dd644b355ff8421c81b374d994c
- check.log Git blob: e3821a954f4813d6803c4b23b0d49fab753668ff
- check.log SHA-256: 166b625d9e01e7c693e8d9fef04831705f492d0febd4c805505e87940defcc21

These checks validate algebra and explicit controls, NOT the topological link interface, actual-source admission, or universal mathematical correctness. No independent review was performed by the author. Historical novelty is not certified.

## Publication and concurrent work

Initial source snapshot: 42bdf64d9322c448611fa3f9e0c0bd02578f143f.
Local manuscript: 08699c74e3eb7e9e996917a934297cce20f9daa7.
Source applications: dd409a89a82e3553d92c5d9ed710341240c1fbe1.
Final checks publication uses live base ba41d0898391eeb0a63cd9a828e2eccbac4a0b90.
Incoming bb3, R5 one-/two-prime compositions, assembly-audit corrections and r=1 descent were preserved. They are other agents' work, not this packet's results. All five files are additions in this directory; no plan/registry or pre-existing proof is changed.

## Review gates and remaining mathematics

Reconstruct the ramification-torus index ek, c=k*beta, the lifted filling slope, the S3 Seifert classification WITH its distinguished unknot, and the linking-degree transfer. Then check the actual ADM quotient lift, whole residue-polynomial argument and source scopes separately.

General branch profiles (especially multiple Puiseux pairs), surviving residue signatures, and geometric generation/transport for the full active support remain unresolved. None follows from this finite arithmetic filter. The assembly audit restored omitted obligations in the live queue; this packet does not silently compress them into an alleged final three-node proof.
