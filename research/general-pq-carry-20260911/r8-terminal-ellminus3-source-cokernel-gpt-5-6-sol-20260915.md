# R8 terminal: the `ell0-3` overlap has a one-coordinate source cokernel

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

## Scope and dependencies

This note works at the literal H5 A/B scope and consumes, without promoting,
the following review-pending worker results at exactly their written scopes:

1. `r8-h10-six-overlap-transfer-gpt-6-astra-pro-20260916.md`: exact row
   dictionaries and the finite/polar source windows;
2. `r8-h10-two-endpoint-source-primitives-gpt-6-astra-pro-20260916.md`:
   the finite equation `3R'-2(H'/H)R=kappa` and the polar source order;
3. `r7-h10-critical-six-overlap-resonance-gpt-5-6-sol-20260915.md`:
   classification of the rational polar homogeneous modes, collapse of all
   products at fixed total order to one complete power, absence of odd modes,
   and the critical normalization of the primary mode;
4. `r8-terminal-first-source-mismatch-gpt-5-6-sol-20260915.md`: the first
   finite source mismatch.

All zero coefficient strata and both family-A quadratic roots are retained.
No fixed-degree computation, generic rank, or choice of a nonzero polynomial
coordinate is used.

**Claim at this checkpoint.** Under those inherited H5 inputs, the surviving
families A and B admit no completion with `kappa != 0`.  Family C is not
reproved here.

## 1. Frozen arithmetic

Put

    s=m+n,       h=mn,       K=h-s,
    E=3s-2,      I=6s+1=2E+5,
    ell0=6K+4.                                             (1)

The critical source direction is absorbed by the primary polar homogeneous
mode

    r4 * epsilon^(2E) * Fbar^rho,
    m rho = K+2/3 =: p,                                   (2)

where `r4=[z^4]R != 0` and `Fbar` is the same global first component in the
polar chart.  Equation (2), including its scalar `r4`, is the exact critical
normalization proved in the inherited resonance note.

We now use the spectral row

    ell3 := ell0-3 = 6K+1.                                (3)

Because `ell3` is odd and `ell3>h` on the A/B terminal range, its exact row
parameters are

    q3 = 3K+1,
    v3 = 3 ell3-3h,
    D3 = 3E+4.                                             (4)

The finite window reconstructs `a_0,...,a_E`.  The polar window through order
`I` reconstructs

    a_(D3-I),...,a_D3 = a_(E-1),...,a_D3.                 (5)

Hence this row has exactly two common recovered coordinates:

    a_(E-1), a_E.                                         (6)

For `a_E`, the reversed polar order is

    D3-E = 2E+4 = I-1.                                    (7)

This one-unit separation from the polar source order is the key point.

## 2. Finite source value of `a_E`

After the inherited local source-free subtraction, the finite source term is

    delta^E H^K R.                                        (8)

Let

    c3 := [z^ell3] H^K R.                                 (9)

In the finite row dictionary

    F(delta)=(1+delta)^q3 A(delta),
    A(delta)=sum a_r delta^r.

The source contribution (8) to this spectral row is `c3 delta^E`.  Therefore
multiplication by `(1+delta)^(-q3)` gives

    a_E^(fin)=c3.                                         (10)

The first-mismatch theorem gives exactly

    c3 = r4 [z^ell3] H^p - kappa/9.                       (11)

No family coefficient appears in the second summand.

## 3. The primary polar mode has `a_E=r4[z^ell3]H^p`

Write the top four spectral rows of the size-`m` first component as

    f_j(epsilon)=[z^(6m-j)] Fbar,       j=0,1,2,3.         (12)

The exact row dictionary implies that, after the reverse Möbius transform,
the highest finite-side coefficient of each `f_j` is the corresponding
coefficient of `H^m`.  Concretely, put

    A1=[z^(6m-1)]H^m,
    A2=[z^(6m-2)]H^m,
    A3=[z^(6m-3)]H^m.                                     (13)

The coefficient of spectral deficit three in `Fbar^rho` is

    rho f_0^(rho-1) f_3
      + rho(rho-1) f_0^(rho-2) f_2 f_1
      + binom(rho,3) f_0^(rho-3) f_1^3.                   (14)

Apply the reverse row transform for (3), multiply by the outer
`epsilon^(2E)`, and remove the common `x^(2E)` where
`x=epsilon/(1-epsilon)`.  Every term in (14) becomes a polynomial of degree
at most four.  Its coefficient of degree four is, respectively,

    rho A3,
    rho(rho-1) A2 A1,
    binom(rho,3) A1^3.                                    (15)

