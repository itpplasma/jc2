# R11-10: the B16 `m0=0` cover system collapses to ONE divisibility in TWO polynomials

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does NOT prove B16, and it does not touch the `m0 != 0` sector.

Input, quoted verbatim and used as the premise (not reproved):
`research/general-pq-carry-20260911/r10/06-b16-pell-stieltjes/`
`02-audited-system-and-root-strata.md`, section 2. With `y=(z^2-1)/4`,
`M(z)=(L+z)/(z-1)`, and `U,L,V,Cbar` the lifts of `u,ell,v,cpoly`:
```
2UV+3M(z)M(-z)=0,                                   (P1)
(z-1)M(z)+(z+1)M(-z)=2z,                            (P2)
2U-(1+z)+(z-1)M(z)=((z^2-1)^3/128)*Cbar(z)^2,       (P3)
deg_z U=deg_z L=2p, deg_z V=2p-2, deg_z M=2p-1, deg_z Cbar=2d-4,
U(+-1)=1, V(+-1)=-6, M(1)=4, M(-1)=1,      p=2d-1.
```
R10-06 states that P1,P2,P3 with those degrees and marks reconstruct `E=0`, the
monic `q` and the paired `A` exactly: the system is an equivalent
reformulation of the `m0=0` B16 source, not a relaxation.

## 1. The reduction

**Theorem 1.1.** Put `s:=z^2`. The system above is EQUIVALENT to the following
data and single condition:
```
N in C[s],   deg_s N = 2d-2,   N(1)=5/2,
Cbar in C[z], deg_z Cbar = 2d-4,                                      (1)
U(z) := (1/2)[ 1 + s + (1-s)N(s) + ((s-1)^3/128) Cbar(z)^2 ],         (2)
deg_z U = 4d-2   and   U(z)  divides  (1-s)N(s)^2 + 2 s N(s) - s.     (3)
```
Given such `(N,Cbar)`, the remaining unknowns are recovered by
```
M(z) = (1+z) N(z^2) - z,                                              (4)
V(z) = -3[ (1-s)N(s)^2 + 2 s N(s) - s ] / (2 U(z)),                   (5)
```
and then P1, P2, P3, ALL SIX MARKS and ALL FOUR DEGREES hold automatically.

*Proof.* **(P2) solves completely.** Split `M=M_e+M_o` into even and odd parts,
so `M(-z)=M_e-M_o`. Then
`(z-1)M+(z+1)M(-z) = 2z M_e - 2 M_o`, and (P2) says exactly `M_o=z(M_e-1)`.
Writing `M_e=N(z^2)` gives (4), and conversely (4) satisfies (P2). Degrees:
`deg_z M=1+2 deg_s N`, so `deg_z M=2p-1=4d-3` iff `deg_s N=2d-2`.

**The `M`-marks.** `M(-1)=(1-1)N(1)+1=1` — automatic, for every `N`.
`M(1)=2N(1)-1`, so `M(1)=4` iff `N(1)=5/2`.

**(P3) defines `U`.** From (4),
`(z-1)M(z)=(z^2-1)N-z^2+z=(s-1)N-s+z`, so (P3) becomes
`2U=(1+z)-(s-1)N+s-z+((s-1)^3/128)Cbar^2 = 1+s+(1-s)N+((s-1)^3/128)Cbar^2`,
which is (2). At `z=+-1` one has `s=1`, so both the `(1-s)N` term and the
`(s-1)^3` term vanish and `2U=1+1=2`: **`U(+-1)=1` is automatic.** Both
displayed summands of (2) have `z`-degree `4d-2`, so `deg_z U=4d-2` is the
statement that their leading coefficients do not cancel; this is the one degree
condition that must be imposed, as in (3).

**(P1) defines `V` and is the divisibility.** From (4),
```
M(z)M(-z) = [(1+z)N-z][(1-z)N+z] = (1-s)N^2 + 2 s N - s,              (6)
```
so (P1) reads `2UV=-3 M(z)M(-z)`, i.e. exactly (5), and it has a POLYNOMIAL
solution `V` iff `U` divides (6) — which is (3). Degrees:
`deg_z(6)=1+2(4d-4)... ` more precisely `deg_s[(1-s)N^2]=1+2(2d-2)=4d-3`, so
`deg_z M(z)M(-z)=8d-6`, and `deg_z V=8d-6-(4d-2)=4d-4=2p-2` — automatic.
**The `V`-marks.** At `s=1`, (6) equals `0+2N(1)-1=4`, and `U(+-1)=1`, so
`V(+-1)=-3*4/2=-6` — automatic, for every admissible `N`.

Every equation and every mark of the original system has now been accounted for,
and conversely (1)-(5) reproduce all of them. QED

## 2. Exact parameter count

**Corollary 2.1.** For each `d`, the `m0=0` B16 source fibre is cut out by
```
free parameters : (2d-1) - 1  [N, minus the normalisation N(1)=5/2]
                + (2d-3)      [Cbar]                      = 4d-5,
conditions      : 4d-2        [the remainder of (6) mod U vanishes],
```
so the system is overdetermined by exactly **3**, uniformly in `d`. The map
`Cbar |-> -Cbar` leaves `U` unchanged, so the parameter space is a double cover
of its image and the count is unaffected.

This is the sharpest quantitative statement available about the `m0=0` sector:
emptiness is EXPECTED (negative expected dimension) but the defect is only 3,
which is why no crude degree or counting argument closes it. Any proof must use
the structure of (3), not its codimension.

## 3. Structure of the divisibility

Write `Mt(z):=M(-z)` and `G(z):=((s-1)^3/128)Cbar(z)^2`, so `2U=1+z+(1-z)M+G`.
Let `beta` be a root of `U`. By (3), `M(beta)Mt(beta)=0`, and:
```
M(beta)=0   =>  G(beta) = -(1+beta),
M(-beta)=0  =>  G(beta) = beta-1,
```
both of which follow from `2U(beta)=0` and (4) alone, so they are consistency
relations rather than extra constraints. Simultaneous `M(beta)=M(-beta)=0`
forces `beta=0` by (P2) (as R10-06 section 3 already records). Hence the root
set of `U` is partitioned, away from `z=0`, into a "sheet `+`" part inside the
zero set of `M` and a "sheet `-`" part inside that of `M(-z)`, with
`deg U = 4d-2`, `deg M = 4d-3` on each side.

## First gap

Emptiness of (1)-(3) for every `d>=5`. This file only reformulates; it excludes
nothing. In particular it does NOT settle any of the strata that R10-06 leaves
open (simple nonbranch, repeated, ramified `z=0`), nor the `m0 != 0` sector.

## Controls

- All six marks of R10-06 are shown to be automatic; if a claimed solution
  violated one, the reduction would be wrong. The checker verifies each mark
  symbolically for a general `N`.
- The only non-automatic degree condition is `deg_z U=4d-2`, i.e. the
  non-cancellation of two leading coefficients; the checker exhibits the exact
  leading-coefficient identity.
- The reduction uses no reality, squarefreeness or genericity assumption, in
  agreement with R10-06 section 2.

## Checker

`check_r11_b16_reduction.py`: verifies (P2) <=> (4) symbolically for a general
even part; verifies (6); verifies that `M(-1)=1`, `U(+-1)=1`, `V(+-1)=-6` and
`deg V=2p-2` are automatic; verifies `M(1)=4 <=> N(1)=5/2`; verifies the whole
equivalence on explicit random `(N,Cbar)` at small `d` by reconstructing
`U,V,M` and checking P1,P2,P3 as polynomial identities; and prints the
parameter count `4d-5` versus `4d-2`.
