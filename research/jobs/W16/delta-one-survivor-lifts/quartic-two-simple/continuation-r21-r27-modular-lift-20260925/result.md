# Quartic two-simple fiber: modular R21–R27 calculation remains unresolved

25 September 2026. **Bounded computation only; no mathematical verdict.** I
tested the seven-variable R21–R27 fiber system that remains after the reviewed
R28-adjustable family. The modular standard-basis runs below all timed out
before returning a basis. No rational Nullstellensatz identity was found or
claimed.

## Exact fiber system

At `x=s-a=2`, let

```text
f(z)=1+2z+f2 z^2+...+f8 z^8,
g(z)=1+5z+g2 z^2+...+g20 z^20.
```

The seven `f2,...,f8` are free. Row R2 sets
`g2=(5*f2+15)/2`; for `3<=m<=20`, rows R3–R20 recursively set

```text
g_m = ( [z^m]f(z)^5 - sum_(i=1..m-1) g_i*g_(m-i) ) / 2.
```

Writing `c=1/(2^52*3^13)`, the tested ideal over `Q[f2,...,f8]` is generated
by

```text
[z^m](g^2-f^5)                         m=21,...,25
[z^26](g^2-f^5) - c
[z^27](g^2-f^5) - (57/16)c.
```

The `theta` freedom from the reviewed family first affects R28, so it is absent
from this system. It cannot help or obstruct these seven rows. The exact
polynomials constructed by `modular_probe.py` have degrees
`10,11,11,12,12,13,13` and respectively `525,610,720,885,1052,1255,1488`
terms over `Q`.

## Bounded modular attempts

Using Singular 4.4.1, I reduced the exact rational equations modulo primes not
dividing their fixed denominators and requested a standard basis in degree
reverse lexicographic order. The recorded outcomes were:

| Prime | Singular routine | Groebner time limit | Outcome |
|---:|---|---:|---|
| 101 | `slimgb` | 80 s | timeout |
| 103 | `std` | 80 s | timeout |
| 7 | `slimgb` | 60 s | timeout |

Polynomial construction took about 20–22 s before each Singular call. None of
the runs returned a basis, so there was no modular unit result to reconstruct.
The timeouts are not evidence for or against solvability. After the probes,
`modular_probe.py --check-only` completed an exact cross-check: specializing
its seven equations at `f2=7/4` gives precisely R21–R27 from the reviewed
fixed-prefix builder. The script rebuilds the equations and reproduces the
bounded computation.

## Relation to the closest reviewed control

The reviewed R28 fiber obstruction proves a unit ideal only after fixing
`f2=7/4` and its corresponding `g2`, `G2` values, and it uses R21–R28. The
reviewed adjustable-family result shows that freeing `A2` and the homogeneous
`theta` direction prevents that R28 argument from transferring to the full
family. This packet instead frees `f2` and tests only R21–R27, with R26 and
R27 fixed. It neither extends nor contradicts either reviewed result.

## Status and next useful step

The first gap is still whether this seven-generator ideal is proper over `Q`.
An exclusion needs an exact rational identity `sum_i S_i e_i=1` (or another
characteristic-zero certificate), verified against these exact equations.
Modular unit output alone would not suffice. A useful next attempt should
reduce the elimination cost structurally or find a low-degree certificate;
repeating these same prime/routine/time-limit combinations is not justified.

No fiber solution, polynomial array, source-admission statement, W16 closure,
or JC2 conclusion is claimed.
