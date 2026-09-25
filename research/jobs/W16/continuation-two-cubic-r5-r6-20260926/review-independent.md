# Independent review: two-cubic R5 threshold and R6 boundary

**Disposition: PASS WITH SCOPE.** Reviewed the fixed coefficient carrier at base
`740781e372c26e529bc2d2b5d2f4901af1741228`, with `h=2,k=5`, even
`d=2n>=4`, and marked roots `a!=b`. No chart or source admission is tested.

## Freeze and exact check

Every input digest in `freeze.json` matches the named file at the frozen base;
the result, verifier, and candidate patch digests match the packet. The declared
worktree patch digest agrees with `candidate.patch`. Ran
`timeout 120 python3 research/jobs/W16/continuation-two-cubic-r5-r6-20260926/verify_r5_r6.py`;
it passes the exact SymPy checks for R5 and R6.

## Arbitrary-array R5 bound

At a marked root, put `nu=ord(A1)`, so `ord(A0)=6n`, `ord(B0)=15n`,
`ord(x1)=nu-6n`, and `ord(xi)>=-6n` for every polynomial `Ai`, `i>=2`.
In the weighted degree-five coefficient, the pure `x1^5` term has nonzero
coefficient `3/256` and, after multiplication by `B0`, order `5nu-15n`.
The other partitions and lower bounds for their order gaps above that term are

| monomial | gap lower bound |
|---|---:|
| `x1^3*x2` | `6n-2nu` |
| `x1*x2^2` | `12n-4nu` |
| `x1^2*x3` | `12n-3nu` |
| `x2*x3` | `18n-5nu` |
| `x1*x4` | `18n-4nu` |
| `x5` | `24n-5nu` |

For `nu<3n` all gaps are strictly positive, while the pure term has negative
order. It cannot cancel, so R5 is non-polynomial. This establishes
`ord_r(A1)>=3n` at each root for arbitrary polynomial array entries; it does
not rely on membership or a choice of `A2`. At equality the pure term has
order zero and all six gaps are nonnegative, so this R5 argument imposes no
additional boundary condition.

## R6 at equality

If `nu=3n`, `x1` has order `-3n` and `y=x2/x1^2=A0*A2/A1^2` is regular.
Among the weighted degree-six monomials, exactly
`x1^6,x1^4*x2,x1^2*x2^2,x2^3` can have order below `-15n`; they sum to
`x1^6 * (5/1024)*(4y-1)^3`. Every other monomial, including those involving
arbitrary `x3,...,x6`, has order at least `-15n` before multiplication by
`B0`. Since `ord(B0*x1^6)=-3n`, regularity of R6 is equivalent to
`ord_r((4y-1)^3)>=3n`, or `y=1/4 mod (s-r)^n`. Since `ord_r(A1^2)=6n`, the identity
`A0*A2-A1^2/4=A1^2*(y-1/4)` gives the equivalent condition
`ord_r(A0*A2-A1^2/4)>=7n`. The same congruence applies independently at `a`
and `b`.

## Compatibility with both top membership caps

Writing the exact cap polynomials as in the packet, the P cap cancels their
terms of degrees `3p` and `3p-1` by fixing the coefficients of `A2` at degrees
`3p-4` and `3p-5`, respectively. The remaining polynomial is an arbitrary
`C` of degree at most `3p-6=12n-6`. In the Q cap, the formulas for `B1,B2`
make the degrees `3q` and `3q-1` cancel using precisely those two fixed
coefficients of `A2` (and the top coefficients of `A1,A0`); lower terms of `C`
enter `B2` only from degree at most `3q-6`. Thus neither cap restricts `C`.
These cancellations agree with the coefficient formulas recorded in the
packet and the exact cap identities in the prior membership control.

The two-root condition prescribes `n` Taylor coefficients of `A2` at each
root. The map from polynomials `C`, `deg C<=12n-6`, to these `2n` jets is
surjective: its degree bound is at least `2n-1`, the interpolation threshold
for two distinct points with multiplicity `n`. Adding the fixed top part of
`A2` merely shifts the prescribed jets. Hence a polynomial `A2` meets both
root conditions while retaining both caps.

## Hostile control and limits

The earlier single-family R5 result concerns only `nu=ceil(9n/4)<3n`; its
R5 failure is a special case of the strict-unique-term argument above. It
explicitly leaves other orders open, so it cannot by itself establish the
universal threshold. The separate `A2=0` hostile top-membership control
correctly rules out that one choice; the interpolation construction here uses
free nonzero `A2` and does not conflict with that result.

No first gap found within the stated carrier and claims. This review does not
classify R6 for `nu>3n`, impose J2 or later rows, construct a full array, or
infer chart/source admission, W16, or JC2.
