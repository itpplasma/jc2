# Polynomial transport of a moving source cover: a complete rigidity test

2026-10-04. AUTHOR PROOFS; independent mathematical reconstruction NOT RUN.
Read base: `1aa4ef597de017ab06c362603581bb6e4cd3eca5` in `itpplasma/jc2`.
Consumer: `B0_NEW_GLOBAL_INPUT`. No unrestricted JC2 proof or new minimum-source
exclusion is claimed. All statements below retain their exact hypotheses.

## 0. What this continuation finishes

The boundary-height calculation and fixed-pair action theorem are already on
main at the read base. They are inputs to the strategy audit, not rediscovered
results. The height matrix has the already known Mordell-Weil rank; no independent
upper budget is supplied by its positivity. The fixed-cover action proof uses a
degree-lowering derivative that does not act on a general moving pair cover.

This packet completes one precise proposed repair: allow ANY polynomial drift
of the P-value, and ask for an everywhere-polynomial lift with t-speed one.
The answer is an exact classification, with no bound on the drift's degrees.
Only translated fixed polynomial covers permit such a lift. On an actual Keller
pair these give an explicit inverse. Conversely a genuine polynomial automorphism
already shows that a fixed monic source projection need not admit any such lift.

We also identify the full polynomial core of the unmodified horizontal derivative,
and its exact pole growth, including the special action primitive. Neither is a
proof that the corresponding source is noninvertible.

## 1. Keep the two finite maps distinct

Let S=C[t,s], P,Q in S, and J_(t,s)(P,Q)=kappa in C*. Choose a source frame
in which P is monic of s-degree m>=1. Such a frame exists after a generic linear
source change and a nonzero constant target scaling; transport kappa accordingly.
The theorem may equally be read in any already specified monic frame.

Set

    A0=C[t,P] subset S,        deg(S/A0)=m,
    R=C[P,Q] subset S,        mu=[C(t,s):C(P,Q)].

The map (t,s)->(t,P) is FINITE and usually ramified on the RETAINED source
polar curve P_s=0. Its degree m is not the Keller degree mu. S is finite free
of rank m over A0, with basis 1,s,...,s^(m-1), and is the full integral closure
of A0 in C(t,s). This is NOT the finite normalization of R used in the height
and missing-boundary programme.

For a polynomial a(t,z), the unique lift of partial_t+a(t,z)partial_z through
z=P is

    nabla_a = partial_t + [a(t,P)-P_t]/P_s * partial_s.       (1.1)

It preserves S exactly when P_s divides a(t,P)-P_t. No regularity follows
merely from uniqueness of this field lift.

## 2. Complete classification of polynomial drift repairs

**Theorem 2.1.** For P in C[t,s] monic of degree m>=2 in s, the following
are equivalent:

(a) There exist polynomials a(t,z), b(t,s) such that

    P_t+b P_s=a(t,P).                                    (2.1)

(b) There exist u,v in C[t] and a fixed monic polynomial p in C[s] such that

    P(t,s)=p(s-u(t))+v(t).                               (2.2)

There is no degree bound on a, b, P, u or v. This is a theorem about a MONIC
polynomial family. It does not classify arbitrary nonmonic maps, meromorphic
lifts, or lifts whose t-component vanishes.

### 2.1 Invariance of the entire reduced critical polynomial

Let V=partial_t+b partial_s. Differentiating (2.1) in s gives

    V(P_s)=(a_z(t,P)-b_s) P_s.                          (2.3)

Write P_s=m product_i h_i^(r_i), with the h_i distinct irreducible monic
polynomials in C[t,s]. Each factor is monic: their leading coefficients have
constant product. In characteristic zero, comparing the lowest h_i-order in
(2.3) shows V(h_i) belongs to (h_i). Thus the monic reduced critical polynomial

    c=product_i h_i

also satisfies V(c)=gamma c with gamma polynomial. It is squarefree over C(t)
and has nonzero discriminant Delta(t) in C[t]. Multiplicities r_i have not
been dropped from P; only the discriminant calculation uses the reduced part.

### 2.2 A polynomial logarithmic derivative forces constant discriminant

In a splitting field write the distinct roots of c as alpha_1,...,alpha_n.
Differentiate c(t,alpha_i)=0 and use V(c)=gamma c. Then

    alpha_i'=b(t,alpha_i).

For Delta=product_(i<j)(alpha_i-alpha_j)^2,

    Delta'/Delta
      =2 sum_(i<j) [b(t,alpha_i)-b(t,alpha_j)]/(alpha_i-alpha_j)
      =H(t) in C[t].                                   (2.4)

