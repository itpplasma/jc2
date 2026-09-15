# R8 Fitting / CI bridge: uniform exclusion of the `s_1=0` `d=3h+1` boundary

**AUTHOR PROOF**, unreviewed. This closes one entire zero stratum of the
scalar system in `r8-d3h1-half-mode-scalar-compression-gpt-5-6-sol-20260916.md`.
It does not close the `s_1!=0` sector or full B16.

Branch: `worker/r8-resj-ten-generator-fitting-support-gpt-5-6-sol-20260916`.
Inputs: the half-mode scalar compression at `f3cc25241bd292fd5263bfcb02a6d656afedfe37`
and the positive diagonal inverse theorem in
`r8-ci-cubic-resolvent-gpt-6-astra-pro-20260916.md`, Theorem 2.

    TERMINAL CLAIM: eliminate every nonzero low-coordinate support.
    NEW CLAIM: in the unresolved boundary d=3h+1, h>=3, the complete
      compressed section system has no point with u!=0 and s1=0.
    FIRST GAP: s1!=0, equivalently the common-root problem p_h=p_(h+2)=0.
    FALSIFIER: a zero even inverse coefficient, failure of parity, or
      vanishing of the explicit h=3 compatibility element at either root.
    FORBIDDEN: assume the scalar slope real; omit the h=3 last-row correction;
      infer the s1!=0 sector from this zero-stratum theorem.
    CHECK: check_r8_d3h1_zero_slope.py; symbolic parity identities and exact
      Q(theta), theta^2=10/3 base certificate. Finite h tests are regressions.

Use the notation of the half-mode note. Thus

    d=3h+1, r=2h, h>=3,
    S(z)=sum s_j z^j,
    F=S M(S^2), M(z^n)=mu_n z^n,                           (1)

with

    s_0=1, s_h=0, s_(h+1)=source mode,
    s_j=0 for h+2<=j<=2h,                                 (2)

and the actual equations

    F_n=0 (3<=n<=2h-1),
    F_2+kappa*s_(h+1)^2=0,
    F_(2h)+omega=0.                                      (3)

Here kappa and omega are nonzero scalar field elements. At both real leading
roots all multipliers needed below satisfy

    mu_0>0, mu_n>mu_0 for n>0.                            (4)

Indeed `mu_n=(A+n)/(B-n)` with
`B=8h+4-6theta`, `theta^2=h+1/3`; for 0<=n<=2h the denominators are positive,
and

    mu_n-mu_0=n(P+g)/((B-n)B)>0.

No free residual coordinate is asserted positive in (4).

## 1. Parity and decimation

**Lemma 1.** Suppose s1=0. Until an externally prescribed odd mode is met,
every odd s_j forced by the equations F_j=0 is zero. If all odd s_j through
2m+1 vanish, write

    T(y)=sum_j s_(2j)y^j,
    M_ev(y^j)=mu_(2j)y^j.                                 (5)

Then the even part of (1) is exactly

    T M_ev(T^2).                                          (6)

Proof. If lower odd coefficients vanish, the coefficient F_(2j+1) is
`(mu_0+2mu_(2j+1))*s_(2j+1)`: every other monomial contributing to odd
degree contains a lower odd coefficient. The scalar multiplier is nonzero,
so the next odd coefficient vanishes. When all odd coefficients vanish,
substitution z^2=y gives (6) coefficientwise. QED.

The positive-inverse theorem remains valid after arbitrary nonzero complex
rescaling of y. More explicitly, if

    T M_ev(T^2)=mu_0+delta*y mod y^(N+1), delta!=0,        (7)

choose rho=-1/delta and put `Ttilde(y)=T(rho*y)`. The diagonal operator
commutes with variable scaling, so

    Ttilde M_ev(Ttilde^2)=mu_0-y.

The cited theorem applies because (4) holds on the even subsequence; hence
EVERY nonconstant coefficient of Ttilde through N is nonzero. Therefore
every corresponding coefficient of T is nonzero. This avoids any assumption
that delta, the source coordinate, or the solution coordinates are real.

## 2. Even h

**Theorem 2.** If h is even, the system (2)-(3) has no solution with s1=0.

