# Luna Max review: fibrewise Riemann--Hurwitz and escape identity

Reviewer: Luna Max, 20 September 2026. Frozen base:
cbd69bd091a17650809d295a1ec9269e8ba4f1bd.

Reviewed packet hashes:

- P-S02 escape identity:
  726e6d60aba0310ec0745ab18fe659c1fd70202520d8005cfb9410b9528257bf
- INV-C algebra-6 second derivation:
  ff346ebbdd6338d8b9a2fe606e4e85855d5ce231bfcfb2fb1d51c12a08912bbe
- P-S12 unit-fibre derivation:
  96ef8b636203f647de071a9c3c0cceea1ca7b72914df2a31355b5f76e78f5b21
- P-S09 infinity-asymmetry correction:
  6aef1f6778ee4cf20374cc89b2e9738362e18e5f935d37b9c88867727d6f0b71

## Verdict

**PASS WITH SCOPE.** The following statements are independently confirmed.

1. For a component C of a reduced fibre P=c and a nonconstant restriction
   q=Q|_C, the corrected identity

       deg(q) = chi(C^nu) + E_C + R_C

   holds, where E_C is the sum of ramification indices at finite-valued
   punctures and R_C is the affine ramification contribution.
2. For a Keller pair, dP is nowhere zero and dQ restricts without zeros on
   every fibre component. Hence R_C=0 and

       deg(Q|_C) = chi(C) + E_C.
3. If no component of the target line P=c lies in the nonproper set, the
   component degrees sum to the generic field degree:

       sum_C deg(Q|_C) = mu.

   Therefore, for every c,

       mu = chi(F_c) + E(c),   E(c)=sum_C E_C.
4. For generic c, the additional budget E(c)=rW, with
   W=sum_i m_i m'_i, follows from the Chau parametrization degrees and the
   transverse cyclic missing-divisor model, after deleting the finite
   singular/special set.

The fourth item is conditional on the packet's named generic hypotheses
(C4)/(C5): the generic missing divisor must have the transverse cyclic local
model, and the imported Chau degree statement must be applied in the chosen
target coordinates. The singular-point corrections and the unconditional
pointwise excess formula are not promoted by this review. The identity is
bookkeeping, not a JC2 obstruction.

## Independent proof

Let C^nu be the normalization of C, let bar C be its smooth projective
completion, and let qbar:bar C -> P^1 be the extension of Q. Write g for
the genus, n_inf for the number of punctures, and d=deg(qbar). At a puncture
mapping to infinity the ramification indices sum to d. At a finite-valued
puncture their sum is E_C. The remaining ramification occurs on C^nu and
has total R_C.

Riemann--Hurwitz gives

    2g-2 = -2d + R_C + (d-n_pol) + (E_C-n_fin)
          = -d + R_C + E_C - n_inf.

Rearranging gives d=2-2g-n_inf+E_C+R_C, which is the displayed formula.

For a Keller pair, dP is nonzero, so every fibre is a smooth reduced affine
curve. If dQ vanished on the tangent line ker(dP) at an affine point, dQ
would be proportional to dP there, contradicting dP wedge dQ nonzero.
Thus Q is nonconstant and unramified on every fibre component; no affine
ramification term remains.

For the degree sum, choose b outside the finite set S_F intersected with the
line P=c and outside the finite branch-value sets of the restrictions to the
finitely many fibre components. The Keller map is finite etale of degree mu
at (c,b), so the number of affine preimages is mu. That number is the sum of
the restriction degrees, proving the sum identity. A target component cannot
equal P=c because the imported Chau parametrization has positive degree
deg(P|h_i^nu)=m'_i r; hence the argument applies for every c in the Keller
setting.

For generic c, the line meets each normalized h_i in m'_i r distinct smooth
ordinary points. At a point with a transverse cyclic missing-divisor model,
the local fibre branches contribute total finite-valued Q-ramification equal
to the missing weight m_i, independent of the line intersection
multiplicity. Summing over the m'_i r points gives
E(c)=r sum_i m_i m'_i=rW. The same argument with P and Q exchanged gives
the symmetric formula with sW.

## Controls

The exact packet controls were replayed successfully:

    python3 research/unblock-round-20260920/packets/P-S02-escape-identity-fib.py
    python3 research/unblock-round-20260920/packets/P-S02-escape-identity-loc.py
    python3 research/unblock-round-20260920/packets/P-S02-escape-identity-split.py
    python3 research/unblock-round-20260920/packets/P-S12-unit-fibre-deg.py

All four exited zero. The controls include affine-ramification failures for
non-Keller maps, a contracted-component rejection, degree sums on Keller
controls, and the finite-map/localization mutations. They independently
support the correction that omitting R_C is invalid outside the Keller case.

## Boundary

This review does not promote the packet's singular-point positivity claim,
the unconditional seed inequality through special points, the imported
Suzuki--Ha--Le theorem, or any contradiction from the identities. It does not
show that the missing weights W are nonzero or that the resulting Euler/RH
budgets close a Keller passport. The first downstream gap is exactly the
singular/special-point escape consumer and its comparison with a source
restriction; the unrestricted JC2 statement remains open.

Promotion: INDEPENDENT-PASS-WITH-SCOPE for
UNBLOCK_20260920_FIBRE_RIEMANN_HURWITZ_AND_ESCAPE_IDENTITY, with the
generic formula explicitly conditional on (C4)/(C5).
