# R30 note 42 — independent Luna Max review

19 September 2026. **PASS — bounded `[2,1,1,1,1]` fiber/delta scope only;
no promotion beyond the retained hypotheses.**

## Frozen inputs

The candidate was authored against base commit
`a430c5a3eb74237fac244f3bab1fe3240f127324` and reviewed before the later
main-plan reconciliation. Candidate digests are:

```text
960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a  42-q3-two-one-one-one-one-fiber-delta-closure.md
df50b03c5723a3849a8bede9324798283537eba3892c6c936abb116da2782d75  check_q3_two-one-one-one-one_fiber_delta.py
```

The scope is literal packet-13 `q=3`, `ell=0`, `r=2`, opposite-face
partition `[2,1,1,1,1]`, pairwise-separated roots, nonzero `lambda`, affine
submersion/reduced fibers, finite contacts, and the fixed 24-unit polar
budget. This review is a frozen leaf review; inherited budget and
submersion premises remain dependencies for end-to-end promotion.

## Audit

Writing `A0=(u-a)^2 R(u)` gives

```text
A0'=(u-a)*(2*R+(u-a)*R'),
gcd(A0,A0')=u-a,
A0''(a)/2=R(a)!=0.
```

The four simple roots have nonzero `A0'`, and every other root of `A0'` has
`A0 != 0`; hence only the double-root graph can carry origin-side contact.
The fixed budget therefore forces `I_a=24`. The `B0` split is exhaustive:
`B0=0` gives `g3=lambda!=0` after the possible `g2` condition, while
`B0(a)!=0` gives `g1=3*B0(a)!=0`. The remaining nonzero cases are exactly a
simple or double zero at `a`.

The horizontal-component pivots are complete on those high-contact strata:
`[x^4]P_y(c_j)=A0'(c_j)`, `[x^3]P_y(a)=B0'(a)` for a simple `B0` zero,
and `[x]P_y(a)=D0'(a)=-b2` for a double zero. No illegal division by
`lambda`, root separation, `B0'(a)`, or `b2` is used. The monic packet bands
give exact bidegree `(4,6)` and exclude boundary-line components. The corner
has parameter-Morse forms `Y^2+X^12` for `K!=0` and
`Y^2+lambda*X^13` for `K=0`; both have delta `6` and at most two branches.
Thus the normalization sequence leaves away-corner capacity

```text
15 + 2 - 1 - 6 = 10.
```

The contact-24 branch has parameter-Morse form
`Y^2+s^24*unit=0`, hence delta `floor(24/2)=12`, contradicting the capacity.

## Verdict and nonclaims

**PASS**, with no mathematical repair required. The checker is a bounded
symbolic/arithmetic oracle for the displayed packet. Minor hardening ideas
(explicit guard assertions for the retained nonzero factors and a direct
zero-contact assertion) are nonessential and were not applied, so the frozen
candidate hashes remain the reviewed inputs. This does not certify the
unreviewed budget/submersion base, other q=3 profiles, other passports, or
unrestricted JC2.
