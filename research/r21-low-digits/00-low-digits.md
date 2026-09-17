# The low canonical D-adic digits C_0,...,C_{r-1}

17 September 2026. AUTHOR-PROOF; independent review pending. Checker:
`check_low_digits.py`, 86 checks, PASS, ~22s. OPEN for JC2.

## 0. Frame (inherited, not re-derived)

Exactly the monic frame of `research/r20/approxroot-faber-terminal/01-canonical-d-adic-jacobian.md`:
`B=C[X]`, `D in B[Y]` monic of degree `n>=2`, `1<r<s`,

    P = sum_{i=0}^r a_i D^i,  a_r=1, a_{r-1}=0,
    Q = sum_{j=0}^s e_j D^j,  e_s=beta != 0,
    deg_Y a_i, deg_Y e_j < n.

`pi_l` is the exact monic D-adic digit projector (repeated Euclidean
division in `Y`, `deg_Y < n`). The all-index canonical formula, already
INDEPENDENT-PASS on main (`terminal-status.md`, checkpoint 17):

    C_k = sum_{i,j} pi_{k-i-j} J(a_i,e_j) + sum_{i,j} pi_{k-i-j+1} B_ij,
    B_ij = j e_j J(a_i,D) + i a_i J(D,e_j).                          (2)

Every product is reduced mod `D` before its digit is read; this is what the
carry falsifier (`research/literature/check_dadic_carry.py`, reproduced
independently inside `check_low_digits.py::control_carry_falsifier`) exists
to police. `pi_l=0` for `l<0` throughout; no term is dropped by hand, the
sums in (2) truncate themselves.

## 1. The quarantine theorem

**Claim.** For `0<=k<=r-2`, `C_k` depends only on `a_0,...,a_{r-2}` (R's own
digits) and `e_0,...,e_{k+1}` (Q's bottom `k+2` digits) — never on `beta`,
never on any `e_j` with `j>k+1`. For `k=r-1` the same holds except one extra
source appears: the leading `a_r=1` crossed with the bottom digit `e_0`.

**Proof (index count, not an example).** In (2), a pair `(i,j)` reaches
digit `k` only if `k-i-j>=0` (first sum) or `k-i-j+1>=0` (second sum), i.e.
`i+j<=k+1`. Since `k<=r-1`, this forces `i+j<=r`.

- `i=r-1` contributes nothing: `a_{r-1}=0` identically.
- `i=r` (`a_r=1`) needs `j<=k+1-r`. For `k<=r-2` this is negative: no
  contribution. For `k=r-1` it forces `j=0` exactly, at digit-shift
  `l=k-i-j+1=0`: `B_{r,0}=0*e_0*J(1,D)+r*1*J(D,e_0)=r*J(D,e_0)` (using
  `J(1,D)=0`), contributing `r*pi_0(J(D,e_0))`.
- `i<=r-2` needs `j<=k+1-i<=k+1<=r-1<s`, so `j` never reaches `s`: `beta`
  never appears in any `C_k`, `k<=r-1`.

**Closed form**, matching `low_digit_formula()` in the checker and verified
against direct division of `J(P,Q)` by `D` in five `(n,r,s)` fixtures plus
the quarantine-index-independence probe at `(n,r,s)=(3,3,5)`:

    C_k = sum_{i=0}^{r-2} sum_{j=0}^{k+1-i} [ pi_{k-i-j} J(a_i,e_j)
                                              + pi_{k-i-j+1} B_ij ]
          + [ r*pi_0 J(D,e_0)  if k=r-1 else 0 ].

For `r=2` this collapses to two explicit equations (checker
`resonant_shear_low_digits`/fixture family confirms them symbolically):

    C_0 = pi_0 J(a_0,e_0) + pi_0(e_1 J(a_0,D))                    = kappa,
    C_1 = pi_1 J(a_0,e_0) + pi_0 J(a_0,e_1) + pi_1(e_1 J(a_0,D))
          + pi_0(2 e_2 J(a_0,D)) + pi_0(2 J(D,e_0))                = 0.

## 2. What this rules out structurally

The quarantine theorem means the low channel is **blind to `s` and to
`beta` beyond the bare fact `s>r`**: `C_0,...,C_{r-1}` are literally the
same polynomial expressions whatever `s` is (as long as `s>r`) and whatever
`beta!=0` is. All of `Q`'s "far" structure — `e_{r+1},...,e_{s-1},beta` —
is invisible to the low equations. Combined with `02-faber-equivalence.md`'s
result that `C_l=0` for `l>=r` scalarizes the FAR structure automatically,
this leaves the low digits as the entire surviving content of the D-adic
route: nothing above index `r-1` and nothing below index `0` remains to be
mined by further weight-homogeneous identities (forbidden by task
discipline point 5 in any case — see `02-verdict.md`).

## 3. Mandatory controls (all PASS in the checker)

- Identity map `P=x,Q=y`: `J(x,y)=1` under the same `jac()` helper used
  everywhere else, and under the independent sparse-convolution oracle.
- Shear invariance: `J` computed in native `(x,y)` equals `J` computed in
  sheared `(X,Y)=(x-y,y)` for a generic bivariate pair, confirmed directly
  (this underlies the entire frame and is not assumed).
- Carry falsifier `D=y^2+x,r=2,s=3,R=xy,E_2=-3y` reproduced inside this
  file's own digit machinery: `J(D,E_2)!=0` yet the true top digit is not
  `r*J(D,E_2)` — the naive unreduced reading is wrong, exactly as the
  falsifier says, and the reduced digits reassemble to `J(P,Q)` exactly.
- `r=1` degeneracy: confirmed vacuous (`R=0` identically, no `a_0` exists),
  so nothing above is a disguised `r=1` argument (task discipline).

See `01-support-restrictions.md` for the RNS support question and
`02-verdict.md` for the verdict.
