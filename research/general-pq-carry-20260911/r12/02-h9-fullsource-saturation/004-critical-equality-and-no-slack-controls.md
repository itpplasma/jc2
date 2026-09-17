# Critical equality sector, affine source grade, and no-slack controls

Date: 2026-09-16. Evidence: AUTHOR PROOF for the elementary lemmas proved below; independent review pending. Universal H9 remains OPEN at this checkpoint.

This note continues R12-02 after the complete-source centre certificates. It also consumes, with explicit attribution rather than duplication, the stronger critical-filtration and fractional-coordinate theorem on `worker/r12-15-universal-certificate-discovery-20260916`, file `02-critical-filtration-and-contact-source-coordinate.md` (blob `17a2d0dfacf3e30bd67cd5371e884f2cfb7618a4`). The consumed sibling claims remain AUTHOR PROOF until independently reviewed.

## 1. Exact transport of the critical equality sector

Use the reviewed radial chain and write its terminal chart

    x=A(t)+z t^R,  y=t^-H,

with highest centre exponent `L=deg A>R` and `ell=L-R>0`. R12-15 proves that `L=B*rho`, `H=B*h`, that the coefficient of `t^L` is the marked nonzero first radial centre, and that the inverse initial angular coordinate has the form

    u=U0(t)+z t^-ell,

where every exponent of `U0` is nonpositive and its constant coefficient is a marked unit.

For an initial monomial `u^a t0^j`, every terminal monomial `z^q t^k` obeys

    k+ell*q <= B*j,                                      (1)

with equality precisely when every non-z factor uses the constant term of `U0`. Hence the equality part is obtained by the literal ring substitution

    u -> alpha_1+z t^-ell,   t0^j -> t^(B j)             (2)

on the initial top row.

The reviewed H6 starting faces are

    A0=a_m R0^m,  B0=a_n R0^n,

for one weighted-homogeneous polynomial `R0`. Since (2) is a ring homomorphism, the ENTIRE equality sector, not merely its first descendant, remains

    a_m Rcrit^m,  a_n Rcrit^n.                           (3)

Thus positive critical excess cannot be produced by an actual source monomial; zero excess is exactly transported old common-power data. Nilpotents and coefficient-zero strata do not alter this coefficientwise statement.

This is a global source-image statement, but it is not a contradiction: the constant Keller source occurs at a strictly negative grade.

## 2. Where the affine source actually lives

Write the terminal pair

    F=t^(mD)(h+sum_(r>=1) f_r t^-r),
    G=t^(nD)(k+sum_(r>=1) g_r t^-r),

with `deg h=mE`, `deg k=nE`. Give a monomial `z^p` in `f_r` excess

    eps_F=ell*(p-mE)-r,

and analogously for G. The exact convolution rule adds excess. Put

    c=(m+n)E-1.                                         (4)

The constant angular source is at excess `-ell*c`. Therefore every associated source equation of excess strictly larger than `-ell*c` is homogeneous; the first affine source coordinate appears only at the deficit `c` grade.

R12-15 proves over the literal contact coefficient ring that, after

    Hbar(x)=h(z)/(h0 z^(mE)),
    Kbar(x)=k(z)/(k0 z^(nE)),   x=z^-1,

one has a unique common-power unit jet modulo `x^c`, while at order c

    [x^c] Hbar^(n/m) = -C/(m D h0 k0 c),
    [x^c] Kbar^(m/n) =  C/(n D h0 k0 c),                (5)

where `C=D(n h'k-m h k')`. Under the actual radial convention `C=-H*kappa`, these are unit multiples of `kappa`.

Equations (3) and (5) therefore live at different filtration levels. Removing the exact equality/common-power sector does not make (5) vanish: (5) is precisely the first affine failure BELOW that sector. Any universal H9 certificate must couple this deficit-c coordinate to an original descent/endpoint equation. Equality-face information by itself has no remaining slack to exploit.

