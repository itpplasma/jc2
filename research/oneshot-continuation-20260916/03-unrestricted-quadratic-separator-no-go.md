# No constant quadratic Pluecker separator, without a support restriction

Date: 2026-09-16.
Status: an exact finite rational identity and its elementary consequence. This
excludes a proposed proof method. It does not prove JC2, does not exclude all
bracket-one pairs on the surface, and does not construct such a pair.
No claim of historical priority is made.

## Statement

Let

    B = C[q,w,r]/(w^2-w-q^2 r), V=B/C,
    {q,w}=q^2, {q,r}=2w-1, {w,r}=2qr,
    beta: Lambda^2_C V -> B, beta([f] wedge [g])={f,g},
    K=ker(beta),
    xi0=[q] wedge [(2w-1)r] - 6[w] wedge [qr].

Then beta(xi0)=1. There is NO C-linear functional

    Psi: Lambda^4_C V -> C

such that Psi(xi wedge xi) is the same nonzero constant for every
xi in beta^(-1)(1). This statement imposes NO finiteness, continuity, grading,
or finite-coordinate assumption on Psi.

In particular, there is no Psi with

    Psi(xi0 wedge xi0) != 0,
    Psi(xi0 wedge k)=0 for every k in K,
    Psi(k wedge l)=0 for every k,l in K.

The earlier file 01-finite-window-no-go.md only ruled out finite-coordinate
functionals. The present result removes that restriction. It does not rule out
higher-degree certificates or polynomial multipliers of Pluecker equations.

## Exact finite certificate

The attached quadratic_certificate.json specifies an 18-dimensional subspace
U of V, 42 explicitly given vectors K_j in Lambda^2 U, and a 52-term identity

    xi0 wedge xi0
      = sum_j a_j (xi0 wedge K_j)
        + sum_(i,j) b_(i,j) (K_i wedge K_j).             (1)

Every coefficient is rational. The right hand side and all K_j are FINITE.
Each K_j is in ker(beta). This is equality in the FULL exterior fourth power,
not equality after a weight projection or modulo a prime.

Here is the exact encoding convention, sufficient to reconstruct every entry:

1. A triple (a,b,c) in `monomials` means [q^a r^b w^c]. All triples have c=0 or 1
   and exclude the constant, so they are linearly independent in V.
2. List the pairs (i,j), 0<=i<j<18, in the order returned by lexicographic
   combinations. A key t in `xi` or a `kernels` entry means the t-th pair in this
   zero-based list. Its value is the rational coefficient of e_i wedge e_j.
3. `xi` is xi0. `kernels` gives the K_j, with their integer labels.
4. A `terms` entry [["x",j],c] means c*xi0 wedge K_j.
   An entry [["k",i,j],c] means c*K_i wedge K_j.

The basis in order is

    w, r, rw, r^2, r^2w, r^3,
    q, qw, qr, qrw, qr^2,
    q^2, q^2w, q^2r, q^2rw, q^2r^2, q^3, q^3r.

`verify_quadratic_certificate.py` is a self-contained exact verifier using only
Python's standard library and rational arithmetic. It implements the defining
relation by

    w^c = w^(c-1) + q^2 r w^(c-2), c>=2,

computes all brackets from the three generator brackets above, and implements
exterior products by alternating permutations. It checks beta(xi0)=1,
beta(K_j)=0 for all 42 vectors, and (1) in every exterior coordinate. It also
checks xi0 wedge xi0 is nonzero. No discovery matrix or modular computation is
trusted by the verifier. Run, in this directory:

    python3 verify_quadratic_certificate.py

The included quadratic_verification.json records the successful replay.
The finite identity (1), not extrapolation from a support census, proves the
unrestricted claim about all linear functionals Psi.

## Proof of the theorem from the certificate

Suppose Psi(xi wedge xi)=lambda for every xi with beta(xi)=1. For any k in K,
xi0+t*k is in that affine fibre for every t in C. Expanding gives

    lambda = Psi(xi0 wedge xi0)
              + 2t*Psi(xi0 wedge k) + t^2*Psi(k wedge k).

Thus Psi(xi0 wedge k)=Psi(k wedge k)=0. Applying the latter equality to k+l
and polarizing gives Psi(k wedge l)=0 for all k,l in K. Apply Psi to (1):
every term on the right vanishes, so lambda=Psi(xi0 wedge xi0)=0.
This contradicts lambda!=0. QED.

There are no continuity or infinite-sum issues in this proof: every expression
fed to Psi is a finite exterior tensor, including the exact identity (1).

## Scope and the surviving mathematical question

It is still possible that every xi in beta^(-1)(1) has xi wedge xi != 0.
The theorem says that this cannot be proved by a SINGLE fixed linear functional
on exterior-four giving a nonzero constant on that entire affine fibre.
Nor does the theorem assert that the 18-dimensional affine slice contains a
rank-two point. A lack of a constant quadratic certificate is not existence.

The unresolved producer question is still whether beta^(-1)(1) contains a
finite-support decomposable tensor. The earlier informal top-weight/finite-end
identification is independently falsified by 02-actual-finite-end-order.md.
Neither of those outstanding questions is answered by (1).

## Provenance

Base inspected branch head: eb404b43c852ce41b1084c5fb693674d4b53ffb8 on
worker/oneshot-boundary-cokernel-20260916. The already present files
01-finite-window-no-go.md and 02-actual-finite-end-order.md are prior work, not
new results of this continuation. The original affine fibre and Euler splitting
were recorded in a39c3ad685426d581eb3fe31d63bca00b6ee1621.
