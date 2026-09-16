# R11-10: the B16 `m0=0` cover system collapses to ONE divisibility in TWO polynomials

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does NOT prove B16, and it does not touch the `m0 != 0` sector.

**Scope warning.** B16 itself is CONDITIONAL in this repository
(`docs/b16-proof/b16-proof.md` section 1.2): it assumes `(Res_j)` for every
`j>=2`, of which `j=2,3` are proved, `j=4,5` are decided only by an msolve
unit-ideal computation with Nullstellensatz cofactors still pending, and
`j>=6` is unsupported. The source-fibre emptiness reformulated here is one of
the two sectors (`m0=0`) of the separate fixed-source obligation. Nothing in
this file changes either status.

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
R10-06 section 1 states in addition, and warns explicitly that these are NOT
implied by degree, parity and endpoints, the LEADING marks of the fixed monic
source:
```
deg u=deg ell=p, deg cpoly=d-2,
lc(cpoly)=1/xi,  lc(u)=lambda/b,  lc(ell)=(1/2-2 lambda)/b,
u(0)=1, u_y(0)=-3, ell(0)=-1,     b=xi^2, lambda=1/[4(2 theta+1)], theta^2=d/3.
```
R10-06 states that P1,P2,P3 with those degrees AND ALL of these marks
reconstruct `E=0`, the monic `q` and the paired `A` exactly.

**Correction to an earlier draft of this file.** The first version of Theorem
1.1 below claimed an equivalence with "the system and all its marks" while using
only the six marks displayed in R10-06 section 2. That was incomplete: the three
LEADING marks above are extra. They are restored in section 6, where they are
shown to pin `lc(Cbar)`, `lc(U)` and `lc(N)` to explicit constants, to impose
exactly TWO independent conditions, and to change the overdetermination count of
Corollary 2.1 from 3 to 5. Theorem 1.1 and sections 3-5 are correct as stated
for the six section-2 marks; section 6 completes the scope.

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

**Corollary 2.1 (superseded by Corollary 6.2).** For the section-2 marks alone,
for each `d`, the fibre is cut out by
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

## 4. Second reduction: `N` disappears, and the divisibility becomes a square

Put `T(s):=(1-s)N(s)+s`, so `N=(T-s)/(1-s)` and, by (2),
```
2U = 1 + T + G,   G(z) := ((z^2-1)^3/128) Cbar(z)^2.                  (7)
```
Completing the square in (6),
```
(1-s) * [ (1-s)N^2+2sN-s ] = T^2 - s = T^2 - z^2
                           = (T-z)(T+z) = (1-z)M(z) * (1+z)M(-z),     (8)
```
which is (6) again, but it exposes the following.

**Theorem 4.1 (second reduction).** Since `U(+-1)=1`, `gcd(U,1-z^2)=1`, so
`U | (6)` iff `U | T^2-z^2`; and `T = 2U-1-G` gives `T = -(1+G) mod U`, hence
```
U | (1+G)^2 - z^2 = (1+G+z)(1+G-z).                                   (9)
```
Therefore the whole `m0=0` sector is equivalent to: find
```
Cbar in C[z] with deg Cbar = 2d-4,  U in C[z] with deg U = 4d-2,       (10)
```
such that, with `G` as in (7) and `T:=2U-1-G`,
```
(a)  T is EVEN in z      (equivalently the odd part of 2U equals that of G);
(b)  U(1)=1  and  N:=(T-z^2)/(1-z^2)  has  N(1)=5/2;
(c)  U  divides  (1+G+z)(1+G-z).                                      (11)
```
`N` is then automatically a polynomial in `s=z^2` of degree `2d-2` with
`N(1)=5/2`, `M=(1+z)N(z^2)-z`, `V=-3(T^2-z^2)/(2(1-z^2)U)`, and P1,P2,P3 with all
six marks and all four degrees hold.

