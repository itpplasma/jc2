# R12-07: the high-centre residual is the H6 source extractor, and the key sees the contact gauge

16 September 2026. AUTHOR PROOF; independent review pending.
This note composes already-published R9/R12 identities at their stated scopes.
It closes two apparent branches of the dynamic descent, but does not yet prove
universal A-DESC.

## 1. Frozen H6 notation and the first high-centre rechart

Use the actual H6 starting chart

    x=c0+u*t0^rho0,       y=t0^(-h0),
    p0=rho0-h0-1,

with primitive normal `(rho0,-h0)`, `rho0>h0>=1`, common positive spectral
weight W, and top common factor

    M(u)=u^r0 * product_i (u^h0-lambda_i)^e_i,
    r0>s0>=0.

The actual H6 datum has at least one nonzero lambda_i. Hence M has the toric
root 0 and at least one nonzero root: `deg rad(M)>=2`.

R9-03 supplies the literal source extractor V_H6:

    W V_H6'-(p0+1)(M'/M)V_H6=C0,       C0!=0,
    rad(M) | V_H6.                                      (1)

At the toric root,

    Z0=(p0+1)r0-W=h0(s0-r0)<0.                          (2)

Now follow the exact radial chain to a terminal contact. R12-15 Theorem 5
writes, with B the product of radial cover indices,

    H=B*h0,       L=deg A=B*rho0,
    u=t^(-L)(A(t)-c0)+z*t^(-ell),       ell=L-R>0.       (3)

The constant term of `t^(-L)(A-c0)` is the first nonzero radial centre
alpha1. Corollary 5.1 identifies the complete highest ell-weight terminal
face with the literal H6 top face under

    u -> alpha1+z*t^(-ell),       t0 -> t^B.             (4)

Therefore after the exact high-centre rechart of note 04 / R12-12 note 07,
the first fixed radial weight has

    pF=B*m*W,       pG=B*n*W,
    g=gcd(pF,pG)=B*W,
    c_rad=L-H=B*(p0+1),                                 (5)

and its common factor rho_face is a translate/nonzero rescale of M. Root
multiplicities and the number of distinct roots are unchanged.

## 2. The R12-12 arithmetic nonresonant branch is impossible on an actual H6 source

Let dM=deg M and N=deg V_H6. Because `rad(M)|V_H6` and `deg rad(M)>=2`,
we have N>=2. The coefficient of u^(N-1) in (1) must vanish: the right side
is a nonzero constant and N-1>=1. Hence

    W*N=(p0+1)*dM.                                      (6)

This identity is unconditional at the actual H6 source scope; the contradiction
argument in the old root-switch proof only used additional sign assumptions
after this leading cancellation.

For the first high-centre primitive state, R12-12 writes

    epsilon=pF+pG-c_rad
            =B*((m+n)W-(p0+1)).                         (7)

Equations (5)--(7) imply

    epsilon*dM/g
      = (m+n)*dM-N in Z.                                (8)

Thus

    g divides epsilon*deg(rho_face).                    (9)

Consequently the arithmetic `g ∤ epsilon*deg(rho)` branch of R12-12 note 08
can NEVER occur for the actual inherited H6 common factor. Its conclusion
that rho has one distinct root is also independently incompatible with the
toric plus nonzero H6 roots.

This is a genuine cross-lane pruning: the first high-centre obstruction of an
actual prepared source is forced onto the resonant sourced branch. It is not a
finite-degree observation.

## 3. At the first sourced residual, the polynomial is unique and is exactly the H6 extractor

R12-12 note 08 shows that when the primitive defect drop first reaches its
nonzero source layer, the reduced residual polynomial Y obeys

    c_rad*rho_face'*Y-g*rho_face*Y'=C1*rho_face,
    C1!=0.                                               (10)

Undo the harmless translation/rescaling in (4), divide by B, and absorb units.
Equation (10) becomes

    (p0+1) M'Y-W M Y'=C2 M,       C2!=0.                 (11)

Multiplying (1) by M gives

    (p0+1)M'V_H6-W M V_H6'=-C0 M.                       (12)

