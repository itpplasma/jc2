# R8-3 continuation: the next one-contact pole band has a cubic defect

**Status:** AUTHOR PROOF, not independently reviewed. Full R8-3 remains OPEN.

Work over characteristic zero in the FULL corrected normalized scalar GGV system with `m=c=0`, `b!=0`, `q` monic of degree `d>=4`, `q(0)=q'(0)=A(0)=0`, `A'(0)=b`, `[y^2]A=0`, `deg A=2d`. Put `k=ord_0(q)>=2`. Assume exactly one nonzero contact, of q-multiplicity one (`h=1`), and let `S` be the squarefree simple-A factor. This note treats the first band not covered by `r8-mixed-minimal-pole-mass-astra-20260916.md`:

    s=deg S=2k-2.

Both leading roots are retained. No reality assumption is made. Repeated regular/simple-A q-roots are retained.

```text
TERMINAL: exclude every full c=0,b!=0 mixed profile.
IMPORTED: reviewed reconstruction/contact formulas and the R6 full-residual
          divisibility/bound; the publication lane excludes h=1,s=2k-3.
NEW:      for h=1,s=2k-2 all residual multiplicity defect divides one
          explicit cubic; v<=3; v=3 is completely saturated by that cubic.
FIRST GAP: exclude the four v=0,1,2,3 polynomial-solution families.
CHECK: check_r8_mixed_next_pole_band_gpt_5_6_sol.py (16 exact identities).
```

The current `main` reread is `4a7add6104d021c2f2f3b0e903f66d15096b56c9`. Imported notation/results are those of `r6-mixed-moment-gpt-6-astra-pro-20260915.md`, `r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md`, and the reviewed C1/C2 reconstruction. In particular, after scaling the unique contact to `1`,

    H=y-1,
    q=y^k H S V,
    J=S V,
    P=H^2 S,
    T=N/P,

where `S` is monic squarefree, `S(0)S(1)V(0)V(1)!=0`, and `v=deg V`. The imported full-residual theorem gives

    G=W/S polynomial,
    y^(2k-2) J^2/(rad(J) S) | G,
    2d <= 6+u+2s+1,                         (1)

where `u=deg rad(J)` and

    W=2y(N'P-NP')+NP+2yN^2.                 (2)

These are necessary conditions from the WHOLE residual, not merely principal parts.

## 1. The numerator has exactly two terms

Here `deg P=s+2=2k` and the reviewed origin order is `ord_0 N=2k-2=s`, with nonzero first coefficient. Infinity gives `deg N=deg P-1=s+1` and leading coefficient `theta`, `3 theta^2=d`. Therefore

    N=y^s(gamma+theta y),                    (3)

with

    gamma != 0.

At each S-root the residue of T is one. Since S is squarefree,

    H^2 S' + L S=N,
    L=(theta-s)(y-1)+delta,                  (4)

where evaluating at the contact gives

    delta=(gamma+theta)/S(1) != 0,
    gamma+theta != 0.                        (5)

Thus, unlike the preceding `s=2k-3` band, there is one genuine additional numerator parameter `gamma`; it is not discarded.

Put `z=y-1` and `S(1+z)=sum a_n z^n`. Coefficient comparison in (4) gives the finite recurrence

    delta a_n+(theta-s+n-1)a_(n-1)
      = gamma binom(s,n)+theta binom(s+1,n), (6)

with `a_(-1)=0`. Hence every coefficient of S lies in `Q(theta,gamma,delta)`. This is coefficient-field descent only; it does not make that field real under the negative theta embedding.

## 2. Exact cubic factor of the full residual

**Theorem 1 (cubic defect factor).** Define

    K(y)=theta(2theta-1)y^3
       +(2delta theta+2gamma theta-3gamma-4k theta-2theta^2+2theta)y^2
       +(2delta gamma-4gamma k-2gamma theta+6gamma+4k theta-theta)y
       +gamma(4k-3).                         (7)

Then the DEFINITION (2), together with (3)-(4), gives the exact identity

    W=y^s S K,
    G=y^s K.                                 (8)

In particular

    K(0)=gamma(4k-3) != 0,
    K(1)=2delta(gamma+theta) != 0,
    lc(K)=theta(2theta-1) != 0.               (9)

So K is an honest cubic and none of its zeros is the origin or the contact.

**Proof.** From (4),

    P'=N+(2H-L)S.

