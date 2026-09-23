# Independent scope review of the leading-power corrigendum

23 September 2026. Fresh independent Astra scope review using proof-audit.

VERDICT: PASS for the scope corrigendum. The original leading-equation
mathematical PASS survives; its full-VL overlap claim is false.

REVIEWED SCOPE: Literal applications of the full reviewed Theorem VL to
examples (10) and (11), and separation of that correction from equations
(1), (1a), (1b), and (9). No authoritative status is changed here.

## Frozen evidence

Base: `37d7e2bf24ed16ceb3922e4cb47a72ee3a35e6d8`.
The supplied `scope-review-astra/frozen.patch` SHA-256 was verified as
`186b16176ada1bfb4573f24cebc9d47438cc4dee0f2545b3518a9c772e132edb`;
its added text is the reviewed corrigendum.
The original proof SHA-256 is
`890a1f3312a58c7e26e5955da5fbedc50d2cf24735693adb17c63da5a5b27d92`.
The full `variable-leading-onset.md` SHA-256 is
`ab24b1d2492a4cdc440a15187a00669a3c9d4ddde0d37dcb0fad1f311e77e80a`,
matching its independent `review-variable-astra/review.md` pin.
Both full proofs and both reviews were read. The startup frontier/context,
queue, registry/atlas matches, carrier contract, and dimensional control
were checked; `git fetch origin` succeeded. No numerical evidence is used.

## Independent clearing and hypothesis check

The surface field is exactly C(x,z), with z=2v-1 and
w=(z²-1)/(4x²). Set t=(z²-1)/4. Its bracket is {x,z}=2x².
Divide this bracket by 2 to apply VL with h=2: an actual mate of value 1
would have value kappa=1/2 for the normalized bracket. VL excludes every
nonzero constant value, so this harmless normalization is legitimate.

For (10), direct termwise substitution, before any clearing, gives

    F=x³+z²(t³ x^(-6)+x+x^(r-4)t²).

For every even r>=4, the unique negative extreme is x^(-6)z²t³;
its coefficient is a nonzero polynomial. Therefore m=6 is minimal and

    H_r=x⁶F=x⁹+z²t³+x⁷z²+x^(r+2)z²t².

The four summands have z-degrees 0, 8, 2, and 6. Thus N=8 and
a_N=1/64, with D=deg_x(a_N)=0 and a_N(0)!=0. At zero,
H_r(0,z)=z²(z-1)³(z+1)³/64. Its complete root list has multiplicities
s_0=2, s_1=s_(-1)=3. There are no other roots. All VL guards hold:
h=2>=2, m=6>=1, N=8>=1; m-D=6<8=N(h-1);
m=6>s_beta(h-1) for all three roots; and a_N has no nonzero roots,
so its root-multiplicity guard is vacuous.

For (11), direct substitution gives

    F=x³t+z²(t² x^(-4)+x).

The x^(-4) coefficient z²t² is nonzero, so m=4 is minimal and

    H=x⁴F=x⁷t+z²t²+x⁵z².

The z-degrees are 2, 6, and 2, giving N=6, a_N=1/16, D=0,
and a_N(0)!=0. Here H(0,z)=z²(z-1)²(z+1)²/16, so all three root
multiplicities are 2. Again h=2, m=4>=1, N=6>=1;
m-D=4<6=N(h-1), m=4>2=s_beta(h-1), and the leading-root guard
is vacuous. These are exact symbolic identities for the entire stated
family, not a finite-degree search.

The full reviewed theorem therefore excludes rational mates for both
examples. In fact all relevant inequalities are strict, so its reviewed
positive-genus conclusion also applies to every geometric generic fibre
component. The corrigendum needs only the weaker no-rational-mate claim.

## First bad bridge and its precise replacement

FIRST BAD BRIDGE in the original review: the assertion that minimal
clearing leaves positive order at x=0 in the highest coefficient.
It does not. Although the surface-normal-form top coefficient is 4x²
in both examples, the naive clearings x⁸F and x⁶F have a common factor
x² in their entire numerators. Canceling that factor gives the minimal
clearings above, whose highest coefficients are nonzero constants.
VL-B fails its literal entrance; full VL succeeds. Thus the original
claim of a scope increment beyond full VL, based on these examples,
is unsupported and specifically contradicted by this calculation.

REPLACEMENT ARGUMENT: the two exact clearings and complete guard checks
above. They prove the corrigendum without changing either example or
adding any hypothesis.

## Why the mathematical leading-equation pass survives

Independently, write a regular mate as C+zD in the free C[x,w]-basis
(1,z). The even bracket equation is

    (1+4x²w)J(F,D)+(2x²F_x-4xwF_w)D=1.

With top w-coefficients f,d and degrees M,N, its w^(M+N) coefficient
is 2x²(2N+1)f'd-4Mx²fd'-4Mxfd. It vanishes since M+N>=1.
Consequently f^(2N+1)=c(xd)^(2M). UFD valuations give (1a);
the odd integer 2N+1 leaves the full 2-adic factor of 2M in every
root multiplicity of f, and the zero valuation is positive. This gives
(1), independently of VL and independently of either example.

For top x-coefficients a,b and degrees L,J, the coefficient at
x^(L+J+1) is 4Lwab'-4(J+1)wa'b+2Lab. The first conclusion already
forces L>=2, so it must vanish. Integration gives
 a^(2(J+1))=c(wb²)^L, and valuation at w=0 gives (9).
The right-hand valuation is positive, implying w divides a; its odd
factor 2 ord_0(b)+1 forces L even. This reconstructs (1b) as well.
No step of these derivations depends on the mistaken overlap paragraph.

CONDITIONAL SUFFIX THAT SURVIVES: All four regular-pair necessary
conditions remain available to lawful actual-surface consumers. The
examples still illustrate the two different leading obstructions and
pass the stated branch and retained-line tests. They do not demonstrate
additional exclusion beyond full VL.

UNNECESSARY DEPENDENCIES: No new review of the unchanged VL proof,
trace transport, decoder, or external priority is needed. No computation
or new source adapter is needed for these polynomial identities.

NON-CLAIMS: This audit neither proves that every leading-equation
exclusion follows from VL nor establishes any other novelty claim.
There is no arbitrary-output normalization, universal deck-even
exclusion, or JC2 conclusion. The three-dimensional control has no
application here: the exact quadratic surface and its two-dimensional
bracket are used explicitly.

REOPENING CONDITION: Changed examples, bracket normalization, cleared
numerators, or broader scope claims require a new scoped check.
