# (L): node disjointness does not imply the support-only budget obstruction

Status: AUTHOR-PROOF of an exact counteraction, awaiting independent review. Initial base `471bded6192a30024ac9cfe607c4f0661b59c6d2`. Only this directory was written.

## Precise retired implication

For C:y²=x³ and D:y²=x³−3a²x/4−a³/4, a nonzero, it is false that every transitive, both-active permutation action of the complement group satisfying disjoint local meridian supports at both mutual nodes and D's self-node must obey

    |supp(m_C)| + |supp(m_D)| >= mu.

The counteraction has mu=9 and support sum 8. It even passes the local cusp uniform-cycle-length condition K2. This retires only the support-only consequence of the global group plus node disjointness, not a condition incorporating actual-source cusp excess, and not JC2. It is distinct from the already retired normal-closure commutation implication.

The original carrier is exactly the reviewed literal `bb6-r7-equal-kappa-strata/L_c1.g`, with its 21 unsimplified relators, six strand generators, and all seven based local pairs. This represents the a=2 member; all nonzero a belong to its scaling orbit. No unbased local quotient or changed stem is used.

## Exact counteraction

On {1,...,9}, assign the original six generators x0,...,x5, in order, to

    x0 = (3 4)
    x1 = (1 9)
    x2 = (2 3)(4 5 7 6)
    x3 = (1 2)(5 8 6 9)
    x4 = (2 3)(4 5 7 6)
    x5 = (2 5).

Products act on the right, matching GAP. Every one of the 21 literal relators evaluates to the identity. The images generate a transitive group (of order 1296, corroborated by GAP). For transitivity without enumerating that group: x3 connects 1 to 2; x2 connects 2 to 3 and x0 connects 3 to 4; the x2 cycle reaches 5,7,6 from 4, and the x3 cycle through 5 reaches 8,9. Thus the orbit of 1 is the full set.

The C strand labels are [3,4,5] in GAP's one-based indexing and D labels are [1,2,6]. The C meridian x2 has support size 6 and the D meridian x0 has support size 2; both are nontrivial.

The literal node entries of LOC are 1,3,4. Direct evaluation gives these pairs, with every stem preserved:

    entry 1: (8 9)                / (2 3 5 7)(4 6)
    entry 3: (1 5 9 6)(2 8)      / (4 7)
    entry 4: (3 4)                / (1 9).

In each line the supports are disjoint. Entries 1 and 3 are mutual nodes; entry 4 is D's self-node. Hence all requested node conditions hold, while 6+2=8<9. The complete exact evaluations of every local pair are in oracle.json.

## Why this is not an actual Keller action

The generic nontrivial cycle lengths are 4 and 2 over C, and 2 over D. An actual source realizing this action would therefore have missing-prime index contribution at least 4+2+2=8; the distinct lengths 4 and 2 cannot be two residue cycles of a single prime. Additional unramified missing primes only add contributions.

At C's cusp (LOC entry 5), the local permutation group has two nontrivial orbits:

- {1,3,5,6,7,8}, size 6, with its nontrivial meridian cycle of length 4;
- {2,4,9}, size 3, with its nontrivial meridian cycle of length 2.

Both satisfy K2. The reviewed local source dictionary forces cusp excess at least (6−4)+(3−2)=3. The actual-source budget (B), in the same marking as the reviewed bb6 filter, would require

    mu−1 >= sum of missing-prime indices + total excess >= 8+3=11,

but mu−1=8. Thus actual source geometry excludes this finite group action. This statement uses the reviewed budget and local degree/index interpretation; the counteraction itself requires no source claim. In particular it would be invalid to infer the support-only inequality by silently discarding the excess term and then reversing an inequality.

First invalid bridge in the proposed route: “all based node supports disjoint implies support sum at least mu.” No earlier group, transitivity, local-node, or K2 premise fails in this example. A possible all-degree obstruction involving support plus cusp excess remains open and is not tested away by this control.

## Independent verification and controls

`verify.py` uses only Python's standard library. It parses the original six-generator relators and LOC words, evaluates them as tuples of integers, and independently computes supports, orbit closure, cusp cycle lengths and excess. It does not import GAP, the simplified group, or the search classification. It verifies the 21 relators, all node conditions, transitivity, both-active status and the support violation. `replay.g` checks the explicit tuple again directly against the same literal words in GAP. Both pass under `timeout 120`.

Positive K1 control on six points:

    [(3 4),(1 6),(2 3)(4 5),(1 2)(5 6),(2 3)(4 5),(2 5)].

It passes every literal relator and node condition and has support sum 4+2=6. Its group has order 48 and centre of order two; the quotient by its centre is S4. This is a valid K1 control, not a Keller action. Its cusp excess lower bound is 2, so it too fails the source budget. A deliberately mutated degree-nine tuple replaces x0 by (3 8); the independent oracle rejects literal relators 3,4,5. Thus the oracle distinguishes presentation validity even where support counts and node tests alone survive.

## Search scope and provenance

The requested first degree-eleven falsifier search completed: 38 transitive classes, 10 both active, zero passing all three node conditions. This is GAP-only finite evidence and not a certified all-degree cutoff. A subsequent degree-at-most-twelve structure extraction found the explicit degree-nine action above. Its proof is the directly verified tuple, independent of census completeness. The full extraction has 721 nontrivial transitive classes, 516 both active, 33 node-disjoint survivors. Some have support sum below their degree; equality is not universal.

A exploratory subgroup-index calculation in B3 exceeded GAP's 4,096,000-coset ceiling; it supplies no mathematical conclusion. Its diagnostic is retained in subgroup.log. The generic process reported normal termination after GAP's internal error, so this is explicitly a failed computation despite a shell zero status. No argument above depends on it or on transport.g's simplified presentation.

Dependencies read: FA15 and current frontier/PLAN; bb6 exact presentation, proof and Opus review; bb7 rho-search and V proof (including its (L) commutation no-go); reviewed Lemma G/source-local contract as inherited from the prior dossier. The dimension-three normalization control lacks this plane complement and source budget. This counteraction is a finite permutation representation of a plane complement, not a characteristic-zero polynomial Keller counterexample.

Freeze: freeze.json records initial base, current HEAD, exact input/code hashes and frozen.patch SHA256. The patch excludes itself and freeze.json. No authority files, commits, pushes or protected hosts were touched.
