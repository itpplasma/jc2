# Refreshed adjoint, Rees and full-incidence comparison

2026-09-15. Decision: FOLLOW THROUGH on the exact quotient interfaces.
Status: AUTHOR PROOF of the elementary comparison below. Sibling auxiliary
results retain their own review status; no terminal theorem is imported.

## 1. The desired adjoint is exactly a dual of the projective source class

Use E_proj=coker[T,(0,-d)] and alpha=[(1,0)] from 08. Over the literal
coefficient ring A, even if nonreduced,

    Hom_A(E_proj,A)
      = {lambda on F direct-sum N:
             lambda*T=0 and lambda*(0,d)=0}.             (1)

This follows directly by applying Hom(-,A) to the presentation, or by the
universal property of the quotient. If lambda(alpha)=c, then

    lambda(beta_kappa)=c*kappa.                          (2)

Conversely, for T,d,lambda,c independent of kappa, a polynomial identity
lambda*T=0 and lambda(beta_kappa)=c*kappa over A[kappa] forces the two
coefficient identities in (1) and lambda(alpha)=c. Thus the source-only,
kappa-independent normalized adjoint asked for in R10-09 is precisely a
dual separator of THIS integral class. The nonzero affine class c0 of 08
is not an obstruction to such a functional: the functional must kill it.
No claim that nonzero module classes always have such an A-valued dual is
made; the torsion and nilpotent controls of 04 show why that is false.

## 2. Identification after the new small complete dual reduction

Read in full the refreshed R10-09 file
05-residue-separator-and-small-dual-interface.md, blob
9688faa33f89502c2c1eee6a70cf6871c27e1405.
Its stated remaining system on the explicitly allowed Delta-unit stratum is

    T_small*z=b0+kappa*b1,
    number of z columns=(n-m)V+1.                        (3)

The exact unit-pivot reductions in that note give the cokernel isomorphism

    coker T_raw ~= coker T_small,
    c0 |-> [b0], c1 |-> [b1].                            (4)

To verify the source assertion, for one block elimination
T=[[P,Q],[R,S]] with P a stated unit matrix, the target quotient map is

    (v_I,v_K) |-> v_K-R P^-1 v_I.

Apply this SAME A-linear map separately to the constant and kappa source
vectors. Iterating gives (4), and does not drop the affine term.
Consequently our global integral source class on that stratum is

    alpha <-> [b1] in coker[T_small,b0].                 (5)

The sign of the appended b0 column does not change its image. Formula
(5) is an exact comparison, not a new nonvanishing theorem. The graph
s=1 and every nonlinear H9 equation remain as in 08.

Equations (1),(5) say exactly what a small adjoint must do:

    nu*T_small=0, nu*b0=0, nu*b1 a unit.                 (6)

The sibling's Schur adjoint then lifts it to the entire original matrix.
If nu instead depends on kappa, only the actual full source-evaluation
identity can be used; one may not compare polynomial coefficients as
though it were kappa-independent.

Theorem 07 supplies, on every smooth complex corner fibre, the COMPLETE
raw Jacobian kernel 1,P,...,P^floor(n/m). It constrains actual homogeneous
solutions of (3), but does not identify all of its uneliminated columns
with homogeneous modes before its remaining rows are imposed. Nor does
it replace nonreduced A by its geometric fibres.

## 3. Refreshed primal source block

Read R10-04's 03-canonical-source-block-over-the-coefficient-ring.md,
blob f77db1a2af760406ec4801a7c09321ed7d577a1c. It gives a finite polynomial
raw diagnostic and its first defect source coefficient while explicitly
retaining the global source-survival gap. Its displayed source block
may be appended only with its proven consequence status and with all
original source rows retained. It is not an automatic separator of alpha.

The existing raw/Rees chain identification in 01 is unchanged. Appending
the coherent mark-scale column produces the Rees version of E_proj, and
its source test requires the same saturation on each coefficient fibre.
The formal coordinate used by the refreshed diagnostic is not substituted
for a polynomial source basis. A strict filtration statement is not
imported from the exact unfiltered Schur comparison (4).

## 4. Refreshed H9 positive-contact evidence

Read R10-07's 003-twelve-row-source-family.md, blob
d59f9314a45a91b803a34e4e0f15f1c3c9d3f5a0. It reports an exact three-parameter
family satisfying the source prefix through relative drop 12, with 71
remaining native source rows and no full Keller claim. This strengthens
the reason for keeping the complete incidence in 04: rejecting the older
two-row residual control in 05 is not a proof that all legal corrections
fail. The new prefix does not contradict our complete-kernel theorem:
it does not solve the full source equations, and P itself also varies.
No computations from that sibling are reported as this worker's checks.

## 5. Terminal obligation in its smallest currently justified form

On the surviving small-system stratum, a sufficient universal source-only
proof is fibrewise nonvanishing of [b1] in coker[T_small,b0], or a complete
family of its dual separators (6), with all nonlinear H9 strata retained.
Where that quotient class vanishes, one must return to the exact affine
source pencil and s=1 incidence; quotient vanishing is not completion.
A zero localized full incidence algebra, with a kappa-power certificate,
would close the prepared-witness route described in the handoff README.

This note supplies the exact global-to-small algebraic identification. It
does not establish the missing universal nonvanishing of (5).
