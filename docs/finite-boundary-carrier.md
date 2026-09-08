# One finite carrier for the ENTIRE plane Keller boundary

8 September 2026. Complete author arguments; independent review pending. PROVED HERE does not claim historical priority. These theorems remove a carrier/coherence and missing-sheet bookkeeping gap. They do NOT remove the universal curve-vanishing obstruction and are not a resolution of JC2.

Use the original data and proved normalization of proof.md: R=C[P,Q], S=C[x,y], K subset L, mu=[L:K], A the full finite normalization, X=Spec A, U=Spec S open in X, pi:X to Spec R finite locally free. Let Z=X minus U be the ENTIRE reduced boundary, and I_Z its ideal in A, with I_Z=A when Z is empty.

## 1. Statement: trace poles plus missing unramified sheets

Define, inside L using the nondegenerate field trace,

    A^vee={u in L : Tr(u A) subset R}=Hom_R(A,R),
    Q_F=A^vee/A,
    C_F=Q_F direct-sum A/I_Z.                            (1)

**Theorem B.** For every original plane Keller map, with no degree, properness, birationality or genericity hypothesis:

(a) A subset A^vee subset S and D_i(A) subset A^vee for i=1,2. Thus every first lifted-derivation pole on the normalization has a representative in the fixed finite module Q_F.

(b) C_F is a finite R-module. Unless zero, it is Cohen-Macaulay of pure dimension one. In particular it has no nonzero submodule supported only at finitely many points. Its support is exactly pi(Z), the actual nonproper-value locus.

(c) For every height-one prime p of R, let q run over primes of A above p, let e_q be the DVR ramification index and f_q=[kappa(q):kappa(p)]. Then

    length_Rp (Q_F)_p = sum_q f_q(e_q-1),
    length_Rp (A/I_Z)_p = sum_(q in Z) f_q,
    length_Rp (C_F)_p = sum_(q in Z) e_q f_q
                     = mu - # F^{-1}(geometric generic point of V(p)). (2)

The last count includes ALL source sheets and all residue degrees. Unramified removed sheets contribute through A/I_Z, even though they contribute zero to Q_F.

(d) If h is a reduced equation of pi(Z), every logarithmic target derivation delta with delta(h) in hR has a well-defined action on C_F, satisfying the Leibniz rule over R. This is an actual action of Der_C(-log h), not an action of the full Weyl algebra.

(e) C_F=0 implies mu=1 and the four polynomial identities. More strongly Q_F=0 already implies this. The theorem does NOT prove either vanishing statement.

## 2. Local trace and derivative calculation with every residue degree

We give the local calculation behind the theorem rather than treating a ramification formula as a rank count. At a height-one target prime p, R_p is a DVR and A tensor_R R_p is a finite semilocal normal one-dimensional algebra. Its local factors are DVRs A_q. The characteristic is zero. Residue extensions are separable and all ramification is tame.

After strict henselization and completion of R_p, each factor, with its residue field split, has the form

    k[[z]] subset k[[u]], z=u^e.                         (3)

Here k is a separably closed residue field of characteristic zero. To see the form, choose a uniformizer u in the complete extension. The base uniformizer equals u^e times a unit; the unit has an e-th root by the nonvanishing of e and Hensel's lemma. Absorb that root into u. The residue extension has been split by the unramified base change. Each original q contributes f_q copies. The finite ranks are e_q f_q, so

    mu=sum_(q|p) e_q f_q.                               (4)

The trace on the Kummer basis 1,u,...,u^(e-1) has Tr(u^j)=0 unless e divides j, in which case Tr(u^j)=e z^(j/e). Testing this basis shows that the trace-dual lattice is

    (k[[u]])^vee = u^(1-e) k[[u]].                      (5)

Its quotient by k[[u]] has base-DVR length e-1. Faithful unramified base change and completion preserve the relevant finite lengths, so (5) gives the first identity of (2) with the factors f_q retained.

For a regular target derivation, choose local coordinates z transverse and w along a smooth point of the target divisor, away from the finite exceptional set on that divisor. After an etale residue extension the tangential coefficient derivatives remain regular. The only possible transverse pole in (3) is

    delta(u)=delta(z)/(e u^(e-1)).                       (6)

Thus delta(A_q) is contained in the codifferent lattice A_q^vee. This argument is at the generic divisor; it does not assume that X is smooth at every closed point. The calculation can equally be made in the completed local surface chart with w retained as a coefficient parameter. Its coefficients have no worse transverse pole than e-1.

