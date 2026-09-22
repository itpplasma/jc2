# An exact finite-jet gate for the actual compact connection orbit

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Author: GPT-6 Astra Pro. Novelty not established.
Frozen mathematical source: jc2@50c46eed43197980aaa16fbeba090eb56241fff3.

This is a finite source-algebra test for the retained-cycle detection
condition, not a proof that the test succeeds for every Keller source.
It removes the previously unspecified jet cutoff: the connection trace
itself supplies the exact cutoff. It does not replace a failed test by a
claim of JC2. No authoritative status or earlier review is changed.

## 1. Source and exact inputs

Use the actual reselected polynomial pair from the parent proof:

    S=C[x,y],  Jac(u,v)=1,  B=C[u],  K=C(u),
    delta=Jac(u,-),  epsilon=Jac(-v,-),
    H=S/delta(S),  nabla[a]=[epsilon(a)].

Every original affine fibre of u is smooth and irreducible. The parent
Kaliman review supplies B-torsion-freeness of H; it is used only when
identifying literal submodules with their generic images below.
The identities epsilon(u)=1, epsilon(v)=0, delta(u)=0, delta(v)=1 and
[epsilon,delta]=0 hold on this same S. No missing divisor is inverted in S.

Let V be a connection-stable K-subspace of H_K of finite positive dimension
r whose basis e_1,...,e_r consists of classes of polynomials f_1,...,f_r in S.
For the application V=K N_+, where N_+ is the actual positive adjoint orbit;
the parent result supplies 0<r<=2g under hypothetical noninvertibility.
The basis can be selected from polynomial positive iterates.
Write, with COLUMN conventions,

    nabla e_j = sum_i e_i C_ij(u),     C in Mat_r(K).       (1)

The data in (1) must be actual quotient identities. One exact certificate
is a common q in B minus {0} and polynomials b_j in S with

    q epsilon(f_j) - sum_i (q C_ij) f_i = delta(b_j),     (2)

where q C_ij are polynomial. Existence of such certificates follows from
(1) and localization of the B-module H; no target-ring descent is used.
The independence of the e_i is an additional required input, not a result
of (2). In particular a guessed matrix and dependent representatives are
not an admitted connection basis.

Fix c in C, z=u-c, A_c=S/zS, and

    Q_c=A_c/delta_c(A_c),   b_c=dim_C Q_c,
    O_c=C[u]_(u-c),        H_c=H tensor_B O_c.

The derivation delta_c is induced by delta. Since the original fibre is a
smooth affine curve and dv freely generates its relative differentials,
Q_c is exactly H1_dR(X_c/C), and is finite-dimensional. It is a quotient
VECTOR SPACE, not a quotient ring. Nothing asserts that the adjoint module
injects into Q_c merely because it injects into A_c.

Choose any C-basis of Q_c, with coordinates denoted coord_c. Define the
formal b_c-by-r source observer

    J_c(t) = sum_(n>=0) t^n J_(c,n),
    column_j J_(c,n) = coord_c([epsilon^n(f_j) mod z])/n!. (3)

All derivatives and reductions in (3) are in the original source.
The theorem can equivalently be stated without choosing a basis, using
exterior powers of Q_c[[t]]. A concrete exact computation must provide
valid reduction and independence certificates for the chosen Q_c basis.
No numerical period evaluation is part of (3).

## 2. Main finite-gate theorem

Put h_c(t)=tr C(c+t), a rational Laurent germ.

**Theorem FG.** Full column rank of J_c over C((t)) is decided as follows.

1. If b_c<r, it fails.
2. If h_c has a pole of order greater than one, or its residue m_c is
   not a nonnegative integer, it fails. Set m_c=0 when h_c is regular.
3. Otherwise form the polynomial matrix

       J_c^{[m_c]}(t)=sum_(n=0)^(m_c) t^n J_(c,n).

   Full column rank holds if and only if at least one r-by-r minor of
   this polynomial matrix has a NONZERO coefficient of t^(m_c).

When the test succeeds, every h in H_c whose generic class lies in V
has, in the basis e_i, coordinates with valuation at least -m_c. This
bound holds for all actual positive iterates simultaneously. Thus H_c
intersect V is a finite ordinary connection lattice.

When the test fails, the full retained-cycle rank condition fails at c;
the test does NOT conclude that the actual orbit has unbounded poles or
that a Keller counterexample exists. Such converses require additional
source/intermediate-extension results with their own review boundary.

The cutoff is input-dependent but exact and known BEFORE any Taylor
search. It need not be bounded by rank or by the degree of u alone.
Trace compatibility in step 2 is only necessary, not sufficient.

## 3. Formal source trivialization, proved in the literal ring

For every M>=1 set

    T_M(f)=sum_(n=0)^(M-1) t^n (epsilon^n(f) mod z)/n!
            in A_c[t]/(t^M).                           (4)

The iterated Leibniz rule proves that T_M is a C-algebra homomorphism.
Since epsilon(z)=1 and epsilon^2(z)=0, T_M(z)=t, so it induces

    S/z^M S -> A_c[t]/(t^M).                            (5)

