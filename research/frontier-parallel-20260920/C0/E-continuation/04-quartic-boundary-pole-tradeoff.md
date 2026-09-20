# E/C0 continuation 04: an exact parameter-versus-boundary pole obstruction

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, gate, Lean execution or independent review is claimed for this packet.

Pre-write main, resolved twice: `d98ef466c83b52e9cf5dd1ef390681ccaf93be5e`.
The preceding comparison from `c2bdd91c038a0a81217bdcf61964f220e7a54ca4`
added the scoped C0 trace review, E-SPECIAL control review and geometric-
symmetry work. The C0 review and current AGENTS were read. Neither that
conditional review nor the E symmetry consumers are used to prove the
explicit algebra below. The concurrently added `03-luna-review-trace-lattice.md`
is preserved unchanged.

## 1. Exact question and result

The preceding two packets identify the unrestricted polynomial-trace
numerator lattice. The attempted next implication was that a trace numerator
admissible there should have a source preimage satisfying E-GENERIC's
stronger finite-boundary and infinity bounds, without adding parameter
factors. This implication needs an additional original-plane theorem.

The present calculation isolates the defect on ONE finite normalization.
For every n>=2 with gcd(n,3)=1, it gives a localized source with literal
Jacobian one, all closed first-component fibers irreducible, generic genus
2n-2, and both retained and missing sheets. For the trace 1/D:

* a pole-bounded generic E witness exists, but requires a pole at t=0;
* a globally regular source witness exists, but needs boundary pole order
  FIVE rather than the E bound THREE;
* no globally regular source witness can satisfy that bound;
* multiplication by precisely one factor t is necessary and sufficient on
  this one-dimensional target-trace ray.

These are exact assertions, not a bounded search. The source is a Laurent
cylinder, NOT the whole polynomial plane, so this is not a Keller
counterexample. It is a materially stronger control on the missing
trace-to-E-space adapter, not a refutation of a future plane-specific proof.

## 2. One finite normalization and its complete missing divisor

Start with

    A=C[s,w], R0=C[s,q], q=w^4+s*w,
    E=s+4*w^3, B=A[E^(-1)].                              (2.1)

Here A is finite free of rank four over R0, with basis 1,w,w^2,w^3 and
relation

    w^4+s*w-q=0.                                        (2.2)

Its generic degree is four because q is a degree-four polynomial in the
transcendental w over C(s). The ring A is normal and is the full integral
closure of R0 in its fraction field. Its Jacobian is E. Thus

    Spec B = Spec A minus {E=0}

is the actual etale open. It is not enlarged or shrunk in subsequent steps.
The complete missing image has reduced equation

    D=27*s^4+256*q^3.                                   (2.3)

The ramification line E is parametrized by w=a, with

    s=-4*a^3, q=-3*a^4.

Coprimality of 3 and 4 shows that this is the normalization of the
irreducible cusp (2.3), with a bijective normalization map. In particular,
the only finite singularity is unibranch. A direct identity is

    D=E^2*C,
    C=27*s^2+40*s*w^3+16*w^6
     =27*s^2+16*q*w^2+24*s*w^3 in A.                     (2.4)

At a generic missing point a!=0, the finite target fiber factors as

    w^4-4*a^3*w+3*a^4=(w-a)^2*(w^2+2*a*w+3*a^2).        (2.5)

The two roots of the quadratic are distinct, different from a, and have
E!=0. They are retained and unramified. The missing factor has e=2 and
residue degree one. At a=0 the fiber is C[w]/(w^4): its single point is
missing and has length four. No retained point at that fiber is invented.

Because the original map is the restriction of this finite normalization,
its nonproper locus is exactly the image of E. Every point on E admits a
transverse curve approaching it from the open, so omission destroys
properness over its image. There is no extra omitted divisor and no extra
nonproper component.

## 3. Exact trace image at boundary pole order three

Let Tr denote the field trace for (2.2). For a polynomial a(w) reduced modulo
(2.2), let ell(a) be its w^3 coefficient. Then

    Tr(a/E)=ell(a).                                     (3.1)

One proof is Lagrange interpolation over a splitting field: for the four
simple generic roots w_i, the coefficient of w^3 in a is the sum of
 a(w_i)/f'(w_i), where f=w^4+s*w-q and f'=E. Both sides descend to R0.
Reduction modulo the monic polynomial makes the formula valid for every
polynomial a. This is not an assumed global codifferent extension.

