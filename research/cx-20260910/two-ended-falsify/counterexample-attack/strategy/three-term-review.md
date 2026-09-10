# Independent review of the three-addition pilot and coverage ledger

VERDICT: PASS at the stated finite scope.

Frozen SHA256 inputs:

- `strategy/three-term-search.py`:
  `efa3bd2ab8e42ea7cc9822291c0a440dc94776dca4c43ee29f558aae26eacd67`.
- `strategy/three-term-certificates.json.gz`:
  `7a29574a20727b81d7c2f74e80155ed886b97841d19315021de53c80f6d88575`.
- `coverage/ledger.py`:
  `492288c20aad81653283988504ecb88f54c967171ddf5901dcfda66fa13eab40`.
- `sparse/search.py`:
  `0119d5c8b7179339dd18d949d0a3bd622ae85bcd2e0c0a7bbb67e7dcb8f63607`.

## Pilot certificate review

Independent enumeration verifies exactly the 256 polynomials

    P=x+x^32*y^40+c*x^2+d*y^2+e*x^u*y,
    0<=u<=31, c,d,e independently in {-1,1}.

The verifier imports neither the search nor its ledger for this certificate
replay. Its independent adjoint calculation verifies every certificate
takes value one on 1 and annihilates the bracket with each of the 2,989
Q monomials in [0,48] by [0,60]. All 765,184 monomial identities hold.
Therefore all complex-coefficient Q in that rectangle are excluded,
including any nonzero constant Jacobian after rescaling Q.

For cases 0 and 255, direct SymPy differentiation of the full P against
every Q monomial agrees with the adjoint calculation, both for actual
certificates and for a synthetic functional giving nonzero values. These
are 11,956 direct comparisons. The positive P=x,Q=y oracle passes, and
a corrupted nonconstant certificate weight preserving lambda(1)=1 is
rejected with its expected nonzero value 32 on the Q=y bracket.

This verifies a bounded mate exclusion for the pilot only. It does not
remove the Q rectangle, fix other r,s values, vary the signs continuously,
or establish a whole three-addition exclusion. No independent claim about
the pilot's axis-gate proof is needed or supplied by this certificate audit.

## Coverage ledger review

The 1,278 lower exponents are ordered canonically. For each first index i,
the number of preceding unordered pairs is the sum of earlier row lengths,
i*(2N-i-1)/2. Each pair has four sign choices. Hence STARTS, TOTAL, decode
and encode implement the declared order correctly. The final sentinel
STARTS[N-1] is never selected by a valid pair index. Independent incremental
row-length enumeration checked 10,212 first/last-row encode/decode cases,
and both out-of-range endpoint IDs are rejected.

The interval builder sorts, deduplicates and merges exactly consecutive
IDs; expansion recovers its set. The verifier checked a nontrivial
unsorted/duplicated example independently.

Ingestion first validates canonical polynomial content, any supplied ID,
within-file uniqueness and the certificate. Accumulation is in local sets;
the passed ledger receives updates only after all records succeed. A test
batch with one valid followed by an invalid record left the input ledger
unchanged. Reingesting a valid file was idempotent for both coverage and
evidence count. Candidate and unknown statuses are not promoted.

The CLI writes to a same-directory temporary file and replaces the target
only after successful validation. This provides the claimed atomic update
under the project's single-controller writer rule; it is not a locking
protocol for concurrent independent writers.

The query output correctly separates finite certificate status from the
universal no-counterexample conclusion for this OLD two-addition domain.
Its reason distinguishes line-theorem automorphism from axis-critical
no-mate. The three-addition pilot is not assigned IDs or universal coverage
from that two-addition domain; importing only the generic certificate
verifier for the pilot does not conflate them.

FIRST BAD BRIDGE: none at these scopes.

`verify_three_term.py` and `three-term-verification.json` record the
independent checks and hashes. Inputs remained unchanged during the run.
The ledger's mutation tests were confined to in-memory copies and a
temporary test file; no authoritative coverage ledger was changed.

REOPENING CONDITION: A new search domain requires a new canonical spec
and its own verified coverage. A larger mate-degree conclusion requires
new certificates or an independent mathematical argument.

Final query recheck: PASS. The current ledger SHA256 remains
`492288c20aad81653283988504ecb88f54c967171ddf5901dcfda66fa13eab40`;
the separate `counterexample_status` and axis-degree reason were already
present in the frozen audited input. When both axis degrees are at least
two, the two additions must be precisely the two pure-axis terms, so the
no-mate reason applies. Otherwise the line-theorem automorphism reason
applies. Neither changes `finite_certificate_status` or promotes a finite
certificate. The safeguard against marking an already verified ID as
unresolved was also present at that same audited hash. No additional
whole-test replay is needed for this unchanged input.