Normality detects membership in A at its height-one localizations. Membership in A^vee is detected by Tr(ua) in R at all height-one primes of the normal R, for every a in A. Consequently (5)-(6) prove globally that D_i(A) subset A^vee. Similarly A subset A^vee because products of integral elements have integral trace. At every height-one point of the ORIGINAL source U the finite normalization is etale, so e=1 and its codifferent is regular. The normal polynomial ring S is the intersection of its height-one valuation rings inside L; hence A^vee subset S.

No claim is made that iterated derivatives stay in this one lattice. In the transverse model, for e>1,

    partial_z^m(u) = product_(j=0)^(m-1)(1/e-j) u^(1-me), (7)

and all coefficients are nonzero. Pole orders grow indefinitely. The first-derivative carrier is finite; the closure under all coordinate derivatives need not be finite over R.

## 3. Purity and finite generation are proved, not assumed

A is finite locally free over R, so its R-dual A^vee is also finite locally free of rank mu. The trace inclusion gives an exact sequence

    0 -> A -> A^vee -> Q_F -> 0.                        (8)

It is generically an isomorphism. At a closed target point the two left terms are free modules over a regular local ring of dimension two. The depth lemma gives depth(Q_F)>=1 whenever Q_F is nonzero there. Its support has dimension at most one, so it is Cohen-Macaulay there. At a height-one point its nonzero localization has finite length by (5). It has no embedded point components. Its support is the discriminant locus, by the finite locally free trace criterion.

By proof.md, Z is a pure curve when nonempty. Its reduced ring A/I_Z is finite over R and reduced, with all minimal components of dimension one. At a closed target point choose an element of its maximal ideal avoiding the finitely many contracted generic primes of these components. It is a nonzerodivisor on the reduced module A/I_Z. Thus this module too has depth at least one and is Cohen-Macaulay of dimension one. Its support is pi(Z). The branch locus is contained in pi(Z), so the support of their direct sum is exactly pi(Z).

A finite module all of whose associated primes have height one has no nonzero point-supported submodule: such a submodule would have a maximal associated prime, which would also be associated to the original module. This proves the last assertion of (b).

This purity statement concerns C_F itself. An arbitrary QUOTIENT of C_F can acquire point-supported pieces; purity is not automatically a carried invariant of a proposed quotient induction.

## 4. Exact missing-sheet lengths

At a height-one target prime, the reduced boundary quotient is the sum of residue fields kappa(q) at exactly the removed q. Its R_p-length is sum_(q in Z) f_q. Every ramified q is removed, since pi is etale on U. Every retained source q has e_q=1. Add this boundary length to the codifferent length from (5) to obtain

    sum_all f_q(e_q-1)+sum_removed f_q
       =sum_removed e_q f_q.

By (4), the last sum equals mu minus sum_retained f_q. After passing to an algebraic closure of kappa(p), an unramified source component with residue degree f_q gives exactly f_q distinct points. This proves the final equality in (2).

There is therefore a single fixed finite module counting the ENTIRE missing geometric fiber, not only its ramified part. No S/R coherence is used: S/R has a generic rank obstruction when mu>1 and is not this module. The trace-zero direct summand of A has generic rank mu-1 and is not this module either.

## 5. The actual parameter action and the first protected-induction failure

Let f be a squarefree equation for the reduced branch locus, f=1 if empty. Such an equation exists because R is a UFD and the nonzero discriminant ideal is locally principal. Let

    Theta_A={delta in Der_C(R): its field lift preserves A}.

**Theorem L.**

    Theta_A=Der_C(-log f).                              (9)

For necessity, at a generic branch divisor there is a q with e>1. If delta(z) is a unit at the corresponding target DVR, (6) has negative valuation and the lift cannot preserve A. Thus delta(z) must be divisible by z at every branch prime. This is precisely logarithmic tangency to reduced f.

Conversely logarithmic tangency makes (6) regular at every ramified q; unramified q impose no restriction. The tangential extension is regular after the residue-etale base change. Intersect the height-one valuation rings of normal A to conclude that the lift preserves A globally. This also handles possible singular closed points of X without assuming they disappear.

Equation (9) is an equality with a concrete finite module:

    Der(-log f)=ker(R^2 -> R/(f)),
    (a,b) |-> a f_r+b f_s mod f.                        (10)

