# INFINITY-CORE continuation: protected four-sheet hub

Date: 2026-09-21. Author: GPT-6 Astra Pro, API continuation of prompt 2.
Status: AUTHOR WORK; universal special-infinity producer OPEN.
Initial main: 31395070a6c4fc0e76cd334ac8523f672022e283.
Pre-write main: 532843de40c2dbe62f3543f8c13f3be8387ac27f.
The five intervening commits modify other lane packets, not the frozen C/303,
C/251--252 or C/284 dependencies. This session writes only this subdirectory.
The earlier INFINITY-CORE/checkpoint.md and all other authors' files are preserved.

## Actual advance

Continue the explicit C/303 six-sheet control, NOT the protected-deformation
alternative. Under t=i*s and target v -> v/i, its real form is

    P(s)=s^4-s^6,
    Q(s)=s^9-3*s^7/2+3*s^5/8+19*s^3/64-3*s/32.

For 0<x<4/27 the four real normalization roots are +/-a,+/-b with
0<a<sqrt(2/3)<b<1; the other two roots are imaginary. Put r=a/b and
B=(1+r^2)/(1+r^2+r^4)=b^2, and H(z)=z^4-3*z^3/2+3*z^2/8+19*z/64-3/32.
Exact rational algebra gives

    (Q(b)-Q(a))/b =
      (1-r)^3*(r^2+r+1)*(5*r^4-4*r^3+13*r^2-4*r+5)
      / (64*(r^2-r+1)^4),
    (Q(b)+Q(a))/b =
      (1+r)^3*(r^2-r+1)*(5*r^4+4*r^3+13*r^2+4*r+5)
      / (64*(r^2+r+1)^4).

Both are strictly positive for 0<r<1. For the only nonobvious numerator,

    5*r^4-4*r^3+13*r^2-4*r+5
      =(r-1)^2*(5*r^2+6*r+5)+15*r^2.

Hence |Q(a)|<Q(b) throughout the interval, not merely on a sample.
The two off-real punctures stay on the imaginary axis and nonzero:
H(-z)<0 for 0<=z<=1/3, by strict convexity and the two negative endpoint
values -3/32 and -431/5184. These identities were actually checked with
Python 3.13.5 / SymPy 1.14.0; the replayable checker is being written.

## Mathematical next step

Construct the actual central four-puncture disk bundle over a thin simply
connected neighborhood of [0,4/27-epsilon]. Its outside punctures remain
separated by the displayed inequalities. The smooth degree-four germ at
s=0 makes the image of this central corridor group cyclic. Attach BOTH
actual cusp balls at s=+/-sqrt(2/3), using tube paths within that central
corridor; their local disks then contain all six fibre generators.
Compose the resulting same-tube joint generation with the selected-unibranch
source-Euler bound. This topology/source composition is not yet promoted.
No independent review, repository gate or Lean run is claimed.

The first universal gap remains production of such protected hubs/compatible
attachments for arbitrary complex special-infinity members, all r=1 and
nonordinary residual strata included. No claim that N=6 equals the original
source degree mu, and no abstract-action or polynomial Keller counterexample.
