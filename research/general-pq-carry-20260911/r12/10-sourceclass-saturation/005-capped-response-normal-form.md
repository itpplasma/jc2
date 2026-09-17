# Capped canonical-source normal form with every mark transported

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**
Universal H9/H10 and unrestricted JC2 remain **OPEN** after this note unless a
later result proves the surviving marked ideal `kappa`-saturated unit.

This note closes the exact transport gap identified by the R12 synthesis:
R12-10/001 split the *uncapped* angular row complex, while R12-15 found the
correct degree-`<d` response resonances.  Here the response block is inserted
into the complete finite marked consumer without ever declaring a high-degree
section to remain inside a cap.  Pair tails, original inverse-image equations,
both endpoints, deck/source marks and every nonlinear later row are literally
substituted through the same quotient-ring isomorphism.

The R12-15 diagonalization was independently reconstructed below from its
finite series identity; its theorem is not renamed a full raw H10 separator.

## 1. Literal row coordinates which respect a finite defect cap

Let `A` be a commutative `Q`-algebra, possibly nonreduced.  Fix

    alpha=mD, beta=nD, S=(m+n)D, M=mnD,
    C=beta*h'*k-alpha*h*k' in A^*,
    B=k^m-Lambda*h^n in A[z], d=deg B>=2,

with `lc(B)` a prescribed unit.  Let `I,J in A[z]` be the explicit contact
Bezout certificate

    B'*I+B*J=1.                                             (1)

