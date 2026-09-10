# Two-ended falsifier: intake and calibration

Input: local main fast-forwarded to 2869b7b on 10 September 2026 under the
user's explicit pull instruction. This initial intake made no subsequent Git
operation, promotion, or edit outside this directory; later pull and publication
instructions are recorded in OUTCOME.md. Section 5 of `two-ended/handle.md` is reserved
for the other worker and was not tested here.

MODE: FALSIFY / preliminary author derivation, independent review pending.
Terminal target remains original unrestricted JC2, with exact polynomial
descent. The first gap here is existence of a Laurent scalar-tail branch
with both nontrivial proper-power ends in an admissible chart. Neither
generic finite etaleness nor a monomial resultant supplies this existence.

## The repository control does not have two proper-power ends

Use v as the Laurent parameter, n=4, m=6, k=0, and

    u2=-2v^-2, u3=v, u4=v^-4,
    nu0=1, nu8=-3/8, all other nu_i=0.

The negative-power term is essential: take

    S=A^(3/2)-(3/8)A^(-1/2).

It does not change B=S_+. The quartic tail formulas in scalar-tail
theorems.md Section 5 give D=u2^2-4u4=0 and exactly

    T1=0, T2=3/8-3/8=0, T3=-v^3/16.

Without nu8 the printed A,B control has T2=3/8 and is not a full
scalar-tail solution with constant Magnus parameters as specified.
Its bracket is 4 d(T3)/dv=-3v^2/4; the repository records resultant
1728v^5. That resultant was not independently replayed here.

At zero epsilon=-1. Scaling t=v^-1 tau gives initial polynomials

    A0=(tau^2-1)^2, B0=(tau^2-1)^3.

This is a nontrivial proper-power end. At infinity delta=1/3, and the
initial polynomials (using fractional weights only to define symbols) are

    Ainf=tau^4+tau,
    Binf=tau^6+(3/2)tau^3+3/8.

Ainf has four simple roots, so it is not a proper power. Moreover

    4 Ainf Binf' - 6 Ainf' Binf = -9/4.

Thus delta*(m+n-1)=3 equals the scalar exponent: this is precisely the
balanced infinity regime, not the strict regime of Section 7.

As a parameterization over s=-v^3/16 the unmarked field is C(v), because
u3=v, and its degree is three. But n=4,m=6 require beta to divide two;
the only chart with 0<alpha<beta and coprime alpha,beta is (1,2), with
L=1, not three. Substituting v proportional to z^(1/3) to repair the
scalar exponent loses Laurent polynomiality. With v=z the coefficients
do have the beta=2 deck characters, and nu8 is allowed; these facts do
not repair L.

Original descent fails as well. For the attempted (alpha,beta)=(1,2),
x=z^2, h=z, k=0, reconstruction gives

    P=(xy^2-x^-1)^2+xy,

which has a pole at x=0. The marking matters: k=z^-1 instead gives
polynomial descent for BOTH components. Setting H=xy^2+2y, these are

    P=H^2+xy+1,
    Q=H^3+(3/2)(xy+1)H+(3/8)x.

Their Jacobian is -3x/8, not a nonzero constant. Indeed the change
x=z^2, t=zy+k(z) gives [P,Q]_(x,y)=[A,B]_(z,t)/2 for every k.
So the control with k=0 fails polynomial descent; with k=z^-1 it DOES
satisfy polynomial descent, but still fails the required scalar exponent
and the constant-Jacobian condition. Polynomial descent alone must not be
confused with descent of an admissible scalar-tail branch to a Keller pair.

## Smallest sector: exact obstruction already available

For (alpha,beta,p,q)=(1,2,2,3), retain every allowed parameter. The
repository's identity

    u3^3+16T3+8u2 T1=0

forces u3^3=-16 eta z. Integral valuations in C(z) prohibit this.
Consequently this smallest nondividing quartic/sextic calibration sector
has no Laurent branch at all, before imposing either endpoint or descent.
This is a recalled exact obstruction, not a new two-ended exclusion.
The supplied sextic/nonic obstruction similarly already excludes its
admissible L=1,2. No branch in a larger sector is constructed in this intake.

## What deck symmetry alone says, without resultants

Original descent implies

    u_j(zeta z)=zeta^(alpha j)u_j(z),  zeta^beta=1.

Hence every exponent e occurring in u_j satisfies e=alpha*j mod beta.
At either endpoint let d be its slope (epsilon or delta), and let a_j be
the coefficient entering its symbol. If a_j is nonzero, then

    (d-alpha)j is an integer multiple of beta.

Put q_d=exp(2 pi i (alpha-d)/beta). Its order h_d is the positive
denominator of (alpha-d)/beta in lowest terms. The symbol satisfies

    A_d(q_d t)=q_d^n A_d(t).

If A_d=D_d^(n/g) with D_d monic of degree g, uniqueness of the monic
root implies D_d(q_d t)=q_d^g D_d(t). Consequently

    D_d=t^(g mod h_d) E_d(t^h_d),

with E_d monic. If D_d is not t^g, necessarily h_d<=g. This derivation
uses only exponent characters and monic-root uniqueness. It applies
separately to both ends, with the same alpha,beta but possibly different
h_d. If the same u_j attains both endpoint slopes, it also gives
(delta-epsilon)j in beta*Z; simultaneous attainment is not automatic.

Deck symmetry does not exchange zero and infinity and supplies no equality
of their coefficients. An explicit control retaining proper powers and
deck symmetry illustrates this limit: for beta=2, alpha=1 and arbitrary
nonzero a,b, put

    D=t^2+a z^-2+b z^2, A=D^2, B=D^3, k=0, nu0=1.

Both ends are proper powers, with D0=t^2+a and Dinf=t^2+b; a and b
vary independently. All characters hold. However every tail is zero,
so this is a control against a relation deduced from deck symmetry and
proper-power symbols alone, not against a relation using the nonzero
scalar equation. That extra equation is exactly the unresolved coupling.

The initial replay was blocked by missing SymPy. The subsequent uv installation
and exact replay are recorded in finite-order.md and evidence.json. That note
also derives a finite-order comparison with an additional trace-dual quotient;
it supersedes the initial absence of a conductor calculation. No admissible
two-ended branch, independent audit, or JC2 result is claimed.
