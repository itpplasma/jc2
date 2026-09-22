# Independent scoped adapter review

22 September 2026. Fresh Astra Low review, independent of the author.

VERDICT: PASS — exact application of previously reviewed Theorem VL.

REVIEWED SCOPE: The report's decisive scope correction for
F=p(w)+xA(w)+beta(2v-1) on S: x^2w=v(v-1), with deg A=e>deg p=d>=2.
This is an allocation/adapter validation, not a new universal exclusion.
The unchanged proof of VL is reused, not reaudited.

FIRST BAD BRIDGE: none in this scope.

## Frozen inputs and dependency

Candidate base: `102953b37276795ee956ff39a21d1622d669b6cb`.
The retained `frozen.patch` has SHA-256
`305582ea4c8dd93884dc904e02bfb6014155e1045937a91b7a6fc36b3a11ea67`,
matching `freeze.json`. All three recorded candidate file hashes match:

- report.md: `0a6a4e5cc51a67ef59a6afc0970d6232771e70d99856670c3ae130b65ceeca04`.
- check.py: `4421a660864a13c4e4aa3c2d3a52601e6d6c78536d31ff9a6ebd2e36a382d168`.
- check.log: `b07334aeae670cd6f78035d492492858f939819e650e49eaf24f70bc00e72a34`.

Exact consumer: sibling `danielewski-all-degree-time-obstruction/variable-leading-onset.md`,
Section 1, SHA-256
`ab24b1d2492a4cdc440a15187a00669a3c9d4ddde0d37dcb0fad1f311e77e80a`.
This agrees with the proof hash in its prior scoped review
`review-variable-astra/review.md`; that review's current SHA-256 is
`70a2acc95ccd022e5224bc48969b5c7798128a06cfead31e1f8b962b0d7c7632`.
Its PASS explicitly covers VL and the strict positive-genus conclusion.
Review checkout HEAD: `e2ad3926e2704349bc53ca56a1b2c955060589e0`.

## Exact reconstruction

The integral surface ring embeds in its x-localization
C[x,x^-1,v], by w=v(v-1)/x^2. Thus its fraction field is exactly
C(x,v), not an extension or surrogate carrier. The existing surface bracket
restricts to {x,v}=x^2. In applying VL, its variable named z means v here,
not the report's auxiliary z=2v-1; there is consequently no factor-of-two
change in h or the bracket convention.

Write q=v(v-1) and A_e=a_e nonzero. In the Laurent polynomial expression
for F, the highest v-degree is 2e and its coefficient is precisely
 a_e x^(1-2e).
Indeed p contributes degree at most 2d<=2e-2, the lower A layers at most
2e-2, and beta(2v-1) at most one. Hence cancellation of this coefficient
is impossible. Its x-valuation proves that the smallest nonnegative
integer m with x^m F in C[x,v] is exactly 2e-1.

With that m the cleared expression is

    H = sum_j p_j x^(2e-1-2j) q^j
        + sum_j A_j x^(2e-2j) q^j
        + beta x^(2e-1)(2v-1).

For p layers the smallest exponent is at least one; for A layers it is
zero only at j=e. All lower A layers have exponent at least two. The odd
term has positive exponent. Therefore

    N=2e,  a_N(x)=a_e,  D=0,  H(0,v)=a_e v^e(v-1)^e.

All zero-layer cases are included: any or all lower coefficients can be
zero, p(0) and A(0) may vanish, and beta may even be zero without changing
this calculation. There are exactly two distinct roots of H(0,v), namely
0 and 1, both of multiplicity e; there is no additional root from a lower
layer or an identically zero specialization. No coprimality of A and p'
is required. The stated degree contract ensures e>=3.

Every premise of general VL now follows literally:

    h=2; m=2e-1>=1; N=2e>=1; a_N(0)=a_e!=0;
    m-D=2e-1 < 2e=N(h-1);
    m=2e-1 > e=s_beta(h-1) at both zero-fibre roots;
    a_N has no nonzero roots, so that guard is vacuous (also strictly).

Consequently F has no G in Frac(O(S)) with {F,G}=kappa nonzero constant,
and every geometric generic fibre component has positive genus.
A regular surface mate is in particular rational and is excluded. For the
generic fibre, localization at x loses no component: neither retained
line x=0 carries F identically equal to the transcendental generic value.
Equivalently H(0,v) is nonzero and clearing creates no vertical component.
The genus statement is therefore about the same function-field components.

The narrower VL-B guard fails because its top normal-form coefficient is
b_e=x and c_e=0, hence L(0)=0. That is no obstruction to using general VL
with the smaller denominator above. The closest hostile control in the
consumer is F=v(v-1)=x^2w, with rational mate 1/[x(2v-1)]. Its cleared
leading coefficient vanishes at zero in the proposed VL-B normalization;
its minimal rational-field denominator is zero, and it does not satisfy
this adapter's e>d>=2 and top coefficient xA_e contract. It contradicts
neither this application nor the preserved prior theorem.

## Boundaries of the verdict

There is no invocation here of an original plane Keller source, cubic
decoder, trace, or descent. Such an application would need its own lawful
map and mate compatibility. Nor does positive generic genus prove an
affine critical point: a rational-mate obstruction and a submersion
obstruction are distinct assertions.

The exact resonance checker and its retained log were read and hash-pinned,
but not replayed or used as evidence for the adapter. The triple-root
claim and the full exceptional polar accounting are outside this review's
approval scope. No such assertion is needed to retire further mate-exclusion
work on this family. In particular this PASS does not promote a polar
critical-point theorem or validate a universal multiplicity bound.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: Any correctly established occurrence of
this literal first coordinate with its stated bracket is already excluded
by VL; producing that occurrence from unrestricted sources remains separate.

UNNECESSARY DEPENDENCIES: beta nonzero, gcd(A,p')=1, polar elimination,
critical-point enumeration, retained-line/affine-separation exclusions,
finite searches, and field-trace transfer.

NON-CLAIMS: No new universal surface exclusion, actual-source producer,
critical-point theorem, historical novelty, A1 closure, or JC2 result.

REOPENING CONDITION: A changed highest layer, denominator, bracket, source
carrier or source map, or leading cancellation invalidating these numerical
premises requires a fresh application check. Changing only lower layers
within this degree contract does not escape the existing theorem.
