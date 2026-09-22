## 5. Positive and hostile controls

**An actual plane Keller pair stays outside the bound.** For odd r>=3,
`P=x+y^r,Q=y` has Jacobian one. Take q=r, L=u^(-1), eta=1. The initial
polynomial is `(Z-1)^r+1`, all of whose roots are simple. The threshold
`eta*d/(q+eta)=r/(r+1)` is less than one, so (ST) fails, as required.
An incorrect weight-independent half-degree bound would exclude this
actual automorphism. The checker explicitly rejects that mutation.

**The same-source (8,12) control remains a survivor of this screen.** With
`g0=s^3*t+s`, `P=g0^2+t`, `Q=-g0^3`, the generic linear source change
`x=s+t,y=t` and shift L=u^2 give `q=eta=1` and
`f(Z)=Z^2*(Z-1)^6`. The common h has multiplicities 1 and 3, not at most 2.
Its exact source Jacobian is `3*g0^2*(3*s^2*t+1)`, not a constant. This
control neither satisfies (CF) nor refutes the source theorem.

**The retained-pole rational exact-mate model is not excluded.** For
`k=1+s^2*t`, the pair

    P=s*k*(3*k-2), Q=t/(3*k-2)^2

has exact rational Jacobian one. Its degree-seven homogeneous first output
has factors s^5*t^2, and after the same linear source choice the multiplicities
are 5 and 2. The oversized root is retained. No false polynomiality of Q or
trace is used. The finite-jet/all-moment families are not assumed to have an
exact global mate; ST requires one for its contradiction.

**Dimension three.** The exact C3 map in `docs/control-normalization.md`
retains Jacobian -2 and its three-point collision under the accompanying
replay. Its level sets are surfaces, not complete curves. Section 2.5 is a
curve argument after a two-variable monic source projection; it supplies
no inversion theorem for that map or its symplectic cotangent lift.

## 6. Provenance, checks, and what remains

The full proof above reconstructs the finite onset argument. The closest
reviewed source is
`research/autonomous-20260922/danielewski-all-degree-time-obstruction/proof.md`
and `review-time-astra/review.md`; this packet adds the actual monic-source
completion and the W16 common-face adapter, not another degree-limited
Danielewski computation.

Direct dependency texts consulted at the task pin include the common-face
proof and its independent review, the singular-chart independent review,
AGENTS.md and PLAN.md. The singular-chart input quotes BGV Theorem 11.2
and Corollary 11.4 at arXiv:2609.05746v1. This packet does not re-prove BGV
or change the global source-admission status. The graph contents endpoint
returned an empty content payload for the oversized graph, so no execution
of `proof_context.py` or complete graph traversal is claimed.

Newton-Puiseux/weighted-face and generic-fibre approaches predate this
packet. Searches checked the primary records for Guccione--Guccione--Valqui,
*The two-dimensional Jacobian conjecture and the lower side of the Newton
polygon*, arXiv:1605.09430, and the older *Jacobian pairs II* record.
Their abstracts do not settle priority for ST or CF; no claim of historical
novelty is made. No unverified theorem from those papers is used here.

`check_exact.py` is an exact AUTHOR checker. It tests a=2..6 for the source
family and its independent rational parametrization, actual Keller positive
controls, the incorrect half-bound mutation, the monicity guard, the (8,12)
and retained-pole controls, and the C3 determinant/collision. The universal
exclusions are the proofs in Sections 2--3, not the sample counts. Neither
this script nor the author is an independent reviewer.

The final A1 problem is still the oversized-root residual (1), subject to
all of the original coupled equations. No normalization into (CF) has been
proved. A nonconstant eliminant coefficient has not been inverted or declared
a unit. This is a completed infinite-class exclusion and a concrete
source-to-time-form adapter, not a completed proof of universal integrality.
