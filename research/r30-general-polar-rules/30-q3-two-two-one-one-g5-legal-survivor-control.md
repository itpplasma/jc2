# R30 note 30 — q=3 [2,2,1,1] generic g5 legal survivor control

19 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna Max review pending.**
The q=3 frontier and unrestricted JC2 remain OPEN.
Companion checker: check_q3_two_two_one_one_g5_legal_survivor.py.

This is a negative control for the generic S!=1 two-double-zero chart of R30
notes 24--26. It proves that the two simultaneous g5 equations have legal
algebraic solutions in the literal packet. Therefore g5-only legal saturation
is not a valid emptiness target. The exhibited source has contact exactly six
at both marked roots, so it does not satisfy the full 24-unit polar budget and
is not a submersion/Keller counterexample.

## Exact legal slice

Use note-24 variables and set

    a=0, S=0, P=p, T=b^2,
    f(p)=9*p^3+13*p^2-9*p-1=0,
    b^2=-2*p^2*(p+1)^2*(p+2).

The cubic f is irreducible over Q. None of p,p+1,p+2 vanishes at a root, so
all displayed generic root-separation factors and S-1 are nonzero.

Reconstruct the literal packet bands in the global u coordinate:

    A0 = u^2*(u-1)^2*(u^2+p)
    B0 = b*u*(u-1)
    c0 = -p*(p+1)^2*(p+2)/2
    c1 = -p*(p^2+2*p+2)
    c2 = p*(3*p^2+7*p+10)/2
    d0 = b*(p^2+2*p+2)/2
    C0 = c0+c1*u+c2*u^2-2*(p+1)*u^3+4*u^4-2*u^5
    D0 = d0-b*u
    E0 = u^4-2*u^3+(p+1)*u^2-(c2-2*p)*u-(c1+p).

These are the note-24 interpolation coefficients, not a freely chosen local
germ. The leakage scalar is

    lambda=d0-b=b*p*(p+2)/2 != 0.

## Exact contact replay

For each marked double root rho=0,1, solve the unique formal critical graph
Psi_u(s,u_rho(s))=0 through order seven and evaluate G=4*Psi-s*Psi_s.
The checker works in Q[p]/(f) with an exact quadratic extension adjoining b,
verifies stationarity and the Euler relation, and gives

    g0=...=g5=0 at both roots,
    g6(0)=-(17932*p^2+33831*p-1585)/108 != 0,
    g6(1)=-(158*p^2+326*p+29)/108 != 0.

Hence I_0=I_1=6.

The resonant critical values are distinct:

    K0=(340*p^2+729*p+140)/108,
    K1=-(65*p^2+126*p+4)/108,
    K0-K1=(45*p^2+95*p+16)/12 != 0.

Thus early shared contact does not force both marked branches onto one
critical-value fiber.

## Positive-dimensional generic g5 locus

Before imposing f(p)=0, on the a=S=0 slice the two primitive g5 residuals are

    F1=T+2*p^2*(p+1)^2*(p+2),
    F2=(-4*p+2)*T+p^6+3*p^5+2*p^4-2*p^3-3*p^2-p,

and

    F2-(-4*p+2)*F1=p*(p+1)^2*f(p).

The (p,T) Jacobian minor on F1=f=0 reduces to
(208*p^2-2700*p-340)/81, coprime to f. Thus the full two-equation generic
g5 locus has rank two and a smooth two-dimensional germ at the displayed
legal point. This is an exact rank calculation, not a dimension heuristic.

## Consequence and scope

The generic S!=1 simultaneous-g5 legal locus is nonempty. The note-25 timeout
cannot become a g5-only unit-ideal proof by increasing runtime. Future
calculations must first add mathematically necessary later-contact or geometric
conditions. The control is suitable for every future saturation, resultant,
serializer and proposed native-Hermite theorem.

The source fails the full polar budget because the marked contacts are only
6+6. It is not asserted to be a critical-point-free source, a polynomial
Keller pair, or a JC2 counterexample.