The last assertion is important: each divided difference is polynomial in its
two roots, the whole sum is symmetric, and the elementary symmetric functions
of the roots are the polynomial coefficients of the MONIC c. No unknown
regularity of an algebraic connection is invoked.

An explicit trace formula confirms it. If b=sum b_k(t)s^k and
p_j=sum_i alpha_i^j (p_0=n), then

    H=sum_(k>=1) b_k [sum_(r=0)^(k-1) p_(k-1-r)p_r - k p_(k-1)].  (2.5)

Now Delta'=H Delta with both H and nonzero Delta polynomial. A nonconstant
Delta has derivative of strictly smaller degree; hence this equality forces
H=0 and Delta in C*. This is a polynomial-degree argument, not an assumption
that a discriminant must be constant.

### 2.3 The critical roots differ by constants

The reduced critical curve c=0 is finite etale over A1_t because its monic
discriminant is a unit. Every connected finite etale cover of the complex affine
line has degree one. For completeness, compactify a connected cover of degree d:
ramification occurs only above infinity, where its total is d-r, r>=1 the number
of infinity points. Riemann-Hurwitz gives 2g-2=-d-r, so d=r=1.
This uses the standard characteristic-zero formula [RH], not JC2.

Consequently c splits as product_i(s-alpha_i(t)) with alpha_i in C[t]. Since
Delta is a nonzero constant, every nonzero difference alpha_i-alpha_j is a
unit of C[t], hence constant. Write alpha_i=u(t)+c_i with c_i in C. Restoring
the fixed multiplicities r_i gives

    P_s=p'(s-u(t))

for a fixed monic degree-m polynomial p. Integrating in s gives (2.2).
The one-distinct-critical-root case is included: its monic linear root is
already polynomial, and there are no difference factors to check.

Conversely, (2.2) satisfies (2.1) with b=u'(t) and a=v'(t). QED.

### 2.4 Every drift and every lift, not just one choice

The equivalence also gives a full parametrization in the admitted form. Put
w=s-u(t), and let C_p(z) be the monic squarefree polynomial whose roots are
all DISTINCT finite critical values of p. Then every polynomial solution of
(2.1), and only those solutions, is given by an arbitrary h in C[t,z]:

    a(t,z)=v'(t)+C_p(z-v(t))*h(t,z),
    b(t,s)=u'(t)+[C_p(p(w))/p'(w)]*h(t,P).             (2.6)

The quotient in brackets is polynomial. At a critical point c of multiplicity
r in p', p(w)-p(c) has multiplicity r+1, so the numerator has sufficient order.
Conversely, evaluating (2.1) at every c forces a(t,v(t)+p(c))=v'(t). The
corresponding distinct linear factors in C[t,z] are pairwise comaximal, so their
product divides a-v'. Division then gives (2.6). This retains repeated critical
points and coincident critical values. There is no remaining higher-drift-degree
classification problem inside this precise polynomial-transport question.

## 3. The Keller consequence, with both inverse compositions

**Corollary 3.1.** Suppose in addition J(P,Q)=kappa!=0. If the polynomial
transport of Theorem 2.1 exists, the original pair is a polynomial automorphism.

Indeed p' has a complex root w0 when m>=2. On s=u(t)+w0, P_s=0 and P_t=v'(t).
The Keller identity gives v'(t) Q_s(t,u(t)+w0)=kappa as an identity in C[t].
Therefore v'(t)=c in C*, so v(t)=ct+d.

Put w=s-u(t), r=P. This is a polynomial coordinate system with Jacobian c:

    t=(r-d-p(w))/c,       s=w+u((r-d-p(w))/c).

In it, write q(r,w) for the original Q. The Jacobian equation is c*q_w=kappa,
so q(r,w)=(kappa/c)w+h(r), h in C[r]. At target coordinates (r,z) define

    w=(c/kappa)(z-h(r)),
    t=(r-d-p(w))/c,
    s=w+u(t).                                           (3.1)

These are the two polynomial inverse coordinates. Substitution first recovers
P=r and Q=z; substitution of r=P(t,s),z=Q(t,s) recovers w=s-u(t), then t,s.
Thus both inverse compositions hold, including all four scalar identities.
If m=1, P=s+v(t) is already a coordinate and the same elementary Jacobian
integration gives the inverse without Theorem 2.1.

This is a sufficient criterion with an exact normal form, NOT a proof that
an arbitrary Keller pair supplies such a transport. The shifted-separated
Keller case is already elementary; the contribution is the all-polynomial-drift
classification that identifies exactly which proposed repairs reach it.

## 4. A Keller automorphism forbids every polynomial drift in its given frame

