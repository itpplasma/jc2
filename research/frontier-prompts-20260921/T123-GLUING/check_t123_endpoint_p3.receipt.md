# T123 endpoint / p=3 termination checker receipt

21 September 2026. Exact regression receipt; NOT an independent proof review.

Base/main immediately before this receipt: `9a4b785ec1109f30e7ef9b7cc35745ebfec5cbd4`.
Checker blob: `b84fb4b9bc19e00203bececd0d8fce73f1f0a77b`.
Local SHA-256 of the exact checker text: `24a3a4073eb856dbabbd3e3825067814512a9319b2d8f93a4548754ce84801cd`.

Executed locally:

    python3 -S /mnt/data/check_t123_endpoint_p3_exact.py

Runtime:

    Python 3.13.5

Exact stdout:

    PASS 56959 exact/regression assertions
    python=3.13.5
    exceptional_slope_rows=19
    first_exceptional_rows=[[22, 9, 5], [32, 13, 7], [52, 21, 11], [62, 25, 13], [82, 33, 17], [92, 37, 19], [112, 45, 23], [122, 49, 25], [142, 57, 29], [152, 61, 31]]

stderr was empty under `-S`.

The checker exercises:

* the packet-09 identity `alpha=e+r>e` on all scanned strict-threshold
  records;
* the complete p=3 one-pair resonance classification and the symbolic
  nonresonant bound against q<=300;
* the even-q zero-slope arithmetic `5b=2q+1` and the canonical
  modulo-`h0` contradiction;
* the (3,7) short/long cap arithmetic through h=100;
* two positive mutation controls: deleting the canonical `-1`, and
  deleting the packet-09 `+A*r` contribution.

The finite scan is only a regression/mutation control. The universal
claims in proof.md are the symbolic arguments there; no finite exhaustion
is used to prove them.

Primary-source visual check performed separately: Borisov,
*On the Stein factorization of resolutions of two-dimensional Keller maps*,
Theorem 3.4, printed page 12 of the author PDF, was visually inspected.
It states the cyclic-quotient finite points on type-3 curves. The stronger
order bound `n<e` is consumed from the repository QS author proof and is
not attributed to Borisov.
