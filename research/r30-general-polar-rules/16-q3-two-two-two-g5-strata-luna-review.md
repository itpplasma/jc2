# R30 note 16 — Luna review of the q3 `[2,2,2]` g5 strata

19 September 2026. **PASS AFTER SCOPED PROSE REPAIR, EXACTLY G5-SCOPED.**
The candidate is frozen at
`8a254dec90875c522a12f675ef39ba5bb9d3840f`, based on
`75c3c227fa24ea5498556d1a6bf76666c42b1905`.

Original reviewed-file digests:

```text
15-q3-two-two-two-g5-strata.md
5959d637376546e326f10e0517e90d9b8e53a76f7888dac39c2120447572e7c4

check_q3_two-two-two_g5.py
faf5df9b69f3a2b44e4b3ace0524eb03c4f4cc1ba3af02b0ef7ddae043736312
```

I repaired one prose transcription only: the term
`12*d1*q^2*w^6*z` in the displayed numerator lacked its leading `+`. The
repaired note digest is
`18b078f24cdc6ce93ff03a837b22f0eb06a51a1de4168e011f0659880ae7f12d`;
the checker is unchanged.

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_g5.py

PASS R30 q3 [2,2,2] g5 strata
double B0 zero: g5=-r*C1*(C1+2*w^2)/(4*w^4)
two-simple pivot determinant: -b*h^2*(h-2*k)/(2*k^2*(h-k)^2)
slice (a,c,d)=(0,1,2): g5=(b^3*(27*b^2+448)/16384, -b^3*(189*b^2+160)/1024)
scope: g5 only; generic two-simple positions and all later contacts remain open
```

## Audit and verdict

**PASS at the stated scope after the display repair.** The local Hensel
series uses only the smooth unit `w=W'(alpha)`. After `J2=J3=0`, the checker
reproduces the displayed `16*w^11*g5` numerator, including all signs and the
positive `12*d1*q^2*w^6*z` term. Euler resonance still gives `g4=0`; no
division by `q`, `r`, or `lambda` is made.

For a literal double zero `B0=b(u-alpha)^2`, the packet relation
`D0=d0-bu` and `J2=J3=0` give `C0(alpha)=0`, `d0=b*alpha`, and
`lambda=-b*alpha`. Thus the legal locus is
`b*alpha*W'(alpha)!=0`. The reduction

```text
g5=-b*C0'(alpha)*(C0'(alpha)+2*W'(alpha)^2)/(4*W'(alpha)^4)
```

has two genuine legal zero factors. The checked witnesses at roots `(1,2,3)`
with `b=1,d0=1,C2=0` have `lambda=-1` and indeed give `g5=0`, so no g5 cap
is silently claimed on this exceptional stratum.

For two simple zeros at `alpha` and `alpha+h`, with third root
`alpha+k`, the position-honest four-equation pivot has determinant

```text
-b*h^2*(h-2*k)/(2*k^2*(h-k)^2).
```

The legal root factors are `b*h*k*(h-k)!=0`; `h=2*k` is a legal rank-drop
stratum and is correctly retained rather than divided away. Away from that
rank drop, the exact slice `(0,1,2)` solves the packet low data with
`lambda=b^3/32`, so it is legal for `b!=0`; the two displayed g5 numerators
have coprime factors in `T=b^2`, and cannot vanish simultaneously. The third
root has nonzero `B0` and stops at first contact. This is only a fixed-position
slice, not a generic-position theorem.

The checker reconstructs the position-honest packet `A0=W^2`, `B0`, `C0`,
`D0`, and `E0` tails, then combines exact local Hensel algebra with the
packet slice. It does not divide by the exceptional factors and reports the
open `h=2*k` and later-contact strata honestly. Scope is exactly through g5;
there is no full `[2,2,2]` polar-budget closure or JC2 claim. No PLAN or graph
file was edited.
