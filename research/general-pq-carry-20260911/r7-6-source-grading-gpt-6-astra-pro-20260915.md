# R7-6 checkpoint 2: the source grading and its homological kernel

15 September 2026. AUTHOR PROOF, unreviewed. The unrestricted completion
claim remains OPEN. These statements concern R4-6 (8.1)-(8.2), with its
bounds unchanged. They do not identify a new label with (C_d).

## Working packet

TERMINAL CLAIM: all K>=3 full-source completions are empty.
ESTABLISHED: the reviewed R4-6 profile identity and completion bounds;
checkpoint 1's reverse finiteness. FIRST GAP: control of mixed positive
coefficient deficits, not the leading profile. FALSIFIER: a missing
normalized homogeneous tangent in Lemma 3, or a misgraded source row.
FORBIDDEN: homogeneous equations imply a primary ideal; local profile
rigidity implies completion rigidity; kill a kernel constant without a gauge.
CHECK: check_r7_6_source_grading.py; independent direct differentiation.

## 1. Source parameters are necessary for this grading

Normalize epsilon=1 by rescaling F,G by epsilon^(-m),epsilon^(-n), and
rescaling the profile coefficients accordingly. This preserves the bounds,
zero strata, source line, and nonzero scalar Jacobian. Set

    R=bQ+P, D=R+Q, s=b-2, C=b(b-1)-1=P N,
    wt(r)=R, wt(v)=-Q, wt(Fface)=Pm, wt(Gface)=Pn,
    w(f_ih)=Pm-Ri+Qh, w(g_ih)=Pn-Ri+Qh.                    (1)

Every untied coefficient in (8.1) has positive integral weight. Restore
source parameters sigma,tau and use the full equation

    J(F,G)=chi*(r+sigma*v+tau)^s, chi=P*gamma!=0.            (2)

Give sigma weight D and tau weight R. The coefficient row of r^i v^h
in (2) is homogeneous of weight Rs-Ri+Qh: a product of an F coefficient
and a G coefficient contributing to that row has that same weight,
since P(m+n)-(R-Q)=Rs. The source term sigma^j tau^k has weight Dj+Rk,
exactly that of r^(s-j-k)v^j. This proves homogeneity of every row.
The original problem is the slice sigma=1,tau=alpha. In particular the
displayed original equations, with their nonzero constant source row at
r^(s-1)v, are not positive-homogeneous equations in the completion
coefficients alone. The all-zero coefficient vector is not a solution of
that slice. This says nothing about whether its ideal is the unit ideal.

## 2. An explicit obstruction to raw finite colength

Even the correctly homogenized, UNGAUGED, UNMARKED system is not primary
to its origin. At sigma=tau=0, for any constants d,p0,...,pq with
q=floor((n-1)/m), the pair

    F=Fface+d, G=Gface+sum_(j=0)^q pj*Fface^j               (3)

satisfies the full equation and every bound and tied coefficient in (8.1).
The Jacobian is unchanged. For j>=1, Fface^j has r degree jm<n, v degree
bjm<bn, and weight Pjm<Pn, so none of the imposed G ties changes.
The added F constant also has strictly positive deficit. The different
powers are linearly independent, giving an affine subspace of dimension
q+2 through the origin. Thus the coefficient algebra has infinite
colength before gauge fixing. This is not a counterexample to completion
emptiness at sigma=1, nor to T1's already normalized (C_d) presentation.

For a homogeneous coefficient ideal I, emptiness of its sigma!=0 locus
is equivalent over C to sigma in sqrt(I), i.e. sigma^M in I for some M
at that fixed system. Positive grading then rescales sigma!=0 to sigma=1.
Primaryity of every coefficient variable is stronger and is false for the
ungauged system by (3). No uniform exponent M, or bound on it, is claimed.
T1's growing exponents and T2's variable-specific data cannot be replaced
by a constant-exponent guess in this different presentation.

## 3. Exact homological kernel in the source congruence sector

Put t=r*v^b, u=r^(-Q)*v^(-R), z=v/r. No identification of the different
monomial covers is made; these are elements of C(r,v). Write

    F0=t^m A(u), G0=t^n B(u),
    n A' B-m A B'=gamma*u^(N-1),
    deg A=K, deg B=L, A(0)=B(0)=1, B=A^(n/m) mod u^N.      (4)

At coefficient deficit kD a variation has the form

    delta F=t^m z^k U(u), delta G=t^n z^k V(u).             (5)

