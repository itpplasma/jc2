# The source-gradient lift is explicit; normalization loses its marked information

2026-10-03. AUTHOR ARGUMENT / COMPLETED LINEAR-LIFTING TEST.
Fresh independent mathematical reconstruction NOT RUN. JC2 remains OPEN.
Read base: `888a53d0c20c45166a1574e396a0077d9d284e61`.
Consumer: `B0_NEW_GLOBAL_INPUT`. Direct controller investigation requested by
user; no pending review gate is treated as accepted and no workers are launched.

## 0. What was tested and obtained

This executes the degree-filtered source-gradient design in the residual-cover
`pivot.md`. It does not return only the determinant or a saturated ideal equality.
It solves the specified homogeneous lifting problem completely, constructs the
cyclic obstruction and its two-step quotient presentation, and computes the
kernel created by restriction to every normalized branch.

The exact annihilator of the distinguished gradient class is (Z^nu), where nu
is the ACTUAL loss of degree of the cusp polynomial. On every marked finite,
nonzero target branch, its image has length (max(p,q)-d)_+ ell. In particular,
when d>=max(p,q), the entire distinguished class restricts to zero at all those
branches. This vanishing is automatic from degrees and the chosen target stratum;
it is NOT a source theorem excluding ramification.

Saturating the conormal before applying the map restores conductor information,
but its length is exactly ((max(p,q)-2)ell-e)_+. The calculation reconstructs
the existing local ramification identity; it yields no opposite inequality.
A potentially nonzero Tor term is identified explicitly rather than discarded.

No hypothetical source is excluded. The low degree estimate recovered below
is the elementary Jacobian-bracket estimate, not claimed as new. The new packet
is an explicit interface computation and scope diagnosis, not a historical
priority claim, independent review, or mathematical promotion.

## 1. Unchanged polynomial source and the exact graded presentation

Let P,Q in S=C[x,y] have J(P,Q)=kappa!=0. Retain literal R=C[P,Q] and the
original projective source P2, with affine coordinates x=X/Z,y=Y/Z. Put

    p=deg(P), q=deg(Q), n=p+q-2, B=C[X,Y,Z].

For one fixed target centre (a,b) use P0=P-a,Q0=Q-b. Their degree-p and
degree-q homogenizations are A_h=P_h-a Z^p and C_h=Q_h-b Z^q. These are
homogeneous polynomials; no normalization algebra or source field is replaced.

Choose integers r,s>=1 and beta!=0 and put

    T=Q0^r-beta^r P0^s, D=max(rq,sp), d=deg(T), nu=D-d,
    Z^nu T_h=C_h^r Z^(D-rq)-beta^r A_h^s Z^(D-sp).

Algebraic independence ensures T is nonconstant. In the marked application
1<r<s are coprime, T is the complete reduced generic-centred cusp pullback,
and all its factors and normalizations are retained. The linear algebra also
covers r=1, used only in the automorphism controls.

Set

    M=[[P_h,X, Q_h,X], [P_h,Y, Q_h,Y]],   g=(T_h,X,T_h,Y)^t,
    w1=-beta^r s A_h^(s-1) Z^(D-sp),
    w2= r C_h^(r-1) Z^(D-rq),           w=(w1,w2)^t.

They obey det(M)=kappa Z^n and M w=Z^nu g. At least one component of w is
not divisible by Z: one padding exponent is zero and neither A_h nor C_h is
divisible by Z. Over B[1/Z] the UNIQUE lift of g is

    M^(-1)g = w/Z^nu.                                      (1)

This fixes the degrees too: the rational components have homogeneous degrees
d-p and d-q. There is no freedom to improve this lift by adding a syzygy of M;
M is injective because its determinant is nonzero in the domain B.

Let G=coker[M:B(1-p) direct-sum B(1-q)->B^2], and gamma=[g]. Then

    Ann_B(gamma)=(Z^nu),
    B gamma ~= (B/(Z^nu))(1-d).                            (2)

