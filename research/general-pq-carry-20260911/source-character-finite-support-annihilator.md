# Source-character finite-support Euler annihilator

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a universal necessary condition for a branch already known to satisfy
the signed-strip source chart and original-plane hatted polynomiality. It
sharpens finite Laurent support into an exact differential identity. It is a
producer input and a component discriminator, not a proof of global descent.

## 1. Hypotheses and modes

Let

    Delta=beta-alpha>0,
    x=z^beta,
    gcd(alpha,beta)=1,

and write a monic depressed normalized coefficient as

    A=t^n+sum_(j=2)^n u_j(z)t^(n-j),
    n=beta*p.

Assume the actual source-root action

    A(zeta z,zeta^alpha t)=A(z,t),  zeta^beta=1,

and the signed-strip/original-plane scaling

    uhat_j(x)=z^(Delta*j)u_j(z) in C[x],
    deg_x uhat_j<=j.                                  (1)

The same argument applies to every normalized coefficient of the other
polynomial target when its corresponding hatted scaling and degree bound hold.

Expand

    uhat_j(x)=sum_(r=0)^j c_(j,r)x^r.

Then

    u_j(z)=sum_(r=0)^j c_(j,r)z^(beta*r-Delta*j).        (2)

The source character is consistent term by term because

    beta*r-Delta*j == alpha*j (mod beta).               (3)

Thus the only allowed Laurent exponents are the finite list

    beta*r-Delta*j,  0<=r<=j.                            (4)

## 2. Exact Euler identity

Set

    E=(z/Delta)d/dz=(sigma)d/d(sigma),
    sigma=eta*z^Delta,  eta in C*.

Each mode in (2) is an eigenvector of `E` with eigenvalue
`(beta*r-Delta*j)/Delta`. Therefore every admissible coefficient satisfies

    **prod_(r=0)^j (Delta*E+Delta*j-beta*r) u_j=0.**     (5)

This identity is exact in the coefficient field and retains every allowed
mode; it does not set constants or zero strata to zero. For example, at
`alpha=1,beta=2,j=2`, (5) is

    E(E-2)(E+2)u_2=0,

with modes `z^-2,1,z^2`, equivalently `sigma^-2,1,sigma^2` after
`sigma=eta*z^Delta`.

## 3. Component test

On a normalized algebraic carrier component with local parameter `tau`, use

    E=(sigma/(d sigma/d tau))d/d tau

where the denominator is nonzero on the chosen smooth open. If an implicit
carrier calculation gives a nonzero value for the left side of (5), that
component cannot contain a dense branch satisfying (1). This is an exact
component exclusion, not a genericity assertion about the whole carrier.

The test remains valid for all `p,q` and all Magnus constants because it uses
only the source character and the hatted support bounds. It is therefore a
cheap discriminator for the arbitrary-`p,q` producer problem.

## 4. Exact boundary

The theorem assumes the signed-strip/original-plane hatted polynomiality and
the degree bound in (1). It does not prove those hypotheses from canonical
tail equations, and it does not control components contained in a digit
discriminant, singular/vertical carrier components, endpoint degeneration, or
the simultaneous two-ended descent problem. Vanishing of (5) is necessary,
not sufficient, for a global branch.

Replay:
`check_source_character_finite_support_annihilator.py`.