In the plane this kernel is locally free of rank two. One proof is the depth lemma: the image in R/(f) has only height-one associated primes and depth at least one at every closed point; the kernel has depth two over the regular local surface ring and is free by the regular-local projective-dimension formula. Equivalently it is a reflexive module on a regular surface. At a generic smooth point of a branch component its frame is (z partial_z, partial_w), so its determinant submodule in wedge^2 Der(R)=R is locally generated by z. Thus the determinant divisor of (10) is the reduced branch divisor. No global basis theorem is required.

Now h is a reduced equation of pi(Z), so every derivation logarithmic along h is also logarithmic along f. Its lift preserves A. It preserves I_Z too. Indeed hA is a differential ideal, and in characteristic zero its radical and its finitely many minimal primes are differential ideals; localizing at a minimal prime proves this without assuming that components move continuously. The boundary ideal is the intersection of the selected height-one boundary primes among those above h, since Z is pure, reduced and contains all their specializations. It is therefore stable.

The trace identity from proof.md shows that such a derivation preserves A^vee: for u in A^vee and a in A,

    Tr((delta u)a)=delta Tr(ua)-Tr(u delta a) in R.

Thus it acts on both quotients in (1), with the Leibniz rule, and establishes (d).

This is the ACTUAL available ring/module/parameter interface. It is not a Weyl action: logarithmic derivations preserve the nonunit ideal hR. In particular their differential-operator algebra is not being assumed simple.

A central-scalar pencil shows why the Stafford parameter argument does not automatically transfer. At a ramified divisor the lift of delta+t epsilon is regular exactly when

    overline{delta(z)}+t overline{epsilon(z)}=0 in kappa(p).

If epsilon is transverse, at most ONE scalar t is good, and there may be none if the required residue-field ratio is not constant. Stafford's activated generating pencils have only finitely many BAD scalars; here the condition may have only finitely many GOOD scalars. Choosing a tangent pencil preserves the old branch ideal rather than deleting it. This is the first failed implication, not a failure to find a finite carrier.

## 6. A precise canonical-divisor consequence

**Theorem K.** The divisor class group Cl(X) is freely generated by the irreducible components E_j of Z. For omega=pi^*(dr wedge ds),

    div_X(omega)=sum_j(e_j-1) E_j.                     (11)

Consequently, if the canonical divisor class of X is torsion, F is a polynomial automorphism.

For generation, restrict a Weil divisor to the factorial open U=A^2; it is principal there. Subtract that principal divisor on X to leave a divisor supported on Z. For independence, a principal divisor supported on Z restricts to a rational function with zero divisor on U. Normal factoriality puts both the function and its inverse in S, so it is a nonzero scalar. Its divisor on X is zero. Thus the E_j give a free basis, not merely generators.

The rational form omega equals kappa dx wedge dy on U. Hence it has zero order on all source divisors. At a boundary prime finite over a target divisor, (3) gives order e_j-1, proving (11). This computes the canonical Weil class on normal X; global smoothness is not assumed.

If that class is torsion, its coordinates in the free basis all vanish. Then every e_j=1. Formula (2) makes Q_F vanish generically on every possible curve component. Its purity from (8) makes it zero, and the trace discriminant criterion makes pi finite etale. The terminal consumer in proof.md finishes all four identities. In particular a globally complete-intersection normalization, whose dualizing sheaf has trivial class, cannot produce a counterexample. Local Gorensteinness or smoothness alone does NOT imply triviality of the canonical class.

The theorem does not prove that K_X is torsion. Its effect is to prohibit cancellation of different boundary coefficients in that class, not to eliminate the actual boundary.

## 7. Why this is plane-specific, and the exact higher-dimensional control

Normality implies Cohen-Macaulayness automatically only up to dimension two. The depth arguments make C_F a CURVE module on a plane and make (10) locally free on a regular surface. In three dimensions an arbitrary normal normalization need not be Cohen-Macaulay and the carrier need not be a curve.

Nevertheless, the ORIGINAL three-variable control in control-normalization.md has a smooth globally free rank-three normalization, so it satisfies the finite-flat premises anyway. On its c!=0 chart the equation is g(t)=ct^3-2t^2+bt-2a=0. At a generic discriminant point it has one double root and one simple root. The double-root branch is removed (x=2/g' has a pole) with e=2,f=1; the simple-root branch is retained. Accordingly the local trace quotient has length one, the reduced missing-boundary quotient has length one, and C_F has length TWO, equal to 3-1. The lifted partial_a has the exact pole proved in that file.

Thus the local formulas and logarithmic action survive the negative control, as they should. The genuinely plane-specific CM-curve conclusion has not been turned into vanishing. No claim of a protected support induction P_h is made: the required source of a curve-removing operation on the SAME map remains OPEN.