If nu=0 both sides denote the zero module. Proof: h gamma=0 is equivalent to
h w/Z^nu belonging to B^2. A component of w prime to Z forces Z^nu|h; the
converse follows from M w=Z^nu g. This is the full annihilator, not just a
bound for the Z-power needed to kill one specialization.

The adjugate identity also gives nu<=n. Otherwise cancelling Z^n in
Z^nu adj(M)g=kappa Z^n w would make both components of w divisible by Z.
Thus

    d>=D-p-q+2.                                           (3)

This recovers the elementary bracket degree estimate and is NOT a new inverse
criterion. No degree bound on P,Q, r,s, nu or a hypothetical source is imposed.

There is a complete graded presentation of H=G/B gamma:

    0 -> B(1-D) --(w1,w2,-Z^nu)^t-->
      B(1-p) direct-sum B(1-q) direct-sum B(1-d)
      --[M | g]--> B^2 -> H -> 0.                         (4)

Every relation is a multiple of the one displayed: solve its first two
coefficients by M^(-1), then use (2). The third column is a labelled gradient,
not a freely chosen matrix column. All source integrability equations remain
part of the data. G and H are not asserted to carry derivation actions.

## 2. Restriction: where Tor actually enters

Sheafify (2)-(4) on the original P2. Write I_gamma=~(B gamma), so
I_gamma=O_(nu L_infinity)(1-d). Let rho:Ctilde->P2 be the disjoint union of
complete normalizations of ALL components of T_h=0. No component lies in Z=0.

Since Z is nonzero in the function field of every component, the pulled-back
matrix M is injective over every normalization DVR. Its locally free
resolution therefore shows

    Tor_1^P2(G,O_Ctilde)=0.

The same statement holds for I_gamma, using its Z^nu resolution. These facts
do NOT say that I_gamma->G stays injective after restriction. The quotient H
has the exact derived-restriction sequence

    0 -> Tor_1^P2(H,O_Ctilde) -> rho^*I_gamma
      -> rho^*G -> rho^*H -> 0.                           (5)

In particular the potentially nonzero term is Tor_1 of the QUOTIENT H, not
Tor_1 of G. This distinction is essential for a proposed lifting argument.

At any infinity point xi use X=1 or Y=1 to trivialize the line bundles. Let
V be its normalized DVR, ell=ord_xi(Z)>0 and a0=min(ord_xi(w1),ord_xi(w2)).
The entries of w are regular, so a0>=0. Equation (1), now over Frac(V), gives

    length_V(V[gamma])=(nu ell-a0)_+,
    length_V Tor_1(H,O_Ctilde)_xi=min(nu ell,a0),
    length_V(rho^*G)_xi=n ell.                            (6)

The last equality is the determinant length, not the length of the cyclic
image. For the first, t^j annihilates the class iff j+a0>=nu ell. Subtract
this image length from the domain length nu ell to obtain the Tor length.
These are exact module calculations, including the term that a naive
restriction would discard.

## 3. The complete marked finite-target computation

Use the same clean centre as the source-cross lower-bound packet and the
same cusp parameter z on each normalized component:

    P0=z^r, Q0=beta z^s.

At a marked boundary point in B_fin, z is finite and nonzero. Since
A_h=Z^p P0 and C_h=Z^q Q0 in the chosen projective trivialization,

    ord_xi(w1)=(D-p)ell,
    ord_xi(w2)=(D-q)ell.

Writing h=max(p,q), (6) becomes

    length_V(V[gamma])=(h-d)_+ ell,
    length_V Tor_1(H,O_Ctilde)_xi=min(nu,D-h)ell.            (7)

This holds at EACH marked point, not just after adding lengths. It retains
unramified missing points and every cross-factor branch. It makes no change
of centre and no classification of sources.

