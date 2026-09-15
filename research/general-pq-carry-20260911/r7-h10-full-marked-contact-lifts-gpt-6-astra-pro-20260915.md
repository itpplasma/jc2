# H10: sourced contacts lift to the full marked polynomial space

**AUTHOR PROOF / exact fixed-system controls; independent review pending.**
**The full H10 A/B compatibility systems remain OPEN.**
GPT-6 Astra Pro, 15 September 2026.
Branch: worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915.
Parent: e0cbd81d15aeaf16803b8d381aac87ed5b49eeac.
Main read at 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

## Working packet

TERMINAL CLAIM: decide the full R6 system (18) on A and B with all
homogeneous window equations, exact plane descent and nonzero source.
NEW FIXED SYSTEM DECIDED: both full outer faces, common H,c, finite
Newton cut, secondary Newton cuts at every relevant nonzero root, the
ENTIRE sourced contact, and the two marked source scalars. This relaxation
is NONEMPTY at (2,7) and (3,7). It is not the complete system (18).
FIRST GAP: the omitted homogeneous window equations; explicit witnesses
below fail them. No implication from the relaxation to (18) is asserted.
FALSIFIER: a reconstructed coefficient outside plane support, wrong face,
missing negative row, wrong contact/source scalar, or arithmetic using only
one conjugate rather than the specified number field.
FORBIDDEN: a contact is a full Keller pair; a consistent linear reduction
proves the nonlinear windows; generic rank removes zero strata; a fixed
choice beta=c=1 is a normalization of every full-system point.
CHECK: check_r7_h10_full_marked_contact_lifts.py. Deterministic exact
number-field elimination, with a separate expanded-plane-coefficient oracle.

The R6 row theorem and first-source-window equivalence, H9 (R4.8)-(R4.9),
and the family-C review are inputs at their reviewed literal H5 scopes.
Sources are research/general-pq-carry-20260911/r6-h10-two-endpoints-gpt-6-
astra-pro-20260915.md, its -first-source-jets.md companion; r3-h9-universal-
pole-lemma-gpt-6-astra-pro-20260914.md sections 10-12; and controller-uniform/
reviews/r7-h10-family-c-three-notes-opus.md. The new controls do not weaken
those statements. They identify why local/contact information cannot be
substituted for the homogeneous windows.

## 1. Exact coefficient space and stronger linear cuts

Write x=u t^2, y=t^-1 and, for h=m,n,

    Q_h=sum_(ell=-3h)^(6h) P_(h,ell)(u)t^ell,
    P_(h,ell)=u^q(u-1)^v sum_(r=0)^D a_(h,ell,r)(u-1)^r,
    q=max(0,ceil(ell/2)), v=max(0,3ell-3h),
    D=6h+2ell-q-v.                                      (1)

Fix a_D=[z^ell]K_c^h in every row and a_0=[z^ell]H^h for ell>=h,
where K_c=(z-c)^6(z-4c)^3/z^3. The overlap at ell=6h is the monic one;
the row ell=-3h has only a_D. No other a is assumed nonzero.
There are N_h=(69h^2-13h)/2 free coordinates at fixed H,c.

Put f_h(delta,z)=delta^(3h)Q_h(1+delta,z/delta^3), and f_(h,r)=[delta^r]f_h.
In the primary chart delta=T^-1 the actual polynomial is
T^(3h) f_h(T^-1,z). At a repeated root beta, the reviewed direct-contact
normal is (a,b)=(n-m,n), and its pole weight is h. Therefore the necessary
secondary Newton conditions are

    ord_(z=beta) f_(h,r) >=
       max(0,ceil((n(3h-r)-h)/(n-m))),  0<=r<3h.          (2)

Every larger r has an automatic nonpositive lower bound. In family A,
the additional simple nonzero root alpha*beta supplies the additional
necessary cut

    ord_(z=alpha*beta) f_(h,r) >= max(0,h-r).            (3)

Indeed the simple-root secondary graph first edge is of slope one; there
is no possible preceding break of greater slope. These are necessary
cuts on actual full solutions, not a claim that the cuts imply a solution.

