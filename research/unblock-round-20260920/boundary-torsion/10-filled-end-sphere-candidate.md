# Filled end-manifold candidate and the missing source adapter

20 September 2026. **AUTHOR-CONTROL / CONDITIONAL CONSUMER.**
Base: `e353dd4bc64f90b46869067099390871093058c5`.

This note records and repairs a clue from the concurrent Claude session.  It
does not add a new necessary condition yet.

## 1. Candidate

Let `W` be a compact target core obtained from a large ball by deleting a
tube around the complete nonproper divisor, and let `W_tilde` be its finite
Keller complement cover.  Using the full marked braid/plumbing data of packet
08, attach the pieces corresponding to retained source sheets and perform the
source-labelled fillings at finite punctures and infinity.  Denote the
resulting closed oriented graph manifold, when the attachment data really
close up, by `Z_rho`.

The proposed condition was

    Z_rho is diffeomorphic to S^3.                        (C6?)

If true, this is stronger than a first-homology torsion test and can be checked
for a fixed marked plumbing by standard graph-manifold recognition.  It would
also recover the reviewed link-filling obstruction in its present sectors.

## 2. The invalid shortcut

The following inference is not valid without a new source theorem:

    V contractible subset C^2
      => boundary V is a homotopy 3-sphere
      => boundary V is S^3.

A compact contractible four-manifold has integral-homology-sphere boundary,
but its boundary need not be simply connected.  Perelman's theorem applies
only after a homotopy-sphere, equivalently in dimension three a simply
connected closed boundary, has actually been proved.

Nor does conic or semialgebraic triviality at infinity repair this by itself.
It gives a product structure outside a sufficiently large regular level of a
chosen proper source exhaustion.  The manifold assembled from the target
cover and retained/missing peripheral pieces has not been identified with
that source level.  Establishing this identification is precisely the
load-bearing gluing problem.

## 3. Exact conditional theorem

The useful statement is therefore conditional.

**Filled-end consumer.**  Suppose the full source-labelled peripheral data
give a compact smooth submanifold `V subset C^2` such that:

1. the marked plumbing/Dehn-filling construction has boundary `Z_rho`;
2. `C^2\int(V)` is diffeomorphic, relative to that boundary, to
   `S^3 x [0,infinity)`.

Then `Z_rho` is diffeomorphic to `S^3`.

This follows immediately by restricting the asserted relative product
diffeomorphism to its boundary.  The point is not the proof of the consumer;
it is the strength of hypothesis 2.

## 4. First unsupported implication

For an actual polynomial Keller source, prove the relative end identification

    assembled source-labelled filled cover Z_rho
      = boundary of a standard product core of C^2.       (E)

The already reviewed facts do not prove (E):

- C3P counts retained peripheral orbits but does not identify the global
  filled boundary;
- PB determines integral first homology at its scope but not the boundary
  fundamental group or diffeomorphism type;
- the marked braid adapter computes the target peripheral inclusions but does
  not supply the source infinity cobordism;
- contractibility or acyclicity of a proposed core is insufficient.

## 5. Decisive checks

Before using `(C6?)`, a source proof must construct the actual attachment map
at every escaping retained end and every missing divisor, including the piece
over the line at infinity, and compare the resulting boundary with a large
Euclidean source sphere.  A valid proof of (E) promotes sphere recognition to
a new C obstruction.  A marked plumbing whose filling is a nontrivial homology
sphere would instead falsify the shortcut, but it would refute `(C6?)` only if
the same plumbing is shown to arise from an actual polynomial Keller source.

Thus the clue narrows the next theorem but currently supplies no C or JC2
closure.