In particular, d>=h makes the restricted gradient class vanish at every
B_fin point. The normalization-side lifting condition is then ALREADY true
at those marks. There is no occurrence of the ramification index e or total
conductor c in (7). This observation does not produce a counterexample to an
implication under all Keller hypotheses; it shows exactly what this test
computes and why it supplies no new ramification restriction.

At a point over z=infinity, put e=-ord_xi(z)>0. The formula instead uses

    a0=min((D-p)ell-r(s-1)e,
           (D-q)ell-s(r-1)e).                             (8)

Its nonnegativity follows from the actual polynomial entries w. Use (6) with
this value. Those terms are NOT interchangeable with (7), and are not dropped.
At retained affine points det(M) is a unit, so rho^*G=0.

## 4. Primitive conormal: the conductor is recovered, not bounded

Could division by the common zero of the gradient repair the loss in (7)?
Let b_xi=min(ord_xi T_h,X,ord_xi T_h,Y). A primitive generator of the
saturated gradient line in V^2 is g_hat=t^(-b_xi)g, unique up to a DVR unit.
The actual map is that line's inclusion in rho^*O^2 followed by the quotient
to rho^*G. From (1) its cyclic image length is

    length_V(V[g_hat])=(nu ell+b_xi-a0)_+.                 (9)

For the TOTAL reduced plane curve, including other components, one has

    b_xi=c_xi+ell-1.                                     (10)

Here c_xi is the total conductor exponent. A proof also fixes the chart issue.
In X=1 put u=Z/X, v=Y/X and f(u,v)=T_h(1,v,u). On f=0,

    (T_h,X,T_h,Y)=(-v f_v-u f_u, f_v).

Finite duality for the normalization of the one-dimensional Gorenstein plane
curve gives ord(du/f_v)=-c_xi. Since ord(du)=ell-1 in characteristic zero,
ord(f_v)=c_xi+ell-1. The relation f_u du+f_v dv=0 implies
ord(u f_u)>=ord(f_v)+1, as v is regular on this chart; if dv=0 identically,
f_u=0 on the branch and the conclusion is unchanged. Thus the two entries
have exactly the common order in (10). Use the symmetric chart if X vanishes.

This duality fact is the local residue/conductor input already used in the
source-cross packet; it is reconstructed here, not claimed as a new theorem.
Finite duality background: Stacks 47.15.8. It includes mutual component
contacts in c_xi; self-conductors alone would give the wrong value.

For B_fin the exact Keller differential identity on the COMPLETE cusp is

    alpha=dx/T_y=dz/(kappa beta^(r-1) z^((r-1)(s-1))).

Indeed J(P0,T)=r kappa Q0^(r-1), so dP0=r kappa Q0^(r-1) alpha; insert
P0=z^r and Q0=beta z^s. If z-z(xi) has order e, then ord(alpha)=e-1.
In the infinity chart alpha=-u^(d-3)du/f_v. Consequently

    c_xi=(d-3)ell-e+1,
    b_xi=(d-2)ell-e,
    length_V(V[g_hat])=((h-2)ell-e)_+.                    (11)

The middle expression is nonnegative because the gradient is regular. No
upper bound e<=1 follows. Equation (11) puts e back into the primitive
conormal image, but only through the existing equality. Calling it a lifting
inequality would re-label the missing conductor theorem.

At B_infinity the same calculation uses ord(alpha)=((r-1)(s-1)-1)e-1;
it is not e-1. All these points and all factors remain in the complete data.

## 5. Why the ambient Hilbert function is not the missing comparison

The locally free two-column resolution implies, for every integer k,

    h0(G(k))=2 h0(O(k))-h0(O(k+1-p))-h0(O(k+1-q)).          (12)

