# Independent audit: SI-bridge-B explicit end-cover packet

22 September 2026. Fresh Luna review of the exact author packet at
`ea151dafb46dab0ae0e2e10a9834a976f5c4fab6`. I did not edit PLAN, the proof
graph, the route ledger, or any author file. The only files written by this
review are this report, `independent_oracle.py`, and its receipt.

## Verdict

    VERDICT: FAIL WITH SCOPE

The bounded permutation/filling computation and the orientation calibration
are reproducible at their stated ranges. Proposition 6.1 is not proved as
stated: its conclusion is asserted when `K_cap` is the unknot, but its proof
uses a Seifert-fibration uniqueness statement that explicitly fails for the
solid-torus unknot exterior. The valid non-solid-torus suffix is a repairable
conditional proposition; the solid-torus/unknot branch must remain open or be
treated by a separate slope calculation.

This is not a refutation of the seven bounded end-cover exclusions under the
literal actual-source contract. It retracts the advertised universal
divisibility/equality formula in the `K_cap=U` branch and every residual claim
that uses that formula there.

## Frozen inputs and hashes

The following packet blobs are the exact files audited at `ea151daf`:

    README.md             b3eed69810c473ccdb9b0f68a91f612cab249917
    01-target-and-bridge  5a6fb0baaf89fff5fcb9fac41a03b9643ef3d4c5
    02-result.md          79d50b9aed6935422484b308d5e31cfda6a73717
    receipt.txt           2264eaa96d8af53e811827fb476e0730eb7c7334
    wirtinger_cable.py    cf0938c181330788f5c2c83077affac0a56f0675
    enum_reps.py          bb18617a27b01df9f451525c5f65a338766c7d69
    end_covers.g          11489c7bd67761191be0422503f92f314a7ff4be
    fill_reps.g           cc062c136f18214b7688fd7811b5a1d24128acf4
    survivor_analysis.g   85d562ce63d63ad012ad1b0519e9ccf82208cae4
    world_check_T34.g     d977d2d00e438a8e91d6db47fdcd4eb25dcc7025

The reviewed reduction consumed by the packet was checked at these live blob
ids:

    bridge-b-astra/proof.md                         cee5d0feaa6557c3fa571b03a71c5b37fe7aa121
    bridge-b-astra/review-luna-20260922/review.md   802b27b5a509b06a25f43f9bb763d191ce0503c2
    C/03-normalization-filled-end.md                1a38a070ea9156028eef4f9ea0b066ce19d98c86
    C/04-luna-review-normalization-filled-end.md    554d8e26522437440ce5eb68518c7594ca23086a

No packet blob differed between the frozen commit and the working checkout.
The replays used Sage 10.9 with GAP 4.14.0 and Python 3.14.6; the author
receipt used GAP 4.16.1/Python 3.14.7. This version difference did not change
the exact outputs below.

## Independent computational reconstruction

`independent_oracle.py` rebuilds the closed-braid Wirtinger propagation,
permutation operations, transitivity test, Lambda filter, and conjugacy
deduplication without importing packet code. Its exact outputs are:

| frozen record | raw | valid | transitive | Lambda | classes |
|---|---:|---:|---:|---:|---:|
| `C23_7`, `mu=7,e=4` | 661500 | 68 | 6 | 6 | 6 |
| `C25_5`, `mu=5,e=2` | 300 | 7 | 6 | 6 | 3 |
| `C25_17`, `mu=5,e=2` | 300 | 7 | 6 | 6 | 3 |

The deliberate mutation `C23_5`, `mu=6,e=4` gives 19 valid, 9 transitive,
8 Lambda-passing classes; changing the required exponent from `2g` to
`2g+1` gives zero Lambda-passing classes. This detects a material filter
mutation rather than only checking a stored expected count.

The packet GAP filling code was also rerun on the three survivor records.
The results agree with the packet:

* `C23_7`, `(mu,e)=(7,4)`: one of six classes has both filling homology
  groups zero, with `n=-1`, `n+e=3`; the other five have nonzero `H_1(dW_X)`.
* `C25_5`, `(5,2)`: all three classes have `H_1(dW_X)=0`,
  `pi_1(E(K_cap))=Z`, `n=1`, and `n+e=3`.
* `C25_17`, `(5,2)`: all three classes have `H_1(dW_X)=0`,
  `n=-1`, and `n+e=1`; the independent GAP 4.14 coset enumeration in
  `survivor_analysis.g` terminates with `|pi_1(dW_X)|=120` for all three.

The last group-order check is stronger than needed for source exclusion:
order 120 already makes the filled end non-simply-connected, regardless of
whether one names it the Poincare sphere. Conversely, the two `H_1=0`
records whose bounded coset enumeration remains undecided are only called
“S3-consistent”; their actual-source exclusion uses the reviewed canonical
source-end adapter, not a homology-sphere inference.

The independent arithmetic checks give the packet's orientation-sensitive
values:

    (4,6), a2=7:  B=4, e=4, A*=1, N*=1, F=-2, n=-1, n+e=3.
    (4,10), a2=5: B=-2, e=2, A*=-1, N*=1, F=2, n=1, n+e=3.
    (4,10), a2=17: B=10, e=2, A*=5, N*=1, n=-1, n+e=1.
    reviewed nine-sheet control: B=2, e=2, A*=1, N*=1, F=-4, n=-3.

The coprime calibration reproduces `n=-5`, `e=6`, `n+e=1` for the
`T(3,4)`, `mu=10` control and the four surviving actions. The mirror-world
check in the packet is consistent with the reviewed coprime formula: the
observed surgery group has order 5, while the opposite mirror convention
would not have that finite lens-space order.

These computations validate the finite representation/filling data and the
sign convention. They do not validate Proposition 6.1 or any source entrance.

