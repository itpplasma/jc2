# R6 degree-(4,10), j=3 / a=17 handoff

23 September 2026. Additive author handoff at live
`c2defdd1fc577e92ab70a1f9e5265fe0cca2394b`. No graph promotion by this file.

## Two distinct theorem scopes

| Packet | Exact implication | Evidence |
|---|---|---|
| `proof.md` | Actual smooth sole-prime residue-one marked source with mu=10,e=5 and end C_(2,17)(T(2,5)) is excluded; source entrance gives the corresponding degree-(4,10), I=1, j=3 cell | New independent Luna PASS-WITH-SCOPE in `review-luna/review.md`; author proof originally committed as `eef6a5fb140b98b56dd96b062d3d5cf2c6e8c6a6` |
| `extension.md` | Entire degree-(4,10), I=1, finite-multibranch, literal j=3 source sector excluded, with no imposed e cutoff | AUTHOR-PROOF ONLY. Published `e0e133ccdf04e0f75dfd5aa374c78326232e50bc`, with checker/log complete at `fd8a2b2cec6e73246dbb7957ee96da9c8846811f`; separate fresh review still required |

The extension does not become reviewed because the e=5 theorem passed.
Its new ingredients are the bound D_i<=5L_i/3, uniform G=gcd(e,10)=1,2,5
exclusions, the e=10 argument, and the geometric finite-delta bound e<=12.
The actual normalizer, original plane, cap meridian and retained leaves
are unchanged. No source degree cutoff is assumed; e<=12 is proved from
the given nonproper curve's infinity type. Other end levels, I>=2,
row 8c, reducible sources and JC2 remain outside this packet.

## Review text correction and checker chronology

The independent e=5 review displays

    chi(Q_i) = -3 D_i/10 + r_i.

Here D_i is the TOTAL raw companion-cover degree, so the correct formula is

    chi(Q_i) = -3 D_i/(10 n_i) + r_i
             = -3(q_i+r_i)/10 + r_i.

The review's immediately following integer equation
`7r_i=10+3q_i-5a2-8a5` is the correct one and is the equation actually
used in its exhaustion. The author's `proof.md` section3 already has the
correct denominator, and both checkers use the raw divided formula.
This is a requested notation repair in the review, not a change to its
frozen author proof. Do not omit n_i in a downstream import.

The review also says the checker was absent in its frozen checkout.
It was added after the proof: `e2db18af877bf218820cbdf591dd45db06a4f8d1`
(checker), `cc2bcda6f3f975c69e2dd4398b676472d54b0ba7` (output). It is now
available and replayed by the author, but no independent computational
review is claimed on that basis.

## Reproduce

    python3 check_c25_e5.py
    python3 check_extension.py

Both require only Python's standard library, with SymPy additionally for
the extension's local-ring and formal-series checks. Runs completed in
under45 seconds individually in the author environment. Outputs should
be compared as JSON, since the committed logs are compactly formatted.

The parent checker includes five explicit local degree-five T(2,5)
actions: the locally allowed q=3 record genuinely exists. The extension
checker instead acts by literal translations in every relevant finite
torus quotient, checks the raw Euler equations, and assembles every
necessary diagram at e=2..12. No diagram survives. Its wider e=13..60
calibration admits 48 labelled necessary assemblies at e=40,k=3,t=4,v=1;
these are not Keller realizations and violate the actual e<=12 geometric
bound. Preserve this control against claiming an unrestricted G=10 cap
obstruction from the same equations.

## Fresh extension review gates

1. Recover the actual SP1/SP3 and CAP-SI entrance for arbitrary e at j=3.
2. Reconstruct the S3 incidence star and retain all leaf degrees.
3. Check the Hermite lattice in extension (5), especially the factor three
   in h0=3d-h_C and the signs used for its order.
4. Check the unbounded G=5 parity and weighted-Euler cases, not just e=5.
5. Check e=10 separately, where the missing cap is regular.
6. Verify (6,10,13) at the actual infinity branch, delta_infinity=24,
   finite delta=12, and the distinct finite multibranch point giving e<=12.
7. Retain the e=40 control and all remaining non-j=3 source classes.

Primary references for the new delta calculation are pinned in extension
section6 (Barucci--D'Anna--Froberg Lemma4.7 and Corollary2.6; Stacks0BYA).
A new review should not silently inherit a broader claim from either the
parent's e=5 pass or the separate generic-(4,6) composition.
