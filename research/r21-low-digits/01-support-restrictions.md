# Literal RNS support on the low digits, and the target-shear gauge

17 September 2026. AUTHOR-PROOF; independent review pending. Checker:
`check_low_digits.py`. OPEN for JC2.

## 1. The literal restrictions being imposed

`H=x^u y^v`, `u,v>0`, `u!=v`, `1<r<s` coprime. `P=H^r+U`, `Q=beta H^s+V`,
`U` confined to the closed rectangle `[0,ru]x[0,rv]` minus its northeast
corner `(ru,rv)`, `V` to `[0,su]x[0,sv]` minus `(su,sv)`
(`docs/route-ledger.md`, `research/r17/constructive-counterexample/01-rns-construction.md`
section 1). `kappa` enters the whole system in exactly one place
(`docs/critical-review-20260917.md` section 2): the canonical frame makes
this literal — `C_0=kappa`, `C_k=0` for every `k>0`, `kappa` appears in no
other digit. The approximate-root shear is `x=X+Y,y=Y`, `n=u+v`; support is
pulled back through this shear, never replaced by a new rectangle in `X,Y`
(`00-current-main-and-gap.md` point 1).

## 2. Shear invariance is exact, but it is not enough

Because `x=X+Y,y=Y` has determinant one, `deg_X` of any transported native
monomial `x^a y^b = (X+Y)^a Y^b` equals `a` EXACTLY — not just an upper
bound. So `deg_X(P_sheared)=deg_x(P_native)<=ru` and
`deg_X(Q_sheared)<=su` exactly (checker `rns_support_probe`, "shear
invariance" check). This looked, at first, like the mechanism that would
push the literal 2D rectangle past the total-degree bound already available
generically (`03-top-channel-classification.md` section 2's method,
extended symmetrically from `S` to `R`): `deg_total a_i<=(r-i)n-1`.

**This does not survive.** A first witness at `(u,v,r)=(1,2,2)`
(`n=3`) gives `deg_X(a_0)<=ru=2`, strictly sharper than the total-degree
bound `2n-1=5`. A second witness at `(u,v,r)=(1,3,2)` (`n=4`) FALSIFIES this
as a general claim: `deg_X(a_0)=4 > ru=2` there (checker
`support_beyond_total_degree`, both witnesses PASS as *reported* facts —
the first is confirmed narrow, the second is confirmed to break it). The
mechanism is genuine and instructive: `D=delta_r(P)` is not itself confined
to `deg_X<=u` — the approximate-root recursion (Newton correction,
`03-top-channel-classification.md` section 2's own triangular bound
`deg_X(D`'s `Y^{n-j}` coefficient`)<=j`) can and does push `deg_X(D)`
strictly above `u` once `v` is large enough relative to `u` (checker:
`deg_X(D)=2` at `(u,v,r)=(1,3,2)`, exceeding `u=1`), and this excess
survives into `a_0=P-D^r` without cancellation. **This is exactly the kind
of naive small-case reading the carry falsifier exists to catch**, and it
is reported here as caught, not asserted.

## 3. The honest answer to "first nontrivial restriction"

Within what is established here, **the literal 2D rectangle shape (the
individual values of `u,v`, `u!=v`, the specific corner beyond forcing
`a_{r-1}=0`) does not impose anything on the low digits sharper than the
total-degree consequence already available by the note-03 method,
extended symmetrically from `S` to `R`:**

    deg_total a_i <= (r-i)n-1,  i=0,...,r-2,
    deg_total e_j <= (s-j)n-1,  j=0,...,r  (only the bottom r+1 digits of
                                            Q's own expansion ever matter
                                            to the low channel, section 1
                                            of 00-low-digits.md).

No sharper bidegree box was found, and the one candidate sharper bound
tried was actively falsified, not merely unproven. Per the task's own
discipline clause: **this is the negative finding to report plainly.** The
one place the rectangle's literal shape does bite at the low end is
structural, not metric: `a_{r-1}=0` (used throughout section 1 of
`00-low-digits.md`) and the fact that `beta` and `e_{>r}` are excluded from
every low digit are consequences of the corner exclusion and the
approximate-root definition, already used, not a new metric restriction.

## 4. Resonant target shear, quotiented, and its low-digit price

`Q -> Q+c*P^k` preserves `J(P,Q)` exactly (`jac(P,P^k)=0` for all `k`,
verified directly) and preserves RNS support (`P^k`'s leading term
`H^{rk}` never collides with `Q`'s reserved corner `H^s` unless `rk=s`,
excluded by `k<s/r`). When `s-1=rk` (resonant), this is exactly the shear
that shifts `e_{s-1} -> e_{s-1}+c`
(`terminal-status.md`, INDEPENDENT-PASS, resonant high-channel gauge).

**New here:** its effect on the LOW digits (`j<r`) is

    e_j -> e_j + c * digit_j(R^k),   j=0,...,r-1,

where `digit_j(R^k)` is `R^k`'s own D-adic digit at `j` (checker
`resonant_shear_low_digits`, verified for `k=1,2`: `D^{rt}*(\text{stuff})`
factors, `t<k`, always land at digit index `>=r`, never below, so only the
pure `R^k` term — `t=k` in the binomial expansion of `(D^r+R)^k` — can
reach the low range). This is NOT the free/independent direction it might
look like: `digit_j(R^k)` is a fixed function of `R` (hence of `P`) alone.
For `k=1`, `digit_j(R)=a_j` (`j<=r-2`) and `digit_{r-1}(R)=0` — the low
digits shift by exactly `c*a_j`, and the top-of-range digit `e_{r-1}` is
untouched. **This does not generalize to `k>=2`**: at `(r,k)=(2,2)`,
`digit_1(R^2)=a_{0,Y}^2` is generically nonzero (checker), so the resonant
shear DOES move the digit at the top of the low range once `k>=2`.

"Quotient by it" means: fix `c=-e_{s-1}` to gauge away the top boundary
scalar, and SUBSTITUTE `e_j -> e_j - e_{s-1}*digit_j(R^k)` throughout the
low equations of `00-low-digits.md` section 1 before reading them. This is
a genuine, computable, forced substitution — not a vanishing of a whole
direction of freedom, and not free of coupling the low system back to `R`.

## 5. Nonresonant case: no legal shear of this family exists

If `s` is not `≡1 (mod r)` (nonresonant), **no** `F(P)=sum_m c_m P^m`
respecting RNS support (i.e. `deg_total F(P)<=deg_total Q=sn`, else it
would overwrite `Q`'s own reserved corner) can touch `e_{s-1}` at all — not
merely "none was found." Proof: RNS support forces `m<=Mmax=floor(s/r)`,
and `P^m`'s D-adic digit support is exactly `[0,rm]` (its own defining
degree bound). In the nonresonant case `s mod r>=2` (since `s≡1 mod r` is
exactly resonance and `s mod r=0` is excluded by `gcd(r,s)=1,r>1`), so
`r*Mmax=s-(s mod r)<=s-2<s-1`: the ENTIRE digit support of every
legally-addable power misses index `s-1`. Verified for `(r,s)=(3,5)`
(`s-1=4`, `4 mod 3 !=0`): checker `nonresonant_exclusion` confirms
`Mmax=1`, `r*Mmax=3<=s-2=3`, and every `P^m`, `m=0,1`, has digit support
top exactly `rm`, missing `4`.

This is a genuine exclusion, correctly scoped: it rules out only the
established legal-move family `Q->Q+F(P)` (the one this repository already
uses for the resonant gauge). It is not a claim that no polynomial change
of variables whatsoever could reach `e_{s-1}` — an unrestricted Tschirnhausen
move is explicitly not treated as a legal RNS descent here (task
discipline), and none is invoked.
