# W16 strict-delayed common-root network

25 September 2026. Conditional all-order recurrence and global solvability
criterion for the selected strict-degree coefficient system.

## Scope

Assume the frozen strict-residual hypotheses in
research/coord-20260924/queue/w16/strict-residual/result.md: the selected
q_chart=1, n=3, beta=s carrier; P,Q in I; J(P,Q)=kappa in C*; p=dh,
q=dk with gcd(h,k)=1 and h,k>=2; the stated common leading form and
deg_s(r)<=3d; and d(hk-h-k)+1 < w=deg_t(Q^h-lambda P^k) < dhk.
The current reviewed all-r equality theorem also excludes w=dL+1 and gives
w>=dL+2, where L=hk-h-k. This capsule handles its delayed subcase
delta>=2, equivalently w>=dL+3; the delta=1 first-correction ODE is tracked
separately in the live graph and is not closed by this work. Use the exact
identities and every membership row below. This is conditional coefficient
algebra only. It supplies no actual-chart admission, q>1 transfer,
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

There is also an exact characteristic-coordinate normal form for the whole
delayed prefix. In an algebraic formal extension put

    a=log(A),  Dcal=(p-z*a_z)partial_s+z*a_s*partial_z,
    theta=z*A^(-1/p).

The divided identity above says Dcal(U)=-h*kappa*z^delta*B^(h-1)/(AG).
Direct differentiation gives Dcal(theta)=0 and
Dcal(s)=p-z*a_z, whose z-constant term is p!=0. Therefore (s,theta) is a
formal coordinate change and, when delta>=2,

    U=sum_(j=1)^(delta-1) C_j*theta^j + O(theta^delta),
    C_j in C.                                                   (8)

This is an exact formal-prefix normal form: it accounts for all lower A_i
interactions, but it is not a polynomial pair. If j is the first index with
C_j!=0, then u_j=C_j*A_0^(-j/p). Let n_x be the multiplicity of x as a root
of r. From A_0=alpha_0*r^h=aV^(dh/rho), the root multiplicities satisfy
m_x=rho*n_x/d, and deg(V)=rho*deg(r)/d. Hence rationality of u_j requires

    d divides j*n_x for every root x of r.                     (9)

The least positive index allowed by (9) is
tau=d/gcd(d, all n_x); set tau=1 when r is constant. The infinity valuation
of A_0^(-j/p) is j*deg(r)/d, integral whenever all the finite conditions
(9) hold. Thus if no multiple of tau lies below delta, every C_j in (8)
vanishes. If a resonance is allowed, it is still one global C_j; its local
values at the distinct roots cannot be independently selected. The exact
power identity and all H_j rows may eliminate an allowed resonance, so this
normal form alone is not promoted to a full coefficient system.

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

## Forced coefficient and Kummer exactness

In the characteristic coordinate `theta=z*A^(-1/p)`, write
`U=sum_(j<delta) C_j*theta^j + C_delta(s)*theta^delta+...`. The lower
`C_j` are constants, so the first forced coefficient of the exact divided
identity gives

```text
p*C_delta' = -h*kappa*A_0^(delta/p-1)*B_0^(h-1)/G_0
            = c_* R^(-1/d),   c_* in C*,   R=r.
```
Indeed the exponent of `R` is `(delta-w)/d+L=-1/d`, using
`L=hk-h-k`, `delta-w=-(dL+1)`, and `A_0=alpha*R^h`,
`B_0=beta*R^k`, `G_0=gamma*R^(w/d)`. The coefficient `C_delta` lies in
`K=C(s,R^(1/d))`; therefore every full pair forces `ds/R^(1/d)` to be exact
in this one Kummer field. This absorbs all lower-coefficient convolutions.

Here is an exact test and its complete profile classification under
`deg(R)<=3d`. Write `R=c0*prod_i(s-a_i)^(m_i)`, and, if there are roots, put
`g0=gcd(d,m_1,...,m_n)`, `e=d/g0`, and
`S=prod_i(s-a_i)^(m_i/g0)`; scalar factors do not affect exactness. Then
`K=C(s,S^(1/e))`. A primitive can be projected to the `S^(-1/e)` character,
so exactness is equivalent to a rational `g` solving

