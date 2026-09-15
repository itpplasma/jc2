# Five exact calibration maps

2026-09-15. Decision: FOLLOW THROUGH with complete literal images.
Status: AUTHOR PROOF of the reconstructed identities; inherited global
coverage/normal-form assertions retain their source status. Tests are
specified here before execution, not reported as universal proofs.

## 1. Corrected H5: a graph reduction followed by a two-slot quotient

Source read: R9-04 terminal H5 A/B exclusion, blob
ce105bb86915d079a2c8569f9aefe1e300198104; R10-05 H5 calibration, blob
86537820b8f8630de3ba23afcfdf3a1c16f46bbd.

Put K=mn-m-n, ell0=6K+4, ell3=6K+1, p0=K+2/3. The two coefficients are
literal common ORIGINAL defect-row coefficients. Since the defect is
G^m-F^n, first adjoin its coefficient graph in R_inc. This step is nonlinear
in G; it is NOT mislabeled an A-linear map from the raw G module.

After the specified complete endpoint reductions, the homogeneous image
on these two coordinates is the column (1,h3), where

    h3=[z^ell3]H^(K+2/3).

The reduced complex and source are

    A --(1,h3)--> A^2,       beta=(0,-kappa/9).             (1)

The covector (-h3,1) annihilates its entire homogeneous column and sends
beta to -kappa/9. This is a genuine nonzero source class over every
coefficient fibre when kappa is a unit.

The source value is independently reconstructed. For monic deg(H)=6,

    3R'-2(H'/H)R=kappa,       deg R<=4,

implies R-r4 H^(2/3)=-(kappa/9)z+O(1): the coefficients z^3 and z^2
vanish successively because the leading operator on z^j is (3j-12)z^(j-1).
Multiplying by H^K gives a3-h3*a0=-kappa/9. No ordinary de Rham
nonvanishing is asserted: on v^3=H,

    d(R/v^2)=(kappa/3) dz/v^2.

The exact source controls to replay are

    H_A=z(z-1)^4(z-beta), 2beta^2-5beta+5=0,
    R_A=(kappa/10)z(z-1)(2beta*z(z-1)-7z^2+15z-10),
    H_B=z(z-1)^5,
    R_B=-(kappa/14)z(z-1)(14-21z+9z^2).

Both A roots are retained by reduction modulo the quadratic.

The original-row reversal is also kept: if
B(eps)=sum_r a_r eps^(D-r)(1-eps)^(v+r), then

    (1+X)^(v+D) B(X/(1+X))=sum_r a_r X^(D-r).             (2)

In particular the deficit-three cubic term is (1+X)Q1^3, not Q1^3.
If Q1=a+bX, its X^4 coefficient is b^3 and cannot be suppressed.

Boundary: the passage from the ENTIRE raw H5 system to the single
homogeneous image in (1) still uses R9-04's stated complete polar-image
assertion. This lane reconstructs the discrepancy and reversal, not an
independent review of all its global source-free mode coverage. Without
that image assertion the raw-to-(1) obstruction implication is conditional.

## 2. Bottom affine moment: a chain map with a nonzero cochain defect

Source read: R10-05 bottom calibration, blob
d2486ceeb4dd70676729dbd64fc30f8cb12ff62f;
R10-09 complete adjoint/transgression, blob
f0c5bbcec925a445822f6e5b51c690d7e26fd7f9.

Use the translated bottom F=tau*t^-d U, U(u,0)=1,
a=rho-h>0, d=hmV>0. The scalar-root-free normalization is

    W=t^-a U^(a/d),
    M(G)=Res_t G F_t W,
    R(H)=-Res_t H W.

Only rational constants and tau^-1 enter each needed finite binomial
coefficient. Direct product differentiation gives the chain identity

    partial_u M(G)=R(J(F,G)).                             (3)

The source -h*kappa*t^(a-1) maps to h*kappa. Thus the moment complex is

    allowed M-image --partial_u--> A[u].                  (4)

Enlarging the allowed M-image to all A[u] makes this source exact
(the primitive is h*kappa*u). The moment is therefore NOT a source
obstruction without an additional restriction on its actual image.

With beta_F(H)=[u^0]Res_t H W, the corresponding row cochain satisfies

    beta_F(J(F,G))=-[u^1]M(G),
    beta_F(-h*kappa*t^(a-1))=-h*kappa.                    (5)

This identifies R10-09's adjoint defect with the dual of our literal
complex. Its correction equation mu*B+nu*L_F=c_F must still be solved,
and its affine mark evaluation mu*d cannot be omitted.

The actual automorphisms P=x+y^N, Q=y give, for
(h,rho,N)=(1,2,2),(2,3,2),(3,5,2),(1,3,3),(1,5,2), respectively,

    M=u+1/4, 2u, 3u, u+1/3, u.                           (6)

They test that the complex accepts a polynomial source producing a nonzero
moment slope. They are not nontrivial H6 corner points.

## 3. B16: the full fixed-source scalar graph, both m0 sectors

Source read: R9-07 source dictionary, blob
ac51f613b7cb5391759ea046e900adf311abde50;
full factor identity, blob bba0dff8d5b3603b351db2cb974fd4d2d1321035;
m0=0 full norm reconstruction, blob 7c2f46b0398a0e18ad0c738c4bdf6305957c1b58;
R10-05 character-descent calibration, blob
83fd13093ddb28df7ab435b4ff85ce335515bec5.

