# H10: the critical six-overlap source direction is exactly resonant

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-5.6 Sol, 15 September 2026.

## Working packet

TERMINAL CLAIM: exclude the complete marked A/B two-endpoint systems.
ESTABLISHED HERE: the six-overlap critical-row source direction is contained
in the legitimate polar source-free resonant image. The immediately lower
spectral row also supplies no obstruction.
FIRST GAP: locate the first lower spectral row whose overlap is not generated
by the growing family of rational polar resonances and the free marked F rows.
FALSIFIER: a mismatch in the resonance order/exponent, a missed independent
odd polar resonance, or failure of the finite source ODE coefficient identity.
FORBIDDEN: the critical six-overlap is a source cokernel; independent formal
resonances are global polynomials; the result proves existence of a full pair.
CHECK: `check_r7_h10_critical_six_overlap_resonance.py`.

## 1. Frozen notation

Let

    s=m+n, h=mn, K=h-s,
    E=3s-2, I=6s+1=2E+5,
    ell0=6h-2E=6K+4.                                    (1)

The reviewed six-overlap theorem gives, in the critical size-h defect row
`ell0`,

    q=3h-E, v=15h-6E, D=3E,                             (2)

with homogeneous endpoint entries a_0=a_D=0. The finite source normal form is

    delta^E C_f(z),       C_f=H^K R_f,                  (3)

where H is monic degree six and R_f is the unique quartic source primitive

    3 R_f'-2(H'/H)R_f=constant !=0.                     (4)

At the polar endpoint write the normalized size-m first component as fbar.
Its leading spectral coefficient is fixed by the top H5 face:

    [z^(6m)] fbar=(1-epsilon)^(15m).                     (5)

The polar leading angular form is `L_c^m`, with

    L_c=((z-c)^2(z-4c)/z)^3,
    [z^5]L_c=-18c,       c!=0.                           (6)

## 2. Classification of the critical polar homogeneous forcing

Before the polar source order, a complete homogeneous mode in G at epsilon
order e has the exact formal form

    constant * epsilon^e * fbar^((6n-e)/(6m)).           (7)

This is the standard complete-resonance subtraction for the polar operator
with weights 6m,6n. Such a mode has rational leading angular coefficient iff

    L_c^(n-e/6)

is rational. Since `L_c=lambda_c^3` with
`lambda_c=(z-c)^2(z-4c)/z`, this requires e even. In particular there is no
new independent homogeneous mode at odd order.

Consider the scalar-adjusted binomial defect. Any product of homogeneous
modes with total epsilon order r is a scalar multiple of ONE complete power
of fbar: multiplication adds the exponents in (7). Hence all source-free
forcing at a fixed total r has only one angular direction. At

    r0=2E                                                       (8)

its defect leading coefficient is

    constant * epsilon^(2E) * fbar^rho,
    m*rho = h-E/3 = K+2/3 =: p.                         (9)

The exponent is rational because

    L_c^p=lambda_c^(3K+2).                               (10)

No assumption is made that `fbar^rho` is a global rational function: (9) is
an identity in the formal polar coefficient field used for homogeneous
subtraction.

## 3. The six-overlap vector is exactly this resonance

Let `r4=[z^4]R_f`, so the top coefficient of (3) is r4. In the critical row
the finite window recovers only

    a_E=r4                                                (11)

from the source column. The row-transfer formula sends this coefficient to

    r4 * epsilon^(D-E) (1-epsilon)^(v+E)
      = r4 * epsilon^(2E)(1-epsilon)^(15K+10).           (12)

On the other hand the top spectral coefficient of (9), using (5), is

    epsilon^(2E) [z^ell0] fbar^rho
      = epsilon^(2E)(1-epsilon)^(15m*rho)
      = epsilon^(2E)(1-epsilon)^(15K+10).                (13)

Thus choosing the single resonance scalar equal to r4 makes (12) and (13)
IDENTICAL as complete epsilon polynomials. It matches all six overlap
coordinates E-5,...,E simultaneously. The equality is not a rank count or a
finite calibration; it is symbolic in m,n.

**Theorem 1.** The critical six-overlap source direction belongs to the full
legitimate source-free polar resonance image on both surviving families (in
fact whenever the displayed common-power/source data exist). Therefore the
six-overlap theorem alone cannot prove H10 source inconsistency.

## 4. The next spectral row is also automatically compatible

Write

    H=z^6+h5*z^5+...,
    R_f=r4*z^4+r3*z^3+....                               (14)

Comparing the z^2 coefficient in (4) gives universally

    r3/r4=(2/3) h5.                                      (15)

Indeed `H'/H=6/z-h5/z^2+...`; the z^3 terms in (4) cancel and the z^2
coefficient is `-3r3+2h5 r4`.

Now move to the row `ell1=ell0-1`. Its row data are

    D1=3E+1,       v1=15h-6E-3.                          (16)

The finite source coefficient at a_E is

    c1=[z^(ell0-1)]H^K R_f
      =r4*(K*h5+r3/r4)
      =r4*p*h5.                                           (17)

The polar top two spectral coefficients of fbar are fixed by the two H5
faces. Besides (5), the row z^(6m-1) has D=1 and therefore

    [z^(6m-1)]fbar
      =m(1-epsilon)^(15m-3)
          [h5*epsilon+k5*(1-epsilon)],                   (18)
    k5=[z^5]L_c=-18c.

The resonance (9) consequently has in row ell1

    r4*p*epsilon^(2E)(1-epsilon)^(15p-3)
       [h5*epsilon+k5*(1-epsilon)].                      (19)

At epsilon order 2E the row transfer has one polar-only coefficient
`a_(E+1)`. Equation (19) fixes it uniquely to

    a_(E+1)=r4*p*k5.                                     (20)

At the first overlap order 2E+1 the tail of (20) contributes
`-(15p-2)a_(E+1)`, while (19) contributes

    r4*p*[h5-(15p-2)k5].                                 (21)

After substituting (20), the k5 terms cancel and the overlap condition is
exactly

    c1=r4*p*h5,                                          (22)

which is already (17). All A/B labels and the nonzero polar scale c are
retained.

**Theorem 2.** The row immediately below the critical row adds no source
obstruction. Its compatibility is a formal consequence of the source ODE
(4) after the unique polar-only coefficient is reconstructed.

There is no new odd-order resonance at 2E+1: equation (7) would have leading
`L_c^(K+1/2)`, which is not rational because L_c is a cube with odd divisor
orders after taking the half power. Thus the above accounting is exhaustive
at this row.

## 5. Consequence for the terminal strategy

The finite source and opposite face are already tuned so that the first two
spectral rows glue through the exact polar resonance. A valid terminal
source-cokernel functional therefore must use lower spectral rows, where:

* a new even resonance appears at order 2E+2 with angular power
  `L_c^(K+1/3)`;
* additional top rows of fbar acquire genuinely free intermediate marked
  coefficients;
* the direct polar source begins at spectral row `ell0-3`.

This explains why the full-marked contact controls survive both source scalars
and why a one-row determinant cannot finish the problem.

## First gap

Compute the coupled source/resonance image in the lower rows beginning at
`ell0-2` and `ell0-3`, with the SAME free F row coefficients, and find the
first nonzero cokernel. The critical six-dimensional overlap and its next row
are now proved to have zero cokernel on the source direction.

## Controls

Zero-source compositions are unaffected. The exact polar source primitive is
not used before its actual spectral support begins. No fractional power is
promoted to a global polynomial. The proof counts nonlinear products of earlier
homogeneous modes: at fixed total epsilon order they collapse to the same
complete fbar power, so they do not create an omitted independent direction.