In the computations ONLY, set beta=c=1. On A work in Q(sqrt(-15)) with
alpha=(5+sqrt(-15))/4 and H=z(z-1)^4(z-alpha). On B take H=z(z-1)^5.
This is a chosen family of controls; it does not delete other beta/c
parameters from the terminal problem. Both conjugate A labels are covered
by exact arithmetic in the quadratic field. The coefficient matrix for
(2)-(3) is linear in every free coordinate of (1), and all its entries
belong to that field (or Q on B). Exact elimination gives:

    family h     free coordinates   rank of (2)-(3)   remaining
    A      2           125                 22             103
    A      7          1645                295            1350
    B      3           291                 60             231
    B      7          1645                340            1305

All residual right-hand sides vanish. These are exact finite ranks,
not an extrapolation to arbitrary m or a dimension of the Keller locus.

## 2. Entire sourced contacts, not just their leading monomials

Use eta=z-1. A contact is a polynomial in eta,T extracted at pole
weight b*i-a*k=h from a monomial eta^k T^i. Put d=1-alpha on A.
At (m,n)=(2,7), prescribe the complete contact polynomials

    F_c=d^m eta^(4m)T^(3m)+eta T,
    G_c=sum_(j=0)^4 binom(n/m,j)d^(n-mj)
                        eta^(4n-nj)T^(3n-(n-m)j).       (4)

They obey J_(eta,T)(F_c,G_c)=-kappa_A T, where

    kappa_A=-binom(7/2,4)/d
           =35(1-sqrt(-15))/512 !=0.                   (5)

At (m,n)=(3,7), use the cubic field Q(b) with

    162b^3-162b^2+45b-4=0,
    C_j(b)=[t^j](1+t+bt^2)^(7/3).

Prescribe

    F_c=eta^15 T^9+eta^8 T^5+b eta T,
    G_c=sum_(j=0)^5 C_j(b) eta^(35-7j)T^(21-4j).         (6)

The entire Jacobian is -kappa_B T, with

    kappa_B=-b C_5(b)
           =-28/2187+98b/729-98b^2/243 !=0.             (7)

The cubic is irreducible over Q, and the source has no common factor with
it, as can also be verified by the Euclidean algorithm. Consequently the
construction works for ALL three conjugate roots, not just a numerical
approximation to a chosen real root. The relations (4)-(7) are exact
contact identities; no root multiplicity or intermediate coefficient is
selected by an unproved generic argument.

Appending the exposed contact coefficients to (2)-(3) is still linear in
the global coordinates (1). Exact combined ranks and affine dimensions are

    family h        rank including contact       remaining
    A      2                  23                    102
    A      7                 299                   1346
    B      3                  62                    229
    B      7                 345                   1300.

In all four systems the augmented matrix has the same rank. The checker
uses the least indexed nonzero column as its pivot, processes equations
in the displayed jet/root/contact order, sets every nonpivot coordinate
to zero, and back-substitutes. This uniquely specified computation is an
explicit algebraic witness construction, not just a Groebner input.
It then expands (1) into actual coefficients x^i y^(2i-ell).

## 3. Both marked source scalars can also be prescribed

This step is a small symbolic theorem, not a new search. For any pair
with the above marks and contacts define L_f(F,G)=[t^0]J_xy(F,G)(1,t).
The reviewed chain rule identifies L_f with the finite coefficient
[delta^E z^0]O_delta, E=3(m+n)-2. The corresponding infinity coefficient
is -J_xy(F,G)(0,0), at epsilon^I z^0, I=6(m+n)+1.

Let u=xy^2. The following three actual plane-polynomial variations lie
strictly below the outer faces and below the entire secondary contacts:

    p=x(u-1)^6           in the F difference space,
    q_f=y^(m-1)(u-1)     in the G difference space,
    q_0=y(u-1)^2         in the G difference space.       (8)

They preserve the full finite H^h faces too. In the primary coordinates,
p=z^2(1+T^-1), and q_f=z^(-(m-1))T^(-3(m-1)-1).
The expression for q_0 is z^-1 T^-5. Thus each has regular coefficients
at the nonzero roots and strictly smaller contact weight. This also checks
that every negative mode is retained rather than discarded.

