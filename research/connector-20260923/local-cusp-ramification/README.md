# Local cusp ramification: two source-level restrictions

23 September 2026. **AUTHOR-PROOFS; fresh independent Luna review required. JC2 remains open.** This packet adds only its own files; it changes no authoritative proof statuses.

## Results

1. `proof.md`: for a finite smooth surface germ with a single smooth ramification curve of index e, local residue degree one, and selected image branch of type (2,2s+1), an integer l>=1 satisfies

       e=(s+1)l, local degree=(2s+1)l, surplus=s*l.

   Ordinary cusp: e=2l and local degree=3l. The e=18/local-degree-23 germ requested by w11r2 cannot exist. The proof uses an actual-coordinate parameter-Morse splitting, an explicit weighted Hamiltonian image calculation, and the DVR norm for the full local length. It does not infer analytic realizability from a permutation passport.

2. `source-application.md`: applies that theorem to the actual original-source boundary budget. The smooth residue-one (N)/(1,9), mu=27 data e_1=3,e_2=18 with a cusp on C_2 require mu>=31 and are impossible at that contract. This is conditional only on the exact source data being supplied, not an independent certification of w11r2's enumeration. Larger-degree completions and singular cusp preimages remain outside this exclusion.

3. `index-three-singular-surplus.md`: under the ADM marked quotient contract for an e=3, f=1 missing component, the unique singular-point length is exactly 2m and surplus 2m-3. This fills the exact-length gap identified in the earlier cubic Luna audit by using the actual double cover and multiplying local degrees. Smooth points on that component have surplus zero or at least two. Its total boundary contribution is therefore 4 or at least 6, never 5. In particular the SINGLE-original-prime singular R5 case e=3, f=1, mu=6 is excluded at that contract. General e>=4, several primes, and higher residue degree are not excluded.

## What changed relative to the former bounds

The w11r2 cusp cost was allowed to be any integer from 1 to e-1. For multiplicity-two residue-one branches on a smooth source, the cost is now fixed by the analytic germ and has an index-divisibility condition. The lowest R5 singular index-three cost likewise has a gap, not merely positivity. These constraints add local analytic information to the old Euler budget; the budget itself is not claimed new.

No conclusion is promoted to reviewed status by this packet. In particular it proves neither row-8c centrality, a general common-fibre/generation producer, universal smoothness of Y, nor JC2.

## Tests actually executed

    python3 check.py

Requires SymPy. `check.log` records 1,355 exact assertions, with 768 independently constructed weighted image linear systems, 32 sharp polynomial models and implicit-resultant degree checks, eight quotient models, a nonconstant-Jacobian-unit coordinate control, and scope mutations. A second complete run reproduced the log byte-for-byte.

Tested/uploaded Git blob hashes:

- `check.py`: `505e86f6c8ee77fea3ca0d2ee73aae718e5e230c`
- `check.log`: `aaae9f61a85220aec8111f2a0a496c04c3559556`

These finite computations check algebra, models and numerical consequences. They do not prove universal local coordinate existence, the ADM source classification, or any global source realization. No independent agent review was performed in this session.

## Provenance and review order

Research base `15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`; exact task is w11r2's local smooth-cusp question and the recorded one-prime R5 edge tuple. The original-source budget route is the checked source-index replacement described by `docs/audits/cubic-ramification-luna-20260923.md`, rather than an unreviewed wholesale QS/QSE import. The singular application explicitly inherits ADM/BGV marked-pair admission.

Review first the weighted kernel/image lemma and parameter-Morse restriction, then the DVR length computation, then actual-source applicability to the degree-27 data. Independently check the quotient double-cover degree calculation and the distinction between one original prime and additional index-one omissions before promoting the degree-six consequence.

The all-index local theorem is author-derived here. Related finite-cover-germ literature is named in the proof; historical priority has not been certified.
