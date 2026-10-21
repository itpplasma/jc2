# Execution corrections

VERIFIED: First checker run failed in original check.py:36 (tuple indexing).
The complete traceback is in failure-01.log; corrected before further checks.

VERIFIED: One final documentation apply_patch failed because the expected
line omitted the prefix "continuing." at review.md:75. rg located the exact
line before retrying. The failed patch made no changes; the corrected patch
succeeded. This was a patch-context error, not mathematical evidence.