Since D/E^3=C/E, identity (2.4) and (3.1) give the COMPLETE basis calculation

    Tr(1/E^3)=24*s/D,
    Tr(w/E^3)=16*q/D,
    Tr(w^2/E^3)=0,
    Tr(w^3/E^3)=3*s^2/D.                                (3.2)

For example, the reduction of C is 27*s^2+16*q*w^2+24*s*w^3. Multiplying
by w and w^2 yields respective w^3 coefficients 16q and zero. Multiplying
by w^3 gives 27s^2-24s^2=3s^2. Since the four powers of w are an R0-basis,
there are no untested source coefficients. Therefore

    Tr(E^(-3)A) = (s,q)/D.                              (3.3)

In particular 1/D is NOT the trace of a source function whose only pole
is E and whose order there is at most three.

## 4. Pole order five is necessary and sufficient for the same trace

The lifted target derivations satisfy

    partial_s(w)=-w/E, partial_q(w)=1/E.

Consequently

    partial_s(E^(-3))=-3*(s-8*w^3)/E^5,
    partial_q(w*E^(-3))=(s-32*w^3)/E^5.                  (4.1)

The weighted Euler identity for D is

    3*s*D_s+4*q*D_q=12D.

It follows that

    1/D=-(3/5)*partial_s(s/D)-(4/5)*partial_q(q/D).

Using (3.2), commuting separable trace with these derivations, and (4.1),
we get the explicit globally regular B-section

    f5=(s+40*w^3)/(40*E^5), Tr(f5)=1/D.                 (4.2)

Thus the obstruction in (3.3) is a pole-bound obstruction, not failure of
unrestricted trace membership.

Order four still cannot work. If a/E^4 has a not divisible by E, examine
the generic point of D. There is exactly one ramified missing factor with
e=2 and residue degree one. In a completed transverse coordinate u on the
target, its local parameter z satisfies u=z^2 after a unit change. The
leading z^(-4) term of a/E^4 has nonzero coefficient and traces to a
nonzero u^(-2) term. Every lower term has smaller pole order. The two
retained factors contribute regular terms because E is a unit there.
There can therefore be no cancellation of this double pole. A trace with
at most a simple pole forces a to vanish generically on E, hence E divides
a in the UFD A, reducing to (3.3).

The numerator in (4.2) restricts to 36*w^3 on E and is generically nonzero.
Its pole order is genuinely five. We have proved that FIVE is the minimum
boundary pole order among all B-sections with trace 1/D.

The residue degree one and uniqueness of the ramified factor in this
argument were proved in (2.5); the same assertion would not automatically
hold for an arbitrary semilocal cover with several ramified factors.

## 5. Literal Jacobian one, with the nonplane source exposed

On Spec B define

    x=E^(-1), y=-E^3*w.

Then

    w=-x^3*y, E=x^(-1), s=x^(-1)+4*x^9*y^3,
    q=-x^2*y-3*x^12*y^4, B=C[x,x^(-1),y].                (5.1)

Direct differentiation gives

    dx wedge dy=E*ds wedge dw=ds wedge dq.              (5.2)

For a fixed n>=2 with gcd(n,3)=1, make the polynomial TARGET shear

    t=s+q^n, q=q,   inverse s=t-q^n.                    (5.3)

Thus dt wedge dq=dx wedge dy, or J_(x,y)(t,q)=1 literally, not just an
unspecified nonconstant unit. However t contains the uncancelled term
x^(-1); it is not a polynomial on the WHOLE (x,y)-plane. Also x is a
nonconstant unit of B and chi_c(Spec B)=0. These explicit differences
prevent applying the original-plane E theorem to this control.

The complete missing equation after the shear is

    D(t,q)=27*(t-q^n)^4+256*q^3,
    Delta=D/27 monic of q-degree d=4n.                  (5.4)

Only a constant normalization separates D and Delta, so all pole orders,
ideals and minimal parameter factors below are unaffected. Formulas for
trace 1/Delta are obtained by multiplying the witnesses by 27.

## 6. Every closed t-fiber is irreducible and smooth on the same open

The whole finite-normalization fiber has equation

    w^4+(t-q^n)*w-q=0.                                  (6.1)

We first check its infinity factorization for EVERY fixed complex t. Put
q=z^(-3), w=z^(-n)h. Equation (6.1) becomes

    h^4-h+t*z^(3n)*h-z^(4n-3)=0.                        (6.2)