Insert this in (2). The `-2yN^2` term from `2y(N'P-NP')` cancels the final `+2yN^2`, leaving

    W=S[2yN'H^2-2yN(2H-L)+NH^2].

Write `N=y^s M`, `M=gamma+theta y`. Factoring `y^s S` gives

    K=M[(2s+1)H^2-4yH+2yL]+2y theta H^2.

Expansion with `s=2k-2` is exactly (7). Equations (9) follow by direct evaluation. `theta!=0` and `1-2theta!=0` are the reviewed infinity units. QED.

Combining (1) and (8) yields the global divisibility

    D_J := J^2/(rad(J) S) | K.               (10)

Thus every excess q-multiplicity away from the contact is supported on at most three zeros of one explicit cubic. Rootwise, if `f=ord_alpha J` and `epsilon=1` when `S(alpha)=0` and zero otherwise, then

    ord_alpha D_J=2f-1-epsilon.              (11)

No coprimality between S and V has been assumed.

## 3. Four exhaustive degree families and their multiplicity catalogue

Since

    d=k+1+s+v=3k-1+v,

(1) gives

    u >= s+2v-3.                             (12)

But `u<=s+v`, hence

    0<=v<=3.                                 (13)

Also `deg D_J=s+2v-u<=3`, in agreement with (10). More precisely:

* `v=0`: `J=S` is squarefree and `D_J=1`.
* `v=1`: either the V-root is new and `D_J=V`, or it is an S-root and `D_J=V^2`; both divide K.
* `v=2`: (12) forces `u>=s+1`. If `u=s+2`, J is squarefree and `D_J=V`. If `u=s+1`, the entire defect has degree three: either a double new V-root gives a cubic power, or one V-root repeats an S-root and the other is new, giving the corresponding quadratic-times-linear divisor. The cases with both V-roots absorbed by S are impossible by (12).
* `v=3`: (12) and `u<=s+3` force `u=s+3`. Hence J is squarefree, S and V are coprime, and `D_J=V`. Since both V and K have degree three and V is monic,

      V=K/[theta(2theta-1)].                 (14)

This is a complete multiplicity catalogue; it does not assume generic roots.

The four leading-root equations are

    theta^2=k+(v-1)/3.                       (15)

## 4. The retained contact jet and saturation of v=3

Let

    f=S'(1)/S(1),   g=V'(1)/V(1).

From (3),

    N'(1)/N(1)=s+theta/(gamma+theta).

Differentiating (4) at `y=1` gives

    f=s+theta/(gamma+theta)-(theta-s)/delta. (16)

The reviewed complete contact principal part is

    t2=delta,
    t1=delta(N'/N-f)=-delta q''(1)/q'(1)-2,
    q''(1)/q'(1)=2(k+f+g).

Substitution of (16) gives the exact undivided contact equation

    2delta(3k-2+theta/(gamma+theta)+g)=theta-2k. (17)

For `v=3`, (14) gives `g=K'(1)/K(1)`. Substitution into (17) simplifies to

    delta=(gamma+theta)(2k-theta)
          /[2(gamma(3k-1)+theta(3k+1))].     (18)

The denominator in (18) cannot vanish: the undivided linear equation would then force `(gamma+theta)(2k-theta)=0`; the first factor is a unit by (5), while `theta=2k` contradicts `theta^2=k+2/3` for `k>=2`. Thus (18) loses no stratum.

Equations (4), (6), (14), (15), and (18) are now a finite exact presentation of the top `v=3` family with only the scalar parameters `gamma,delta` over `Q(theta)`. What is NOT yet proved is that its polynomial-consistency equation `a_s=1` has no admissible root, nor that the lower `v` families are empty.

## 5. Scope and next attack

This reduction genuinely uses the complete residual through imported divisibility (1); the CRT polynomiality controls do not satisfy it and therefore do not falsify the theorem. The negative-conjugate argument of the preceding band cannot simply be copied: `s=2k-2` is even and `gamma` is an additional coefficient, so a negative-theta embedding need not make the coefficient field real.

The next exact target is now finite and explicit: eliminate the polynomial-consistency condition from recurrence (6) against (17) plus the divisor catalogue (10)-(14), first for `v=3` and then `v=2,1,0`. A finite-degree scan is evidence only and will not be used as the all-k proof.

Checker commit predecessor: `7cd070e7f7d1e6ebae7240b04ab82e2875d204b5`; local replay: `16 PASS, 0 FAIL`.
