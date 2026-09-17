> **BUG FOUND AND CORRECTED, 18 September.** The family written here as
> `j A_j E_i J(D,E_i)` carries an extraneous `E_i`; the correct bracket is
> `j A_j J(D,E_i)`. Confirmed by direct symbolic Leibniz expansion in
> `research/r21-faber-tension/`. With the correction the `r=2 / v<=3`
> restriction below is unnecessary and the formula holds for all `r,s,n` - but
> the resulting condition is automatically implied for any Keller mate, so it
> filters nothing. See `R21_FABER_SUBSUMES_CARRY`.

# The true top D-adic channel

Status: **AUTHOR-PROOF, restricted scope** (proved for `r=2` at any `v`, or
`v<=3` at any `r`; general `r>=3,v>=4` is **OPEN**, gap named in section 4).
Supersedes the retracted claim in `research/literature/04-top-dadic-coefficient.md`
section 1. Checked in `check_compositeness.py`.

## 0. What was wrong

The retracted claim compared TOTAL DEGREES of unreduced terms and concluded
"`D^(r+s-2)` dominates, so the top equation is `J(D,E_{s-1})=0`." This
conflates the *unreduced* coefficient of `D^(r+s-2)` (a raw algebraic
grouping) with the *canonical digit* at that index in the actual base-`D`
expansion of `J(P,Q)` (unique representation with every digit of `y`-degree
`< v`). These differ whenever a raw coefficient itself has `y`-degree `>= v`:
its excess carries into the *next* digit up, exactly like carrying in
long division. The falsifier (`D=y^2+x`, `r=2`, `s=3`, `R=xy`, `E_2=-3y`)
shows the carry from a lower raw term exactly cancels the naive top term at
`D^(r+s-2)`; verified independently below, matching the coordinator's report.

## 1. The unreduced expansion (still correct, reclassified)

Write `R = sum_{j=0}^{r-2} A_j D^j` and `S := Q - beta D^s = sum_{i=0}^{s-1}
E_i D^i`, both canonical digit expansions (`deg_y A_j, deg_y E_i < v`; this is
AM73-GADIC applied twice, to `R` and to `S`, with the same generator `D`; `R`'s
top digit index is forced to `<= r-2` because `deg_y R < v(r-1)` — a direct
consequence of the approximate-root defining property, AM73-APPROXROOT-DEF).
Leibniz's rule for `J` gives, as a pure polynomial identity (no digit
reduction yet, verified symbolically in the checker for several `(r,s)`):

    J(P,Q) = r * sum_{i=0}^{s-1} D^(r+i-1) J(D,E_i)
           + sum_{j=0}^{r-2} sum_{i=0}^{s} [
               D^(i+j-1) * ( j A_j E_i J(D,E_i) + i E_i J(A_j,D) )
               + D^(i+j) J(A_j,E_i)
             ]

(the `i=s` slot has `E_s=beta` constant, so `J(D,E_s)=J(A_j,E_s)=0`
identically; only `i E_i J(A_j,D)|_{i=s} = s*beta*J(A_j,D)` survives from it).
**Lemma (unchanged, still true):** the raw index `r+s-2` has a UNIQUE nonzero
contributor: `r*i=s-1` in the first sum. Proof: the `"i+j-1"` family needs
`i+j=r+s-1`, impossible since `i<=s, j<=r-2` gives `i+j<=r+s-2`; the `"i+j"`
family needs `i+j=r+s-2`, forcing the single pair `(i,j)=(s,r-2)`, whose value
is `J(A_{r-2}, E_s) = J(A_{r-2},beta) = 0`. So `RawCoeff_{r+s-2} = r*J(D,E_{s-1})`
and nothing else. This survives the correction; it is a fact about the
*unreduced* sum, not yet the canonical digit.

## 2. The carry mechanism

Each `RawCoeff_k` is a genuine polynomial, generally with `y`-degree `>= v`.
Divide it once in `y` by `D`: `RawCoeff_k = digit_k + D * carry_k` with
`deg_y digit_k < v`. Since `D^k * RawCoeff_k = D^k * digit_k + D^(k+1) *
carry_k`, the canonical digit at index `k` picks up `digit_k` from its own
label and `carry_{k-1}` from the term one level down:

    TrueDigit_k = digit(RawCoeff_k) + carry(RawCoeff_{k-1}).

Verified exactly against the falsifier (`D=y^2+x,r=2,s=3`): hand-expanding
`RawCoeff_3=-6` (already a digit, no carry down), `RawCoeff_2 = 6y^2-3x-3y =
6D+(-9x-3y)` (carries `6` up into channel 3, exactly cancelling `-6`),
`RawCoeff_1=-12y^3+6xy=-12yD+18xy` (carries `-12y` into channel 2). Summing:
`TrueDigit_3=-6+6=0`, `TrueDigit_2=(-9x-3y)+(-12y)=-9x-15y`,
`TrueDigit_1=18xy`, `TrueDigit_0=0` — matches sympy's independent direct
base-`D` division of `J(P,Q)` exactly (`check_compositeness.py`,
`check_falsifier_digits`).

