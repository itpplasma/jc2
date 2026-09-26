# Wave 9 synthesis addendum: reviewed q2 two-ended descent

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. This addendum updates only the q2 capsule entry in `lead-wave9-result.md`; it does not change any parent status.

During refresh, `two-ended-descent-20260926.md` arrived from main at author commit `9efbe11bb3ffe65f758922fa7bce3c072561e171`. Its exact result hash is `14a8987296f1a2f14ed83e60021edf1f50f7caf497d1a88ad4ea140f10aa7394`. An independent Luna review returned **PASS WITH SCOPE**; review hash `40cfaedde4869d0e44f9f5c229f1315e578e00471fd61ac3de254f2b0ce5fe86`, with exact-input provenance in the adjacent `review-two-ended-descent-20260926/` directory.

The accepted conditional result proves legal simultaneous two-ended descent whenever the extreme ratio (or its reciprocal) is integral, terminating at a pair with ratio `k/h`, coprime `h,k>=2`, and common-power structure separately at each extreme. It does not prove the two end roots or constants agree. The nondividing terminal pair remains open, so this does not exclude the q2 pure-beta stratum or close W16.

The original q2 worktree checker could not be rerun here because SymPy is unavailable; its earlier frozen PASS remains finite verification only. The new proof's independent mathematical review is the basis for accepting this conditional descent, not a rerun of that checker.
