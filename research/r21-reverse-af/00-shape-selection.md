# Shape selection: (deg P, deg Q) = (72, 108), i.e. (g, r, s) = (36, 2, 3)

17 September 2026. BOUNDED counterexample lane, never a proof route (task
framing). Status: EXACT-COMPUTATION-SCOPED where numbers are quoted below;
see `02-verdict.md` for the terminal verdict.

## 1. The candidates on the table

A counterexample with `deg P = r g`, `deg Q = s g`, `gcd(r,s)=1`, `r,s>1`
must satisfy the classical constraints handed to this lane: `g >= 16`,
`g` composite, `g != 2p`, and `max(r,s) * g >= 125` **unless**
`(deg P, deg Q) = (72,108)`.

| g | (r,s) | (deg P, deg Q) | max(r,s)*g | admissible how |
|---|---|---|---|---|
| 36 | (2,3) | (72,108) | 108 | **named exception** to the 125 bound |
| 18 | (2,7) | (36,126) | 126 | satisfies the general bound (>=125) |
| 25 | (2,5) | (50,125) | 125 | satisfies the general bound, at equality |

## 2. Pick: (g,r,s) = (36,2,3)

Reasons:

- It is the **only** pair below the general `max(r,s)*g >= 125` floor, i.e.
  the one pair the classical literature had to name as a standalone
  exception rather than derive from the general bound. That makes it the
  natural target for any lane trying to falsify or reconstruct a
  counterexample directly, since it is the single smallest-degree shape the
  literature could not already exclude by the general argument.
- `deg P * deg Q = 7776` and `deg P, deg Q` are both far smaller than the
  other two candidates' effective scale (`max(r,s)*g` of 126 and 125), so any
  reconstruction attempt (Sections 2-3) has the smallest possible target
  resultant to reason about.
- `r=2, s=3` is the minimal coprime pair with `r,s>1`, giving the shortest
  Chau normal form for `R_0` (Section 2 below): only 5 non-leading monomial
  slots survive at `M=1` (`u^2, uv, u, v, 1`), against more for larger
  `(r,s)`.
- `g=36 = 4*9` is composite and not `2p` (18 is not prime), satisfying the
  Heitmann/GGV floor independently of the `max(r,s)*g` exception.

`g=18,(r,s)=(2,7)` and `g=25,(r,s)=(2,5)` remain admissible fallbacks if
`(72,108)` is closed; they were not pursued here (bounded scope, one shape
per pass).

## 3. What (72,108) does *not* buy

Being the named exception to the classical bound is a fact about which
degree pairs the LITERATURE could not rule out by that one argument; it is
not evidence that `(72,108)` is more likely to host a genuine counterexample
than the other two. All three remain open. Section 4 of `02-verdict.md`
records this as a discipline point, not a hedge.
