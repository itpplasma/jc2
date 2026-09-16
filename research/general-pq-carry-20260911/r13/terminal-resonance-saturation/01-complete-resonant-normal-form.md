# Complete resonant normal form: the exact interface used in R13

Status: reconstructed R12 AUTHOR-PROOF interfaces, review pending unless an
independent reviewed result is explicitly named. This note is not a new H9
certificate or a replacement definition of an actual terminal record.

## 1. Literal finite equations before elimination

Fix one actual finite record sigma, with its actual support sets, prescribed
unit list and complete original marking equations. Keep its native polynomial
coefficients, both source polynomials, centre coefficients, defect coefficients,
root/deck parameters, both endpoint constants and every inverse-image variable.
Let R_sigma be that literal polynomial coefficient ring localized at the
prescribed units, and I_sigma its complete incidence ideal. No symbol called
an actual record is assumed to contain the solution whose existence is at issue.
The global front-end construction is a separate obligation.

For the terminal chart x=A(t)+z*t^R, y=t^-H write

    alpha=mD, beta=nD, S=alpha+beta, M=mnD,
    F=sum_i f_i(z)t^(alpha-i), G=sum_i g_i(z)t^(beta-i),
    f_0=h, g_0=k, C=-H*kappa.

The complete pair rows are the polynomial coefficients of

    E_j = sum_(i=0)^j [(beta-j+i) f_i' g_(j-i)
                         -(alpha-i) f_i g_(j-i)'] - C*[j=0].

A coefficient outside a support cap is literally zero, not an omitted equation.
Every j through the full product-tail bound is retained. The same ideal retains
all coefficients of the original inverse-image identities

    F-P(A(t)+z*t^R,t^-H), G-Q(A(t)+z*t^R,t^-H),

and every original endpoint/source/deck/root equation of sigma. Laurent powers
in t can be shifted to coefficient polynomials; this does not invert a free
coefficient. A coefficient presentation using a precomputed inverse-image
matrix is equivalent only when all its rows and affine constants are kept.

The complete marked ideal is larger than the displayed pair rows. In
particular a finite Laurent polynomial F is not automatically a native
polynomial P. Note 06 gives a coefficient-one failure of that implication.

For saturation it is legitimate to work on R_sigma[kappa^-1] and then clear
the finitely many kappa denominators in a produced certificate. If a quoted
normal-form formula divides by C=-H*kappa, this localization must be recorded;
it is not an identity on kappa=0 without denominator clearing. No other
unprescribed coefficient, discriminant or minor is inverted.

## 2. Canonical response coordinates and every retained variable

R12-10 notes 001 and 005 prove equality of the direct/canonical coefficient
ideals and the cap-preserving coordinate transport. Let

    B=k^m-Lambda*h^n, d=deg B=(mn-m-n)E+1,
    theta_j=d(S-j)/M.

The reconstruction retains the full defect coefficient, its quotient q_j and
its degree-<d remainder e_j. With the prescribed literal Bezout identity
B'I+B J=1, use

    u_j=rem_B(I e_j).

Keep u_j(0) as a separate coordinate. The response on the nonconstant part is

    H_theta(u)=u'-(theta/d)*quo(B'u,B),
    A[z]_<d/A -> A[z]_<(d-1).

The Toeplitz matrices from R12-15, formed from the finite coefficients of
(B/(lc(B)z^d))^(plus or minus theta/d), are inverse unimodular matrices over
the stated coefficient ring. They conjugate the response to the diagonal

    1-theta, 2-theta, ..., d-1-theta.

This is polynomial long division by a named-unit leading coefficient, not a
fraction-field calculation. The actual contact labels make each theta_j a
fixed rational number. Every nonzero diagonal entry is therefore a numerical
unit. A zero diagonal entry is retained, never inverted.

After applying the same matrices to response rows, each nonresonant equation
has the form

    a_(j,k) s_(j,k) + B_(j,k)(other retained coordinates)=0,

where a_(j,k) is a prescribed unit and B_(j,k) does not contain this pivot
variable. Substitute s_(j,k)=-a_(j,k)^-1 B_(j,k) into EVERY subsequent equation
and mark. A resonant equation instead retains its scalar residual and its
free nonconstant coordinate. Constants u_j(0), quotient coordinates q_j,
finite tail equations and nonlinear later rows are not removed by this step.

For a finite record, iterated graph substitution gives an exact isomorphism
of the complete localized forcing algebras. Its inverse reinserts the solved
pivot polynomials. Thus actual ideal membership transports in both directions,
including arbitrary nonreduced base changes. This elementary isomorphism does
not assert that the resulting algebra is zero.

## 3. Two resonance statements which must not be conflated

R12-15 gives the finite response resonance list. With g=gcd(M,d), q=M/g,

    j=S-r*q, k=(d/g)*r, 1<=r<=floor((S-1)/q).

All these response resonances occur before j=S. At j=S the nonconstant
response pivots are 1,...,d-1. R12-10/006 additionally kills the logarithmic
flux constant by the ORIGINAL polynomial primitive. The surviving Hamiltonian
modes are not thereby removed from the complete marking equations.

R12-03/06 gives a different, principal Newton-face statement for

    L_(i,j)(f)=W0*z*p*f'+(r*j-s*i)*p*f-v*z*p'*f.

Its only possible nonunit scalar pivot is on the common-power ray. That does
not say the entire nonlinear, capped, marked presentation has only one
variable or no rank drops. It identifies the leading candidate transgression;
it does not supply the next retained equation that annihilates it.

## 4. Transporting the terminal kappa coordinate really gives a NONZERO source

Put c=(m+n)E-1 and normalize Hbar=h/(h0*z^(mE)), Kbar=k/(k0*z^(nE)), xi=1/z.
With A_r(a;U)=[xi^r]U^a, the exact recurrence is

    r*A_r=sum_i (((a+1)i-r)*U_i*A_(r-i)).

The correct pre-source identities are

    Hbar^(n/m)=Kbar mod xi^c,
    Kbar^(m/n)=Hbar mod xi^c.

The terminal identity is

    A_c(n/m;Hbar)=-C/(m D h0 k0 c)
                  =H*kappa/(m D h0 k0 c).

The coefficient on the right is a prescribed unit times kappa. Every exact
normal-form substitution carries this identity to the same identity in the
transformed quotient. It does NOT carry it to zero. To obtain a contradiction,
a retained cap/source/endpoint equation must additionally annihilate this
coordinate or a specified power of it. No such equation has been derived here.

Note 02 proves that a contact satisfying this identity can have kappa
invertible. Its polynomial-image failure is then computed, rather than silently
omitted, in note 06. Consequently this transport is not itself a certificate.

## 5. Provenance and evidence levels

R12-02 001--004: centre identity and equality/no-slack controls at
8603311bf1466a78c8f33fb8138703d6f41a9ca2.
R12-10 001--006: literal ideals, capped normal form and exact flux, unchanged
through 77955a81d1269d752611007f0d39abe10940103c; 007--012 were also read.
R12-03 01--14: raw forcing, exact transport, face resonance, endpoint and
pole-clearance limits, at cef0fee184426fe66a9bedaff7a184fd01f2a203. The later
07a85b3de54f0b3f2f05c4e080b348f9e3a05eb6 adds extractor predictions/check code,
not a reviewed terminal theorem.
R12-15 REPORT, certificates.py, 01, 02 and 03 at
4823b672328a45217266dad3b6ee08f77d852df3.

All these normal-form/response statements remain at their quoted author-proof
scope. The independent Sol and Fable review verdicts are recorded separately
in note 05; they are not a review of the full normal-form construction.
