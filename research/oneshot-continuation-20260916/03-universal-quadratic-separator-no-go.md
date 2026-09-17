# No universal scalar quadratic Pluecker separator, even with infinite coordinate support

Date: 2026-09-16. This strengthens 01-finite-window-no-go.md and rules out the specific quadratic separator proposed in the preceding discussion. It is not a proof of JC2, not a counterexample, and not an exclusion of the entire Poisson producer.

Put z=2w-1, so

    B=C[q,r,z]/(z^2-1-4q^2r),
    {q,r}=z, {q,z}=2q^2, {z,r}=4qr.

Let V=B/C, beta:Lambda^2 V -> B be the bracket map, K=ker(beta), and

    xi=[q] wedge [zr]-3[z] wedge [qr].

Then beta(xi)=z^2-4q^2r=1.

## Theorem

For every C-linear functional Psi:Lambda^4 V -> C, with NO restriction on its coordinate support, the function

    Q_Psi(eta)=Psi(eta wedge eta)

cannot be a nonzero constant on the affine space beta^(-1)(1).

Consequently there is no Psi satisfying all three conditions

    Psi(xi wedge xi)!=0,
    Psi(xi wedge k)=0 for all k in K,
    Psi(k wedge l)=0 for all k,l in K.                  (1)

In fact every individual Q_Psi has a zero somewhere on beta^(-1)(1). This last statement does not say that all Pluecker quadrics have a COMMON zero.

## Proof from an explicit finite identity

The accompanying self-contained verifier defines 31 concrete k_i in K supported on the following 15 independent basis classes:

    e0=z, e1=r, e2=rz, e3=r^2, e4=r^2z, e5=r^3,
    e6=q, e7=qz, e8=qr, e9=qrz, e10=qr^2,
    e11=q^2, e12=q^2z, e13=q^2r, e14=q^3.

The indices i of the k_i are labels, not basis indices. The file's KERNEL_DATA gives every k_i as an integer linear combination of e_a wedge e_b. Its IDENTITY_DATA gives the following exact identity in Lambda^4 V:

    xi wedge xi = -2 xi wedge k8
      -35/16 k0 wedge k18 +25/6 k0 wedge k42 -25/2 k0 wedge k45
      -25/12 k1 wedge k32 +35/144 k1 wedge k61 +10/3 k2 wedge k39
      +19/54 k3 wedge k58 -5 k5 wedge k33 +3/4 k5 wedge k41
      +5/9 k5 wedge k57 -67/36 k6 wedge k14 -19/18 k6 wedge k22
      +20/9 k6 wedge k56 +19/108 k7 wedge k58 -13/3 k8 wedge k8
      +5/6 k9 wedge k9 +7/18 k9 wedge k20 -10 k9 wedge k49
      -10/9 k10 wedge k44 -1/6 k11 wedge k18 +19/24 k11 wedge k24
      +17/36 k15 wedge k44 +23/18 k15 wedge k52 -23/12 k17 wedge k41.
                                                               (2)

For example,

    k8=-[z] wedge [qr]-[r] wedge [qz]+[rz] wedge [q],

whose bracket is zero by the Leibniz rule. All other kernel relations are checked in exactly the same literal ring.

Suppose Q_Psi is constant c on xi+K. For k in K, evaluating on xi+t k and comparing powers of t yields

    Psi(xi wedge k)=0, Psi(k wedge k)=0.

Polarization gives Psi(k wedge l)=0 for all k,l in K. Applying Psi to (2) gives c=Psi(xi wedge xi)=0. This proves the main theorem and excludes (1).

For the last assertion, assume Q_Psi has no zero on xi+K. On every affine line in this space it is a one-variable complex polynomial of degree at most two with no root, and hence is constant. Any two points lie on such a line, so Q_Psi is a nonzero constant on xi+K, contradicting the theorem. QED.

## How the finite certificate verifies an unrestricted theorem

The computation is not an exclusion of bounded-degree F,G. It verifies the finite polynomial/exterior identity (2). The hypotheses on a UNIVERSAL separator force it to vanish on every term of its right hand side, regardless of any additional, higher-degree inputs on which the functional is defined. Therefore the theorem applies to every functional on the full infinite-dimensional Lambda^4 V.

There are two independent arithmetic replays:

1. The identity was extracted using an exact rational SymPy kernel computation and checked as an exterior-vector equality.
2. verify_quadratic_separator.py uses only Python's standard library and fractions.Fraction. It independently computes every monomial bracket, reduces using z^2=1+4q^2r, verifies beta(xi)=1 and beta(k_i)=0 for all 31 k_i, and expands both sides of (2) in the exterior basis. It prints PASS.

No floating-point calculation is used by the certificate verifier. A separate floating-point sparsification experiment was not used as evidence and did not replace (2).

## Boundaries of the result

This does not rule out the existence of a decomposable eta in beta^(-1)(1), and does not produce one. It does not exclude simultaneous nonlinear constraints, higher-degree elimination identities, F-dependent adjoint objects, or a genuine polynomial degree-descent theorem. It proves that the particular single scalar quadratic obstruction proposed earlier is unavailable, even after removing the finite-coordinate restriction.