There are three simple roots with h(0)^3=1. The remaining simple root
has h=-z^(4n-3)+higher terms, so w=-q^(1-n)+higher terms. The latter is
unramified over q=infinity. Because gcd(n,3)=1, a loop about q=infinity
cyclically permutes the three large roots; they form one irreducible
factor of degree three over the local Laurent field, while the small root
forms the degree-one factor. This follows also by replacing z by a cube
root of unity times z in the leading terms.

Any factorization of (6.1) over C(q) must respect these two local orbits.
A proper factorization therefore supplies a linear factor, i.e. a root
r in C(q). Monicity makes r integral over C[q], hence r in C[q]. The
constant coefficient of (6.1) implies r divides q. It is nonzero, so r is
either a nonzero constant or a*q. A constant leaves an uncancelled q^n
term. For a*q, the degrees 4 and n+1 cannot cancel: n=3 is excluded and
a!=0. Thus no root exists and (6.1) is irreducible for every t.

Its intersection with E is finite, since

    t|E=-4*w^3+(-3)^n*w^(4n)                            (6.3)

is nonconstant. Removing that finite set preserves nonemptiness and
irreducibility. On the resulting fiber inside Spec B, (5.2) makes dt
nowhere zero, so EVERY closed t-fiber of this localized source is smooth
and irreducible. Affine critical points on the deleted divisor have not
been disproved or silently retained.

## 7. Complete generic boundary, including both infinity points

For generic t, (6.3) has 4n distinct roots, all nonzero. They are exactly
the finite omitted points. All have q-ramification index two. Their q-values
are distinct: equal q-values imply w'=zeta*w with zeta^4=1; equality of t
then forces zeta^3=1, hence zeta=1. The generic map is unramified at every
retained finite point by (5.2).

At infinity there are exactly TWO points, not one: the degree-three orbit
of large roots and the small root in Section 6. The pole orders of q are
respectively three and one, accounting for the whole degree four. Their
ramification contributions are two and zero. Hence Riemann--Hurwitz gives

    2g-2=-2*4+4n*(2-1)+(3-1)=4n-6,
    g=2n-2 >=2.                                         (7.1)

The complete boundary has 4n+2 geometric points. Thus

    chi_gen=2-2g-(4n+2)=4-8n.

This calculation uses the smooth projective normalization of the generic
curve, all omitted points and all infinity branches. The classical
characteristic-zero Riemann--Hurwitz formula, with residue-degree weights,
was checked in Stacks Section 53.12, tag 0C1B. Here the preceding calculation
supplies its actual degree and ramification inputs; after geometric
splitting the listed points have residue degree one.

At the finite cusp point the local length is four, while the generic
boundary contribution is e*f=2. The own selected correction is two. The
whole-source Euler budget for this control is accordingly

    4 = chi_c(Spec B)+2+2 = 0+2+2,

not 1+2+2. This is another explicit place where replacing the open cylinder
by A^2 would make a false argument.

## 8. The exact E witness and its unavoidable parameter factor

On the actual generic fiber over k=C(t), let F_E be the FULL dual source
space used by E-GENERIC 03. Its bounds are: pole order at most three at
each finite omitted point (e=2), order at least seven at the large infinity
point (q-pole order three), and order at least three at the small infinity
point (q-pole order one). It is regular at every retained affine point.

Consider

    Theta=(1/24+q^(n-1)*w/16)/E^3.                       (8.1)

The two basis traces in (3.2) give

    Tr(Theta)=(s+q^n)/D=t/D.                             (8.2)

This is a globally regular B-section with the required finite bound. We
check BOTH infinity points explicitly.

At the large point, valuations are

    v(q)=-3, v(w)=-n, v(E)=-3n.

The two terms in the numerator have different valuations, so

    v(Theta)=9n-(4n-3)=5n+3 >=7.

At the small point,

    v(q)=-1, v(w)=n-1, v(E)=-n,
    q^(n-1)*w tends to -1.

The numerator tends to 1/24-1/16=-1/48, not zero. Thus

    v(Theta)=3n >=3.

Therefore Theta is in F_E intersect B. The generic section

    phi=Theta/t

is in F_E and has trace 1/D. But it cannot belong to B: if it did, the
finite boundary bound would give phi in E^(-3)A, contradicting (3.3).
The pole along the original t=0 fiber is genuine, not an arbitrary choice
of Riemann--Roch basis.

In fact the exact statement for the whole scalar ray is

    a(t)/D has a preimage in F_E intersect B
       if and only if a(0)=0.                            (8.3)

