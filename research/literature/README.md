# Imported literature, as usable statements

This directory holds what the published corpus gives us, in our notation,
citable and formalization-ready. It is evidence and interface, never proof of
our own.

- `../../docs/literature-statements.yaml` - the machine-readable database. One
  entry per usable statement: id, paper, exact citation location, how it was
  read, status, hypotheses, the statement, its translation into our variables,
  caveats, and which proof-graph nodes consume it.
- `../../docs/literature.md` - the DOI-verified bibliography.
- `../../docs/literature-manifest.yaml` - the fetch list; PDFs land in
  `literature/`, which is gitignored.
- `check_statements.py` - validates the database against the manifest, the
  bibliography and the proof graph, and encodes the arithmetic of the
  degree-ratio obstruction. Frozen in the gate.

Thematic notes:

- `01-nonproper-value-set.md` - Jelonek and Chau on `A_f`, and the degree-ratio
  obstruction derived from them.
- `02-fibre-and-euler-constraints.md` - Chau 1999: two branches at infinity of
  `{P=0}`, and the Euler-characteristic arithmetic `chi_P = mu + r t`.
- `03-prior-art-collisions.md` - our results that are already published, and
  the one place where we may be ahead.

## Rules

1. **Statements, not proofs.** Mathematical statements are imported and
   restated in our own words with an exact location. Proofs stay in the papers:
   `docs/external-source-and-copyright-policy.md`.
2. **Status is about reading, not about truth.** `QUOTED-CHECKED` means the
   statement was read in the primary text at the cited location.
   `UNPROVED-IN-SOURCE` means the source itself declines to prove it -
   Heitmann's Theorem 2.25 is the live example, and it must never be used as a
   constraint.
3. **An import is not an application.** Every entry names hypotheses; whether
   our survivor satisfies them is a separate, explicit check, recorded in the
   consuming node's `boundary`.
4. **For formalization**, the database is the interface list: each entry is a
   statement to be introduced as an explicit hypothesis with its citation,
   never as a hidden axiom.
