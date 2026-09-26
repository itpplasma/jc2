# Independent review of F01: finite fibres in a completion

24 September 2026. Review-only packet; no status promotion.

## Verdict

**PASS-WITH-SCOPE.** No first invalid mathematical bridge found in the
stated source projection and completion analysis. The blow-up control
refutes the stronger conclusions for the convention in which a fibration
need only have generic fibre `P1` and may have reducible special fibres. It
is not a Keller counterexample: it uses the identity Keller map and changes
only its chosen completion.

## Frozen inputs and source pins

- Candidate base: `de4c2a107186eeec260021c83740fa3a409a2290` (current `HEAD`).
- Candidate `result.md` SHA-256 matches the supplied pin:
  `8f8fcb85f7105f0f34fb9f7b59a7cc7ac68722e52fb36aba50edeca476e33c49`.
- `docs/full-normalization-ruling.md` matches
  `323082eafa97b020b9c9b925abfe1af85a613449091459873466e913d05f7a7c`;
  the scoped review at
  `research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md`
  matches `091d8053fa3ed1c49a1871c4d68d6f784247246f64f1e9a435b91252d3b0393d`.
  The ruling review froze the proof at its pre-header hash and records the
  only later difference as a one-line header update. Its scope is precisely
  the `P1`-valued projection on the full normalizer, not a fibration there.
- `docs/plane-boundary-and-fibers.md` matches
  `4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d`.
- The S05 genus-drop proof matches
  `6f59a9ac5f01bfb142130fbb7e36b3631a40b13a0b5e07672c8397b9a9cf7b79`.
  Its Theorem A review matches the supplied hash
  `f9f74db9a04fa10a0b497263d9d0d2831889ad983094cd1ed23a7b0e59153e35`.
  **Pin discrepancy:** F01 lists the Theorem B–E review hash as
  `0e5b0522a02c0a9b4580607ed93e0aa1d920213b2b936350af11fe0373a84fd0dd`,
  but the referenced `review-sonnet/review.md` at the frozen base hashes to
  `0e5b0522a02c0a7f73f5198c033d6d44df0074a30ec2bfc3b3490f080e7341ca`.
  The file's actual verdict is PASS-WITH-SCOPE for B–E; Theorem A is handled
  separately. This is a manifest error, not a mathematical gap in F01.
- `docs/control-normalization.md` (the nearest S04 control) matches
  `6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5`.
  F01 uses it only as a dimension gate and expressly forbids transferring
  the plane-line argument; that use is accurate.

## Audit of the load-bearing claims

1. **Exceptional curves over `Sing(Y)`.** The source projection gives
   `tau^{-1}(A1)=U`; hence every point of `Y\U`, including `Sing(Y)`, maps
   to infinity. Every irreducible component of a resolution fiber over a
   singular point is mapped by `r` to that point, so its composition with
   the extended projection is constant infinity. The whole exceptional
   tree lies in the infinity fibre. This needs no classification of the
   singularity or exceptional tree. The same argument puts strict
   transforms of missing curves in that fibre.

2. **Horizontal boundary.** Over the generic point of the base, the
   resolved source open is exactly `A1` and the assumed generic complete
   fibre is `P1`. Its complement is one geometric point. Thus there is one
   horizontal boundary component, of degree one over the base. A proper
   degree-one horizontal curve over the normal base `P1` is a section.
   No claim that the full normalizer itself has an `A1`-fibration is used.

3. **Finite open fibre.** From `tau^{-1}(A1)=U` and the identity
   `f|_U=pr_t`, the scheme-theoretic fibre over each finite `c`, restricted
   to `tilde Y`, is exactly `{t=c} ~= A1_z`. Its closure is one irreducible
   component of `V_c`; every other component is disjoint from `U` and is
   therefore boundary. Properness closes the source line, but does not
   make that closure the whole fibre.

4. **Blow-up control.** For the identity Keller pair on `U=A2_(z,t)`, the
   full normalizer is `Y=U` and `tau=t`. On `V0=P1_z x P1_t`, let `S0` be
   `{z=infinity} x P1_t` and `F0=P1_z x {t=0}`. They meet transversely once;
   both have self-intersection zero. Blow up `q=S0 intersect F0`, outside
   `U`. The source open and `tau` are unchanged, while
   `sigma^*S0=S0'+E`, `sigma^*F0=F0'+E`, and the new boundary is
   `S0' union F_infinity union E`.

   Recomputing on the blow-up gives
   `S0'^2=F0'^2=E^2=-1`,
   `S0'·F0'=0`, `S0'·E=F0'·E=1`. Since `t` vanishes to order one on `F0`,
   `f^*(0)=F0'+E` with both multiplicities one. Thus the finite fibre is
   reducible with two `P1` components meeting once, and
   `(F0'+E)·F0'=(F0'+E)·E=0`. Also `F0'\E ~= A1`, the unchanged source
   fibre. The blow-up is smooth, proper over the base, and has connected
   fibres; its generic fibre remains `P1`.

## Convention caveat and exact scope

If “`P1`-fibration” permits reducible special fibres and means the generic
fibre is `P1`, the blow-up is within the premise. It refutes both assertions
that every boundary curve lies in `S union F_infinity` and that every finite
fibre is a single `P1`, when those are asserted for **every chosen
completion**.

If “`P1`-fibration” means every fibre is already a single `P1`, the blow-up
model is outside the premise. Under that strict convention the single-fibre
claim is assumed. Since each finite fibre contains the open `A1` source
fibre, a single `P1` has only one boundary point there, so no extra finite
vertical component can occur; together with the unique horizontal section,
the stated boundary containment follows. F01 correctly flags this
convention dependence.

The conditional smoothness suffix is valid: if a completion has no
vertical boundary over `A1`, its finite fibre is only the closure of the
source line plus its point on the horizontal section. At that point, for a
section `s`, `df(ds(1))=d(f o s)(1)=1`; hence the fibre is smooth there.
It is smooth on its `A1` open because `f|_U=pr_t`. The hypothesis excludes
all other fibre components, so the resulting smooth projective completion
of `A1` is one `P1`. No such boundary-minimal completion is deduced from
the reviewed ruling.

## Review record

- **First bad mathematical bridge:** none within the stated scope.
- **Surviving conditional suffix:** finite-fibre smoothness and a single
  `P1` hold under the explicitly added no-vertical-boundary premise.
- **Non-claims:** no canonical completion or contraction theorem; no
  classification of the infinity fibre; no JC2 proof/refutation. The
  identity source is a completion-choice control only.
- **Provenance repair:** correct the S05 B–E review hash in F01 before
  reusing its input manifest.