After scaling `V_H6` by `-C2/C0`, equations (11) and (12) have the same
right side. Their difference H therefore satisfies

    (p0+1)M'H-W M H'=0.                                 (13)

### Theorem 3.1 (no polynomial homogeneous ambiguity)

The only polynomial solution of (13) is H=0.

**Proof.** If H is nonzero, let s=ord_0 H>=0 at the toric root. The lowest
coefficient of (13) gives

    (p0+1)r0=W*s.                                       (14)

But (2) says

    0<(p0+1)r0<W.

No nonnegative integer s satisfies (14). QED.

Hence the sourced residual Y is, up to its forced nonzero scalar,

    Y = V_H6.                                           (15)

So the resonant residual branch does not create a new uncontrolled polynomial:
it recovers the literal source extractor already attached to the original H6
record. In particular all its roots and multiplicities must be interpreted
with the retained H6 source equation; they are not free Belyi parameters.

This theorem is conditional only on being at the first nonzero sourced defect
layer of R12-12 note 08. It does not assert that every sequence of source-free
intermediate defect cancellations has already been eliminated.

## 4. The first contact correction is measured directly by the terminal key

Return to an arbitrary terminal contact chart and write

    F=t^(mD)(h+f*t^(-j)+lower),
    G=t^(nD)(k+g*t^(-j)+lower),       j>=1,              (16)

where j is the first nonzero correction drop. Put

    S=(m+n)D,
    Wc=n*h'*k-m*h*k',       D*Wc=-H*kappa.               (17)

R9-02 gives the exact tangent coordinates

    f=h'*U+mD*h*V,
    g=k'*U+nD*k*V,                                    (18)

and the complete first-row source equation

    U'+(S-j)V=0.                                        (19)

The global key is

    K=(mP Q_x-nQ P_x)/(c*kappa)-y,
    c=H/D,

and in the radial chart `P_x=F_z/t^R`, `Q_x=G_z/t^R`, with R-H=S.

### Theorem 4.1 (first key row)

If j!=S, the coefficient of `t^(-H-j)` in the complete pullback of K is

    K_j(z) = -j/(S-j) * U'(z).                         (20)

At the resonance j=S, equation (19) says U is constant and

    K_S(z)=S*V(z).                                     (21)

**Proof.** The drop-j coefficient of

    N=mF G_z-nG F_z

is

    m f k'-n k f' + m h g'-n g h'.                    (22)

Substitute (18). The coefficient of U is the negative derivative of the
constant Wc and is zero; all V' terms cancel. The result is

    N_j=-Wc*(U'+S V).                                  (23)

For j!=S, (19) gives `V=-U'/(S-j)`, hence

    N_j=Wc*j*U'/(S-j).                                 (24)

Since `Wc/kappa=-H/D=-c`, division by `c*kappa*t^R` gives (20).
For j=S, U'=0 and (23) gives (21). QED.

Thus the terminal key is not an unrelated global polynomial: its first
nonzero radial row is the derivative of the unique source-coordinate gauge
mode, except at the single Poincare-type resonance where it is the V-mode
itself.

This formula is exact and uses the COMPLETE first source row, not a formal
Euler iteration. It supplies a concrete bridge between the key-degree lane and
the literal contact/source-transgression lane.

## 5. Consequence and remaining gap

The dynamic picture is now narrower:

1. resonant top-x key degrees are removed by the legal target descent of note 01;
2. the inherited high-centre arithmetic nonresonant branch is absent by (9);
3. the first sourced high-centre residual is exactly the original H6 extractor
   by (15);
4. the first terminal correction is read by the key through (20)-(21).

What remains is the genuinely nonlinear continuation between the first contact
correction and the top-x coefficient of the full key: later source rows contain
quadratic terms, and a source-coordinate mode not integrable by a polynomial
target automorphism can survive. Proving that the complete marked polynomial
descent forces the eventual top key mode into note 01's resonance set would
finish A-DESC. Equation (20) is the exact chain-level interface for that final
step; it is not itself that theorem.

No H9/H10/JC2 promotion is claimed by this note.
