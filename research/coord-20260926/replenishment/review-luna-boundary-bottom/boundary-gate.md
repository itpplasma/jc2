# Grand strategy: source mechanisms and terminal gates, 26 September 2026

MODE: DISCOVER/FALSIFY. Author mathematics, not controller promotion.
This is the one-off Astra Ultra strategy assignment, not a persistent model
policy or an eighth execution lead. No shared state, queue, Git index or
history is changed. A fresh independent Luna review is required before using
new deductions as accepted mathematics. The evolving memo records exact first
gaps and useful falsifiers; counts of hypotheses are not counts of routes.

## 1. Immediate uniform Poisson falsifier: the decoded source line

**Author theorem (ready for independent review).** Let

    B2 = C[q,w,r]/(q^2 r-w(w-1)),
    {q,w}=q^2, {q,r}=2w-1, {w,r}=2qr.

Let F,G in B2 obey {F,G}=c in C*. Write
f(r)=F(0,1,r), g(r)=G(0,1,r). Then the polynomial map
r -> (f(r),g(r)) CANNOT be injective. In particular, neither f nor g
can be affine linear with nonzero slope. More generally, no polynomial
H(U,V) can make H(f(r),g(r)) affine linear with nonzero slope.

Proof. Put D=1+x^2 y and use the whole-plane polynomial decoder

    Phi(x,y)=(xD,D^2,2y+x^2y^2).

Direct polynomial differentiation gives

    q^2 r=w(w-1),
    J(q,w)=2q^2, J(q,r)=2(2w-1), J(w,r)=4qr.

Therefore P=F o Phi and Q=G o Phi are polynomials with J(P,Q)=2c.
This verification uses the positive sign in {w,r}; the negative sign in
an early bank preamble is erroneous. On the ACTUAL affine source line
x=0, Phi(0,y)=(0,1,2y). Hence injectivity of (f,g) makes (P,Q)
injective on x=0. Gwozdziewicz, Injectivity on one line,
alg-geom/9305008v1, Theorem 1.1, printed page 1 (proof page 2), applies:
a polynomial map of the affine plane over an algebraically closed field of
characteristic zero, with nonzero constant Jacobian and injective restriction
to one affine line, is a polynomial automorphism. These are exactly the
hypotheses here, with field C and line x=0. In particular (P,Q) is injective.
But

    Phi(1,0)=(1,1,0)=Phi(-1,-2),

so (P,Q) has two explicitly distinct points in one fibre. Contradiction.
An affine-linear H(f,g) separates every pair of parameters, proving the
last assertion. No native-to-plane mate descent is assumed: both outputs
are native by hypothesis and their decoded images are explicitly polynomial.

Primary source was absent from the local literature tree despite an older
packet's path, so the exact v1 PDF was restored from
https://arxiv.org/pdf/alg-geom/9305008v1 and read through both proof pages.
This is the same theorem already used in the independently reviewed W16
one-bottom-zero consumer, but this B2 decoder adapter is a new author claim.

**Applications to both prepared families.** In proposal 4A,

    F=lambda r w^2 + [q(w-v)+(aw+b)]^2+C(w),
    f(r)=lambda r+(a+b)^2+C(1).

In proposal 4B,

    F=lambda r w^2+q^3 A^3+q^2 A^2 B+q A C+E(w),
    f(r)=lambda r+E(1).

Both have lambda!=0, so neither can belong to ANY native constant-bracket
pair, independently of all top resonance, critical-locus, fractional-root,
coefficient-support and termination questions. The same argument excludes
EVERY F whose L1 restriction is nonconstant affine linear, including arbitrary
additional native terms that vanish on L1={q=0,w=1}. It is not a theorem
excluding all B2 pairs or all plane mates of a fixed decoded F.

**Minimal hostile control and honest restart.** A nonlinear immersed nodal
line is not excluded. In native coordinates consider

    F0=r^2-q, G0=r^3-r-(3/2)qr.

Their restriction to L1 is (r^2,r^3-r), an immersion with a collision at
r=1,-1. The restriction field is C(r), since r=g/(f-1), so this is not a
multiple normalization cover. Direct computation gives

    {F0,G0}=(2w-1)(1+(3/2)q),

which equals 1 along L1 but is NOT globally constant. Thus source-line
immersion, birationality on normalization, and the entire first bracket row
are compatible with the necessary noninjectivity. A new native search must
change the boundary restrictions themselves, retain this type of collision,
and then enforce the full bracket identity. More top layers above a fixed
linear f(r) cannot repair the retired mechanism.

**Review obligations.** Independently reconstruct all three decoder brackets,
check the source points and source line, read Theorem 1.1 at its exact scope,
and verify both family restrictions. Deliberate mutations: lambda=0 removes
the affine-slope proof; the nodal control passes the line condition but fails
the full bracket; (x^2,y) has an injective line but fails the global constant
Jacobian hypothesis. No computation cutoff is involved.

## Frozen inputs for this memo

Base commit: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.

| Input | SHA256 |
|---|---|
| `docs/target.md` | `046d40ba65c8de058c3b7ae94ad42e2cd50832f05aa188f58bbde9930abda8ab` |
| `docs/proof-graph.yaml` | `1311e5044897dfe98be882fa1c44fb323524473a804e874d9a856d52b065fb45` |
| `docs/agent/rules.md` | `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee` |
| `docs/agent/mathematical-contract.md` | `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5` |
| `research/coord-20260925/strategy-round/synthesis.md` | `847dc6c2bb3e4c04abaa0472614b5da13c84105ae276f4367b2f9b75b848065a` |
| `research/coord-20260926/replenishment/poisson-proposal.md` | `d209784b7d5745dd93eeb301cbf77397416de316ace4f27ed58a77b820cf9eab` |
| `research/coord-20260926/replenishment/normalized-curves-proposal.md` | `4b039cc4ae0f7f52e331ba9b447234ddb59ffa3fc3f20861ce8382ded0c6ed89` |
| `research/coord-20260926/replenishment/freeze.json` | `ec5a049d583b814e777fa132dba7ff622c6d83656d9f110316ec9538b49df748` |
| `research/jobs/POISSON/native-bracket-structure/normal-form-bracket/low-first-20260926/bracket-one-no-go.md` | `1845a4d95459ac97a5131bc8d9c4a0bbfde48976119c31ea492a29f512dd21a0` |
| `research/jobs/W16/injective-line-one-bottom-zero-20260925/result.md` | `e61cc4acc768ae8e2b57edb368d80bd035d2b303e121b2145b75a95ae87d307c` |
| `research/jobs/W16/injective-line-one-bottom-zero-20260925/review-independent-luna-low/review.md` | `d20bb165f57cad411fd74afd52ddc71410e52fcf51abf8a0540a386b900053d2` |
| `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf` | `4cce6a7334640ea47036b1fb8c676e28da7946dbd15d0a48868b30d94c68585a` |

