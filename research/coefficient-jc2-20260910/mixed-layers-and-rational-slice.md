# Mixed homogeneous layers: exact propagation and the rational-slice boundary

10 September 2026. Native JC2 continuation after the coefficient transfer.
Status: author derivations, independent review pending. The leading-form
and fractional-power methods are classical; no novelty is claimed. The
unequal-degree power inclusion is in the adjacent note. Here the ACTUAL
successive Jacobian equations are used, rather than translating a fixed top.

This note proves necessary conditions for actual complex polynomial Keller
pairs. Unlike the adjacent power-ideal theorem, its divisions take place in
a rational function field. It is NOT a polynomial certificate over the full
nonreduced universal coefficient ring.

## 1. A homogeneous rational centralizer lemma

Call a nonconstant homogeneous H in C[x,y] primitive when it is not a
constant times a proper power. Equivalently the multiplicities of its linear
factors have greatest common divisor one. Let deg H=g>0. If a nonzero rational
homogeneous T of integer degree r satisfies {T,H}=0, then

    g divides r,              T=alpha H^(r/g), alpha in C*.

Indeed proportionality of gradients and Euler's homogeneous identity give

dT=(r T/(g H))dH. Thus d(T^g/H^r)=0, and this rational function is constant.
At each irreducible factor l of H, valuation gives

g ord_l(T)=r ord_l(H). Since the multiplicities have gcd one, g divides r.
There are no other zeros or poles of T. Unique factorization in C[x,y]
then proves the displayed form, also for negative r. If r=0 the same
argument says T is constant. No algebraic-function branch is used here.

## 2. The next two ACTUAL mixed equations

Suppose {P,Q}=c in C*, with top forms

    P_m=a H^p, Q_n=b H^q,   m=pg, n=qg, a,b in C*,

and H primitive as above. Assume g>2 so losses of one and two degrees
are nonresonant. Write U=Q_(n-1), V=Q_(n-2). Then necessarily

    P_(m-1)=(ap/(bq)) H^(p-q) U,                       (2.1)

    P_(m-2)=(ap/(bq)) H^(p-q) V
             +ap(p-q)/(2b^2 q^2) H^(p-2q) U^2.        (2.2)

To prove this, the full bracket equations of degrees m+n-3 and m+n-4 are

    {aH^p,U}+{P_(m-1),bH^q}=0,
    {aH^p,V}+{P_(m-1),U}+{P_(m-2),bH^q}=0.

Insert (2.1) into the first equation and (2.2) into the second. The
Leibniz rule cancels them identically, with unrestricted U,V and their
first derivatives. Any difference between an actual solution and the
stated expression commutes with H. Its respective homogeneous degree is
pg-1 or pg-2, neither divisible by g. Section 1 forces that difference
to vanish. This proves both identities, not just one possible ansatz.

For example p=3,q=2 yields

    P_(3g-2)=(3a/(2b))H V+(3a/(8b^2)) U^2/H.

Because the left side is polynomial, H divides U^2. If H is square-free
this forces H to divide U. For repeated factors one must retain their
multiplicities; one cannot replace H|U^2 by H|U. These are consequences of
the actual mixed equation, not of the original top bracket alone.
At g=1 or 2 there are resonant centralizer terms and the displayed formulas
without those terms are not asserted. Section 3 retains all resonances.

## 3. Continue every positive bracket degree without pretending roots are polynomial

Assume m+n>2. By the top bracket and unique factorization, after nonzero
constant target scalings one can write

    P_m=H^p,    Q_n=H^q,    m=pg, n=qg,

with primitive H. The new bracket constant c may differ from the original.
The exponents p,q need not be coprime after H is chosen primitive.

Use the degree-completed ring consisting of formal sums of rational
homogeneous functions with integer degrees bounded above. Multiplication
and differentiation are well-defined degree by degree. The expansion

    T=H * (1+(Q-H^q)/H^q)^(1/q)                         (3.1)

