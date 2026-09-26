# W16 strict-delayed common-root network

25 September 2026. Conditional all-order recurrence and global solvability
criterion for the selected strict-degree coefficient system.

## Scope

Assume the frozen strict-residual hypotheses in
research/coord-20260924/queue/w16/strict-residual/result.md: the selected
q_chart=1, n=3, beta=s carrier; P,Q in I; J(P,Q)=kappa in C*; p=dh,
q=dk with gcd(h,k)=1 and h,k>=2; the stated common leading form and
deg_s(r)<=3d; and d(hk-h-k)+1 < w=deg_t(Q^h-lambda P^k) < dhk.
Use the exact identities and all membership rows below. This is conditional
coefficient algebra only. It supplies no actual-chart admission, q>1 transfer,
literal-integrality conclusion, full pair, or unrestricted JC2 result.

Put rho=gcd(p,w), D=dhk-w, delta=w-(d(hk-h-k)+1), and z=t^(-1). Use the
reviewed exact expansions, with

    A_0=alpha_0*r^h, B_0=beta_0*r^k,
    lambda=beta_0^h/alpha_0^k, W=Q^h-lambda*P^k,

    P=t^p A(s,z),  Q=t^q B(s,z),  W=t^w G(s,z),
    A=sum_i A_i(s)z^i, B=sum_i B_i(s)z^i, G=sum_i G_i(s)z^i,

with zero padding. The strict-residual theorem gives
A_0=a V^(p/rho), G_0=b V^(w/rho), for a nonzero polynomial V and nonzero
constants a,b. Let m_xi be the multiplicity of a distinct root xi of V.
If V is constant, the finite-root statements below are empty and infinity is
still retained.

## Exact recurrence at every coefficient

The power identity is imposed coefficient by coefficient at every n>=0:

    sum_(i_1+...+i_h=n) B_i1 ... B_ih
      - lambda sum_(j_1+...+j_k=n) A_j1 ... A_jk
       = 0                  (n<D),
       = G_(n-D)             (n>=D).

For each F=sum_(i=0)^N f_i(s)t^i, literal membership in I requires every row

    H_j^F(u)=sum_(i=j)^N (-1)^(i-j) binom(i,j) u^(2i+j) f_i(1/u)
       in C[u],                 0<=j<=N.

These rows are required for P and Q; they then hold for W=Q^h-lambda P^k
because I is a subring. No finite subset of rows is substituted for the full
membership condition.

In C(s)[[z]], define

    Y=A/A_0, X=G/G_0,
    U=log(X)-(w/p)log(Y)=sum_(ell>=1) u_ell(s)z^ell,
    a_i(s)=[z^i]log(Y), sigma=A_0'/A_0.

The formal logarithms are well-defined because X(0)=Y(0)=1. Direct division
of exact identity (2) by AG gives

    z(A_s/A) U_z + (p-z A_z/A)U_s
       = -h*kappa*z^delta*B^(h-1)/(A G).

Consequently, for every ell>=1, not only in the homogeneous prefix,

    p*u_ell' + ell*sigma*u_ell = Theta_ell,                    (4)

where

    Theta_ell =
      sum_(i=1)^(ell-1) ( i*a_i*u_(ell-i)' - (ell-i)*a_i'*u_(ell-i) )
      - h*kappa*[z^ell](z^delta*B^(h-1)/(A G)).                (5)

All coefficients in (5) come from the same A,B,G. In particular, for
ell<delta the last term vanishes, recovering the delayed recurrence; at
ell=delta it begins with -h*kappa*B_0^(h-1)/(A_0G_0). For larger ell it
retains every lower coefficient of B^(h-1)/(AG). Equations (1), (4), (5),
and every H_j row remain simultaneous constraints.

At the first forced order the source term has a useful common-root form.
The leading identities A_0=alpha_0*r^h=aV^(dh/rho) imply
r=eta*V^(d/rho) up to a nonzero scalar eta: their root divisors and degrees
agree. Since k(h-1)-h=hk-h-k=L and delta-w=-(dL+1), the source contribution
to omega_delta is exactly

    -(h*kappa/p) [z^delta](z^delta*mu_delta*B^(h-1)/(A G)) ds
       = -C_* V^(-1/rho) ds,       C_* in C*.

Here the coefficient extraction is only of the displayed source factor, so
the full omega_delta also includes the lower-convolution term from (5).
That term may cancel its residues or exactness class; no obstruction follows
from the nonzero source term alone. The point is that the first forcing
reaches every common root and infinity through one shared radical V^(-1/rho).

Since sigma=(p/rho)V'/V, (4) is the rational first-order equation

    u_ell' + (ell/rho)(V'/V)u_ell = Theta_ell/p.                (6)

