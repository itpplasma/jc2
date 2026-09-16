# R12-07: what coordinate changes cannot make descend

16 September 2026. AUTHOR PROOF; independent review pending.
These results exclude specific inference patterns, not universal A-DESC.

## 1. The normalized volume order is invariant on the transported divisor

Let nu be a primitive divisorial valuation of C(x,y). Write

    k_nu=ord_nu(dx wedge dy).

For a source polynomial automorphism sigma=(u,v), J(sigma) is a nonzero
constant: the chain rule for sigma and its polynomial inverse shows it is a
unit of C[x,y]. Consequently

    du wedge dv=J(sigma) dx wedge dy,
    ord_nu(du wedge dv)=k_nu.                         (1.1)

Equivalently, transport nu with the source automorphism; the volume order at
the transported divisor is unchanged. Target polynomial automorphisms do not
change the source volume form and multiply the Keller determinant by a
nonzero scalar. They do not change this conclusion.

In an UNRAMIFIED primitive radial chart

    x=A(t)+z t^R, y=t^(-H), u=1/t,

one computes

    dx wedge dy=H t^(R-H-1) dt wedge dz
                =-H u^(H-R-1) du wedge dz.           (1.2)

Hence k_nu=H-R-1. In particular H-R cannot strictly decrease when one merely
changes polynomial coordinates or chart descriptions of the SAME divisor.
This directly rules out that use of the candidate invariant in R11 Fable
`14-strategy-and-fallbacks.md`, Route A.

### Ramification normalization is essential

If the chart is on a finite source-root cover of ramification index e over
nu, the pullback of a two-form of order k_nu has order

    e*k_nu+(e-1).

To see this in characteristic zero at a general smooth point, write a base
uniformizer w=s^e times a unit, and take a separating residual parameter.
The factor dw has order e-1; the coefficient contributes e*k_nu. A residue
field extension is separable, so it contributes no further generic order.
Comparing with (1.2) gives

    H-R=e*(k_nu+1).                                 (1.3)

Thus (H-R)/e is the intrinsic invariant. Comparing unnormalized H-R across
different covers could manufacture a fictitious descent. On a fixed
unramified chart, e=1 and the ordinary H-R is invariant.

This does NOT prove that all escape divisors have the same volume order.
A strategy may choose a DIFFERENT divisor. It must prove that the replacement
is still an escape divisor with all required markings and a smaller measure;
(1.1) supplies no such producer.

## 2. The generic-fibre different cannot change under the resonant target group

Keep the notation of note 01 and set K0=C(P), q=Q, L=C(x,y). Let N be the
normalization of K0[q] in L. For P'=P+b0 and Q'=Q+g(P),

    C(P')=C(P), C(P')[Q']=C(P)[Q]                     (2.1)

as subrings of the SAME field L. Hence N, the relative differential module
Omega_(N/K0[q]), and the different ideal are identical objects before and
after the transformation. Their local lengths do not strictly decrease.
An invertible source change merely transports this diagram isomorphically.

This statement concerns the fixed pencil (up to translation) in (2.1).
Changing the pencil by a general target automorphism is not covered; one
must not claim its different is invariant without identifying that new
base ring. It is also not a construction of a stable lattice or a proof
that the different vanishes.

## 3. The source subgroup preserving the marked line does not lower key degree

**Theorem 3.1.** Every polynomial source automorphism preserving the ideal
(y) has the form

    sigma(x,y)=(a*x+h(y), b*y), a,b in C*, h in C[y].  (3.1)

For a Keller pair transformed by precomposition with sigma, and with the
same c,m,n, its key satisfies

    K_sigma(x,y)=K(a*x+h(y),b*y)/b.                  (3.2)

In particular deg_x K_sigma=deg_x K. The y degree of its highest x
coefficient is also unchanged.

**Proof.** An automorphism preserving (y) takes its generator to b*y, since
the only polynomial units are constants. After removing this scaling, it
is a C[y]-automorphism of C[y][x]. The x degrees of a polynomial and its
compositional inverse multiply; thus each is degree one in x. Its leading
coefficient must be a unit of C[y], namely a nonzero constant a. This proves
(3.1). Precomposition multiplies kappa by ab, and the x derivatives of
P composed with sigma and Q composed with sigma acquire a factor a. Thus
A_sigma=A composed with sigma divided by b, and subtracting y gives (3.2).
Its top x coefficient is a^d k_d(b*y)/b, proving both degree assertions.
QED.

The source action and target action commute. Therefore combining arbitrary
words from (3.1) and the filtered target group of note 01 cannot lower the x
degree at a nonresonant top degree: consolidate the target word, apply note
01 Theorem 4.1, and use (3.2). This remains an obstruction for any subgroup
whose elements also preserve the prescribed H6 chart and markings. It is
NOT a claim that every source automorphism preserves (y).

In the radial chart, removing a positive centre term a_j t^j by a shear
holding y fixed would require h(y)=a_j y^(-j/H). This is not a polynomial
for j>0 (and may not even be rational if H does not divide j). Formal
centre subtraction is therefore not an element of (3.1).

## 4. Newton area can increase under an actual Keller equivalence

Take the genuine polynomial automorphism

    P=y+x^2, Q=x, J(P,Q)=-1,
    m=2,n=3,c=1, K=4x^2-3y.

For any N>=1, precompose with the polynomial automorphism

    sigma_N=(x+y^N,y), sigma_N^(-1)=(x-y^N,y).

Then

    P_N=y+(x+y^N)^2, Q_N=x+y^N,
    J(P_N,Q_N)=-1,
    K_N=4(x+y^N)^2-3y.                              (4.1)

Adjoin the origin to the support before taking the Newton polygon. For K
its area is 1. For K_N the polygon has vertices (0,0),(2,0),(0,2N), so its
area is 2N. The y-support height and deg_y K_N are 2N, while deg_x stays 2.
All numbers are exact. The checker calculates the convex hull rather than
assuming its vertices.

For any source chart chi, set chi_N=sigma_N^(-1) composed with chi. Then
P_N composed with chi_N=P composed with chi, and the same holds for Q.
Thus the complete chart equations are preserved under transported marks;
the increase is not caused by omitting a Keller row.

This is a control AGAINST AUTOMATIC monotonicity for arbitrary legal
coordinate equivalences. It is an automorphism, not a terminal
nonautomorphism. It does not refute the existence of a carefully directed
Newton-area-decreasing algorithm on the terminal class. Any such algorithm
still needs its next-step selector and its proof of admissibility.

## 5. Two additional safeguards

A proposed source substitution (x,y+lambda*K), holding x fixed, has
Jacobian 1+lambda*K_y. If d>=1 and k_d(y) is nonconstant, K_y has a nonzero
x^d coefficient, so this determinant is nonconstant for lambda!=0. It is
not a polynomial automorphism. A simultaneous new companion coordinate
would need a separate construction; it is not supplied by naming K a key.

Minimizing a numerical complexity over the entire allowed equivalence orbit
does give a canonical quantity, provided a minimum exists. But the quantity
is constant along that orbit, since its orbit does not change. It cannot then
be a strictly decreasing invariant under those same transformations.
Canonicalization and descent are distinct operations.

## 6. Remaining pivot

The resonant algorithm is a real degree descent. At a nonresonant terminal
key, changing only the filtered target coordinates or source coordinates
preserving (y) cannot repair its obstruction. Volume order on a fixed divisor
also cannot decrease. A successful extension must therefore use additional
complete-source constraints to exclude that locus, or construct a different
admissible divisor/pencil/mark system and prove a genuinely new decreasing
invariant. That universal construction is not proved here.