For the K=3 types and k=1,2,3, the literal bounds force U(0)=V(0)=0,
deg U<=K, deg V<=L; at later steps a stricter central degree bound applies.
This follows directly by solving the lattice equation: the monomials in
(5) are r^(m-k-hQ)v^(bm+k-hR), and similarly for G. A nonpositive h
violates the upper v bound; h>K (or h>L) violates the lower v bound for
these three steps. No coefficient has been rounded away.

**Lemma 3.** Let Omega=P(m+n)-kD!=0. In the space of (5) with the stated
u degree bounds and zero constant terms, the kernel of delta J=0 is zero
unless

    h0=(b+1)k/P is an integer with 1<=h0<N.                (6)

When (6) holds the kernel is one dimensional. A generator is obtained
from the Hamiltonian

    H=t^(m+n) z^k T(u),
    T=[u^h0 A(u)^(Omega/(Pm))]_(<=N),                     (7)
    (delta F,delta G)=({F0,H},{G0,H})/(chi*r^s).

The resulting pair is rational in r,v; polynomiality is a FURTHER condition.
Without the two zero-constant normalizations there is in addition the
one-dimensional direction T=u^N.

*Proof.* For a kernel pair, omega=delta F dG0-delta G dF0 is closed.
For E=Rr partial_r-Qv partial_v, its weight is Omega. Direct differentiation
(or the identity d(i_E omega)=Omega omega for a closed homogeneous form)
gives the rational primitive

    H=P/Omega*(n delta F G0-m delta G F0).

Thus H has the displayed form with T a polynomial of degree <=N. Solving
for the variations gives the following exact numerators, over chi*u^N:

    U: (b+1)m k A T+Omega*u A' T-Pm*u A T',
    V: (b+1)n k B T+Omega*u B' T-Pn*u B T'.                (8)

For U to be a polynomial with U(0)=0, its numerator must vanish modulo
u^(N+1). Dividing by the unit mA gives a triangular recurrence for T_h
with diagonal (b+1)k-Ph, for 0<=h<=N. The value h=N is never resonant:
PN=C=(b+1)(b-2)+1. If there is no integer h0 in (6), T=0. Otherwise the
unique formal solution up to scalar is u^h0 A^(Omega/(Pm)), truncated
at N. Its V numerator also vanishes modulo u^(N+1): use
B'/B=(n/m)A'/A+O(u^(N-1)) and h0>=1. Formula (8) then has degrees at most
K,L, so it really yields the asserted kernel. The map T to the pair is
injective: the only zero Hamiltonian vector fields have constant H,
whereas Omega!=0. Allowing nonzero constants in U,V imposes vanishing
only modulo u^N; T_N becomes an additional free parameter, represented
by u^N. This proves all assertions. QED.

For b=8,P=5,K=3,L=8 there is no resonance at k=1,2,3, since 5 does not
divide 9k. For b=4,P=1, resonances at k=1,2 are h0=5,10; k=3 has none.
Here D=n-m, nu=n/m, and (7) becomes respectively

    T1=u^5 A^2, T2=u^10*(1+(3-nu)x1*u).

T1 is just a scalar multiple of the Hamiltonian F0^2, so its variation
is a target shear G -> G+constant*F. T2 is not to be discarded: it is
the genuine second-order shape repair in checkpoint 3.

## 4. Independent bracket formula used by the checker

For arbitrary polynomials A,B and integers i,j, direct differentiation gives

    {t^m z^i A, t^n z^j B} = t^(m+n) z^(i+j)/(rv) *
      [(b+1)(mj-ni)AB + u(Pn-Dj)A'B + u(Di-Pm)AB'].        (9)

The checker differentiates Laurent polynomials in r,v independently and
compares with (9). The uniform proof is the determinant of the three log
exponent vectors (1,b),(-Q,-R),(-1,1), not finite interpolation.

## First gap and controls

The lemmas above are complete author arguments. They do not prove that
coefficients of deficit outside D*Z vanish. Such coefficients can multiply
into the source rows; checkpoint 3 retains an explicit admissible control.
No inference from leading/profile rigidity to full polynomiality is used.
All profile roots, endpoint nonvanishings, zero middle coefficients and
literal marks are retained. Adding marks can only restrict the unmarked
system; target gauges here are used to study that larger system, not to
assert that any particular marked normal form has those gauges.