## First bad bridge: Proposition 6.1

The proposition assumes `B != 0`, `dW_X=S^3`, and that `C_*(ret)` is not
`T^2 x I`. It then lets `P` be the JSJ piece of `E(K_cap)` containing the
missing boundary `T_M` and argues:

    C_*(ret) is contained in P
    => the Seifert fibration on C_*(ret) is the unique fibration of P
    => h_* = +/- (ell_K + F lambda).

The second implication is not available when `P` is a solid torus. The packet
itself lists this as the `K_cap=U` case and says that Seifert-fibration
uniqueness fails there, but the proposition's hypotheses do not exclude it.
Excluding `C_*(ret)=T^2 x I` is not equivalent to excluding a solid-torus
`P`: a nontrivial cable space with a cone can sit between the boundary of a
solid torus and an inner torus, while the ambient knot exterior remains the
solid torus of the unknot.

There is a concrete topological model of the missing case. Let
`E(U)=V=D^2 x S^1` with boundary basis `(ell_K,lambda)` and take the cable
space `C(2,-1)` inside `V`. Its outer regular fibre has slope

    h_P = 2 ell_K - lambda

in the convention used in the Astra reduction (`h_C|T_0=a m_0+m ell_0`).
Fill its inner boundary by the companion solid torus to recover `V`, and fill
the outer boundary along `lambda` to obtain `S^3`. This has a cone and is not
`T^2 x I`, but the ambient JSJ piece containing `T_M` is the solid torus and
its boundary fibration is not unique.

In the Proposition 6.1 notation choose `e=2`, `B=4`, so
`gcd(e,B)=2`, `A_*=2`, `N_*=1`, and take `n=0`. Then

    h_* = A_* m_M-N_* lambda = 2 ell_K-lambda,

which is exactly the cable-space fibre above, while `|B|=4` does not divide
`e=2`. This is an explicit obstruction to the *argument*: the same stated
topological data do not force the primitive fibre to have longitude
coefficient `+/-1`. It is not asserted to be a Keller source; an additional
actual-cover/source lemma would be needed to rule it out.

Thus the first invalid sentence is the primitive comparison step in the
solid-torus case. The controls `C25_5` and the nine-sheet `K_cap=U` record
instances where the formula happens to hold, but they do not repair the
missing uniqueness implication. In the `T^2 x I` branch the packet already
states that `n` is unconstrained by `h_*`; that branch is correctly separate.

## Exact repair and surviving suffix

A valid repaired proposition is obtained by adding the actual hypothesis

    the JSJ piece P containing T_M is not a solid torus
    (equivalently, in the listed knot-exterior classification, K_cap is not U),

and retaining the stated non-`T^2 x I` and actual star/edge-map hypotheses.
Then the unique Seifert-fibration argument applies to the torus-knot,
cable-space, and composing-space cases. Primitive comparison gives, with
`h_P=epsilon(ell_K+F lambda)`,

    A_*=epsilon=sign(B),  |B|=gcd(e,B),
    n=F+sign(B)e/|B|.

This corrected branch is the reusable theorem. For a solid-torus ambient
piece, the correct separate calculation must allow

    h_P=epsilon(p ell_K+q lambda),  p>1 possible,

so comparison yields `A_*=epsilon p` and
`A_* n-N_*=epsilon q`; it gives neither `|B| | e` nor the claimed integer
`F` formula without a new source/cover restriction. The `K_cap=U` equality
locus and the residual set's `F=-p` entry must therefore be marked
conditional on such a restriction, not consumed as consequences of
Proposition 6.1.

The following suffix survives independently of this failure:

* the bounded representation enumeration in the explicitly stated range;
* the exact `H_1` filters and the order-120 non-simply-connected control;
* the four source-consistent survivors' exclusions under the reviewed
  source-end `S^3` adapter and Theorem T, with the latter applied only when
  the actual source supplies `dW_X=S^3`;
* the coprime and mirror-sensitive orientation calibration; and
* the reviewed Astra peripheral/lattice identities consumed by the packet.

The all-`B` companion-piece claim in Section 3.3 and the non-solid-torus
repair of Proposition 6.1 remain author-level imports, not independently
promoted theorems here.

## Scope and reproducibility corrections

The exact bounded claim is:

    all levels of (4,6) and (4,10), with mu<=6 and all 2<=e<mu,
    or mu in {7,8} with e<=4,

subject to the literal smooth one-prime residue-one marked-cap contract. It
does not include `mu=7,8,e>=5` or any `mu>=9`, and it does not impose the
finite singularity/source Euler ledger on an abstract end action.

The committed generator `wirtinger_cable.py` and committed `end_covers.g`
omit the `(4,10)` levels `a2=13,15,17`. The receipt says that an extended
uncommitted `knots.g` was used for those runs. Therefore those three levels
are not replayable from the frozen repository without an additional generated
input or a generator repair. This is a reproducibility defect, not a detected
mathematical counterexample; the `a2=17` survivor was independently rebuilt
here by calling the committed `emit` routine for that missing level.

The sentence “no cover in range satisfies the transverse bound” also needs a
scope qualifier: the `a2=17` three-class `H_1=0` control has
`n+e=1=2 tau(T(2,3))-1`, but it is not `S^3` (`|pi_1|=120`). The valid claim
is that no **S3-filled/source-consistent** cover in the bounded range survives
the transverse inequality.

## Non-claims and reopening condition

This review does not establish a universal Bridge-B theorem, any source
entrance for special infinity, general cable recognition, a result for the
omitted degree ranges, or unrestricted JC2. Reopen the rejected proposition
only after either (i) proving that the actual Keller source/action excludes
the solid-torus ambient case, or (ii) proving a separate solid-torus slope
bound strong enough to replace the missing `|B| | e` step.