Use the actual polynomial automorphism from the preceding action packet:

    Q=t+s^2,       P=s+Q^2,       kappa=-1,
    s=P-Q^2,       t=Q-(P-Q^2)^2.                       (4.1)

P is monic of s-degree four:

    P=s^4+2t s^2+s+t^2.

If it had form (2.2), its zero s^3 coefficient would force u(t) to be constant,
after allowing the constant s^3 coefficient of p. Its s^2 coefficient would then
be constant, contrary to 2t. Thus NO polynomial a(t,z), of ANY degree, makes
nabla_a preserve S for this specified monic projection.

This is not a counterexample to JC2 or to Corollary 3.1. It refutes automatic
regularization in a given lawful frame. Other source/target frames may behave
differently; choosing a frame with this property for every hypothetical
counterexample remains an unsupported inverse-level producer.

A second independent check uses the reduced critical discriminant:

    P_s=4s^3+4ts+1,
    disc_s(P_s)=-1024t^3-432.

It is nonconstant, contradicting the necessary constant-discriminant conclusion
(2.4). Both inverse compositions in (4.1) and this discriminant are checked.

## 5. The exact polynomial core with zero target drift

Set nabla=nabla_0=partial_t-(P_t/P_s)partial_s. Define

    S_infty={f in S : nabla^j f belongs to S for every j>=0}.

**Theorem 5.1.** For an actual monic Keller first component P,

    S_infty=C[t,P].                                    (5.1)

More generally the argument needs the geometric integrality of the generic
P-fibre, not the full mate once that fact is supplied. The all-iterate condition
cannot be replaced by a fixed finite derivative cutoff independent of f.

### 5.1 The constant-field premise is proved on the original source

Let k=C(P), L=C(t,s), and k' the algebraic closure of k in L. The normalization
of C[P] in k' is a finite smooth affine curve ring inside S. It is rational:
a suitable affine source line maps dominantly to the curve, and its projective
normalization is dominated by P1. Its units lie in S*=C*, so the affine rational
curve has exactly one puncture and its ring is C[R0] for a polynomial R0 in S.
Write P=h(R0). Then J(P,Q)=h'(R0)J(R0,Q)=kappa makes h'(R0) a unit, so h is
linear. Hence k'=k. This reconstructs the existing generic-fibre lemma rather
than presuming a rational generic P-fibre. The latter need not be rational.

### 5.2 All regular derivatives eliminate every finite ramified exponent

Over an algebraic closure of k, the normal generic P-fibre is finite over A1_t.
At a point above t=a choose a completed uniformizer z with t-a=z^e. This is
permitted in characteristic zero after absorbing a unit into z. The derivation
is (e z^(e-1))^(-1) d/dz.

If a regular f=sum c_j z^j has all iterated derivatives regular, every nonzero
c_j with j not divisible by e is impossible: after n>j/e derivatives it has
nonzero coefficient product_(r=0)^(n-1)(j/e-r) and negative exponent j-ne.
Distinct original exponents cannot cancel this term. Thus f belongs to the
unramified completed subfield at every finite branch, for every conjugate place.

The subextension generated by f has no finite ramification. Normalize A1_t in
that subextension; its connected components are finite etale, hence trivial by
the Riemann-Hurwitz argument of section 2.3. Therefore f belongs to kbar(t).
Descent gives f in k(t), since f is defined over k and the generic fibre is
geometrically integral. Finally f is integral over A0=C[t,P] because f belongs
to S. Normality of A0 gives f in A0. The reverse inclusion follows directly
from nabla(t)=1 and nabla(P)=0. QED.

In particular every C-subalgebra of S preserved by nabla lies inside A0. This is
not an assertion about the original target ring C[P,Q], and A0=S is not inferred.

## 6. The Keller condition forces the poles rather than cancelling them

For any irreducible h dividing P_s, set r=ord_h(P_s)>=1. The equation
P_t Q_s-P_s Q_t=kappa makes P_t a unit at (h). Monicity excludes a nonconstant
factor depending only on t, so h_s is also a unit at the generic point of h.
Consequently

    ord_h(nabla^n s)=1-n(r+1),       n>=1.             (6.1)

Proof: the first derivative is -P_t/P_s, of order -r. If a rational function
has negative h-order k, its s derivative has order k-1 and nonzero leading
coefficient. Multiplying by -P_t/P_s gives order k-r-1; its t derivative has
order at least k-1 and cannot cancel the lower term. Induction proves (6.1).
This retains multiplicities; no assumption of simple polar roots is made.

Thus no finite S-module of rational functions containing s can be preserved
by nabla: its generators would give a lower h-valuation bound, contradicted
by (6.1). The same conclusion holds for a finite A0-module in L containing s.

