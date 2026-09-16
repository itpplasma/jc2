# Predictions before the binomial pole-clearance calculation

Date: 2026-09-16.
Status: predictions only; no H10 promotion.

Use the R12-04 terminal notation

    c=H/D=H0/D0,
    rho=(m+n)E-1,
    Delta=Q^m-Lambda P^n,
    psi=k^m/h^n,
    R0=h^a k^b,  am+bn=1,
    Yhat^D0=R0(Z)^H0/r^H0.

At the mixed fibre z=infinity one has

    ord(psi-Lambda)=rho,
    ord(R0)=-E.                                         (P1)

At the generic point of every irreducible component of Delta=0, P and Q,
and hence r=P^a Q^b, are units.  Normalizing the base divisorial valuation by
`v(Delta)=1`, the terminal branch should therefore satisfy

    v(Yhat)=-E*c/rho.                                   (P2)

Thus an integral multiplier supported on that component needs vanishing order
at least

    s0=ceil(E*c/rho).                                   (P3)

R12-04 proves that the z=infinity branch lies above EVERY irreducible
component of the reduced Delta divisor, so a global polynomial eigen-multiplier
which clears this pole on every component must contain each component with
multiplicity at least s0.

Because

    V(Delta)=mn*Delta                                   (P4)

and irreducible factors of the reduced Darboux polynomial Delta are themselves
V-Darboux eigenpolynomials, the total Euler weight of any such eigen-multiplier
is at least

    s0*mn.                                               (P5)

The numerical inequality

    mn*E > rho=(m+n)E-1                                (P6)

for coprime 1<m<n should imply, from s0*rho>=E*c,

    s0*mn > c.                                          (P7)

Hence the corrected eigenvalue

    -c+s0*mn

is strictly positive.  Clearing the unavoidable affine binomial pole cannot
produce the negative integral eigenfunction required by Sol Theorem 4.1.

Decision rule: if P1--P7 hold, record this as a no-go for denominator clearing,
not as H10 progress.  A successful globalization must eliminate the binomial
pole/ramification itself (stable order, rational branch, invariant scalar),
not merely multiply it away.
