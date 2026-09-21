# T123 target-jets checkpoint

21 September 2026. AUTHOR-PROOF / independent review PENDING.
Initial dossier f08caaf84a996abe37684d92c5462ccab5109f7c.
Proof commits: e954709a6e23c4c268a10f24d6e8fed3c668cf08 (J18),
193f052407c74a758b5f26eb9d478b39ec9e7666 (CB and polynomial-family consumer).
The containing verification commit freezes the checkers and receipts.
Dependencies unchanged through 51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0.

STRONGEST RESULT: Under the literal actual-source contracts S1--S3,
T=sum(m_beta-1)>=1 forces pq<(T+1)(p+q), for arbitrary finite intrinsic
branch types and arbitrary polar losses. The all-parameter six-cap
arithmetic lemma and the full-germ source capacity have incompatible values
in the complementary regime. No fixed loss or map-degree bound is assumed.

IMMEDIATE EXCLUSION: For every odd b>=7, the actual polynomial target
parametrization (t^4+t^b,t^8+2t^(b+4)) is excluded as the COMPLETE nonproper
divisor of a source satisfying S1--S3. It has coprime degrees (b,b+4), one
intrinsic multiplicity-four branch, T=3, and pq>4(p+q). Arbitrary other
collisions of smooth branches are allowed. This is not a universal source
classification and does not say these polynomial curves do not exist.

J18: The characteristic (4,14,d), d>=19 odd, cannot occur on a coprime
polynomial normalization with p+q=18. The nominal (7,11) growing-loss
control therefore has no global target realization at those degrees.
Its actual local finite germs remain valid. Combining the actual cap
eA=HL-1 with e=18H-1 bounds H<=floor((L-17)/18) for this branch/index class.

FALSIFIED STRENGTHENING: A general prohibition of a second characteristic
exponent beyond p+q fails on the displayed polynomial family for b>=9.
It is repaired by the CB source contradiction, not by pretending the
countercontrol is a Keller map.

FIRST REMAINING IMPLICATION: Independently reconstruct S1--S3 on the same
actual finite normalization. Inside that category the positive residual is
T+1>pq/(p+q); the present proof does not exclude it. For q>p(p-1), this
forces T=p-1 and u'|v', but no contradiction for that class is claimed.
Outside the category, nonprimitive/multi-piece infinity and reducible
complete divisors remain. Universal T123 and all four unrestricted inverse
identities remain OPEN.

EXECUTION: 80 jet assertions; 18 named boundary checks plus 7,868 six-case
records, 23,604 shifts and 1,614 residue rows; separate author oracle with
122 reversion comparisons and 68,662 raw trials/516 records. All exit0,
Python3.13.5/SymPy1.14.0, byte-compilation passed. No full gate, Lean or
independent mathematical review. Scripts and outputs match their local
executed Git blobs. See execution.md and freeze.json.