## 3. The clean equation, one level above the naive guess

`RawCoeff_{r+s-2}` is contaminated (section 1's "i+j" family reaches it with
value 0, but `carry(RawCoeff_{r+s-3})` reaches it too and is a genuine mix of
many terms — this is exactly where the falsifier's cancellation happens).
**Channel `r+s-1` is different: nothing in the unreduced sum has raw index
`r+s-1`** (max raw index is `r+s-2`), so its digit can ONLY come from
`carry(RawCoeff_{r+s-2}) = carry(r*J(D,E_{s-1}))`, provided no lower raw term's
own carry reaches that far. Bounding generic `y`-degrees of every family
(`J(D,E_i)<=2v-2`; `A_j E_i J(D,E_i) <=4v-4`, only present when `j>=1`, i.e.
`r>=3`; `E_i J(A_j,D)<=3v-3`; `J(A_j,E_i)<=2v-2`) and their carry-reach shows:
the `j A_j E_i J(D,E_i)` family (the only one needing `r>=3` to exist at all)
reaches at most `(r+s-4)+floor(4-4/v)`, which equals `r+s-1` only when
`v>=4`; every other family stays `<= r+s-2`. **So for `r=2` (any `v`) or
`v<=3` (any `r`), channel `r+s-1` is uncontaminated:**

    TrueDigit_{r+s-1}(J(P,Q)) = r * carry_D( J(D,E_{s-1}) )

where `carry_D(F)` is the quotient of `F` divided by `D` in `y`. Verified on
two independent worked examples: `(r,s,v)=(2,3,2)` with `J(D,E_2)=-3` already
a digit (`carry=0`, predicts and matches `TrueDigit_4=0`, absent); and
`D=y^2+xy`, `E_2=xy+5` giving `J(D,E_2)=-2y^2 = -2*D+2xy` (`carry=-2`),
predicting `TrueDigit_4 = 2*(-2) = -4`, which matches the independently
computed digit exactly (`check_compositeness.py`,
`check_clean_channel_prediction`). A third example at `(r,s,v)=(3,4,2)`
confirms channel `r+s-1=6` is correctly absent (predicted `0` since
`J(D,E_3)=-3` is already a digit there too), while the lower channel
`r+s-2=5` is genuinely contaminated to `0` by a different mechanism — direct
confirmation that `r+s-2` is not safe but `r+s-1` is, in this regime.

**Since `J(P,Q)=kappa` is an actual nonzero constant, every digit above index
0 vanishes, in particular `TrueDigit_{r+s-1}=0`. In the regime `r=2` or
`v<=3`, this forces:**

    deg_y( J(D, E_{s-1}) ) < v.

This is the TRUE, carry-safe top equation this session can certify. It is
**strictly weaker** than the retracted "`J(D,E_{s-1})=0`": it bounds the
Jacobian's degree, it does not force it to vanish.

## 4. First open gap

For `r>=3` and `v>=4`, the `j A_j E_i J(D,E_i)` family's generic degree bound
allows it to reach channel `r+s-1` too (worked example at `(r,s,v)=(3,4,2)`
shows a *different*, already-covered channel — `r+s-2` — being contaminated,
not `r+s-1`; no example with `v>=4` was constructed here). **The first
unsupported step: whether this family's contamination of channel `r+s-1`
is actually realized for some genuine `(D,A_j,E_i)` data with `v>=4,r>=3`, or
whether it is a loose bound that never bites, has not been determined.**
Until it is, `deg_y(J(D,E_{s-1}))<v` is only established for `r=2` or `v<=3`.

**Discipline check (mandatory control):** the argument used `r>=2` essentially
twice — `R != 0` is forced only for `r>=2` (task 4.1 of the critical review:
`P` is never an exact power, so `R=P-D^r=0` would need `P=D^r`, excluded); and
`r=1` collapses `A_j`'s index range to empty *for the trivial reason* that
`D=P` exactly (not because of any nontrivial cancellation), which is a
different, vacuous mechanism from the `j=0`-forced vanishing of the
`r=2`-clean case. Both are checked explicitly in `check_compositeness.py`.

## 5. Relation to task 2-4 below

Tasks 2-4 as posed assume the top equation is the exact centralizer condition
`J(D,E_{s-1})=0`. Section 3 shows the directly-derived condition is instead
`deg_y(J(D,E_{s-1}))<v`, which is **not** shown here to imply
`J(D,E_{s-1})=0`. Per the coordinator's instruction, this reduction is **not
assumed**. `01-classification.md` and `02-verdict.md` answer tasks 2 and 4 as
self-contained classical/algebraic facts (they are well-posed regardless), but
their bearing on the actual top equation of section 3 is now open, not
established, and is stated as such throughout.
