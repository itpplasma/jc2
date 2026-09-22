# Independent Luna Max audit: common-face invariant

Date: 2026-09-22
Reviewer: Luna Max (independent proof audit)
Verdict: **PASS WITH SCOPE**

## Frozen input

The review packet is frozen at source base
`35132f6371fd3755c5d5c29d4870cde78d1e7097`.  The controller-supplied
ordered-addition patch is `/tmp/jc2-common-face-review.patch`, SHA-256
`8dd1a7c9027b34170adbf75ede283724a020e94e67cd8e2315f5343efd425e37`.
The checked author files have hashes

| file | SHA-256 |
|---|---|
| `proof.md` | `9c4ffc4d9a2656ef4a1f394e85e3627a052231b5fcb4c9f3c106c96d0fdaae05` |
| `check_exact.py` | `10b977d1bae6c7c71ee3d611d03a51ea99c3c60ae93050a1112fb24da4261bc8` |

The checkout has since advanced cleanly to `6c96fd02`; the incoming additions
do not alter these frozen inputs or their cited W16 dependencies.  I read the
W16 degree packet Section 5.4 and its independent review at the cited hashes,
and used the proof-audit protocol.

## Reviewed scope

I audited the exact-Jacobian implication `tau>0`, the full repeated-factor
norm and its Laurent denominator clearing, the passage to the actual chart
and all full thickenings `H_ch^r`, and the `(8,12)` same-source control.  The
review does not promote any graph or plan status.

## Evidence

The supplied replay passes:

    python3 research/a1-20260922/common-face-invariant/check_exact.py
    PASS-EXACT-COMMON-FACE-NORM; SymPy 1.14.0; 28 checks; degree 67

I also ran the clean-room oracle
`independent_oracle.py`.  It rebuilds the source map after `x=s+t,y=t`,
forms the Laurent chart by substitution, and computes the norm as the
determinant of multiplication by `Abar` in the nonreduced algebra
`Q(u)[z]/(H)`, rather than calling a resultant routine:

    python3 research/a1-20260922/common-face-invariant/review-luna-20260922/independent_oracle.py
    PASS-INDEPENDENT-MATRIX-NORM; repeated multiplicity=3; degree=67; all-r by factorization

This independently confirms the source degrees and leading coefficients,
the triple factor, the degree-67 monic norm, chart divisibility, the source
Jacobian, and the retained-line pole.  `git diff --check` reports no
whitespace errors for the tracked frozen inputs; the newly written review
files were inspected directly.

## Audit findings

The proof of positive top exponent is valid at the stated W16 scope.  If the
largest exponent of `T` were nonpositive, evaluating at `z=0` puts both
source-polynomial pullbacks in `C[u^{-1}]`; evaluating the polynomial chart at
`c=0` puts them in `C[u]`.  Their intersection is `C`, so their fixed-`z`
`u` derivatives vanish.  The restricted Jacobian is then zero, contradicting
`q*kappa*u^(-q-1)`.  This uses literal source polynomiality and does not
silently replace the chart by a Laurent coordinate ring.

For the norm, after a rational ramification `u=t^ell`, weighted homogeneity
gives every root of `H` as `rho*t^(-ell*eta)`, with zero roots and repeated
nonzero roots retained.  Since `P` has total degree and `y` degree both `d`
and is monic in `y`, the unique maximal power at each root is
`(-t_tau)^d u^(tau*d)`.  Thus the product over all `g` roots, with their
multiplicities, has leading coefficient `(-t_tau)^(dg)`.  Multiplying by a
single `U^L` clearing all negative powers and by its inverse gives a genuine
monic `F(U,X)` in `C[U,X]`.

There is a harmless sign convention in the prose: with the displayed order,
`Res_z(H,Abar-X)=prod_i(Abar(rho_i)-X)=(-1)^g chi_A(X)`, where `chi_A` is the
usual characteristic polynomial.  Cayley-Hamilton still gives the asserted
zero, including nonreduced factors, so this wording does not change any
load-bearing conclusion.  The matrix-norm oracle independently obtains the
same product for `H=z(z-u^(-1))^3`, including multiplicity three.

After `z=u^n c`, the resultant identity gives divisibility by `H_ch` after
inverting `u`.  Writing `H_ch=u^h H_0` and using `gcd(H_0,u)=1` correctly
descends the divisibility to `C[c,u]`; multiplying by `u^h` gives the stated
monic relation.  Raising that relation to the `r`th power gives a monic
degree `r*deg(F_ch)` equation modulo `H_ch^r`.  This is exactly an all-`r`
statement with a family of equations.  It does not assert that the original
`F_ch(u,A)` is zero in the full chart, nor that one fixed polynomial is zero
modulo every power.

The hostile control is correctly adapted from the reviewed source carrier.
For

    g0=s^3*t+s,  P=g0^2+t,  Q=-g0^3,

the frame `x=s+t,y=t` is linear unimodular, and the chart
`x=u^(-1), y=u^3*c-u^2` has `n=3,q=1,e=2`.  Direct substitution gives
`H=z(z-u^(-1))^3`, `H_ch=c(u^4c-1)^3`, `d=8,N=12`, and `tau=2`.  The norm

    (a0-X)(a1-X)^3

becomes the polynomial

    F(U,X)=(a0(U)-X)[U*a1(U)-U*X]^3,

which is monic of degree `16+3*17=67`.  The two chart divisibilities give
`F(u,A)=H_ch*K_0*K_1^3`, so its `r`th power has the asserted relation for
every `r>=1`, including the nilpotent thickening of the triple factor.

The control is explicitly outside the Keller hypothesis:

    J_(s,t)(P,Q)=3*g0^2*(3*s^2*t+1).

Its zero-root restriction is `u^(-2)E_0(u)` with
`E_0=3*g_0(u)^2*(-2-6u^3-3u^6)`, not a Laurent unit.  Hence it does not
satisfy the exact coupled congruence from the W16 packet.  It nevertheless
does show that the norm identities on every common-face thickening do not,
by themselves, produce global target-ring integrality: if `u=1/(s+t)` were
integral over `C[P,Q]`, transitivity would make it integral over the normal
ring `C[s,t]`, forcing `u` into `C[s,t]`, which is impossible.

## Audit result

`FIRST BAD BRIDGE`: none inside the claimed norm and control results.  The
first unsupported implication is the explicitly identified attempted lift

    F_ch(u,A)=H_ch*K and F_ch monic
        => a monic zero identity in literal C[A,B][u].

`REPLACEMENT ARGUMENT`: none needed.  The conditional suffix survives: a new
argument using the exact coupled Keller equations could still force the
right-hand factor away or construct a genuine target-ring factorization.

`UNNECESSARY DEPENDENCIES`: the norm leading-term calculation uses only the
same-source monic full-degree support, `tau>0`, and the weighted face.  It
does not use an unproved degree cutoff, formal-root coordinate, nonsquare
leading factor, even-support hypothesis, or coprime assumption.

`NON-CLAIMS`: this is not a Keller counterexample, not a universal
integrality theorem, not a composite-gcd degree-coverage result, and not a
single fixed polynomial annihilating all powers of `H_ch`.

`REOPENING CONDITION`: use the exact coupled Jacobian equations on the same
source carrier to prove a target-ring zero identity or a lawful factorization
that removes `H_ch`; the common-face norm and its multiplicities alone cannot
provide that step.