*Proof.* Everything except (9) is Theorem 1.1 rewritten with `T` in place of
`N`. For (9): `U | T^2-z^2` and `T+1+G=2U == 0 mod U` give
`T == -(1+G) mod U`, so `T^2-z^2 == (1+G)^2-z^2 mod U`; the two divisibilities
are equivalent. `T` even forces `T(-1)=T(1)`, and `T(1)=2U(1)-1-G(1)=1` because
`G(+-1)=0`; hence `(1-z^2) | (T-z^2)` and `N` is a polynomial in `s`. QED

**Remark 4.2 (why (9) is the right form).** The polynomial `1+G` is
`1 + (z^2-1)^3 Cbar(z)^2/128`: a UNIT plus `(z^2-1)^3` times a perfect square.
Condition (11c) says that a polynomial `U` of degree `4d-2`, whose odd part is
prescribed to be half the odd part of `G`, divides the product of the two
shifts `1+G+z` and `1+G-z`, whose difference is `2z`. Writing
`U=U_+ U_-` with `U_+=gcd(U,1+G+z)` and `U_-=gcd(U,1+G-z)` (legitimate whenever
`gcd(1+G+z,1+G-z) | 2z` is trivial, i.e. `Cbar(0)^2 != 128`), and
`1+G+z=U_+ S_+`, `1+G-z=U_- S_-`, one gets the Bezout-type identity
```
U_+ S_+ - U_- S_- = 2z,   deg U_+ + deg U_- = 4d-2,
deg S_+ = deg U_-,  deg S_- = deg U_+.                                (12)
```
Two polynomials of degree `4d-2` whose difference has degree 1: this is the same
extremal-`abc` shape that `04` Theorem 1.1 identified on the H9 side. It is the
most promising structure in the `m0=0` sector and, to this lane's knowledge, has
not been used. **No exclusion is claimed from it here.**

**Lemma 4.3 (free structure of `A` and `B`).** `G` vanishes to order exactly 3
at each of `z=+-1` (it is `(z^2-1)^3/128` times a square with `Cbar(+-1) != 0`
generically, and to order `>=3` always). Hence
```
A(-1)=0 and ord_{z=-1}A=1,    B(1)=0 and ord_{z=1}B=1,
A(1)=2,                       B(-1)=2,                                (13)
```
so `(z+1) | A`, `(z-1) | B`, each exactly once, while `U(+-1)=1` makes `U`
coprime to `z^2-1`. Therefore
```
U_+ | A/(z+1),   U_- | B/(z-1),   both quotients of degree 4d-3.       (14)
```
The Wronskian of the pair is computed exactly:
```
W(A,B) = A B' - A' B = 2[ z G' - (1+G) ],   deg W = 4d-2,
lc(W) = 2(4d-3) lc(G) != 0,                                           (15)
```
so `W` never vanishes and the Mason-Stothers/Wronskian machinery is available on
(12) without a degeneracy case. This is the concrete continuation point.

## 5. Third reduction: everything is a parity-constrained divisor of ONE polynomial

Set
```
kappa(z) := (z^2-1) Cbar(z) / 8,     Q := kappa^2,                     (16)
```
so `kappa in C[z]` has degree `2d-2` and is divisible by `z^2-1`, and
```
G = (z^2-1) Q / 2.                                                    (17)
```

**Theorem 5.1 (kappa form).** With `A=1+z+G`, `B=1-z+G` as in section 4,
```
2A = (z^2-1)Q + 2(1+z),     2B = (z^2-1)Q + 2(1-z),                   (18)
A = (z+1) Ahat,  2 Ahat = (z-1)Q + 2;
B = (z-1) Bhat,  2 Bhat = (z+1)Q - 2;                                 (19)
4 Ahat Bhat = Psi := (z^2-1) Q^2 + 4 Q - 4,   deg Psi = 8d-6;         (20)
(z^2-1) Psi = 4 A B = [(z^2-1)Q+2]^2 - 4 z^2.                         (21)
```
Put `D := 4U`. Then the entire `m0=0` sector is equivalent to:
```
find kappa in C[z] with deg kappa = 2d-2 and (z^2-1) | kappa, and a
divisor D of Psi with deg D = 4d-2, such that
  (i)   D - (z^2-1)Q - 2  is EVEN in z  (it equals 2T);
  (ii)  D(+-1) = 4;
  (iii) N := (T-z^2)/(1-z^2) satisfies N(1) = 5/2, i.e. T'(1) = -3/2
        in the variable s = z^2.                                      (22)
```

