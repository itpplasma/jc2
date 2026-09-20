# Independent review: global B0 cross-factor adjunction

20 September 2026. **PASS-WITH-SCOPE / REPAIRED.**

Reviewed packet:
`research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md`.
Reviewed base: `f52bf0e1430f07ae9e13563fc6ff29a605c8c3c0`.

## Verdict

The common-source identity is correct.  On the normalization of every
irreducible factor `T_i=0` of

    T=Q^r-beta^r P^s=product_i T_i,

put `H_i=T/T_i` and let `z` satisfy
`P=z^r, Q=beta z^s`.  With the Poincare-residue differential `eta_i`
defined intrinsically (locally `dx/T_{i,y}` where `T_{i,y}!=0`, and
`-dy/T_{i,x}` where `T_{i,x}!=0`), one has

    H_i dz = kappa beta^(r-1) z^((r-1)(s-1)) eta_i.       (A)

Hence

    div(H_i)
      = div(eta_i)-R_z+M Z_0+(2-M)Z_inf,
    M=(r-1)(s-1).                                         (B)

At the generic-centred clean finite contacts where the already reviewed tame
closed-point base-change model applies, (B) gives exactly

    ord_p(eta_i)-ord_p(H_i)=e_j/gcd(e_j,I_y)-1

on each normalized branch and therefore

    R_(j,y)=f_j(e_j-gcd(e_j,I_y)).

Thus the packet really converts the finite ramification defect into a
**same-source cross-factor adjunction defect**.  This is materially stronger
than the previous separate target-contact bounds.

The packet does **not** prove the sign
`ord_p(eta_i)<=ord_p(H_i)`.  That sign, or an equivalent global divisor
inequality, is now the load-bearing B0 theorem.

## Reconstruction

On `T_i=0`, the factorization and chain rule give

    H_i J(P,T_i)=J(P,T)
                =r kappa Q^(r-1)
                =r kappa beta^(r-1) z^(s(r-1)).

The residue identity `dP=J(P,T_i) eta_i` and `P=z^r` give

    H_i r z^(r-1) dz
      =r kappa beta^(r-1) z^(s(r-1)) eta_i,

which is (A) after cancellation in the function field.  Since

    div(dz)=R_z-2Z_inf,
    div(z)=Z_0-Z_inf,

taking divisors yields (B).

At a clean contact the normalized local model has
`g=gcd(e_j,I_y)` branches for each residue sheet and ramification index
`e_j/g`.  The contact value of `z` is finite and nonzero, so the
`Z_0,Z_inf` terms vanish there.  Summing the resulting
`e_j/g-1` over the `f_j g` branches gives the reviewed normalized
base-change ramification contribution.

The global degree check in the packet is also correct: degrees of both sides
of (B) cancel identically by Riemann--Hurwitz.  Therefore no contradiction can
come from total divisor degree alone; a closing sign must use where the
zeros/poles occur, i.e. literal RNS support or the source boundary tree.

## Repair to packet wording

The displayed notation

    eta_i = dx/(partial_y T_i) = -dy/(partial_x T_i)

must be read patchwise/intrinsically.  For a vertical or horizontal plane
factor one denominator can vanish identically.  The Poincare residue
differential is nevertheless well-defined in the function field using the
nonzero partial derivative.  This is a wording repair, not a failure of (A).

Section 3 is valid only at the generic-centred clean finite contacts covered by
the repaired tame/strictly-henselian local theorem already used in B0/33--36.
It must not be extrapolated to arbitrary singular closed points.

## Chau citation debt from B0/38--41

The separate Sol repair on the forced one-degree contact drop can now be
discharged at theorem level.  Nguyen Van Chau, *Note on the Jacobian condition
and the non-proper value set*, Ann. Polon. Math. 84 (2004), Theorem 1, states
that after a source frame with

    deg P=deg_y P=K d,   deg Q=deg_y Q=K e,

and leading source coefficients `A,B`, **every irreducible component** of
the nonproper set has a polynomial parametrization

    xi -> (A xi^(m d)+lower, B xi^(m e)+lower).

For the literal RNS top forms in the auxiliary source frame,
`A=h^r, B=beta h^s`; hence `B^r/A^s=beta^r`.  Factoring Chau's
parametrization through the proper normalization cancels the leading
coefficient of the self-map exactly as reconstructed in B0/40.  Therefore the
source-pinned ratio required by B0/41 is supplied by the cited theorem, at its
stated hypotheses.

Accordingly the componentwise conclusion

    lc(q_alpha)^r=beta^r lc(p_alpha)^s,
    deg(q_alpha^r-beta^r p_alpha^s)<=m'_alpha*r*s-1

may be promoted to **INDEPENDENT-PASS-WITH-SCOPE**.  The target-side sharp
control B0/39 still proves that this one-degree loss alone is not terminal.

Primary source:
Nguyen Van Chau, Annales Polonici Mathematici 84 (2004), 203--210,
Theorem 1, DOI 10.4064/ap84-3-2.

## Remaining B0 theorem

After this review the fastest terminal target is no longer another contact
capacity estimate.  It is one of the equivalent same-source statements

    ord_p(eta_i) <= ord_p(H_i)
        at every finite missing point,

or a global effective-divisor version strong enough to imply

    R_fin=0,

which contradicts the independently reviewed generic-centre theorem
`R_fin>=1` for a nonbirational survivor.

If that pointwise sign is false, the next acceptable result is an aggregate
divisor inequality forcing

    D=sum_alpha m_alpha*d_alpha <= mu-2.

No B0 or JC2 closure is claimed by this review.
