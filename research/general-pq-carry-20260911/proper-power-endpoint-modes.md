# First correction modes at a genuine proper-power endpoint

11 September 2026. AUTHOR PROOF; independent review pending. This replaces the exact-p-th-power endpoint hypothesis of `endpoint-linear-modes.md` by the actual proper-power endpoint

    A_0=G^(p/d), B_0=G^(q/d), d=gcd(p,q).

It is the endpoint mode theorem relevant to the genuine residual frontier.

## 1. Setup

Write

    p=d a,
    q=d b,
    gcd(a,b)=1,

and assume at x=0

    A_0=G(w)^a,
    B_0=G(w)^b,                                          (1)

with G monic of degree beta*d.

Use the full hatted Jacobian equation

    x(A_xB_w-A_wB_x)
      +Delta(q A_wB-pAB_w)
       =c x^(Delta(p+q)).                                (2)

Let r>=1 be the first x-order, after any common lower correction of G has already been absorbed, at which the pair has an additional perturbation

    A=G(x,w)^a+x^r A1(w)+O(x^(r+1)),
    B=G(x,w)^b+x^r B1(w)+O(x^(r+1)).                     (3)

Assume r<Delta(p+q), so the right side of (2) has no x^r term.

Define the composition defect

    Phi=a B1-b G^(b-a) A1.                               (4)

## 2. Exact ODE

The x-multiplied ordinary Jacobian contributes

    -r G^(a-1)G' Phi.                                    (5)

The linear part of the second term in (2) is

    -d Delta G^(a-1)(G Phi'-bG'Phi).                     (6)

Therefore the x^r equation is

    **d Delta G Phi'+(r-qDelta)G'Phi=0.**                (7)

No assumption that G is a d-th power is used.

## 3. Polynomial solutions

If Phi=0, the perturbation is tangent to the proper-power composition locus.

Suppose Phi is nonzero. Equation (7) integrates in C(w) to

    Phi=c G^(b-r/(dDelta)),                               (8)

for c in C*.

Comparing degrees in w gives

    deg Phi=beta*d*b-beta*r/Delta.                       (9)

Because gcd(beta,Delta)=1 and deg Phi is an integer,

    **Delta divides r.**                                 (10)

Write

    r=k Delta.                                           (11)

Then

    Phi=c G^(b-k/d).                                     (12)

## 4. Maximal perfect-power index of G

Write

    G=J^e                                                     (13)

with e maximal and J not a proper power.

The marked endpoint factorization gives

    (w-kappa)^(Delta*d) divides G,

and deg G=beta*d. Since gcd(beta,Delta)=1, every perfect-power index e of G divides

    gcd(beta*d,Delta*d)=d.                               (14)

Hence

    **e divides d.**                                     (15)

Put

    c0=d/e.                                               (16)

Equation (12) becomes

    Phi=c J^(e*b-e*k/d).                                 (17)

Since J is not a proper power, this is a polynomial exactly when

    e*k/d is an integer

and the exponent is nonnegative. Equivalently

    **c0 divides k,       1<=k<=q.**                     (18)

Writing k=c0*ell, the allowed noncomposition mode is

    **Phi=c J^(e*b-ell).**                               (19)

## 5. Two limiting cases

### Primitive common root

If e=1, then c0=d. The first noncomposition corrections can occur only at

    r=d Delta, 2d Delta, ..., b d Delta=qDelta,          (20)

with modes

    G^(b-1), G^(b-2), ..., 1.

Thus a primitive genuine common root is substantially more rigid than an exact p-th-power endpoint.

### Exact d-th power common root

If e=d, then c0=1 and G=J^d. Equation (19) becomes

    Phi=c J^(q-k),                                       (21)

for every 1<=k<=q. This is exactly the theorem in `endpoint-linear-modes.md` with H=J.

So the earlier calibration theorem is the maximally nonprimitive endpoint case of the present result.

## 6. Genuine (72,108) 2:3 frontier

For every recorded frontier tuple

    a=2,
    b=3.                                                  (22)

Hence if the common root G is primitive (e=1), only THREE noncomposition endpoint orders are possible:

    r=d Delta, 2d Delta, 3d Delta,                        (23)

with defects proportional to

    G^2, G, 1.                                            (24)

If G has perfect-power index e|d, the spacing is d/e times Delta and there are 3e possible modes.

This converts the endpoint freedom from q possible Delta-spaced modes to at most 3e modes, controlled by the actual perfect-power index of the common root.

## 7. Relation to the D-adic digit variety

The maximal power index e is visible in the gcd-root digit state. If all gcd-root digits vanish, G=J^d and e=d; otherwise generically e is smaller, with the primitive case e=1 the most rigid.

Thus the convolution-defect programme and the endpoint-mode programme address
the same endpoint geometry from two sides:

- carry-corrected D-adic endpoint-image defects may measure departure of G from a d-th power;
- smaller e sparsifies the allowed noncomposition endpoint modes by (18).

A termination argument can therefore split by e, but the needed
carry-corrected endpoint-image equations and their nonvanishing criterion
remain open.

## 8. Scope

This theorem classifies only the first correction after already absorbed common-root corrections. Higher corrections have nonlinear forcing from earlier modes. It does not prove that any allowed mode extends to a full Laurent Keller branch.
