# The two claims, stated exactly, and the basis check

17 September 2026. Read-only audit of two packets already on main:
`research/r20/approxroot-faber-terminal/{00,01,02,03}*.md` (source (a)) and
`research/r20-compositeness/00-top-equation.md` plus
`research/r20-compositeness/{01-classification,02-verdict}.md` (source (b)).
No files outside `research/r21-faber-tension/` are touched.

## Basis check first (task step 1)

Both packets use the SAME object: a monic-in-`y` polynomial `D` of `y`-degree
`n` (a's name) `= v` (b's name), with the canonical **digit** of an arbitrary
`F` defined by repeated Euclidean division of `F` by `D` in `y`:
`F = sum_l pi_l(F) D^l`, `deg_y pi_l(F) < n`, unique. a calls the map `pi_l`;
b calls `digit_k(.)`/`carry_D(.)` for the same operation (`carry_D(F)` =
`pi_1` of `F` in a's notation, i.e. the quotient of one division step). There
is **no Faber-vs-D-adic mismatch on this specific question**: (a)'s Note 02
*also* re-derives the D-adic top-channel formula from an independent Faber
calculation and gets the byte-identical equation (a's eq. 6) that b derives
by raw carry-tracking (b's `00-top-equation.md` section 3) — so "Faber" here
is not a competing basis, it is (a)'s *method of proof* for a statement about
the *same* D-adic digit b computes directly.

`v = deg_y D = n` literally: confirmed by (a)'s own note 01 ("`n=deg_Y D`")
and (b)'s `01-classification.md` ("`D is monic of y-degree v`... `in the
ambient setup`"), and by both packets using the identical witness
`D = y^2+x` (a calls the sheared coordinates `X,Y`; for this specific `D` no
shear changes anything, since `D` is already monic without one). (a)'s note
00 flags a real native-RNS-vs-monic-frame shear (`n=u+v_native`) for the
*support-parameterization* question elsewhere in the programme, but that
shear is common to both packets' shared "genuine monic frame of note 01" and
does not create a mismatch **between (a) and (b)**, only a possible caveat
for both together against the raw RNS rectangle (out of scope here).

**Conclusion of step 1: same basis, same digit, no mismatch to exploit.**
The tension, if real, is about content, not notation.

## Claim (a) — R20_FABER_SCALARITY

Source: `research/r20/approxroot-faber-terminal/02-faber-equivalence.md`
section 2 and 5 (built on note 01's frame).

Hypotheses: `B=C[X]`, `D in B[Y]` monic, `deg_Y D=n>=2`; `P=D^r+R`, `r>=2`,
`deg_Y R<(r-1)n` (R = 0 is not excluded); `N=rn`; `Theta_m=(P^{m/N})_+` for
`0<=m<=N`, the Faber/approximate-root **positive parts of `P` itself** (not
of `D`), each monic of degree `m`.

**Exact statement, two parts:**
1. (Necessity, section 2) If `Q` is any polynomial with `J(P,Q)=kappa`, a
   constant, then in the unique expansion `Q=sum_m q_m(X) Theta_m`, every
   `q_m` is a complex scalar (`q_m'(X)=0` for all `m`, including `m=0`).
2. (Sufficiency, section 5) Conversely, for **arbitrary** complex scalars
   `c_m` (no constraint on `J(P,Q)` being constant, or even on the low
   channels), `Q=sum c_m Theta_m` gives `deg_Y J(P,Q)<=N-2=rn-2` — hence
   every canonical D-adic digit `C_l` of `J(P,Q)` with `l>=r` is
   automatically `0`, for **every** admissible monic `D` of degree `n`
   (in particular whichever `D` is `P`'s own `r`-th approximate root).

Consequence drawn on main: "high-channel algebra cannot force anything, so
that whole direction is retired" (task framing).

## Claim (b) — R20_CARRY_SAFE_CHANNEL

Source: `research/r20-compositeness/00-top-equation.md`.

Hypotheses: same monic frame; `P=D^r+R`, `R=sum_{j=0}^{r-2}A_jD^j`
(`deg_y A_j<v`); `Q=beta D^s+S`, `S=sum_{i=0}^{s-1}E_iD^i` (`deg_y E_i<v`),
`s>r`.

**Exact statement:** the canonical digit at index `r+s-1` is
`TrueDigit_{r+s-1}(J(P,Q)) = r*carry_D(J(D,E_{s-1}))`, and since `J(P,Q)=kappa`
forces every digit above index 0 to vanish, this channel gives
`deg_y(J(D,E_{s-1})) < v`. **Proved uncontaminated** (no other algebraic
family also reaches index `r+s-1`) only for `r=2` (any `v`) or `v<=3` (any
`r`); general `r>=3,v>=4` is left **OPEN**, with the exact obstruction named:
the family `j*A_j*E_i*J(D,E_i)` (from b's own displayed product rule) has
generic degree `4v-4`, which can reach index `r+s-1` when `v>=4`.

b explicitly does **not** claim this condition decides anything about
`E_{s-1}` or compositeness of `D` (`02-verdict.md`, Task 3: "neither derived
equation constrains a constant `E_{s-1}` at all").

## Where the packets actually interact

(a)'s note 01, section 0, already read (b)'s `00-top-equation.md` before
publishing and asserts a bug in exactly the family that blocks b's general
case: b's displayed term `j A_j E_i J(D,E_i)` should be `j A_j J(D,E_i)`
(no extra `E_i` factor), lowering its generic degree from `4v-4` to `3v-3`.
This is the concrete, checkable claim resolved in `01-resolution.md` and
`check_tension.py`.