The coefficients a_i and u_i, and hence Theta_ell, are rational functions
with finite poles only at roots of V. This follows inductively from their
definitions and the nonzero leading coefficients A_0,G_0; it does not assign
separate coefficient functions at different roots.

## Global root and infinity criterion

Fix ell and the already coupled lower coefficients in (5). Let

    mu_ell = V^(ell/rho),   K_ell=C(s,mu_ell),
    omega_ell = mu_ell*(Theta_ell/p) ds.

The power in mu_ell is interpreted algebraically if it is not rational.
Equation (6) is equivalent in K_ell to

    d(mu_ell*u_ell)=omega_ell.                                  (7)

Thus (6) has a solution u_ell in C(s) exactly when omega_ell has a
meromorphic primitive in K_ell. For the reverse implication, K_ell/C(s) is
cyclic Galois: project any primitive onto the character of mu_ell. The
result remains a primitive and lies in the one-dimensional eigenspace
mu_ell*C(s), so it equals mu_ell times a rational u_ell.

This yields a genuinely global coupling test. If a rational solution exists,
then

    Res_P(omega_ell)=0

at every point P of the normalized projective curve of K_ell above every
distinct root of V and above s=infinity. All those places must be retained.
These residue equations are computed from the single Theta_ell in (5), so
rootwise choices are not independent. If the curve has positive genus,
zero residues are only necessary: one must also show omega_ell has a
meromorphic primitive; zero residues do not remove the remaining global
period obstruction.

There is a sharper residue-only criterion in the rational-integrating-factor
case. Namely, mu_ell is rational iff

    rho divides ell*m_xi for every root xi of V.

Then mu_ell is a polynomial, omega_ell is a rational differential on the
s-line, and (6) has a rational solution iff the residue of omega_ell vanishes
at every finite pole and at infinity. The infinity residue is the negative
sum of finite residues, but it is retained explicitly. A solution is

    u_ell = mu_ell^(-1) ( integral(mu_ell*Theta_ell/p ds) + C ).

Whenever one rational solution exists, every other differs by the single
global homogeneous term C*V^(-ell/rho), if that term is rational. Locally at
xi its exponent is -ell*m_xi/rho; at infinity it is
-ell*deg(V)/rho. Thus separate constants chosen at roots can patch only when
they are restrictions of this one global term and its infinity expansion.
If V is constant, (6) is simply u_ell'=Theta_ell/p and the same rational
primitive test on P^1, including infinity, applies.

For orientation, when delta>=2, equation (4) at ell=1 is homogeneous:

    u_1=C*V^(-1/rho).

This is rational exactly when rho divides every m_xi, equivalently A_0 is
a p-th power in C[s]. In that case the same C governs all roots and
infinity. Otherwise u_1=0. This is only the first recurrence coefficient;
it is not a polynomial pair or an all-order conclusion.

Infinity also carries the coefficient constraints from literal membership.
The top row H_N^F gives deg_s(f_N)<=3N; lower coefficient rows mix several
f_i and cannot be replaced by independent degree bounds. Thus the polynomial
part at infinity in (6) must come from the same polynomial coefficients of
A,G and satisfy every H_j row. On the Kummer curve, residues and exactness
are checked at every point above infinity, not just at one chosen branch.

## Why residues alone do not close the strict residual

Positive genus can occur with the reviewed strict leading-degree arithmetic.
For example, h=3, k=2, d=2, p=6, q=4, w=8 give rho=2, L=1,
delta=5 and D=4. With r=V a squarefree quartic, deg_s(r)=4<=3d and
A_0=aV^3, B_0=bV^2, G_0=cV^4 have the required leading exponents and obey
the reviewed leading-coefficient degree bounds. The curve for ell=1 is
y^2=V(s), a genus-one curve. The ODE-level forcing Theta_1/p=1/V gives
omega_1=ds/y, a nonzero holomorphic differential: every residue, including
those over the roots and infinity, is zero, but there is no meromorphic
primitive. This is only a control on the rational ODE and leading arithmetic.
It is not asserted to be the forcing of an admissible coefficient array, to
satisfy every H_j row, or to give P,Q.

## First gap and discriminating next test

The exact recurrence and root criterion do not show that any actual
coefficient array satisfying the power identity and all H_j rows has a
nonzero residue or a non-exact omega_ell. Conversely they do not construct
such a full array. In particular, a residue-free calculation on a single
root or on a truncated prefix cannot close the source coefficient system.

The next discriminating test is to keep one global coefficient array, impose
the full coefficient equations of (1) and every literal H_j(P), H_j(Q) row,
then form (5) sequentially. At the first order where the resulting omega_ell
is obstructed, check residues at all points over every root and infinity;
if they vanish, test exactness on K_ell rather than stopping at residues.
This gives a scoped obstruction only if it rules out every allowed lower
array, and it remains separate from actual chart admission and unrestricted
JC2.