is defined by the binomial series, since its inner perturbation has strictly
negative degree. It has leading term H, satisfies T^q=Q, and {T,Q}=0.
All its homogeneous coefficients are rational functions. T is NOT asserted
to be polynomial, and this is not a polynomial source coordinate change.

Start with R=P. Whenever its highest homogeneous degree r satisfies
r>2-n, the highest degree r+n-2 of {R,Q} must vanish because {R,Q}=c.
Thus its leading term R_r commutes with H. Section 1 gives
R_r=alpha H^k, where r=gk. Subtract alpha T^k from R. This leaves {R,Q}=c
and strictly lowers its highest degree. Integer k may be negative.

Only finitely many integer degrees lie between m and 2-n, so this procedure
terminates after finitely many subtractions. It cannot terminate with R=0,
or with highest degree less than 2-n, because then its bracket with Q could
not have nonzero constant term. Therefore

    P=sum_(finitely many k) alpha_k T^k + R,
    deg R=2-n,
    {R_(2-n),H^q}=c.                                    (3.2)

Here R remains an infinite degree-descending series in general. Equation
(3.2) is an EXACT consequence of the complete polynomial Keller identity,
not of truncated input data. It is also not polynomial inversion: it ends
at a rational homogeneous slice for H^q, not at zero residual.

## 4. A known leading-form restriction recovered from that endpoint

Put S=R_(2-n) H^q. Then S is rational homogeneous of degree two and

    {S,H}=(c/q)H.                                       (4.1)

In fact S is polynomial. To see this, choose linear coordinates making
any proposed pole line x=0, and set t=x/y. Write S=y^2 s(t) and H=y^g h(t).
The bracket equation becomes, up to the nonzero determinant of the coordinate
change,

    g s' h-2s h'=kappa h,       kappa in C*.

If ord_0(s)=k<0 and ord_0(h)=e>=0, the left side has order k+e-1 and
nonzero leading factor gk-2e. This order is strictly less than e, contrary
to the right side. Every homogeneous rational denominator splits into lines
over C, and each line can be treated this way. Hence S has no denominator.

The Hamiltonian derivation {S,-} is now a trace-zero linear vector field.
It has a nonzero eigenvalue on H by (4.1), so its two-by-two linear matrix
cannot be nilpotent. It has distinct eigenvalues lambda,-lambda, lambda!=0.
Choose eigen-linear-forms L1,L2. The monomials L1^a L2^b, a+b=g, have distinct
weights (a-b)lambda. Thus H, being an eigenvector, has the form

    H=alpha L1^a L2^b,       a+b=g, a!=b.                (4.2)

Zero exponents are allowed; if only one exponent is nonzero, primitiveness
forces it to be one. This is a necessary leading-form restriction, not an
inversion theorem or a classification of full polynomial pairs.

The appearance of a homogeneous polynomial Hamiltonian satisfying an
identity such as (4.1) is established Jacobian-conjecture methodology. The
primary Guccione--Guccione--Horruitiner--Valqui paper cited below, Proposition
1.2 and its use of their earlier Theorem 2.6, explicitly retains that structure.
This section gives the total-degree rational-slice calculation in full rather
than claiming a newly discovered method. It does not import their more general
weighted hypotheses into our statement without proof.

## 5. A real endpoint obstruction, with its exact scope

Equation (3.2), even with (4.1)-(4.2), is consistent with rational pairs
having nonzero constant Jacobian and nondividing positive degrees. For

    H=x^a y^b,  a!=b,  q>=1,
    R=1/[q(b-a)] * x^(1-aq) y^(1-bq),

one has the exact identity {R,H^q}=1. In particular

    Q=(x^2 y)^2,
    P=(x^2 y)^3-1/(2x^3 y)