## 3. The terminal contact saturates polynomial abc exactly

Let

    Bc=k^m-Lambda h^n,
    d=(mn-m-n)E+1,
    N=mnE.

The terminal passport theorem gives:

- `h,k,Bc` are pairwise coprime;
- all three are squarefree except that the powers in `k^m` and `h^n` are deliberate;
- `deg h=mE`, `deg k=nE`, `deg Bc=d`.

Apply polynomial Mason-Stothers to the coprime relation

    k^m + (-Lambda h^n) = Bc.

The radical of the product has degree

    deg rad(k h Bc)=nE+mE+d=N+1.                        (6)

The largest degree of the three summands is `N`, so the inequality is

    N <= (N+1)-1=N.                                     (7)

It is equality identically for EVERY terminal H9 contact. Hence no argument using only the usual degree/radical side of polynomial abc can exclude any surviving contact. A successful abc refinement must import additional marked/global data beyond the contact triple.

This is the same rigidity seen by the Belyi passport from a different exact invariant: there is no unspent ramification/radical budget.

## 4. B-minimality is not consumed by one legal target shear

At the reviewed H6 starting face, give P,Q top weights `mW,nW`, with `1<m<n` and `gcd(m,n)=1`. Consider an elementary polynomial target shear

    (P,Q) -> (P, Q+F(P)).

If `deg F=s>=1`, its top contribution has weight `s*mW`. Cancellation of the existing `nW` face requires

    s*m=n.                                               (8)

This has no integer solution because `m>1`, `gcd(m,n)=1`. If `s*m<n`, the old Q face survives; if `s*m>n`, the shear raises rather than lowers the top weight. The opposite elementary shear requires `s*n=m`, also impossible.

Therefore the nonzero fractional failure (5) cannot be converted into a B-minimality contradiction by the naive single triangular target cancellation. This does NOT rule out a genuinely dynamic sequence involving source transformations, a defect coordinate, or a new well-founded invariant. It records the exact first legality obstruction that such a descent must overcome.

## 5. Dynamic coordinate pivot and its exact legality gate

The full Keller equation produces the original polynomial

    Ystar = D/(H*kappa) * (m P Q_x-n Q P_x)

with terminal pullback

    Ystar(X,Y)=t^-H + strictly lower radial rows.

Thus `K=Ystar-y` is an original polynomial of strictly better terminal radial order. This is the strongest currently available polynomial improvement object on the H9 branch.

However replacing the source coordinate y by Ystar is legal only after constructing a polynomial automorphism (or another operation proved to preserve counterexample status and the H6 marks). The identity above alone does not show `(x,Ystar)` is a polynomial coordinate system: its Jacobian is `partial_y Ystar`, which is not known to be a nonzero constant. R12-07 contains explicit controls against silently treating such dynamic centering as an automorphism.

So the next exact producer is now narrow:

> use the whole Keller frame/full-source incidence to turn the polynomial improvement `Ystar-y` into a legal well-founded descent, OR prove that the deficit-c affine coordinate (5) lies in a nilpotent/endpoint ideal on every genuine higher-centre open.

Either producer combines immediately with the existing R12-02/R12-10 saturation machinery. Without one of them, declaring the high-centre opens empty would be a false promotion.

## 6. Finite regression contract

`check_critical_equality.py` checks, with exact rational/symbolic arithmetic:

1. the transport weight inequality and equality condition over a broad integer grid;
2. the universal degree identity `mE+nE+d=mnE+1`, i.e. exact Mason equality;
3. impossibility of equal-weight single triangular shears for coprime `1<m<n`;
4. the `(m,n,E)=(2,3,1)` exact contact `h=z^2+1`, `k=z^3+3z/2`;
5. the order-c fractional coefficients `3/8` and `-1/4`, including their exact source scalars;
6. symbolic first-escape common-power tangent cancellation.

Finite PASS is regression evidence for the displayed algebra only, not a universal H9 computation.