```text
S*g' + ((e-1)/e)*S'*g = 1.                         (10)
```
Equivalently `H=S*g` is a polynomial solving
`H'-(S'/(e*S))*H=1`: a rational solution `H` has no finite poles, since its
leading pole term cannot cancel. At each root, with `nu_i=m_i/g0` and
`beta_i=1-nu_i/e`, this equation forces `H(a_i)=0` and
`beta_i*H'(a_i)=1`; thus `nu_i=e` is impossible. Put `M=deg(S)<=3e`.
The exact profiles are:

- No roots: exact (`R` is constant).
- One root: exact iff `M!=e`.
- At least two roots: exact only in the following cases. If `M=2e`, there
  must be exactly two roots, both `nu_i!=e`. If `M=3e`, there may be two
  roots, both `nu_i!=e`; or three roots, all `nu_i!=e` and
  `sum_i beta_i*a_i=0`. Every other multiple-root profile is non-exact.

For one root `H=e(s-a)/(e-M)` works iff `M!=e`. For `n>=2`, `H` has at
least `n` roots and its leading term forces `deg(H)=M/e in {2,3}`. Degree
two gives the two-root product; degree three uses `H'(a_i)=1/beta_i` and the
weighted condition. Strict leading data require `d | rho*m_i` at every root.

At `a_i`, put `g_i=gcd(d,m_i)`, `e_i=d/g_i`, and
`R_i=R/(s-a_i)^(m_i)`. With `s-a_i=t^(e_i)`,

```text
omega_R=e_i*t^((d-m_i)/g_i-1)*R_i(a_i+t^e_i)^(-1/d) dt.
```
A residue can occur only if `m_i/d` is a positive integer; it is proportional
to the coefficient of `x^(m_i/d-1)` in `R_i(a_i+x)^(-1/d)`. At infinity put
`M_R=deg(R)`, `g_inf=gcd(d,M_R)`, `e_inf=d/g_inf`, and
`R=c0*s^M_R*(1+b1/s+...)`; use `s=t^(-e_inf)`.

```text
omega_R=-e_inf*c0^(-1/d)*t^((M_R-d)/g_inf-1)
        *(1+b1*t^e_inf+...)^(-1/d) dt.
```
The infinity residue is nonzero exactly when `M_R=d` (zero for constant `R`);
(10) also tests global periods on positive-genus `K`.

Exact profiles survive the strict leading arithmetic. For `d=2`,
`R=s^3*(s-1)` has `e=2`, `M=4=2e`; `g=2/s^2` solves (10), and it fits
`h=3,k=2,w=8`, `delta=5`, `rho=2`. More strongly, for `c!=0` set
`P=t^6*R^3`, `Q=t^4*R^2+c`. Then

```text
Q^3-P^2=3c*t^8*R^4+3c^2*t^4*R^2+c^3,
```
so the same-pair power identity holds exactly with `w=8`. Every membership
row holds (`deg(R^3)=12=2p`, `deg(R^2)=8=2q`; the constant is allowed), but
`P=(t^2*R)^3`, `Q=(t^2*R)^2+c` gives `J(P,Q)=0`. Thus (2)'s nonzero row
rejects this control; possible lower corrections still require one full array.

A strict-branch positive-genus exact survivor is `d=4`,
`R=s*(s-5)^2*(s-2)^9`, `h=3,k=2,w=8`, `delta=3`, `rho=4`:
`e=4`, `M=12=3e`, `sum beta_i*a_i=0`, and
`H=(2/15)*s*(s-5)*(s-2)` solves the polynomial equation. Conversely, a
squarefree quartic with `d=2` has genus one: `ds/sqrt(R)` has zero residues
but is not exact (`n=4` is excluded by (10)). Residues alone miss periods;
exactness alone misses the same-pair Jacobian/membership system.

## First gap and discriminating next test

The forced filter leaves exact profiles; it neither eliminates every array
satisfying (1), (2) with `kappa!=0` and all `H_j` rows nor constructs one.
The displayed exact-power control passes all `H_j` but has `J=0`; single-root
or finite-prefix residue checks cannot close the remaining gap.

Next, keep one global array, impose all coefficients of (1) and every
`H_j(P),H_j(Q)`, then form (5) sequentially. Check all residues above every
root and infinity; if zero, test exactness on `K_ell`. An obstruction must
cover every allowed lower array and remains separate from chart admission
and unrestricted JC2.
