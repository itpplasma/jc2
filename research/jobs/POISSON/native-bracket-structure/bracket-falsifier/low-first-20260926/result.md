# Exact control against an endpoint-only bracket check

26 September 2026. The capsule does not name a proposed simplification or a
surviving candidate. If the simplification under test is “check only the
negative endpoint row,” this exact B2 pair is a counterexample to that rule:

```text
T=w(w-1),
F=r*w^2 + q*(w-3/4)^2 + q^2*(w-3/4)^2,
G=q.
```
Using `q^2*r=T` and the exact Laurent bracket formula,

```text
{F,G} = -(T*w^2)' - q^3*((w-3/4)^2)' - q^4*((w-3/4)^2)'
      = -4w^3+3w^2 -(2w-3/2)q^3 -(2w-3/2)q^4.
```
Keeping only the bottom row misses two nonzero exact rows. This does not
identify any more specific intended simplification and does not concern the
asymmetric q-cubed candidate; no such candidate-specific falsifier is claimed.

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