This map is an isomorphism. On the associated gradeds for the z and t
filtrations it is the identity: T_M(z^j f)=t^j T_M(f), whose degree-j
coefficient is f mod z. Injectivity follows by taking the first nonzero
z-adic term, and surjectivity follows by correcting one coefficient at a
time, lifting it from A_c to S. Both filtrations have length M. This is
an exact finite-ring proof, not convergence of a formal flow on the plane.

Commutation of delta and epsilon implies

    T_M(delta f)=delta_c(T_M(f)),                       (6)

where the right side acts coefficientwise. Surjectivity of (5) therefore
identifies their images and gives compatible B-module isomorphisms

    H/z^M H = S/(delta S+z^M S)
              ~= Q_c tensor_C C[t]/(t^M).              (7)

The parameter u acts on the right by c+t. Localizing by any p(u) with
p(c)!=0 makes no change to these quotients. Taking inverse limits gives

    H_c completion ~= Q_c[[t]].                        (8)

This asserts an isomorphism of COMPLETIONS, not injectivity into the
completion. Its kernel on H_c is precisely intersection_M z^M H_c.
Completion can annihilate a nonzero module in this nonfinite setting.

Ordinary differentiation does NOT act on C[t]/(t^M). The correct finite
identity is derivative T_(M+1)(f)=T_M(epsilon f) modulo t^M. On the inverse
limit it gives a well-defined connection and

    T(nabla h)=(d/dt)T(h),   T(p(u)h)=p(c+t)T(h).        (9)

Inverting nonzero polynomials in u extends this map to

    H_K -> Q_c((t)).                                   (10)

This is lawful since every nonzero p(c+t) is invertible in C((t)).
No injectivity of (10), and no descent of its local kernel to K, is assumed.
Applying (9)-(10) to (1) proves the EXACT formal equation

    J_c'=J_c C(c+t).                                   (11)

Thus the Taylor observer is not an arbitrary finite jet matrix.
Its differential equation controls every omitted coefficient.

## 4. Why the trace gives a stopping bound

For any selection I of r rows let D_I(t)=det (J_c)_I(t).
The determinant derivative identity, applied over the field C((t)), gives

    D_I'=h_c D_I.                                     (12)

This remains true when D_I=0; one may prove it by the multilinear
expansion of the determinant, without dividing by D_I.

If D_I is a nonzero power series, write D_I=t^m a(t), where m is a
nonnegative integer and a(0)!=0. Then

    h_c = D_I'/D_I = m/t + a'/a.                       (13)

It has no pole of order greater than one, and its residue is m. This
proves the failure criteria in steps 1-2 and, more importantly, proves
that EVERY nonzero maximal minor has EXACT order m_c. In step 3 a minor
therefore vanishes identically if its coefficient at that order vanishes.
That coefficient depends only on the matrix entries through order m_c,
which proves the finite equivalence. No uniqueness theorem beyond the
identity (13), and no unproved effective formal normal form, is needed.

A rank-only bound would be false: J=(t^M), C=(M/t) has rank one and first
nonzero determinant coefficient at arbitrary M. The input trace records M.
For C=0 and J=diag(1,0), the trace is admissible but every maximal minor
is zero; trace compatibility alone cannot produce detection.

## 5. From the finite certificate to all-order source pole bounds

Assume a maximal minor Q of J_c has order m_c. Let h in H_c have generic
class sum_i q_i(u)e_i in V. Each q_i belongs to K. Its Taylor image in (8)
has coefficients in Q_c[[t]], because h belongs to the LITERAL H_c.
Restrict its coordinates to the selected rows to obtain p_h(t) in C[[t]]^r.
Equation (10) gives

    Q(t) q(c+t)=p_h(t),
    q(c+t)=adj(Q(t)) p_h(t)/det Q(t).                   (14)

All entries of the adjugate and p_h are power series; hence every q_i has
valuation at least -m_c. For rational q_i this is exactly the algebraic
(u-c)-valuation. Neither the coefficients of Q nor its inverse need be
rational functions. The coordinates whose valuations are bounded already
are rational, by their original definition in V.

Using the source torsion-free injection, H_c intersect V is therefore
contained in z^(-m_c) O_c^r. It is an O_c-submodule of this finite free
module, hence finite by Noetherianity. It is connection-stable because
both H_c and V are stable and differentiation preserves O_c. Consequently
it is an ordinary algebraic connection lattice, not just a formal one.

For the positive orbit, all its generators and iterates belong to H_c.
The bound thus applies to every order without more computations. The
finite set Sigma of poles of C and the initial orbit coordinates is
already supplied by the parent proof. If FG succeeds at every c in Sigma,
the literal N_+ is finite over B; the reviewed finite-connection consumer
contradicts its nonvanishing. This is a COMPLETE conditional assembly,
not a theorem that the finitely many tests succeed for every source.