*Proof.* (17) is (16) substituted into `G=((z^2-1)^3/128)Cbar^2`. (18) is then
immediate, and (19) follows because `G` is divisible by `(z^2-1)^3`, so
`A=(1+z)+(z+1)^3(z-1)^3Cbar^2/128` has `(z+1)` as an exact factor, and likewise
for `B`. Multiplying the two lines of (19) gives (20); multiplying (18) gives
(21). For the equivalence: `4U = 2+2T+(z^2-1)Q` by (7) and (17), which is (i);
`U(+-1)=1` is (ii); `U | (1+G)^2-z^2 = AB` by (9), and since `U(+-1)=1` makes `U`
coprime to `z^2-1`, this is `U | Ahat Bhat`, i.e. `D | Psi` up to the constant 4;
(iii) is Theorem 4.1(b). QED

**Remark 5.2 (what this buys).** The `m0=0` sector is now: *one* polynomial
`Psi`, built from *one* unknown `kappa` by the explicit formula (20), must admit
a divisor of exactly half its degree plus one, whose deviation from
`(z^2-1)kappa^2+2` is an even polynomial. There is no longer any trace of
`U,V,M,L,Cbar,N` as separate unknowns, nor of the six marks: everything is `kappa`
plus a parity-constrained factorisation of `Psi`. Two further observations:

- By (21), `Psi` is, up to the factor `z^2-1`, a difference of a square and
  `4z^2`: `(z^2-1)Psi = [(z^2-1)Q+2]^2-(2z)^2`. So the factorisation being
  sought is a factorisation of a difference of two squares whose "gap" is the
  fixed quantity `2z`. This is again the extremal shape of `04`.
- The reflection `z |-> -z` sends `(kappa, A, B)` to `(kappa(-z), B, A)`; so if
  `kappa` is even or odd then `A(-z)=B(z)`, `AB` is even, and the parity
  condition (i) becomes a genuine symmetry constraint on the chosen divisor.
  That sub-case is a concrete, strictly smaller target.

**No exclusion is claimed here.** Theorem 5.1 is a reformulation; the emptiness
statement for `d>=7` (the range still unsupported in `docs/b16-proof`) is
untouched.

## 6. The three leading marks restored, and an exact consistency identity

Lifting along `y=(z^2-1)/4` turns the leading marks of R10-06 section 1 into
three explicit constants:
```
lc_z(Cbar) = (1/xi) 4^{-(d-2)},
lc_z(U)    = (lambda/b) 4^{-(2d-1)},
lc_s(N)    = lc_z(L) = ((1/2-2 lambda)/b) 4^{-(2d-1)},                (23)
```
using `deg_y cpoly=d-2`, `deg_y u=deg_y ell=p=2d-1`, `M=(L+z)/(z-1)` so
`lc(M)=lc(L)`, and `M=(1+z)N(z^2)-z` so `lc_z(M)=lc_s(N)`.

**Theorem 6.1 (the three leading marks are exactly two conditions).** Taking the
degree-`(4d-2)` coefficient of `2U = 1+s+(1-s)N(s)+((s-1)^3/128)Cbar(z)^2` gives
the identity
```
2 lc_z(U) = - lc_s(N) + lc_z(Cbar)^2 / 128,                           (24)
```
and the three values (23) SATISFY (24) identically in `d`, using `b=xi^2`:
```
lc(Cbar)^2/128 = (1/b) 4^{-2(d-2)}/128 = (1/b) 4^{-(2d-1)}/2,
- lc(N) + lc(Cbar)^2/128 = 4^{-(2d-1)} (1/b)[ -(1/2-2 lambda) + 1/2 ]
                         = 4^{-(2d-1)} (2 lambda / b) = 2 lc(U).
```
Hence exactly two of the three leading marks are independent, and imposing them
removes 2 free parameters.

