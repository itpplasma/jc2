# Independent review: finite residue descent (descent.md, Theorem FD)

Reviewer: fresh instance, no prior authorship of this packet. Base:
`4abaefc6`, packet pinned to `c4ddf3fa...`. Target: `descent.md`.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

## Card

| Item | Finding |
|---|---|
| Theorem FD (iff, rational->polynomial descent) | Reconstructed by hand; correct |
| Sec 2 (affine poles are vertical) | Correct: D=Jac(P,-) is P's Hamiltonian field, D(P)=0 always, D(f)/f forced by D(R)=kappa; standard Darboux-curve argument |
| Lemma LR (log-residue decomposition) | Correct; independently re-derived and inverted on a fresh (f1,f2,H) not in the packet |
| Lemma VK (kernel = fibre-diagonal) | Correct; independently verified on a fresh 6-component fibre (author's cases top out at 4) |
| Sec 5 triangular decoder (9) | Correct linear algebra given LR+VK; matches check_descent.py |
| check_descent.py | Runs clean, 71/71, SHA-256 matches claimed hash |
| Adds beyond AM (proof.md, already PASS) | Yes: AM is one-directional (poly mate -> exact moments); FD is the full iff plus an explicit rational-mate repair map psi and a sharp first-obstruction order j0 |
| Adds beyond Theorem R (a1-fixed-degree/README.md) | Independent route, same substance: R/F work on the generic fibre's branch primitives of omega=dx/P_y; FD works on the source plane's vertical divisors of R. Genuinely different technique, not a restatement |
| Closes A1 or JC2 | No — author disclaims this and the disclaimer is accurate |

## What I checked

Read Sections 1-7 line by line. Sec 2's DVR argument is the standard fact
that a submersion's Hamiltonian field D=Jac(P,-) satisfies D(P)=0
automatically and is tangent to every level curve of P, localizing all
affine poles of any rational mate to finitely many fibres. Sec 3's Lemma
LR (closed rational form = dH + constant-coefficient dlog f's), the one
genuinely imported fact, I re-derived independently on a fresh non-SC
example (`oracle_lr_independent.py`), recovering the exact constants and
primitive H by inverting the construction blind. Sec 4's Lemma VK (kernel
of the divisor matrix = fibre-diagonal) I re-verified on a fresh
6-component fibre beyond the author's largest case
(`oracle_vk_independent.py`). Sec 5's decoder (6),(9) is routine linear
algebra given LR+VK; matches `check_descent.py` (71/71, SHA-256 confirmed).
Sec 6's converse and Sec 7's two scope controls (`s(st-1)`, `s^2 t`) are
correct; hand-checked by direct differentiation.

## Novelty vs. sibling results

Beyond AM: AM is one-directional (poly mate => exact moments); FD adds the
converse, an explicit repair map psi(T), and a sharp obstruction depth j0.

Beyond Theorem R/F (`a1-fixed-degree/README.md`): F's "D constant" iff is
the same underlying fact, reached by a disjoint mechanism (branch
primitives of omega on C_T vs. source-plane vertical divisors of alpha_n).
Neither packet cites the other; independent confirmation by an unrelated
method, plus FD's sharp-depth/j0 statement not present in R/F.

## Bridge to A1/JC2

FD is a rational-mate repair tool. An actual Keller pair's Q has M=0, so
FD applies vacuously there (noted in Sec 1). No new Keller exclusion, no
u-integrality, no JC2 progress — matches the author's own disclaimers.
