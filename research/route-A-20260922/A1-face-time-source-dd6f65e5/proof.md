# A1 face-time source theorem

**AUTHOR-PROOF; independent review required.**

The complete proof is stored verbatim in three contiguous parts because the GitHub connector has a per-write payload limit:

1. [proof-1.md](proof-1.md) — theorem CF/ST and Sections 1–2.
2. [proof-2.md](proof-2.md) — A1 adapter and exact all-degree source family, Sections 3–4.
3. [proof-3.md](proof-3.md) — controls, provenance, and remaining scope, Sections 5–6.

Read the three files in order as one document.

Core conclusion: if the reviewed W16 common face
`H(z,u)=u^{-eta g}h(u^eta z)` has root multiplicities `m_i` satisfying

    (q+eta) m_i <= eta g

for every root, then no actual plane Keller pair can realize that common-face data. Equivalently every surviving A1 source must have an oversized root
`m_i > eta g/(q+eta)` for some root.

This is an infinite-class source contradiction, not universal A1 integrality or JC2. The oversized-root residual remains open.

`check_exact.py` is the exact author checker and is not an independent review.
