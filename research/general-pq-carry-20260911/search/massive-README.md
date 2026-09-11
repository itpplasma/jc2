# Massive order-data campaign

The pilot had 33,408 samples. This follow-up keeps the same reproducible
family grid, adds the odd chain values \(\beta=3,15,17,19\), and raises every
task to 2,400 samples. The manifest therefore contains 1,704 tasks and
4,089,600 sampled systems, over 120 times the pilot's sample count.

Every sample retains its complete first-nonzero-order vector, rank, defect,
inconsistent-row count, case digest, and modular consistency flag. Outputs are
gzip-compressed JSON; the raw artifacts stay on the cluster run roots and are
verified by decompressed SHA-256 sidecars. `aggregate_stream.py` processes the
compressed corpus without loading all records into memory and preserves column
histograms, minima, maxima, modal orders, rank histograms, and a streaming
digest of every order vector. It is the processing path for the completed
shards; no random subsampling is performed by the reducer.

The search remains finite-field conjecture mining at prime 1009. Full rank or
inconsistency in these samples is not a characteristic-zero proof. The exact
generating-function and quotient-Hankel identities in the parent packet are
the mathematical structures this corpus is intended to stress and generalize.

The completed run found exactly two consistent modular records among all
4,089,600 samples. They are the sparse
\(p=6,q=9,\beta=3,s=2\) family \(D=t^3+ct, L=t^2+c, E=0\). An exact
SymPy replay confirms only the searched 16 rows: the first omitted negative
tail coefficient occurs at order 25 and equals \(-7/384\) for all three exact
checks \(c=1,525,606\). Thus these are truncated-tail controls, not full
scalar survivors; see [massive-survivor-report.md](massive-survivor-report.md).