First replace F by F+(1-F_x(0,0))*p. Since p_x(0,0)=1, the new F_x(0,0)
is one. Its row P_(m,m)(1)=H_1^m is unchanged, where H_1=[z]H!=0.
From the literal toric bracket one gets

    L_f(F,q_f)=m H_1^m !=0,  L_f(F,q_0)=0,
    J_xy(F,q_0)(0,0)=1.                                (9)

For example q_f has only t^(1-m) row u-1, with value zero and derivative
one at u=1, so the only contribution is m*P_(m,m)(1).
Both the value and derivative of q_0 at u=1 vanish. At the origin q_0
has gradient (0,1), proving the last identity after the F normalization.

Therefore, for the SAME nonzero contact source kappa, replace successively

    G <- G+(kappa-L_f(F,G))/(m H_1^m)*q_f;
    G <- G+(kappa-J_xy(F,G)(0,0))*q_0.                  (10)

All denominators are proved units at every retained conjugate. After (10)

    L_f(F,G)=J_xy(F,G)(0,0)=kappa !=0.                 (11)

Both sourced scalars now agree, but the rest of each source order and
the homogeneous windows are NOT asserted zero. The entire contact still
has Jacobian -kappa T. Thus (1)-(11) define a nonempty relaxation of the
requested full system, with all its polynomial supports and full faces.

## 4. Independent plane replay and first failed rows

The checker rederives the following from the EXPANDED coefficients only:
plane support; the entire top and infinity faces; every negative finite
power cancellation; the complete H^h finite face; all cuts (2)-(3);
the exposed full contact; both scalars (11); and the actual window rows.
The construction's jet-matrix equations are not used as this oracle.

Every check is repeated after the three modifications (8)-(10).
The resulting first nonzero homogeneous rows include

    A finite:   [delta^1 z^8]O_delta
                 =(427546875-114778125 sqrt(-15))/2048;
    A infinity: [epsilon^1 z^-21]O_inf=-15188870766450010226688;
    B finite:   [delta^2 z^9]O_delta=312984;
    B infinity: [epsilon^1 z^-21]O_inf=-139676080144656514601189376.

At B the complete finite rows zero and one vanish; at A row zero vanishes.
These displayed coefficients are nonzero in EVERY conjugate field.
Consequently neither pair is a Keller pair or a point of system (18).
This is an explicit failure, not a timeout, probabilistic test, or a
reason to delete the witness's coefficient stratum.

Final run: 27,146 exact coefficient/divisibility audits PASS, plus contact,
source-scalar and window checks, in 24.022 seconds; cap 55 seconds.
An initial oracle incorrectly compared a SymPy algebraic-field zero to
the Python integer 0 (that comparison is false). Replacing it by the
field's zero fixed the harness; no mathematical prediction changed.
No rational Groebner basis, independent referee or repository gate ran.

The executable emits the complete sparse plane coefficients as
r7_h10_contact_lift_A.json and r7_h10_contact_lift_B.json. Each entry is
[i,j,[c0,c1,...]], meaning (c0+c1*theta+...)x^i y^j; theta=sqrt(-15) on A
and the specified cubic root b on B. Their SHA256 digests are

    A 5bdfe1086c60b524761345f0b557c258237a55763a769c85981b9ce7bee2df4c
    B aa2477788c27576f4a68ac49aeb88bfb71488dfec856eeb6306bb429967af3aa.

## Controls and first gap

This control is stronger than independent endpoint interpolation: the two
ends, both source scalars and the entire noncommuting contact come from
ONE pair of literal plane polynomials. It is also stronger than a
Jacobian-zero composition control. Nevertheless it fails the full windows.
It refutes a proposed shortcut only when that shortcut omits those rows.

The full system's zero strata remain part of the terminal target. Setting
nonpivot coordinates to zero here chooses witnesses; it is NOT used to
assert that arbitrary full solutions have those zeros. No inference uses
the legacy completion/finite-row/near-Keller/extreme-row prefixes. Those
fixtures were not separately rerun. Triangular automorphisms and the
Abhyankar variable-source example are not subjected to a false exclusion.

FIRST GAP: exclude the nonlinear common-coefficient homogeneous windows,
not merely the full marked contact, uniformly on A and B. Neither the
rational-monomialization obstruction nor the present consistent linear
systems supply that exclusion. Family C remains the already reviewed result.