Necessity follows from (3.3), since (s,q)=(t,q) after (5.3), and
(t,q) intersect C[t]=(t). If a=t*b, then b(t)*Theta is the required
preimage, proving sufficiency. The minimal parameter factor is exactly t.

Theta is primitive with respect to every whole t-fiber. At t=0 this was
just proved. If t-c divided Theta in B for c!=0, then tracing its quotient
would give t/((t-c)D), with a vertical target pole along t=c. A trace of a
B-section has poles only on the complete nonproper divisor D, so this is
impossible. Thus even primitivity of a source section does not imply
primitivity of its target trace.

The globally regular witness f5 of (4.2) also satisfies the infinity
inequalities: its valuations there are 12n and 4n, respectively. Its exact
failure is at the finite omitted boundary, where its generic pole order is
five rather than three. Hence the two alternatives are sharply separated
on this one literal source:

    phi: E-bound satisfied, parameter regularity fails;
    f5:  parameter regularity satisfied, E-bound fails.

No section satisfies both. This refutes the unqualified pole-bounded
trace-lifting implication, not a theorem with the additional whole-plane
hypothesis.

## 9. Its complete generic logarithmic obstruction is nonzero

This paragraph uses E-GENERIC 01's AUTHOR-PROOF affine-exhaustion theorem;
the explicit trace obstruction above does not depend on it.

For the monic polynomial in (5.4),

    Delta=q^(4n)-4t*q^(3n)+6t^2*q^(2n)-4t^3*q^n+t^4
           +(256/27)*q^3,

the centroid is zero. An affine-velocity solution would have beta=0 and
would require c_i'=i*a*c_i for every centered coefficient. The q^3
coefficient is a nonzero constant, and, by the restrictions on n, it does
not overlap another displayed exponent. It forces a=0. The coefficient
of q^(3n), equal to -4t, then has derivative -4 and cannot satisfy that
equation. Thus the COMPLETE generic E class is nonzero, not merely the
failure of a guessed two-dimensional subspace.

We do not assert that the particular phi in Section 8 is itself a nonzero
velocity-weighted dual witness; nonzero full obstruction follows from the
complete criterion. Trace membership and evaluation of the distinguished
functional are different questions.

## 10. What remains for the actual polynomial plane

The preceding trace-lattice result produces unrestricted polynomial trace
preimages. The extra module

    L_tr / {Delta*Tr(f): f in F_E intersect C[x,y]}

for an actual Keller plane remains the missing pole-bounded source adapter.
The localized control proves that finite normalization, exact Jacobian one,
irreducible fibers, high genus, and retained sheets do not annihilate the
corresponding defect by themselves.

A whole-plane argument may still show that this defect vanishes, or may
use it positively in an Euler/duality contradiction. It must retain the
parameter factor rather than cancel it based only on target trace
membership. Even vanishing of this lifting defect would not by itself
prove vanishing of the velocity functional; that remains a separate E
obligation. No red parent is declared closed.

## 11. Finite Luna obligations and primary scope

1. Reconstruct (3.1) by interpolation and all FOUR traces in (3.2) from the
   original monic equation; do not test only the displayed witnesses.
2. Verify the discriminant pullback, retained quadratic factor, local
   residue degree, and the minimum-pole-order-four exclusion.
3. Rebuild the derivative identity yielding f5 and the Darboux inverse
   formulas, including the uncancelled x^(-1) in t.
4. Check every fixed-t factorization argument and the gcd(n,3) role. Mutate
   n to 3 to verify that the infinity-orbit proof no longer applies.
5. Check both infinity points, all 4n finite omissions, genus (7.1), and
   every valuation of Theta and f5. Deleting the small infinity point is an
   invalid mutation.
6. Verify the exact scalar image ideal (t), actual primitivity of Theta,
   and the distinction between phi and f5.
7. Keep the nonplane and chi=0 source hypotheses explicit. Do not relabel
   the example as a polynomial Keller counterexample or as a failure of
   an independently proved whole-plane theorem.

Primary formula read in HTML: https://stacks.math.columbia.edu/tag/0C1B,
Section 53.12, particularly the characteristic-zero formula and its
residue-degree hypotheses. The trace, factorization, valuation and ideal
proofs are supplied above without a claimed CAS receipt. The E pole-bound
interface comes from the existing source-labelled E-GENERIC 01--03, with
their current review boundaries. Shared dashboards and concurrent lane
files are not modified.