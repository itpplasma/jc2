# The proposed constant quadratic Pluecker separator does not exist

16 September 2026. PROVED-HERE by a literal exact certificate; independent review pending. No JC2 or single-bracket conclusion.

## Statement

Let B=C[q,w,r]/(q^2 r-w(w-1)), V=B/C, beta(f wedge g)={f,g}, K=ker(beta), and xi=q wedge((2w-1)r)-6w wedge(qr). Then beta(xi)=1. There is NO complex-linear functional Psi on Lambda^4 V, of finite or infinite support, satisfying simultaneously

    Psi(xi wedge xi) != 0,
    Psi(xi wedge K)=0,
    Psi(K wedge K)=0.

Equivalently xi wedge xi belongs to xi wedge K + span(K wedge K). This excludes the exact proposed constant quadratic separator, not the full Pluecker intersection and not nonlinear ideal certificates with nonconstant multipliers.

## Complete certificate and proof

Put z=2w-1. Then B=C[q,z,r]/(z^2-1-4q^2r), with {q,z}=2q^2, {q,r}=z, {z,r}=4qr. In V the same xi is q wedge(zr)-3z wedge(qr). Take the twelve independent classes

    e=(z,r,q,zr,r^2,qz,qr,q^2,r^2z,qrz,qr^2,q^2z),

indexed from zero. Independence follows from the monic relation in z: B is a free C[q,r]-module with basis 1,z.

The sibling file verify_separator.py supplies 24 explicit two-vectors K_i in this basis and 25 rational coefficients. Its K_DATA and IDENTITY are the complete certificate, not search output requiring a solver. They assert the literal identity

    xi wedge xi = 2 xi wedge K_2 + sum_(a,b) c_(a,b) K_a wedge K_b,

where the remaining 24 terms and all K_i are explicitly printed in that file. In particular both sides equal -6 e_0 wedge e_2 wedge e_3 wedge e_6.

Every beta(K_i) is verified as an exact rational identity in the faithful localization r=(z^2-1)/(4q^2), using the independent formula 2q^2(f_q g_z-f_z g_q). There is no additional kernel-completeness hypothesis: it is enough that these particular K_i lie in the full kernel. Exterior multiplication and every coefficient comparison use fractions.Fraction. The verifier checks all 495 four-vector coordinates exactly.

Applying a putative Psi to the displayed identity gives Psi(xi wedge xi)=0. This contradicts the defining nonzero condition and proves the statement for the FULL V. A finite identity in a subspace is a universal falsifier of this proposed separator; it is not a bounded search being extrapolated.

Executed: python verify_separator.py. PASS: beta(xi)=1, all 24 kernel memberships, and the 25-term exterior identity. Python/SymPy exact arithmetic; no floating-point tolerance or Groebner/linear solve occurs in the verifier. Discovery used exact nullspace calculations, weight/parity splitting, and support pruning; unsuccessful numerical sparsification was not used as proof.

## Scope and corrected next step

This proves neither existence nor nonexistence of xi+K with (xi+K)^2=0. Absence of a constant quadratic separator is weaker than nonemptiness of that quadratic system. More elaborate Pluecker ideal certificates remain possible.

The earlier recommendation to prioritize this quotient was a valid falsification test, and that test now returns a definitive negative. Do not keep increasing the functional support: even arbitrary support cannot repair it. Move to actual Newton branches or nonlinear certificates that use variable multipliers.

U2's Newton/graph argument must also be distinguished from an inference about top weight powers. A common-power leading face is not itself a finite target image; subleading rows and the true differential order must be kept. The next packet will use the actual q-infinity chart, not identify the leading monomial cusp with a nonproper curve by assumption.
