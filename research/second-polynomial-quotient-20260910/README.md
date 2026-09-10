# Second quotient and a source-descent boundary theorem

10 September 2026. Original unrestricted JC2 remains OPEN. All general
arguments are AUTHOR PROOFS; independent mathematical review pending.
The proof is in proof.md, remote proof commit 8ac235c5a2d4b73aa0fb2ba53fbb9780bfb4c2a7.

## What is closed

For p=6,q=9, monic degree-beta D and A=D^6+R, arbitrary coefficients and
all effective Magnus parameters over any characteristic-zero field:

    5beta/3 < deg R < 7beta/4

has no solution even to the first 5beta high-tail equations. This closes
(beta,deg R)=(11,19) at scalar level. The corrected fourth equation retains
N=[L Pi/D]_+ and the fifth retains V=L Pi-ND and the full Omega. Eliminating
quadratic terms forces eta!=0, E=A0 L+B0 Pi+N/(6eta)+D0, and then an
uncancellable LN/(8eta) term. No zero a_5 stratum is discarded.

At beta=3d>=6, deg R=5d, the eta!=0 stratum forces D,L,E to be polynomials
in Pi of degrees 3,2,2. Its first nonzero negative order is divisible by d,
so it cannot equal 6beta-1. The eta=0 stratum is different: fixed complex
Magnus constants force lc(L)^3=16iota in C*. Original source-root descent
requires lc(L)(zeta*z)=zeta^(-alpha*2d)lc(L)(z). These are incompatible for
gcd(alpha,3d)=1. This closes (9,15) WITH source descent. We do not assert
abstract scalar emptiness of its whole eta=0 parameter variety.

With the earlier author results, for ODD beta>=5, FIXED Magnus constants
and the actual source-root character, deg R<7beta/4 is excluded from the
forced scalar system. The exact 5beta/3 boundary needs the extra descent
hypotheses; the open intervals have the stronger scalar conclusion. This
covers remainder degrees through 15 at beta9 and through 19 at beta11.
It remains a scoped p=6,q=9 theorem, not an entire residual Keller degree
sector, an all-p,q result, or a universal original-plane radical certificate.

## Why this is not universal scalar emptiness

An explicit family in proof.md has all high tails zero and ZERO forced
scalar, on eta=0. It is retained as a control. Giving its leading coefficient
the necessary source character instead makes one Magnus coefficient depend
on z. Thus the proof uses fixed constants and source descent together,
without claiming to have constructed or classified a nonzero scalar survivor.
The old beta2 genuine nonzero scalar survivor also remains accepted.

The action is mu_beta on the SOURCE-root coordinate x=z^beta, not the
mu_(beta-alpha) coefficient-field cover or the Keller inverse-sheet action.
Use of the actual residual normalization retains the upstream proof/review
qualifications; no transfer between these different covers is assumed.

## Reproduction and evidence

    python research/second-polynomial-quotient-20260910/check.py

Requires SymPy and the imported same-owner predecessor check_series.py.
It passed 93 grouped assertions in two fresh processes with byte-identical
output. The report separately lists 256880 bounded later-monomial checks,
57 open-band degree configurations and 282 character configurations; these
are bookkeeping controls, NOT independent all-degree theorem evidence.
The rational part compares original Laurent series with every one of the
five polynomial parts, including a_5=0, and uses a separate binomial oracle.

Expected exact Git blobs of locally executed material:

    proof.md       ff21cf140238991e735db4dd9f7df5bff8eeac24
    check.py       a2263fb3a9995924f8d7a6a99997ae0a524ff479
    evidence.json  c295ceba7b7655d63575ba03e332d21d7602a7cc

No independent reviewer, Lean build, previous-cluster replay or terminal
JC2 proof is claimed. Primary canonical-system context is GGV,
arXiv:1406.0886v3, rechecked in HTML; no external implementation/proof prose
was copied and no historical novelty is asserted.

## Remaining boundary

At 4s=3beta, [LN/D]_+ is a new polynomial quotient. The first uncovered
campaign degrees are now 16 (beta9) and 20 (beta11). The control D=t^4,
L=t^3 gives [LN/D]_+=3/8, so it cannot be deleted. The general remainder
range still reaches 5beta-1 and the other p,q sectors remain unresolved.
Next work must retain that quotient or derive a general relation controlling
the quotient sequence, not assume an all-degree small-remainder bound.
The survivor-first guardrail remains in force.