For every fixed d and retained leading root use finite coefficient variables
q(y), A(y), with q monic degree d, the prescribed leading A coefficient,
and ALL corrected marks

    m=q(0), q'(0)=0,
    A(0)=-m^2/4, A'(0)=b, [y^2]A=-3b,
    b=xi^2!=0,
    mu1=m*b, mu0=-b^2.

The equivalent weighted source-orbit test is
c^(2d-1)=psi_(d,xi)*b^(2d-2), psi_(d,xi)=(-3)^(2d-1)xi^2,
with b localized. The normalized representative c=-3b is used here.
Neither m nor any later pivot is inverted. Both m=0 and m!=0 survive.

Every coefficient of the FULL corrected polynomial must vanish:

    E=6(A-q^2/4+m*q/4-b*y/6)^2-4y*A*A'
      -6(m*q/4-b*y/6)^2+b*y*q^2-3*m*b*y^2*q-6*b^2*y^3.   (7)

In particular A(0)=0 would be WRONG on the m!=0 sector. The raw-to-B16
map is its documented source dictionary plus coefficient graph equations;
it is not a claimed equivalence from arbitrary ODE solutions to plane
Keller pairs. The source b is NOT identified with the original kappa.

A direct whole-equation oracle is

    F0=4A-q^2, R0=m*q-2b*y, G0=F0+2R0,
    3(F0+R0)^2-8E
       =32y*A*(A'-b)+3R0^2+24b*y^2*(m*q+2b*y).            (8)

The marked jets give F0(0)=-2m^2 and
G0(0)=[y]G0=0, [y^2]G0=-12b. These include the zero/nonzero m split
without dividing by m. In the m=0 sector, put D=A/y, S=q/y and

    T=4D'-2(D-b)/y+3S^2.

The quotient is polynomial by D(0)=b, and the exact equivalence is

    E=-(y^3/8)*(8D*T-(3y*S^4+12b*S^2-48b^2)).             (9)

The Pell/norm reduction additionally retains S_base=C(y)^2 with the even
square root on z^2=1+4y. Its coefficient graph is (2) of note 04. A norm-only
or wrong-character point is rejected by the FULL object, not by assigning
an invented additive kappa residue.

## 4. Positive-contact incidence: retain both failed source rows

Source read: R9-02 descended contact control, blob
fa63cc5372934f5df80abea28b817a670cb25226;
R10-07 startup packet, blob b9e6f6b06263c8b705b8ab0068d2bf770e7777b3.

Let beta satisfy 54beta^2-36beta+5=0, c=4/3,
d0=2/9+4beta/3, e=4beta/9-4/81, w=xy^4-1. The actual source polynomials are

    P=x^3*w^9+x^2*y*w^5+beta*x*y^2*w,
    Q=x^4*w^12+c*x^3*y*w^8+d0*x^2*y^2*w^4+e*x*y^3.

Exact differentiation, reducing only modulo the quadratic, gives

    J(P,Q)=-beta*e*x*y^4,     kappa=-beta*e!=0,
    J(P,Q)-kappa=kappa*w.                                 (10)

Their full adapter x=1+t^16+z*t^11,y=t^-4 has determinant -4t^6 and
sends the complete residual to

    4beta*e*(z*t+t^-10).                                  (11)

The selected contact source t^6 is correct, but BOTH rows in (11) are
nonzero. Equations (10)--(11) are a direct calibration of the chain map
in 01 and of the full incidence graph in 04. Our object rejects this
particular coefficient point while its contact-only quotient accepts it.
This is not a proof that every legal coupled correction is rejected.

At the terminal contact, h=z^9+z^5+beta*z and
k=z^12+c*z^8+d0*z^4+e satisfy 4h'k-3hk'=4beta*e.
This is independently tested alongside (10), avoiding a source-face-only
oracle. All additional H9 equations remain equations on the SAME P,Q.
R10-07 had only a startup packet at the read above; no universal result
from that branch is presumed.

## 5. Raw Rees and adjoint: an actual matrix identification

Source read: R10-04 raw module, blob
bd933b95f444bbee4f41876c7b6f57cd7aa9a543;
saturated Rees note, blob 0aaae0ec339c7b9556fe18396fac15b5c67eb562;
R10-09 complete adjoint, blob cited in section 2.

The plane-to-raw binomial coefficient matrices are inverse over A. Under
the Jacobian multiplier, the complete matrices satisfy

    T_raw * C_source = C_target * T_plane,                (12)

with marks transported by the same C_source. The source vectors obey
the identical target transform. Thus the literal source section, the
saturated Rees source test and the full adjoint pairing are the SAME
finite coefficient problem, not three independent source claims.

Every degree shift is preserved until saturation. The delayed-column
control T=[[1,1],[1,-1]], T^H=[[1,1],[Y,-Y]], beta=e2 has

    T*(1/2,-1/2)=beta,
    T^H*(1/2,-1/2)=Y*beta.

Its apparent initial obstruction is killed by a legal full-column
combination. The checker must accept this cancellation. The source is not
reported nonzero merely because it misses the unsaturated initial image.

## Calibration conclusion

All five enter one literal source presentation NATURALLY, but not all are
linear quotients of the same two-slot vector space: H5 and B16 require
their actual nonlinear graph reductions, the bottom moment is a cochain
whose defect matters, positive contact requires every source row, and Rees
requires saturation on each coefficient fibre. These distinctions are part
of the construction, not arbitrary extra choices made to force a result.
The only unconditional universal contradiction proved by this lane so far
is for the explicit smooth P_b family in 02, NOT the full H6 family.
