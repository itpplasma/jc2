# Independent Luna review: algebra hostile control

Review date: 2026-10-02
Disposition: pass for the stated finite falsifier and scope; no promotion.

## Frozen inputs

- Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`
- Frozen result: `result-20261001.md`
- Frozen result SHA256: `ecefb3498adb5c2b39fdb20802dea12d76afb48ec5bf7b4a4fa1ced1fad002ac`
- Current tracked worktree patch relative to the base (`git diff --binary BASE`) SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty tracked patch). The frozen untracked result is covered separately by its exact SHA256 above.
- Contract read: `docs/agent/rules.md`, “W16 globality gate”; source interface: `research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/multiplicative-factor-obstruction-20260926.md`.

## Arithmetic check

Write (e_i=T^i), for (0\le i\le3), and (a_i=\phi(e_i)). The unit equation gives (a_0=1). The four unordered products involving (e_0=1) give (a_0=a_0^2) and (a_i=a_0a_i) for (i=1,2,3); all hold by the unit equation. The remaining six unordered pairs give exactly

\[
 a_1^2=a_2,\quad a_1a_2=a_3,\quad a_1a_3=Xa_0,\quad
 a_2^2=Xa_0,\quad a_2a_3=Xa_1,\quad a_3^2=Xa_2.
\]

These are the products (T^iT^j) for (1\le i\le j\le3), reducing exponents at least four using (T^4=X). In particular, the first two equations give (a_2=a_1^2), (a_3=a_1^3); then (a_1a_3=Xa_0) gives (a_1^4=X). This has no solution in (S=\mathbb C[X,Y]): for nonzero (f\in S), its (X)-adic order is a nonnegative integer and \(\operatorname{ord}_X(f^4)=4\operatorname{ord}_X(f)\), while \(\operatorname{ord}_X(X)=1\). Thus (B) has no unital (S)-algebra character.

For a unital (S)-algebra map (S\times B\to S), the idempotent ((1,0)) must map to an idempotent of the domain (S), hence to 0 or 1. If it maps to 1 the map is the first projection (the diagonal (S)-structure fixes its value on ((s,0))); if it maps to 0 the restriction to the second factor is a unital (S)-algebra character (B\to S), which was just ruled out. The first projection is therefore the only character.

The residual field derivative check is also correct: in characteristic zero, differentiating (T^4=X) in the fraction field over the extension of \(\partial_X\) gives \(\partial_X T=1/(4T^3)\). Since (B\cong\mathbb C[T,Y]\) and (T=0) is a divisor, this rational derivative has a pole there. It supports the stated distinction between entrywise differentiated module identities and a regular connection on the algebra; it is not used as a separate source-level obstruction.

## Source and globality scope

The control (C=S\times B) is an abstract finite (S)-algebra. The result does not exhibit it as (A\otimes_R S) for the integral closure (A) of an actual Keller source (R=\mathbb C[P,Q]\) in its source field, and specifies no such source map or source open. That is the first missing source premise. It also gives no field symmetry of an actual source extension whose preservation of the source open could be checked. The multiplicative-factor source interface makes that preservation issue explicit; an abstract algebra character calculation cannot supply it.

Accordingly, the demonstrated failure is limited to the weakened inference from module unit blocks and differentiated matrix identities to a second algebra character. The arbitrary-r actual-source producer remains untested. Under the W16 globality gate this finite falsifier supports no bounded-rank inference and authorizes no successor task. I found no arithmetic or scope defect in the frozen result as stated.