**Corollary 6.2 (corrected count).** With all nine marks of R10-06 (six from
section 2, three from section 1),
```
free parameters : 4d-5 - 2 = 4d-7,      conditions : 4d-2,
```
so the `m0=0` source fibre is overdetermined by exactly **5**, uniformly in `d`,
not 3.

*Consistency check.* (24) is a nontrivial identity between R10-06's independently
derived constants `xi, lambda, b` and this lane's reduction; that it holds for
every `d` is strong evidence that both are correct. The checker verifies it
symbolically in `d` and `theta`.

## 7. A sharp concrete test case: `Cbar` even

**Theorem 7.1.** In the notation of section 5, `kappa=(z^2-1)Cbar/8` has even
degree `2d-2`, so `kappa` can never be an odd polynomial. If `Cbar` is EVEN then
`kappa`, `Q=kappa^2`, `G=(z^2-1)Q/2` and hence `U` are all even, `B(z)=A(-z)`,
and:

1. `D:=4U` is even, and setting `D_+ := gcd(D,A)` one has
   `D = D_+(z) D_+(-z)` whenever `gcd(A,A(-z))=1`, which holds iff
   `Cbar(0)^2 != 128`;
2. conversely, for ANY factorisation `A = D_+ S` with `deg D_+ = 2d-1`, the
   polynomial `D:=D_+(z)D_+(-z)` is automatically even, of degree `4d-2`, and
   divides `A A(-z) = A B`. **The divisibility condition (11c) is therefore
   automatically satisfiable in this sub-case;**
3. what remains are only the normalisations
```
   D(+-1)=4,   T'(1)=-3/2  (in s),   lc(D)=4 lc(U) of (23),            (25)
```
   i.e. three scalar conditions on the `d-2` free coefficients of an even
   `Cbar` of degree `2d-4` with `lc(Cbar)` fixed by (23), together with the
   discrete choice of the factor `D_+`.

*Proof.* 1,2: `D(-z)=D_+(-z)D_+(z)=D(z)`; `D_+ | A` gives `D_+(-z) | A(-z)=B`;
degrees add to `4d-2`. `gcd(A,B)` divides `A-B=2z` and `A(0)=1-Cbar(0)^2/128`.
3: the divisibility is discharged by 2, and the remaining content of (11),(22),
(23) is exactly (25). QED

**Remark 7.2 (why this is the right next experiment, and its two outcomes).**
A naive expected-dimension count for (25) gives `d-2` parameters against 3
conditions, i.e. expected dimension `d-5`, POSITIVE for `d>=6`. This is a
heuristic, not an existence statement: the conditions may be inconsistent, and
the choice of `D_+` is constrained, not free. But the sub-case is small enough to
decide, and either outcome is decisive for the programme:

- if a genuine solution exists, the `m0=0` source fibre is NOT empty and the
  expected B16 route through it is refuted, which would be a major negative
  finding;
- if the conditions are provably inconsistent, the mechanism that kills them is
  the first real exclusion mechanism in the sector beyond R10-06's one-drop
  theorem, and is a candidate to generalise to `Cbar` of mixed parity.

**No claim is made here in either direction.** In particular this lane does NOT
assert that the `m0=0` fibre is nonempty. The point of Theorem 7.1 is that the
hard part of the system (the divisibility) evaporates in this sub-case, so the
sub-case is decidable by elementary means and should be decided first.

## First gap

Emptiness of (1)-(3), equivalently of (10)-(11) with the leading marks (23),
for every `d>=5` (in fact `d>=7`, since `d=5,6` are decided elsewhere in the
repository modulo pending certification). The decidable sub-case of section 7
is untouched. This file
only reformulates; it excludes nothing. The concrete new handles are (12) and the kappa form (22). In particular it does NOT settle any of the strata that R10-06 leaves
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
parameter count `4d-5` versus `4d-2`; and verifies Theorem 4.1, including
`U | T^2-z^2  <=>  U | (1+G)^2-z^2` and the Bezout identity (12) on explicit
data; and verifies Theorem 5.1's identities (17)-(21).