For one corrected defect row `e(z)` define

    u = rem_B(I*e),                  deg u < d,
    r = rem_B(B'*u),
    q = quo(e-r,B).                                         (2)

Division by `B` uses only its unit leading coefficient.  Because (1) gives
`rem_B(I*rem_B(B'*u))=u`, (2) is an `A`-linear coefficient-coordinate
isomorphism

    e  <->  (q,u),
    e=B*q+rem_B(B'*u).                                     (3)

This statement is valid in every finite degree window.  If `deg e<=K`, the
condition is carried to the right side as the exact vanishing of the
coefficients of (3) above `K`; it is **not** replaced by an independent bound
on `q` or `u`.  Thus a cap is an equation in the new coordinates, not a hidden
assumption about their support.

For the row equations of R10-01/001, use the lift

    U=u,
    V=(q-quo(B'*u,B))/M.                                  (4)

Then `B'U+MBV=e` exactly.  Put

    theta=d*(S-j)/M,
    H_theta(u)=u'-(theta/d)*quo(B'*u,B).                  (5)

The normalized source of (4) is

    U'+(S-j)V = H_theta(u)+(S-j)q/M.                     (6)

In the nonlinear recursion `e_j=d_j-T_j`, with all earlier rows already
fixed, the complete `R_j,T_j` are retained.  Applying the canonical remainder
projection of R12-10/001 therefore gives

    rho_j/C = H_(theta_j)(u_j^+)+Phi_j,                  (7)

where `u_j^+=u_j-u_j(0)` and `Phi_j` is a polynomial in `q_j`, the constant
`u_j(0)`, the original defect variables and earlier transformed rows.  The
constant actually drops out of the current linear response, but it is retained
as a variable because later nonlinear equations and marks may depend on it.
Equation (7) is an identity of coefficient polynomials; `Phi_j` is not set to
zero and no later row is truncated.

Why `H_theta(u^+)` already lies in degree `<d-1`: `u'` has that degree, while
`quo(B'u,B)` has degree at most `d-2`.  Hence the canonical remainder
projection acts as the identity on the current response term.

## 2. All-ring Toeplitz diagonalization of the capped response

Normalize at infinity

    B/b_d = z^d C0(1/z),
    C0(X)=1+c_1 X+...+c_d X^d.                          (8)

For rational-polynomial exponent `a`, define `A_0(a)=1` and recursively

    r*A_r(a)=sum_(i=1)^min(r,d) (((a+1)*i-r)c_i*A_(r-i)(a)). (9)

This is the finite coefficient identity `A_r(a)=[X^r] C0(X)^a`, proved by
`C0*(C0^a)'=a*C0'*C0^a`; only nonzero integers are divided by.

Let `n=d-1`, and in the coefficient bases `z,...,z^n` and
`1,...,z^(n-1)` define upper triangular Toeplitz matrices

    P_(i,k)=A_(k-i)(theta/d),
    W_(i,k)=A_(k-i)(-theta/d)       (i<=k),             (10)

with zeros below the diagonal.

**Theorem 9 (capped response diagonalization).** Exactly over `A`,

    P*W=W*P=1,
    H_theta*P=P*diag(1-theta,...,n-theta).              (11)

No `k-theta`, root difference, discriminant, source coefficient or matrix
minor is inverted.

**Proof.** Put `g(z)=C0(1/z)^(theta/d)` as a formal unit series at infinity.
The `k`th column of `P` is the positive polynomial part
`U_k=[z^k g(z)]_(>0)`.  Since

    g'/g=(theta/d)*(B'/B-d/z),

and `B'/B` begins with `d/z`, taking nonnegative polynomial parts gives

    H_theta(U_k)=(k-theta)[z^(k-1)g(z)]_(>=0).

This is the `k`th column of the right side of (11).  The identity `PW=1` is
truncated multiplication of `C0^(theta/d)` and `C0^(-theta/d)`; triangularity
then gives `WP=1`.  All displayed coefficients are finite rational
polynomials in the coefficients of `B`, so the identities survive arbitrary
base change, including nilpotents. QED.

Write

    u_j^+ = P_j*a_j,
    y_j = W_j*(rho_j/C),
    phi_j = W_j*Phi_j.                                  (12)

Then the complete source equations at row `j` are literally

    (k-theta_j)*a_(j,k) + phi_(j,k) = 0,
                       1<=k<=d-1.                      (13)

The `phi_(j,k)` may contain every earlier variable and the current `q_j`;
there is no claim that they are affine in the whole finite system.

## 3. Resonances and exact unit elimination

A factor in (13) is nonunit only when it is zero as a rational number, i.e.
`theta_j=k` with `1<=k<=d-1`.  Put `g=gcd(M,d)` and `q0=M/g`.  The complete
list is

    j=S-r*q0,
    k=r*(d/g),
    1<=r<=floor((S-1)/q0).                             (14)

In particular every response resonance occurs strictly before `j=S`; at
`j=S`, `theta=0` and all factors `1,...,d-1` are rational units.

**Theorem 10 (cap- and mark-preserving normal form).** Fix the complete finite
consumer through the proved stopping index `N_delta` of R10-01/004.  Adjoin the
auxiliary graph variables `e_j=d_j-T_j`, then make the coefficient transforms
(2), (10), (12).  Successively eliminate every `a_(j,k)` for which
`k-theta_j != 0` using (13).  The resulting quotient ring is canonically
isomorphic to the original complete canonical-source quotient.  Its retained
variables include, without exception:

1. every original defect/source coefficient and adapter/contact parameter;
2. every `q_j` and every constant low coordinate `u_j(0)`;
3. the single resonant coordinate `a_(j,k)` at each row listed in (14);
4. every higher-degree/cap residual obtained by expanding (3);
5. all canonical pair-tail equations past `N_F,N_G`;
6. the complete literal inverse-image/source equations;
7. both endpoint graphs, deck/root/source marks, normalization and zero strata;
8. every surviving resonant scalar source equation `phi_(j,k)=0`;
9. every nonlinear later equation after the actual substitutions.

The transformation and its inverse commute with arbitrary base change.  In
particular they retain nonreduced and rank-drop strata.

**Proof.** (2) is an invertible coefficient transform by (1) and unit-leading
polynomial division.  `P_j,W_j` are mutually inverse by Theorem 9.  For a
nonresonant entry, (13) has coefficient `k-theta_j in Q^*`, so quotienting by
that equation is the explicit polynomial graph isomorphism

    a_(j,k) = -phi_(j,k)/(k-theta_j).                  (15)

Apply (15) to **every** remaining polynomial generator, including cap, tail,
endpoint and inverse-image generators.  Polynomial substitution commutes with
base change because the only denominator is a fixed nonzero rational integer.
Proceed in increasing `j`; triangularity of the canonical recurrence means
`phi_j` contains no later low response coordinate, although later equations
can depend arbitrarily on the value being substituted.  At a resonant factor
zero, (13) becomes the retained equation `phi_(j,k)=0` and cannot eliminate
`a_(j,k)`.  The constant coordinate never occurred in (13), so it also remains.
Repeated graph elimination is a composition of literal quotient-ring
isomorphisms.  Nothing in the proof removes a generator merely because it is
outside a preferred cap: such coefficients occur as explicit equations in
item 4 or in the pair-tail equations. QED.

**Corollary 10.1 (source layer compression).** Before the transformed global
marks are imposed, the complete finite source layer has at most

    N_delta + floor((S-1)*g/M)                         (16)

nonconstant low response freedoms: one constant coordinate per row plus at
most the displayed number of resonant coordinates.  This is a statement about
low response coordinates only.  The `q_j`, high defect variables and original
source coefficients remain and may have large dimension.

This corollary is deliberately not advertised as a dimension bound on the
Keller incidence scheme.

## 4. Exact relation to the source-class saturation consumers

Let `J_surv` be the full transformed ideal after Theorem 10.  Because every
step is an isomorphism,

    (J_original : kappa^infinity)=(1)
       iff
    (J_surv : kappa^infinity)=(1).                    (17)

Any literal certificate produced in `J_surv` pulls back algorithmically to the
original direct H9 ideal using Theorem 3 of R12-10/001.  Conversely a hostile
solution or nilpotent thickening in the original marked system transports to
one in `J_surv`; the normal form cannot hide it.

R12-10/003 may now be applied to a surviving finite matrix or nonlinear
remainder without the uncapped-section loophole: if a row `lambda` has
`lambda*b=c*kappa mod H` and explicit powers of every coefficient of
`lambda*T` lie in the *transformed complete mark ideal*, its difference-of-
powers certificate gives `kappa^E in J_surv`, hence in the original ideal.
R12-10/004 gives the analogous aggregate-minor consumer.

Theorem 10 itself does not produce those power witnesses.  In particular:

- a constant mode can encode an honest finite `z`-shear and need not be
  killed by pair-tail equations alone;
- a resonant mode can survive the source block and must be tested against the
  original descent/endpoint equations;
- high quotient modes `q_j` were never discarded;
- R12-15's response separator is not a left syzygy of the complete raw H10
  matrix without an additional faithful block map.

Thus the remaining universal task has become smaller but not vacuous:

> prove that the transformed complete global mark ideal kills the retained
> constant/resonant/high modes after `kappa` localization, uniformly over every
> actual routed record, or construct the corresponding nilpotent/Fitting
> witnesses.

That is the exact point at which H9/H10 remain open in this lane.

## 5. Scheme-theoretic controls

1. If `theta=k+epsilon` with `epsilon^2=0`, the determinant contains a
   nonzero nilpotent factor; the normal form does not replace it by the reduced
   resonance `theta=k`.
2. A cap equation whose leading coefficient vanishes after specialization is
   still literally substituted; no generic cap rank is used.
3. A source-free rational family may make every `rho_j` vanish while its pair
   tails generate `(lambda^e)`; those tail equations remain in `J_surv`.
4. The equality-line cancellation in R12-10/002 is preserved because the
   inverse-image mark is transported after substitution rather than replaced
   by a strict-growth estimate.
5. At a genuine rational resonance, exactly one scalar source equation and one
   low coordinate survive; they are never removed by a pseudoinverse.

These are requirements on any later universal certificate, not optional
simplifications.
