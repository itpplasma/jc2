# The next repeated face: exact obstruction and an unbounded direct attack

Status: AUTHOR-PROOF / NEGATIVE CONTROL, independent review pending. The square-face theorem is not generalized by ignoring a repeated initial root. This note identifies that root, then excludes its entire affine-perturbation family by a separate produced critical point.

## 1. The first repeated cubic balance

For k>=1 set

    P=y*(y*(xy-1)^(3k)-1)^2+lambda*x.

Its lowest balanced row is S^3 for S=y*(xy-1)^(2k). With z=xy the exact equation x^3(P-p)=F is

    F=z^3(z-1)^(6k)-2xz^2(z-1)^(3k)+x^2z
          +x^3(lambda*x-p).

Putting z=1+t, x=t^(3k)X and dividing by t^(6k) gives the initial polynomial

    (X-1)^2.

It has NO simple nonzero root. Thus the constant-unit implicit recursion used in note 03 cannot simply be reused. Neither the existence of a boundary graph nor polynomiality of its primitive's residue is inferred at this repeated root.

## 2. An actual all-degree critical-point producer kills that entire family

More generally, for EVERY integer s>=1 and every lambda in C,

    P=y*(y*(xy-1)^s-1)^2+lambda*x                       (1)

has an affine critical point. No bound on a hypothetical mate is involved.

If lambda=0, the nonempty curve y*(xy-1)^s=1 consists of critical points. Suppose lambda!=0. For a new parameter z define

    w=z-1, D=(2s+3)z-3, E=(s+1)z-1,
    C_s(z)=lambda*w^(2s-2)*D^4-4sE.                    (2)

This is a nonconstant polynomial of degree 2s+2, with leading coefficient lambda*(2s+3)^4. It therefore has a complex root z0.

No root z0 makes D vanish, because

    C_s(3/(2s+3))=-4s^2/(2s+3)!=0.

For s>=2, no root makes w vanish either, since C_s(1)=-4s^2!=0. For s=1, the w factor has exponent zero in every denominator, so w=0 is legitimate and need not be excluded.

Consequently the ORIGINAL affine point

    y0=1/((z0-1)^(s-1)*((2s+3)z0-3)),
    x0=z0/y0

is well defined. Direct native differentiation, with no use of a mate equation, gives

    P_y(x0,y0)=0,
    P_x(x0,y0)=C_s(z0)/((z0-1)^(2s-2)*((2s+3)z0-3)^4)=0.

This proves (1) has no polynomial Keller mate. Thus the failure of the simple-root mechanism has been attacked on an entire unbounded repeated family, not left as an uninterpreted formal survivor.

The proof does NOT cover arbitrary replacements of lambda*x by R(x,xy), nor arbitrary coupled cubic rows. Those must retain their additional terms in the critical equations.

## 3. Why the global dual cannot be transferred to the n>=2 Poisson construction

Note 01 concerns uv=T(z) and its exact native plane chart. For

    B_n=C[u,v,z]/(u^n v-z(z-1)), n>=2,
    {u,z}=u^n, {v,z}=-nvu^(n-1), {u,v}=2z-1,

there is instead the exact identity

    {u, (2(n+2)z/(n-1)-1)*v}
        +{v, (6z/(n-1))*u}=1.                         (3)

Expansion reduces it to (2z-1)^2-4z(z-1)=1. All denominators in (3) are nonzero complex constants.

Therefore no linear functional normalized on 1 can annihilate EVERY bracket on B_n. This precisely refutes transferring note 01's global dual to the n>=2 construction. It does NOT give a SINGLE pair with bracket one: both summands are nonconstant brackets. No plane counterexample is produced, and the original X1/HC2 Pluecker distinction remains necessary.

## 4. Evidence and exact surviving questions

scripts/check_square_face.py independently checks the native P_x/P_y formula, every forbidden-denominator guard, the lambda=0 critical curve, and the repeated initial face; that suite has 381 exact assertions. scripts/check_extension.py checks (3) for n=2..9 and confirms each individual bracket is nonconstant; that suite has 769 assertions. The symbolic all-s and all-n proofs are given above, not inferred from those finite ranges.

Unrestricted gaps are not erased: there is no proof that all relevant higher-power faces have a simple root before the fibre parameter enters, that repeated clusters force the particular critical-point family (1), or that an arbitrary source can be legally transformed to a balanced weight-(1,-1) chart. The new square closure and subring classification do not assume any of these statements.