All intermediate marked coefficients of `f_2,f_3` occur at lower polynomial
degrees and therefore do not enter (15).  Summing (15) gives

    [z^(6m rho-3)] (H^m)^rho
      = [z^ell3] H^p,                                    (16)

because `m rho=p` and `6p=ell0`.

Since `a_E` is exactly the coefficient of

    x^(D3-E)=x^(2E+4),                                    (17)

(14)--(16) prove that the normalized primary mode (2) contributes

    a_E^(primary)=r4 [z^ell3] H^p.                        (18)

This statement is independent of every free intermediate marked row of
`Fbar`.

## 4. Every other allowed polar contribution has zero `a_E`

We check the remaining possibilities from the inherited complete-resonance
classification.

### 4.1 New even resonance

The next independent rational homogeneous mode starts at order `2E+2` and has
leading power

    Fbar^sigma,       m sigma = K+1/3.                    (19)

Its top spectral degree is `ell0-2`.  To reach row `ell3` it uses spectral
deficit one, hence is proportional to

    epsilon^(2E+2) f_0^(sigma-1) f_1.                    (20)

Under the same reverse Möbius transform, (20) is

    x^(2E+2) times a polynomial of degree at most one.    (21)

Thus its transformed degree is at most `2E+3`, strictly below (17), and

    a_E^(new resonance)=0.                                (22)

All nonlinear products with the same total order collapse to this same power
by the inherited fixed-total-order theorem, so (22) covers them as well.
There is no independent odd mode.  Modes of total order at least `2E+4`
have top spectral degree at most `ell0-4` and cannot reach row (3).

### 4.2 Direct polar source

The direct polar source starts at epsilon order

    I=2E+5.                                                (23)

The reverse transform cannot lower the smallest power of `x`: a term
`epsilon^I` becomes `x^I` times a power series/polynomial in `1+x`.
Since `a_E` is the coefficient at `x^(I-1)` by (7),

    a_E^(direct polar source)=0.                           (24)

This is the row-theoretic refinement of the earlier observation that the
polar source first has spectral degree `ell0-3`: it enters the *other* common
coordinate `a_(E-1)`, one reverse order later than `a_E`.

### 4.3 Free marked first-component rows

They already occur inside (14) and (20).  Section 3 shows that their
contribution to the degree-four coefficient of the primary mode vanishes;
section 4.1 shows that the new mode has total transformed degree at most
three after removing `x^(2E)`.  Hence no independent free marked coefficient
can change (18) at `a_E`.

Thus (18) is the complete polar value of the common coordinate `a_E`.

## 5. Contradiction

The SAME global row must have the same recovered coefficient `a_E` from both
ends.  Equations (10)--(11) and (18), together with section 4, give

    r4 [z^ell3]H^p - kappa/9
       = r4 [z^ell3]H^p.                                  (25)

Therefore

    kappa=0,                                               (26)

contrary to the nonzero-source hypothesis.

**Theorem (H5 A/B terminal closure, AUTHOR PROOF).** Under the inherited
literal H5 marked embedding, complete-resonance classification and exact
source-primitive theorems listed above, neither family

    A: n=4m-1,
    B: 2n=5m-1

admits a complete polynomial solution with `kappa != 0`.

The proof is uniform in `m,n`, retains both family-A roots, and does not use
the family equations after the prior classification has placed the solution
on A or B.  Combined with the separately reviewed family-C closure, this
would close the three-family H5 terminal endgame after independent review of
the dependencies and this note.

It is **not** an unrestricted JC2 proof: the universal H6/H9/H10 atlas still
requires transport of this one-coordinate cokernel, or an analogous
source-order calculation, through every routed terminal chart.

## 6. Why the earlier no-go result is not contradicted

The critical row `ell0` is exactly resonant, and `ell0-1` is automatically
compatible.  The finite source remains homogeneous also in `ell0-2`; that
row is where the next even resonance first appears.  The source becomes
inhomogeneous only in `ell0-3`, by (11).  At precisely that row, the common
coordinate `a_E` is seen from the polar side at order `I-1`, before the direct
polar source at order `I`.  The earlier no-go theorem stopped before this
source-asymmetric overlap.

## First gap toward unrestricted JC2

Extract the invariant content of (7), (11), (22), (24) in a general H6
terminal adapter.  The required universal statement is:

> at the first spectral row where the finite source primitive departs from
> its primary homogeneous mode, one common recovered coefficient is still
> one polar order earlier than the direct opposite source, while every new
> rational homogeneous resonance has strictly smaller reverse degree.

If this survives the general H9/H10 adapter arithmetic, the same
one-coordinate cokernel closes every routed positive/negative terminal
system.  If not, the exact failed inequality identifies the remaining
universal cases.
