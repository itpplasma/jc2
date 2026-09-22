# Independent scope audit: retained poles and Kaliman adapter

Date: 2026-09-22. Reviewer: independent proof audit.

## Freeze

The review is frozen at base commit
`f6a32fc40fafbd32a2098e8617a653afc511c728` and the ordered untracked-addition
patch digest
`faa3d47f3d4d203e685aac1de1108d8d2813d028c4a86bb0c7cb787596646412`.
The three reviewed input hashes are:

```text
proof.md       8c38f39bffc43202b8ca66dbdb0090786e06dcd5dd79f9d9de9c552e6d0ad394
check_exact.py bffd8e06c4a42e6929a071d8af5355e12b134810704e339b9a3c3bd9756c858c
adapter.md     b344f152889a623ff6c60ed655bdec48650d486071002288626bd78e063555cf
```

I reused the unchanged scoped W16 source-admission and same-source degree
reviews, and the reviewed R28 principal-parts result.  Their current hashes
are recorded here for closure:

```text
W16 source proof   c9cb54772de16797c466fd5baced32a867414732eb053ca5192a6adefd7fe320
W16 source review  c46bb1e0c1296725ee540e3d294b2607b879f529ef7534c698da4cf641c98a26
W16 degree proof   a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d
W16 degree review  57e92fecc1c7bd5befe424cd92933c05cfa4109594daa2b5d2da1bb89dd151a7
R28 proof          8bfb66679c6bb296b8e76cae4dfd6bf4048cf5da9755871dd457734be9a740ee
R28 review         5ef1b45676e350f7254342589bcdb3beb653ec0152bd68faf9767e585a2862d1
Kaliman PDF        1b04d6b922f801976cbbcd093a6b89a94390bc749a5476be12ba0ba57aa979af
```

## Verdict

**VERDICT: REPAIR (scoped).**  The retained-pole proof passes on its fixed
source, and the Kaliman transfer passes after one exact normalization repair.
The packet does not prove the universal A1 theorem or provide its missing
source adapter.

## REVIEWED SCOPE

The audited implications are: all rational mates and all polynomial
multipliers for the displayed `P`; the three-component principal parts and
annihilator; the positive and negative pole-transfer controls; the marked
whole-`M` uniqueness lemma and its generic-point limitation; the literal
same-ring/normalizer/same-selected-source transfer under Kaliman; arbitrary
transformed W16 degrees; and the R28 consequence for an irreducible-fibre
presentation.

| component | verdict | exact scope |
|---|---|---|
| Rational mates of fixed `P` | PASS | `D(Q)=1` in `C(s,t)` gives `Q=Q0+h(P)`, `h in C(P)` |
| Polynomial times and principal parts | PASS WITH SCOPE | `D(T)=A(P)` and the displayed source; `Ann([1])=(P^2)` |
| Pole-transfer controls | PASS | the supplied positive coordinate control and the fixed-`P` shifted mate |
| Marked whole-`M` lemma | PASS WITH SCOPE | `P|M` finite nonconstant and both mates regular near all of `M` |
| Kaliman adapter | REPAIR, then PASS WITH SCOPE | same `R`, `Y`, `V`, `X`, `M`; arbitrary new degrees |
| R28 irreducible-fibre consequence | PASS WITH SCOPE | supplied rational mate only; no producer or integrality conclusion |

## FIRST BAD BRIDGE

`adapter.md:28` invokes Kaliman directly for a “polynomial Keller pair”, while
the project hypothesis is `J(P,Q)=kappa in C*` and Kaliman’s theorem on p.45
is stated for `J=1`. This is a minor but real source-applicability omission.

The exact replacement is to apply the primary theorem to
`beta(P,Q)=(P,Q/kappa)`, whose Jacobian is one, and then set
`alpha=alpha_K o beta`. Both `beta` and `alpha_K` are polynomial target
automorphisms, so `C[alpha_1(P,Q),alpha_2(P,Q)]=C[P,Q]`. This repairs the
bridge without changing the literal ring or the selected source. If “Keller
pair” is locally normalized to `J=1`, the repair is vacuous.

## EVIDENCE

Put `k=1+s^2t`, `b=3k-2`, `p=k b`, and `v=k^2(k-1)`. The rational change
`(s,t) <-> (P,k)` has

```text
P=s p(k),       s=P/p(k),       t=(k-1)p(k)^2/P^2,
D=(P^2/p(k))*partial_k.
```

Since `v'=p`, `D(v/P^2)=1`; the constants of `partial_k` in
`C(P)(k)` are `C(P)`. Therefore every rational mate is exactly
`Q0+h(P)`, with no ansatz or degree restriction. The intersection
`C[s,t] intersect C(P)=C[P]` follows by clearing a finite pole of a reduced
rational function at a nonconstant divisor `P-c`.

The zero fibre is the disjoint reduced union
`E_s=(s)`, `E_k=(k)`, `E_b=(b)`. The mate `Q0=t/b^2` is regular on the first
two and has order two on `E_b`. The identity