Proof. Write h=2m. The source mode h+1 is odd and occurs after the marked
coefficient s_h. Up through degree h, Lemma 1 gives an even series T. If
F2=0, then s2=0; equation (3) then gives s_(h+1)=0. Triangular recursion
forces all s_j through h+1 to vanish, while the final equation is
`omega=0`, impossible. Hence F2!=0.

The equations F_4=...=F_h=0 say that (7) holds through degree m with
`delta=F2`. The positive-inverse theorem after rescaling says its m-th
coefficient is nonzero. That coefficient is s_(2m)=s_h, contradicting the
normalization mark s_h=0. QED.

This includes h=4,6,8,... uniformly; no finite degree calculation is used.

## 3. Odd h >=5

**Theorem 3.** If h is odd and h>=5, the system (2)-(3) has no solution
with s1=0.

Proof. Write h=2m+1, m>=2. The mark s_h is odd and is therefore automatic
by Lemma 1. The source mode h+1=2m+2 is even. Equations F_4,...,F_(h+1)=0
determine the decimated series as the unique inverse (7) through degree
m+1. The externally prescribed source mode is simply the coefficient that
this inverse demands; parity is not broken.

The next absent even mode is

    s_(h+3)=s_(2m+4)=0.                                    (8)

Since h>=5, `h+3<=2h-1`, so the actual row F_(h+3)=0 is present in (3).
Thus (7) holds through decimated degree m+2. Its coefficient of y^(m+2)
is s_(h+3), which the positive-inverse theorem says is nonzero. This
contradicts (8). QED.

## 4. Exact base h=3

The only odd case not covered by Theorem 3 is

    h=3, d=10, r=6.                                       (9)

Put

    a=s2, zeta=s4,
    nu_j=mu_(2j), j=0,1,2,3,
    A=nu_0+2nu_1,
    C=(nu_2+2nu_1)/(nu_0+2nu_2),
    D=nu_2-2C(nu_1+nu_2+nu_3).                            (10)

Parity and F4=0 give

    zeta=-C*a^2,
    F2=A*a,
    F6=D*a^3.                                             (11)

If a=0, then zeta=0 and the last equation in (3) gives omega=0, impossible.
For a!=0, the source and last equations become

    a^3=-A/(kappa*C^2),
    D*a^3+omega=0.                                       (12)

Hence a solution would force

    H:=omega-D*A/(kappa*C^2)=0.                            (13)

**Lemma 4 (exact characteristic-zero certificate).** In
`Q(theta)`, `theta^2=10/3`, direct substitution of the reviewed eta and
quartic Gamma coefficients gives

    H=-(C0+C1*theta)/D0,                                  (14)

where

    C0=367108927319329893935577595,
    C1=118699421723742295904104731,
    D0=81544371235201892368950872.

Its quadratic norm is nonzero. Equivalently

    3*C0^2-10*C1^2
      =263411366377138870857609760970203162593193772632128465 !=0.  (15)

Therefore H is nonzero at BOTH leading-root embeddings, and (12) is
inconsistent. This excludes h=3. QED.

The checker derives (10)-(13) symbolically from `S M(S^2)` and reconstructs
(14)-(15) using the exact R5 eta formula and the one-mode quartic recurrence;
the displayed integers are frozen outputs, not floating-point recognition.

## 5. Conclusion and handoff

Combining Theorems 2-3 and Lemma 4:

**Theorem 5 (zero-slope boundary exclusion).** For every h>=3 and both
leading roots, the complete `d=3h+1`, `r=2h`, u!=0 scalar section has no
solution with s1=0. Every source value, including source zero, is retained.

Thus the last unresolved upper-boundary sector is now entirely the
`s1!=0` common-root problem. After scaling s1=1 it is enough to prove

    gcd(p_h(x),p_(h+2)(x))=1                               (16)

for the fractional-linear multiplier `mu_n=(A+n)/(B-n)`. Numerical
interlacing is not used as proof.

Controls: the proof uses the source-specific equation (3), retains the last
quartic row for h=3, and does not replace the original system by a parity
subsystem. Complex variable rescaling is explicit. The positive-inverse
theorem is applied only after its scalar hypotheses (4) are proved. The d=3
GGV exception is outside d=10 and higher. No finite modular computation,
flatness, or section-to-global inference appears in the uniform argument.
