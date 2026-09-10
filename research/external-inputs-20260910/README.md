# JC2-focused external mathematical intake

10 September 2026. Research evidence, not a replacement for the live PLAN.md.
The original unrestricted plane theorem remains unproved by this packet.

## Paper results and source boundaries

* [Square-free audit](squarefree-audit.md): a divisor-block theorem proves
  strong square-free extraction automatic for every complex Keller map.
  An exact three-variable split-factor control prevents upgrading it to
  irreducible-factor descent. The newer SSRN claims 7229458 and 7229398 could
  not be retrieved and are quarantined, NOT declared disproved or ingested
  as theorems. The older primary literature is cited at the checked scope.
* [Source-line adapter](source-line-adapter.md): the exact two constant-
  cofactor premise that would suffice for the plane inverse, its degree bound,
  and the direct doubled-gradient inverse/Legendre formulas. The missing
  constant-cofactor premise is NOT proved. A nilpotent coefficient matrix is
  also shown insufficient for the Keller condition of its cubic-linear map.
* [Exact certificate transfer](exact-certificate-transfer.md): an original
  implementation of modular support selection with rational verification,
  applied to the full native first-tail ideal. Exact finite dual certificates
  prove r_4 and r_4^2 do not belong to I_4. They do NOT disprove radical
  membership; any successful exponent for that representative is at least 3.

All general arguments are author derivations awaiting independent review.
There is no claim of historical novelty, external-archive replay, a new
independent reviewer, or Lean verification. No unlicensed material was copied.
The Helali and GaugeGap scopes are different and are recorded separately.

## Reproduction

Python with SymPy is sufficient (executed with SymPy 1.14.0). From this folder:

    python check_squarefree_controls.py
    python replay_quartic.py

The first checks 60 exact calibration assertions. The second reconstructs
all 27 quartic Jacobian generators and the first-tail representative using a
separate Taylor implementation, and checks the supplied 5-term and 48-term
functionals on ALL possibly nonzero generator multiples. Their pairings with
r_4 and r_4^2 are respectively 6 and 72. Every unlisted multiple has zero
pairing by finite-support divisibility, not an assumed degree cutoff. Both
replays were repeated in fresh processes with identical output.

Optional discovery, which is NOT required to verify the certificates:

    python run_support_pilot.py --degree 2 --exponent 1
    python run_support_pilot.py --degree 3 --exponent 1
    python run_support_pilot.py --degree 4 --exponent 1
    python run_support_pilot.py --degree 4 --exponent 2

These reconstruct the complete indicated bidegree, not a random sample.
A degree-four exponent-three attempt timed out without a conclusion; no job
from this packet is left running. Do not disable assertion checks.

## Integration decision

Keep the native all-degree JC2 producer and concurrent Magnus/Laurent work.
Use this packet to reject false factor-descent or reducedness shortcuts and
to verify finite certificate evidence when it bears on a structural argument.
Do not replace the paper mission with another sequence of bounded-degree
experiments, or reopen unrelated HC4 rank classifications. For the external
square-free lead, the next indispensable input is the actual versioned proof
and its genuinely stronger plane-specific step; the automatic properties
proved here do not supply that step.