There is also an exact FIRST-step domain:

    nabla(f) in S  iff  P_s divides f_s.              (6.2)

It follows from coprimality of P_t,P_s and the formula for nabla. For the
actual moment primitive L_s=P_s Q, (6.2) gives nabla L in S. More precisely,

    (nabla L)_s=P_s Q_t-P_t Q_s=-kappa.

Subtracting a polynomial of t from L fixes the integration constant and gives

    nabla L=-kappa s,
    nabla^2 L=kappa P_t/P_s.                          (6.3)

The first derivative is genuinely polynomial. The SECOND one has a pole at
EVERY polar prime h, of exact order r. Thereafter (6.1) gives unbounded poles.
This repairs an overbroad claim that all moment differentiation fails at the
first step, while proving that unrestricted repeated differentiation cannot
remain polynomial even on this distinguished actual-action primitive.

On the full P-equal pair field the corresponding identity is

    nabla_pair Delta L=-kappa(v-u).

Endpoint poles MAY cancel on some particular pair component. No statement
about their absence or exact pairwise orders is inferred from (6.1). The
complete Q-collision divisor, normalization, all critical places and infinity
still have to be retained in any new pairwise comparison.

## 7. Positive and hostile controls

For every m>=2, (P,Q)=(t+s^m,s) is a genuine automorphism. Its zero-drift
horizontal derivative has the poles (6.1), while the polynomial drift a=1
has regular lift partial_t. This separates zero drift from arbitrary drift.
The special L=m*s^(m+1)/(m+1) satisfies (6.3) exactly.

For this same family, f=s^(mN+1) has polynomial derivatives through order N,
but nabla^(N+1)f has a nonzero s^(1-m) pole. Therefore no fixed finite number
of derivative checks certifies membership of S_infty in all source degrees.
This is an all-N proof, not a proposal to run a derivative-order census.

The composite non-Keller P=s^m has nabla=partial_t, so all of S is stable,
including s not in C[t,P]. This tests the constant-field/geometric-integrality
hypothesis in Theorem 5.1; it is not an all-hypotheses counterexample.

## 8. Strategy consequence and exact residual

The height calculation needs an INDEPENDENT, quantitatively strong constraint
on the actual Q-marked boundary. Corrected positivity and the identity
rank(H)=N+n_inf-nu_P-1 do not furnish one. A claimed N-free bound must actually
exclude the N>0 range, not merely omit N typographically.

The action route now has a fully classified regular-polynomial-transport option.
There is no need to search higher drift degrees: all of them are covered by
Theorem 2.1. An unproved regularizing drift cannot serve as the universal source
adapter. The next legitimate action construction must work with the moving
ramified cover and its forced pole terms, or supply a separately justified
change of source/category with both inverse compositions transported.

No new upper height budget, universal nonempty-conductor exclusion, same-centre
R_fin<=0 theorem, I*T=0 theorem, or unrestricted JC2 inverse is proved here.
The finished result is the all-polynomial-drift classification, its conditional
explicit inverse, and the complete polynomial core/pole-growth test.

## 9. Sources, prior art and verification boundary

[RH] Stacks Project, Section 53.12, tag 0C1B and Lemma 53.12.4, tag 0C1F:
https://stacks.math.columbia.edu/tag/0C1B
https://stacks.math.columbia.edu/tag/0C1F
Primary HTML definitions, local differential calculation, characteristic-zero
Riemann-Hurwitz formula and lemma proof read in this pass. The consequence for
finite etale covers of A1 is proved in section 2.3.

Existing source inputs at the pinned read base:
- docs/generic-fiber-mordell-weil.md: generic-fibre constant field and Picard data.
- boundary-heights-residue/result.md and complete-collision-action/result.md
  under research/jobs/B0/structural-global-20261004/: the already completed
  height calculation and the exact moving-cover failure, respectively.
- docs/target.md and docs/agent/repo-safety.md: unchanged target and safe writes.

The height strategy also checks Shioda's primary 1992 note, Mordell-Weil
lattices for higher genus fibration, DOI 10.3792/pjaa.68.247, for its stated
rational-point and trace hypotheses. It is not invoked to create a degree-one
boundary point. The existing integral normalization b*Z_a-d_a*Z_0 is retained.
The fixed-moment paper is not imported as an all-moving-moment theorem.

No historical novelty is claimed for the discriminant, Puiseux, finite-etale,
or differential-algebra mechanisms. The arguments above provide their exact
source adapters. A limited repository search is not a priority search.
Exact algebra tests are supporting evidence, not proofs of the all-degree
statements or independent mathematical reconstruction. See the separate run
receipt for what was actually executed.