```text
v+4/27 = b^2(3k+1)/27
```

gives the order-two principal-part vector `(0,0,-4/27)` modulo the diagonal;
all other negative coefficients vanish. Thus `A(P)Q0` can be polynomialized
exactly when `P^2` divides `A(P)`, and every polynomial solution is
`A(P)v/P^2+r(P)`. This proves the fixed-source annihilator `(P^2)`.

The negative control is genuine: `Q0-a/P^2`, `a=-4/27`, still has exact
Jacobian one and moves the double pole to `E_s` and `E_k`, while no polynomial
mate exists. The positive control `P=x`, `Q=y+1/x` becomes `y` after subtracting
`1/P`, with Jacobian one before and after. Pole cancellation therefore does
not by itself force a critical curve; the obstruction is simultaneous
regularity on the complete fibre.

For the marked statement, on the chart `s=u^-1`, `t=u^2(cu-1)`,
`P|M=-2c` and `Q0` is regular near every point of `M={u=0}`. If
`Q1-Q0=h(P)` and both mates are regular near all of `M`, a finite pole of
`h` at `c0` would be a pole at a point of the finite surjective map
`P|M:M -> A1`; hence `h` is polynomial. Generic-point regularity alone is
insufficient: `1/P` is regular at the generic point but has a pole at
`(c,u)=(0,0)`, exactly as the control computes.

### Kaliman and the same source

The cached primary PDF was read at pp.45, 49 and 50. Page 45 states the
reduction and the existence of a polynomial target automorphism. Page 49
constructs the one-variable shear `A_g(u,v)=(u+g(v),v)`. Page 50 chooses a
final linear combination `p_1+bq_1` outside a finite exceptional set, so the
first coordinate has irreducible fibres. Together with the normalization repair
above, this is a full polynomial target automorphism `alpha`.

Because `alpha` is invertible,
`R=C[P,Q]=C[P1,Q1]` literally. The fraction field, integral closure `Y`,
finite normalization, and selected open `V=X union M` are therefore unchanged;
the target map is merely postcomposed by an isomorphism. Ramification and
smoothness data at the same `M` are unchanged, and the Jacobian is multiplied
by a nonzero constant. The reviewed W16 admission and degree normalization
accept arbitrary transformed degrees: a generic linear source change and
constant target rescalings preserve the same source and irreducibility of all
`P1` fibres. No old degree pair, common face, approximate root, or RNS
normalization is preserved or needed.

For the R28 consequence, irreducible fibres make every component quotient
`C^1/C` zero. Hence the reviewed unmarked principal-part obstruction for any
**supplied** rational time vanishes and can be removed by a rational function
of `P1`. This is not a rational-mate producer: in the Keller setting the
polynomial `Q1` is already a supplied mate, and R28 gives no integrality of
the W16 chart variable. A marked whole-`M` obstruction could still carry new
information, but its required polar mate is not constructed here.

## COMPUTATION

The supplied `check_exact.py` replay passes with 37 checks under SymPy 1.14.0.
I separately ran
`review-luna-20260922/independent_oracle.py` (SHA-256
`3cf37fe4cf8cda5232b610ddd6cd7f9c640eb3ec9c058169aafc1b14df712fdd`): it uses direct original-coordinate derivatives, three
generic transverse valuation substitutions, a small independent multiplier
sample, the order-two shift, the positive control, and the whole-`M` test. It
passes with `PASS-CLEAN-ROOM`; these checks corroborate the formulas but do
not establish the all-mate quantifier, which comes from the field proof.

## CONDITIONAL SUFFIX THAT SURVIVES

After the scalar-Jacobian normalization, the fixed-`P` classification,
principal-part/annihilator calculation, pole-transfer controls, same-ring
Kaliman adapter, arbitrary-degree W16 reuse, and irreducible-fibre R28
consequence all survive at the scopes above. The marked lemma remains a valid
conditional consumer. The first missing universal input is an actual admitted
smooth W16 source construction of a rational exact mate regular near the whole
same `M` with a nonzero source-pole class modulo allowed corrections.

## UNNECESSARY DEPENDENCIES

The finite checker is not needed for the all-mate theorem. The R28 and W16
reviews are reused only for their recorded scoped implications; they do not
promote this packet. No frontier-max composition ansatz is used to classify
the fixed source.

## NON-CLAIMS

This review does not infer a universal A1 entrance, a rational-mate producer,
literal RNS degree compatibility, universal integrality, a counterexample, or
JC2. It also does not treat the Kaliman target change as preserving old degree
data.

## REOPENING CONDITION

Reopen the retained-pole route only after an actual-source adapter supplies
the whole-`M` regular rational mate and proves its nonzero componentwise class,
or after a different marked invariant with the same literal-ring conclusion
is established. A generic-point pole, a summed trace, or the irreducible-fibre
target presentation is insufficient.
