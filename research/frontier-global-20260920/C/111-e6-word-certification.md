# Certified identification of the four consumed E6 peripheral words

## Result

The four frozen paths used by the centralizer-generation packet have the
following certified Artin words in `B5=<s0,s1,s2,s3>`:

```
cusp:
s3*s2*s0*s3^-1*s2*s3*s0^-1

node_first:
s1^-1*s2^-1*s1*s3*s1^-1*s2*s1

node_last:
s0*s3*s2*s1*s0*s1*s0^-1*s1^-1*s2^-1*s3^-1*s0^-1

normal:
s2
```

This conclusion uses SIROCCO as a validated-numerics theorem/implementation,
not merely the reproducibility of a floating-point run.  The earlier radial
certificate independently proves that these exact frozen base paths avoid the
polynomial discriminant.

## Frozen geometry

The checker uses without alteration:

- `t0=2-2i`;
- `eps=(100+37i)/10^14`;
- `rho=1/200`;
- the same straight stems and positively oriented square loops;
- the same ordering of the four exact `QQbar` roots of
  `81t^4-162t^3+36t^2+30t+25`;
- the same four-segment normal circle.

Thus this is a new certificate for the already frozen paths, not a replacement
homotopy.  Only the ordinary cusp, first node, last node, and normal circle are
recomputed because these are exactly the four words consumed by
`/tmp/astra-e6-peripheral-generation.md`.

## Why a successful call is a certificate here

The primary reference is Marco-Buzunariz--Rodriguez, *SIROCCO: A Library for
Certified Polynomial Root Continuation*, ICMS 2016, LNCS 9725, 191--197,
DOI `10.1007/978-3-319-42432-3_24`; the author-hosted postprint is
<https://zaguan.unizar.es/record/131386/files/texto_completo.pdf>.

Section 2, Theorem 1 and Corollary 1 give the interval-Newton uniqueness and
existence criterion.  Section 3.1 applies it on each continuation box.  The
paper's main output guarantee is that the returned PL approximation and the
actual root path lie in mutually disjoint certified tubes; consequently they
represent the same braid.  This is precisely stronger than ordinary numerical
root tracking.

The installed stack is Sage 10.9 with `libsirocco` 2.1.1.  Its source-level
control flow matches that theorem as follows.

1. `followstrand` converts every exact `QQbar` coefficient to an enclosing
   `ComplexIntervalField(prec)` coefficient box, after the exact affine path
   substitution.
2. At precision above 53 it calls `contpath_mp`; the Cython wrapper calls
   `homotopyPath_mp` from `libsirocco`.
3. If SIROCCO cannot validate a step, it returns `NULL`; the wrapper raises
   `ValueError("libsirocco could not guarantee one step")`.
4. `followstrand` discards that attempt and recursively doubles precision.
   It returns a PL strand only after `homotopyPath_mp` succeeds.  Therefore a
   diagnostic from a discarded lower-precision attempt is not itself a
   certificate, but a returned higher-precision PL strand is.
5. `braid_in_segment` interval-isolates all exact endpoint roots and accepts a
   strand endpoint only when it lies in exactly one such interval.  Ambiguous
   matching causes another precision doubling.

This directly answers the earlier review objection: the old warning-bearing
log did not explain the contract, but successful SIROCCO continuation is not
an uncertified predictor/corrector result.  Its success condition is the
interval-Newton tube validation from the primary algorithm.

## Crossing extraction

After certified continuation, Sage converts the returned coordinates to exact
rationals and calls `braid_from_piecewise`.  That routine synchronizes all PL
breakpoints, detects real-coordinate order reversals by exact rational
comparison, computes each crossing time rationally, and takes its sign from
the exact rational imaginary separation.  It then constructs the corresponding
Artin generator in `B5`.

The checker wraps this routine with a separate generic-position audit.  For
every real-order reversal in every returned rational PL strand, it recomputes
the crossing time and asserts that the imaginary separation is nonzero.
It audited 42 such crossings.  Thus no tangential/zero-sign crossing is being
silently resolved by numerical tolerance.  Sage's endpoint adjustments use
the same exact crossing routine and interval-isolated exact endpoint roots.

Finally, the four returned elements are compared as exact Sage `B5` elements
against the frozen words displayed above.  This last comparison is group
normal-form equality, not string comparison.

## Warning-free forced-precision run

To eliminate the ambiguity caused by the former low-precision retries, the
new checker explicitly passes precision 424 for every polynomial segment.
Every continuation succeeded on its first requested precision: the complete
log contains no `Singularity detected` or `could not guarantee` diagnostic.

Command:

```
cd /home/ert/proj/jc2
timeout 240 sage /tmp/sol-e6-word-certification.sage \
  > /tmp/sol-e6-word-certification.log 2>&1
```

Exit status: 0.  Output:

```
cusp: s3*s2*s0*s3^-1*s2*s3*s0^-1
node_first: s1^-1*s2^-1*s1*s3*s1^-1*s2*s1
node_last: s0*s3*s2*s1*s0*s1*s0^-1*s1^-1*s2^-1*s3^-1*s0^-1
normal: s2
forced precision bits: 424
nondegenerate rational PL crossings audited: 42
four certified words: exact B5 comparison passed
```

Hashes:

```
6cccb5fb0feb361f671d17929f2b2054b3c7a09285c9daacfb46115cfb7e1be6  /tmp/sol-e6-word-certification.sage
196232ba0e7275ab48219d4f6082ecef21233ca60044281759a929a10f218e82  /tmp/sol-e6-word-certification.log
d1acc5fbbfe1dc58eded355e3def6dd2a67d91e8963f7716377236ea37c7121c  zariski_vankampen.py
90a9108175c55489966c2b3838493721132442b3b6877e50f7ccccd9665c2b92  sage/libs/sirocco...so
```

The downloaded primary postprint used for this source audit has SHA-256
`e4e6063240a00dbdf3dfb116fc6ab14dcfec0cc02c9ed19731786a573414388e`.

## Exact applicability chain

- Regularity along every path is already proved by the independently reviewed
  discriminant/radial interval certificate.
- Exact algebraic path endpoints and coefficients are enclosed, rather than
  rounded and treated as exact.
- SIROCCO validates unique disjoint root tubes over each parameter subinterval.
- Exact interval-Newton endpoint isolation identifies which root enters and
  leaves each tube.
- Exact rational PL crossing extraction gives the Artin word, with all actual
  crossing signs independently checked nonzero.

Therefore the four words above are the braid monodromies of the actual frozen
root paths, under the installed certified-continuation contract.

## Scope and trust boundary

This closes the path-to-word identification conditional on the published
SIROCCO algorithm and its installed implementation.  It is not a formally
verified reimplementation of interval Newton or MPFR.  It makes no claim about
the other two unused node paths, centralizer generation, or the geometric
source adapter beyond consuming its already-reviewed path avoidance.
