# SIROCCO interval-Newton sign and source-trust check

VERDICT: REPAIR

## REVIEWED SCOPE:

I checked the primary SIROCCO paper's printed interval-Newton theorem against
the actual Sage endpoint validator and the SIROCCO 2.1.1 implementation used
by the E6 word certificate.  This is a source-contract repair only; it does
not rerun or re-review the E6 paths.

## FROZEN INPUTS:

```
e4e6063240a00dbdf3dfb116fc6ab14dcfec0cc02c9ed19731786a573414388e  /tmp/sirocco-paper.pdf
1a31e982de92541bcf5c870bc22ad0b5678bd62777d861c85c5598db6fa8197e  /tmp/luna-sirocco-page-4.png
d1acc5fbbfe1dc58eded355e3def6dd2a67d91e8963f7716377236ea37c7121c  Sage zariski_vankampen.py
9bf59f7a3fbb99f604a73199c122270d262fb7fc42abbb19a8ace10748f5af39  Sage sirocco.pyx
18c2ab607efec0b5b83d4ac0596a84ecb89caa0bf7f6f7bbb922cb53bbcde36d  /usr/lib/libsirocco.so
```

The source checkout is SIROCCO2 tag `2.1.1`, commit
`2195fccda54220104c80fcf92a164554c1b17407`, matching the installed package's
URL/version metadata (`sirocco-2.1.1-2.1`).  Its relevant source hashes are

```
79a9b8785773d066005a85874dfbad437b063386c5d328e84d303139b3ca0d6a  lib/sirocco.cpp
3b3cdb4060cac16229b9fb57a9f51566c98a1e97c5a58db6f26eef031bd1a3d1  include/sirocco.hpp
6e83322ad47fc3f00093fd8008b12d59427a17367f5bb6ee0f0381efe7a54f1f  README.md
```

## FIRST BAD BRIDGE:

Literal import of page 194's Theorem 1 as printed.  A visual render of
publication page 194 (PDF page 4) shows

```
N(y0,Y,f) = y0 + f(y0)/[f'(Y)]
```

and its final exclusion bullet says `f(y)=0` for every `y` when
`N(y0,Y,f) ∩ Y = empty`.  Both displayed formulas are wrong as printed.  The third bullet
also says `y in N(...)` after introducing `y1`; that is a variable typo.

## EVIDENCE:

The standard linearization equation
`0 = f(y0) + f'(Y)(y-y0)` gives

```
N(y0,Y,f) = y0 - f(y0)/[f'(Y)].
```

The installed Sage implementation uses this subtraction in two independent
places.  In `zariski_vankampen.py`, `newton` returns at line 613
`x0 - f(x0) / f.derivative()(i0)`.  In the SIROCCO 2.1.1 source,
`include/sirocco.hpp:newtonTest` line 49 is
`N = Iy0 - (N / aux)`, after rejecting derivative intervals containing zero.
The actual correctors in `lib/sirocco.cpp` lines 34--36 and 59--61 compute
`increment=f/f.diffY` and update `y0 = y0 - increment` for both ordinary and
MPFR complex arithmetic.

The source README independently describes the returned path as enclosed by
validated one-root tubes and says distinct-root tubes do not intersect.  The
installed binary exports `correctRoot<Complex>` and `correctRoot<MPComplex>`;
its frozen hash is listed above.  I have not claimed a reproducible source-to-
binary build, so the binary remains within the pre-existing external-library
trust boundary.  The source and the binary's exported implementation are
consistent with the correct minus sign; the printed plus is a publication
typo, not the operation used by the audited run.

The final paper bullet is also repaired to `f(y) != 0` for every `y in Y`.
That is the only conclusion compatible with `N ∩ Y = empty` and with the
interval-Newton exclusion statement used by the validator.  The `y`/`y1`
variable mismatch is harmless after renaming.

## REPLACEMENT ARGUMENT:

Replace the cited theorem in the source contract by the corrected statement:

1. Assume `0 notin [f'(Y)]` and define
   `N=y0-f(y0)/[f'(Y)]`.
2. If `y1,y2 in Y` satisfy `f(y1)=f(y2)`, then `y1=y2`.
3. If `N subseteq Y`, interval Newton gives existence and uniqueness of a
   root in `Y`, with the root in `N`.
4. If `y1 in Y` satisfies `f(y1)=0`, then `y1 in N`.
5. If `N intersect Y = empty`, then `f(y) != 0` for every `y in Y`.

The Sage `newton`, SIROCCO `newtonTest`, and both compiled correctors implement
exactly this repaired sign/exclusion contract.  Therefore the E6
path-to-word certificate can retain its conditional PASS after replacing the
literal paper transcription by this erratum.

## CONDITIONAL SUFFIX THAT SURVIVES:

The interval-Newton tube implication used in the E6 review survives
conditionally on the frozen SIROCCO implementation and its published method.
No word, radial, centralizer, or source-transport conclusion is changed by
this correction.

## UNNECESSARY DEPENDENCIES:

No numerical replay, braid computation, or group calculation is needed to
resolve this sign issue.  The visual PDF check, Sage source, SIROCCO source,
and installed binary hash suffice.

## NON-CLAIMS:

This note does not formally verify the external C++/MPFR binary, prove a
reproducible build from commit `2195...`, or repair any other SIROCCO
implementation issue.  It only prevents the false printed plus/equality
formulas from being imported as the theorem.

## REOPENING CONDITION:

Reopen if the installed SIROCCO binary is replaced without a corresponding
source/sign audit, if the E6 packet cites the printed plus formula literally,
or if a future validator changes the interval-Newton update or exclusion
condition.