This uses H1(P2,O(j))=0, Stacks 30.8.1. The whole graded Hilbert function is
therefore fixed by p,q. It cannot by itself recover a distribution among
specific finite-target and infinite-target branches. The distinguished
cyclic summand adds the explicit degree loss nu through (2); restriction
then loses the amount measured in (6)-(8). There is no hidden dimension
vanishing left to obtain from the displayed two-column linear problem.

This is not a theorem that the FULL integrable matrix contains no useful
information. It does contain the complete polynomial gradients. The scoped
conclusion concerns determinant/Hilbert data, its unique linear lift, and the
specified normalized cyclic images. A new use of the unsaturated extension
class and simultaneous integrability is not refuted by these computations.

## 6. Exact controls, without fictional Keller realizations

A. For every m,n>=1 with n>=2, the actual polynomial automorphism

    P=x+y^m, Q=y+P^n

has inverse y=Q-P^n, x=P-(Q-P^n)^m. Use r=1,s=n,beta=1 only as a control.
Then T=y, d=1, nu=mn-1 and gamma has EXACT Z-nilpotence mn-1. Thus arbitrarily
long nonzero gradient obstructions coexist with all four polynomial inverse
identities. They cannot themselves measure noninvertibility.

B. With P=x+y^m,Q=y, m>=2 and r=2,s=3, the complete cusp has normalization
x=z^2-z^(3m),y=z^3. It has one retained ordinary cusp and one infinity branch.
Put d=3m. The infinity branch has ell=d, e=1 and conductor c=d(d-3); direct
substitution into its gradients gives b=d(d-2)-1. Its primitive conormal image
in rho^*G has length (m-2)d+3, which is positive even though F is an automorphism.
This is an infinity contribution, not a marked finite-target counterexample.
It forbids silently dropping the infinity part of a proposed comparison.

C. The determinant-one matrix

    [[1+xy,-x^2],[y^2,1-xy]]

does not have integrable columns: their curls are x and y (with a fixed sign
convention). The determinant alone must not replace the source gradients.
The whole-plane map (x^2,y) has integrable columns but nonconstant Jacobian;
it must not pass the source adapter. The existing full-J Laurent controls
lack extension of both outputs to S. These controls are not combined.

D. Independent finite DVR linear algebra checks the image and Tor lengths
by ranks of multiplication matrices over Q[t]/(t^L), not by reusing the
valuation formula as its oracle. Cusp-plus-extra-branch controls check that
(10) includes mutual conductor terms. These are local controls only.

## 7. Result, first gap, and the next direction

The proposed LINEAR gradient-lift subproblem is solved: its preimage, exact
annihilator, quotient resolution, normalized image and derived-restriction
kernel are explicit in all degrees. No arbitrary truncation or hypothesis
about a full retained fibre was introduced. These interface theorems require
fresh independent mathematical reconstruction.

The attempted implication from this lift to the marked conductor upper law
has NOT been obtained. The nonprimitive marked image discards e; saturation
puts it back only as the known conductor/ramification equality. Neither a
new source exclusion nor a universal JC2 quantifier is discharged.

Do not commission another determinant, Hilbert-function, or normalized-lift
calculation. The remaining possible repair must use the UNSATURATED extension

    0 -> O_(nu L_infinity)(1-d) -> G -> H -> 0

together with the simultaneous integrability of BOTH columns BEFORE passing
to Ctilde. It must prove an additional inequality on the MARKED distribution
of conormal content b_xi, namely

    sum_(B_fin) b_xi >= (d-2)sum_(B_fin)ell_xi - #B_fin.     (13)

By (11), (13) is exactly R_fin<=0; stating it does not prove it. A useful
continuation must identify an extension-class or source-degree consequence
not determined by (1)-(12), and test that consequence against separate
integrability, whole-plane and retained-ramification controls. No such
additional consequence has been established in this packet. Until it exists,
this is a blocked research direction, not another ready-to-run theorem.

This records where the current pivot stops. It does not refute a future
argument using the full integrable presentation, and it does not turn
independent review of these identities into acceptance of the sign consumer.
