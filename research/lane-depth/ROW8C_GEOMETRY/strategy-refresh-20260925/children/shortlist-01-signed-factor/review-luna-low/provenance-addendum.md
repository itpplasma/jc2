# Provenance addendum

At current `HEAD` `b40c90379d34c458e998fba4038f95d8017a8e5a`, the exact command

`git diff --binary 52d985dbccd3bfedf415b08da0ffc47306dfb8f0 -- docs/proof-graph.yaml docs/queue/row8c-geometry.yaml`

has SHA-256 `d8eafde2a67c343b4fdb57a03fb6a505bad2013b5d8489a32fc8098096771fad`, matching the snapshot observed during review. The files reviewed are byte-identical at this HEAD: `result.md` SHA-256 `2b3578521083513c8c635e0a6ab2c4e58502b77f552f0029a5f4631cd115607f`; `verify_control.py` `4ae1470fd8753a97eca97832a2f740cf9c9e0d5b9e57c2e4b609f781394a1753`; first review `review.md` `19995686281ec3517c5d0c76d7c8a7b583becd9287537d7164056d74b76531eb`.

Thus the exact current/review-time authority-file snapshot is reproducible. The original author freeze digest `a5b00afb93dfdced8de6ef87b5b716684e58f91b8be1be0179dedb62684b1f46` remains unreconstructed. Per that freeze, those authority-file edits were concurrent state and explicitly excluded from the authored result; this provenance limitation therefore does not affect any mathematical input or the independent calculations in the review.