The proof of (14) is algebraic and rederives the retained-period bound
without requiring periods or the newer compact intermediate-extension
packet. The latter's monodromy equivalence has a separate author/review
boundary and is not an input here.

## 6. Exact relation to the retained-cycle condition

On the original smooth affine curve, integration identifies Q_c with the
dual of H_1(X_c,C). This is the usual algebraic de Rham comparison used in
the retained-cycle packet. Transport a compact cycle by the local flow of
epsilon. Differentiation of integral f dv gives integral epsilon(f) dv
because epsilon(v)=0. Therefore the Taylor series of its period is exactly
its special-fibre integration functional applied to (4).

In bases the analytic period matrix equals L J_c(t), where L is the
constant invertible special-fibre period pairing matrix. Thus their ranks
agree. This paragraph identifies the pre-existing analytic condition;
the finite gate, its pole-bound proof, and their literal source maps in
Sections 1-5 do not need this comparison as a separate analytic import.

In particular failure of the gate isolates a nonzero formal differential
kernel in V tensor_K C((t)). Such a kernel need not descend to K. It must
not be replaced by a rationally defined class or a source-polynomial
primitive without another theorem.

## 7. Controls and coordinate-change boundary

The punctured elliptic control in the parent retained-cycle packet has
u=y^2-x^3, v=x and e=[1/y] with nabla e=-e/(6u). It is NOT a polynomial
Keller pair on A2. At c=0 its trace residue is -1/6, so FG rules out any
nonzero holomorphic rank-one observer. On the actual special normalization
x=s^2,y=s^3, (1/y)dv=2s^(-2)ds=d(-2/s); the transported period is indeed
zero. No completion-vanishing shortcut or false rank promotion occurs.

For the Jordan system C=[[0,1],[0,0]]/t, the constant observer
J=[[0,1],[0,2]] has rank one, despite compatible trace zero. The nonidentity
unipotent mode remains invisible. This is a differential-module control,
not a constructed Keller source.

The source assumption on h in (14) is essential. With J=(t), C=(1/t),
a formal vector t^(-2)e has observer t^(-1), not a power series. Its poles
are therefore not bounded by (14); it is outside the required H_c image.

Changing only the mate cannot improve the gate. For v'=v+p(u),

    epsilon'=epsilon-p'(u)delta.

It induces EXACTLY the same connection on H. On the generic u-curve,
p(u) is a constant, so adding it does not change the poles of v or their
orders. The complete marking, fixed adjoints, N_+, and V are unchanged.
A useful target-reselection must change u and rebuild its module; the
old obstruction cannot be removed by a same-u mate shear.

This invariance is algebraic, not an assertion that a generic choice of a
new u avoids bad loci. No openness/constructibility theorem for the new
coordinate family is provided. Good ordinary-lattice vectors in a fixed
connection can themselves form a proper subspace.

## 8. Reproducibility, ancestry, and remaining proof obligation

`check_exact.py` compares source Taylor derivatives against the explicit
polynomial flow of a nonlinear plane automorphism; checks multiplication,
delta descent, factorials and the precision-lowering derivative rule;
and tests nontrivial quotient, delayed determinant, trace, Jordan,
fractional, gauge and initial-section controls by independent formulas.
It also verifies the actual punctured elliptic recurrence and its special
fibre primitive. Those checks calibrate the formulas; they do not prove
universal source detection or certify an arbitrary cohomology basis.

The determinant identity is the classical Abel-Liouville/Jacobi identity;
formal Taylor trivialization is the standard derivation-with-a-slice
construction. The contribution claimed here is the explicit original-source
quotient map and the resulting exact finite cutoff for the JC2 observer,
not invention of those general identities or a literature priority claim.

Source and dependency boundary at the frozen revision:
- ../proof.md and ../review-astra/review.md: rebuilt source and torsion-free
  positive-orbit reduction;
- ../retained-cycle-bound/proof.md: detection formulation and the separate
  punctured elliptic control (AUTHOR-PROOF at its addition);
- ../../finite-connection-consumer-low/proof.md and its scoped review:
  finite stable modules vanish;
- ../../adjoint-connection-orbit-low/: polynomial representatives and
  compact generic rank, as consumed by the parent restart.

The curve identification Q_c=H1_dR(X_c) and its finite dimension are the
dimension-two inputs. The three-dimensional control has surface fibres; a
single-derivation cokernel is not their full relative H1. The terminal
consumer also uses the two-dimensional polynomial coframe. The argument
therefore does not exclude that higher-dimensional control.

The proof obligations still OPEN are substantive: on every hypothetical
source either prove these finitely specified maximal minors nonzero at
all relevant c, or supply a different nonzero ordinary compact submodule.
Neither the finite adjoint carrier nor unit-ideal generation proves that.
A finite gate makes a certificate checkable; it does not manufacture it.

No independent review, Lean build, universal pole theorem, JC2 conclusion,
or authoritative graph promotion is claimed. This directory alone is owned
by the present contribution; concurrent packets are preserved unchanged.