satisfies {P,Q}=1 as a rational identity and has positive leading degrees
nine and six. Both leading-power and rational-slice conditions hold, but
there is no polynomial degree-lowering target shear from the ratio 9/6.
This is NOT a polynomial Keller counterexample: P has poles on x y=0.
It refutes only a contradiction drawn from the rational endpoint without
using the remaining whole-polynomial compatibility.

More importantly, one cannot repair the argument by declaring every
negative-degree rational slice inadmissible for a polynomial input. Take
an ACTUAL polynomial automorphism

    P=x+y^2,             Q=y+(x+y^2)^2.

Its inverse is y=s-r^2, x=r-(s-r^2)^2, with both orders immediate. In the
formal degree completion, with leading fourth root Q^(1/4) equal to y,
its expansion satisfies

    P=Q^(1/2)-(1/2)Q^(-1/4)+x/(4y^3)+O_hom(-3),
    {x/(4y^3),y^4}=1.                                   (5.1)

Here O_hom(-3) means terms of homogeneous degree at most -3, not a bound
in all analytic directions. Substituting (x,y)->(x/z,y/z) and expanding in
z checks the exact coefficient x z^2/(4y^3) after the two displayed root
terms. Thus even a polynomial automorphism has precisely such a rational
slice. Its full infinite expansions cancel to give the original polynomial;
one cannot demand termwise absence of those rational denominators.

## 6. Where this continuation stops

The equal-degree Wronskian input has now been extended to unequal degrees
as an ORIGINAL-coefficient-ring power certificate in the adjacent note.
The first two mixed equations have been solved at nonresonant degree losses.
The full constant-Jacobian equation has then been followed, with resonances
retained, to the rational homogeneous endpoint and its quadratic Hamiltonian.

The missing step is not any of those calculations. It is a theorem that
uses the joint POLYNOMIAL compatibility of all fractional-power blocks and
remaining terms to produce a polynomial degree reduction, or directly

    r_d^N in I_d for every d, with some N=N(d)>0.

The rational endpoint in Section 3 does not distinguish the rational control
from genuine polynomial inverses; the latter themselves show that a blanket
no-pole rule for the individual expansion coefficients is false. No operation
on this expansion has been shown to decrease a polynomial complexity while
remaining inside the original polynomial ring. In particular no root of Q,
negative power of Q, or rational residue is silently used as a target shear.

This is the first unresolved global polynomial-compatibility bridge for the
present continuation. It does not refute the full coefficient strategy. It
also does not establish a kernel-checked new theorem: all fresh arguments
remain author proofs pending independent review.

## 7. Provenance and replay

- The equal-degree power theorem and all-degree representative/compiler are
  the same-owner transferred inputs in the pinned paper snapshot. The native
  core note and adjacent unequal-degree note state exactly how they are used.
- J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui, The Jacobian
  Conjecture: Approximate roots and intersection numbers, arXiv:1708.09367v2,
  https://arxiv.org/html/1708.09367 . The full HTML introduction and Section 1
  were inspected. Proposition 1.2 cites the homogeneous Hamiltonian identity
  from Theorem 2.6 of their earlier J. Algebra 471 (2017), 13-74 paper.
  Our elementary Sections 1-4 are written out, not a claim of having checked
  all the hypotheses of that more general theorem from its original PDF.
- D. Holik and M. Karas, Dependence between homogeneous components of
  polynomials with small degree of Poisson bracket, Ann. Polon. Math. 128
  (2022), 121-142, DOI 10.4064/ap210126-4-1. Publisher abstract inspected for
  methodological overlap; no numbered theorem from it is used as an input.

check_mixed_degree.py replays independent derivative-jet identities for
(2.1)-(2.2), an explicit polynomial completion of those two top equations,
the rational examples, and both inverse orders and expansion (5.1) of the
true automorphism, together with the earlier power/translation controls.
Finite tests are supporting evidence, not the proofs of the all-degree
statements. No independent review or formal build is claimed in this run.
