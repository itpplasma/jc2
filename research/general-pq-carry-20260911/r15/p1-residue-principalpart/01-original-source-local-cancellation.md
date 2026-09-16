# Original-source local cancellation: exact native map and a higher-jet no-go

2026-09-16. AUTHOR-PROOF / decisive failed mechanism; independent review pending.
This is NOT a degree-one theorem. It settles the proposed replacement of a vanishing residue by an unrestricted higher principal-part dual. It does not discard the native opposite-endpoint constraints.

## 1. Original generic fibre and its differential

Use the original rings R=C[x,y], L=Frac(R), K=C(P), S=K tensor_{C[P]} R, q=Q, with J(P,Q)=kappa!=0. The relative differential omega_P is characterized by

    omega_P=dy/P_x=-dx/P_y,
    dH=J(P,H) omega_P,       dq=kappa omega_P.

The displayed fractions are used on the respective charts and agree in Omega_{L/K}. The gradient unit ideal makes omega_P regular and nowhere zero on U=Spec S. Let N be the integral closure of K[q] in this same L, and T=Spec N minus U. The reviewed R14-P2 interface gives a finite set of missing closed points and, after the single geometric field extension k/K,

    S_k/N_k = direct sum_{v in T_k} PP(s_v),
    PP(s)=k((s))/k[[s]].                                  (1)

This is the principal-parts map of the actual affine source. Its surjectivity follows from affine H^1 vanishing on Spec N_k, not from a projective Mittag-Leffler assertion. The exact dependencies are in 00-working-packet.md. Primary affine-vanishing reference: Stacks tag 01XB; normalization/open immersion: tag 02LQ.

## 2. The complete native-source-to-principal-part map

Put PP_Omega(s)=k((s))ds/k[[s]]ds and delta=J(P,-)/kappa. For each original place define

    Theta_v(H)=pp_v(H dq),   H in S_k.

No native monomial is omitted. If x=x_v(s), y=y_v(s), then the column attached to H=x^i y^j is computed by substituting the COMPLETE Laurent expansions x_v,y_v. The Keller chain rule gives

    Theta_v(delta H)=pp_v(d(H_v)).                       (2)

In particular, for every r>=1,

    [s^(-r)ds] Theta_v(delta H)
       =(1-r)[s^(1-r)] H_v.                              (3)

Thus the residue row r=1 is zero on every native column; every higher row r>=2 extracts a generally nonzero pole coefficient of the INPUT H. Formula (3) retains all lower terms and all cancellations in H_v. It is not a top-face formula.

At a finite-q place choose q=q_v+s^e, e>=1. Then dq=e s^(e-1)ds is regular. Hence

    Theta_v(1)=0                                         (4)

for every finite-q missing place, ramified or unramified. Equivalently every principal-part coefficient of kappa omega_P vanishes there. A nonzero principal part of x or y is not a nonzero principal part of the constant Jacobian source.

This identifies exactly the form-dependent step in P1-RES. For P=F(x,xy), F(0,Z) nonconstant, its boundary chart produces a nonzero residue of omega_P BEFORE a rational Q exists. Once a mate exists, its finite-q places instead satisfy (4). Mixed-weight terms cannot be dropped when identifying those places.

## 3. Complete cancellation theorem

**Theorem LC.** On each individual missing place the following sequence is exact:

    0 -> PP(s) --d--> PP_Omega(s) --Res--> k -> 0.         (5)

Consequently every k-linear functional on direct sum_v PP_Omega(s_v) that annihilates pp(dH) for EVERY H in S_k is a linear combination of the INDIVIDUAL residues. This holds even without a finite jet-depth bound on the functional.

**Proof.** A principal part is a finite sum. For j>=1,

    d(s^(-j))=-j s^(-j-1)ds.

Every differential principal-part coefficient except that of s^-1 ds has a unique finite principal-part primitive. A derivative has zero residue, and no nonzero function principal part differentiates to zero. This proves (5). By (1), any prescribed function principal part at one missing place, with zero principal parts at all the others, is realized by an element of S_k. Applying d proves that the global native derivative columns realize the direct sum of all the kernels of the separate residue maps. The quotient is therefore exactly k^{T_k}. QED.

An annihilator that is k-linear and kills delta(R) also kills delta(S_k): delta is K-linear and localization in P followed by extension to k gives S_k. Thus the theorem genuinely tests ALL original polynomial columns, not only a local substitute. Individual witnesses in S_k need not themselves be single complex-coefficient polynomials; if a linear functional detects their k-linear combination, it necessarily fails on at least one underlying native polynomial column.

There is no rank/generic-coefficient assumption. At e=1 the same statement holds. Multiple points over one q-value remain separate summands. No coefficient-scheme reduction, radical test, or nilpotent assertion is made.

## 4. Lower-term cancellation has no terminal higher-jet remainder

For a complete differential alpha=(sum a_n s^n)ds with finite principal part, define

    H_pp=sum_{n<=-2} a_n/(n+1) s^(n+1).

Then pp(alpha-dH_pp)=a_-1 s^-1 ds. This is a FINITE triangular elimination for each actual principal part. It terminates at the ordinary residue, not at a new noncancellable higher coefficient. If the ordinary residue is zero, every principal-part coefficient is removed. The assertion concerns local principal parts; it does not assert that a global primitive exists on a positive-genus curve.

A raw selector of the first nonzero higher pole coefficient cannot both annihilate all native columns and detect the source: (3) supplies a native-column witness against it. Adding endpoint rows could change the restricted affine problem, but then one must prove the endpoint identity on that actual restricted subspace. Local exactness does not supply that identity.

## 5. Explicit controls

(a) Same-value places: take N=k[s], q=s^2, S=k[s,s^-1,(s^2-1)^-1]. The deleted places 1 and -1 are unramified and both lie over q=1; 0 is ramified. For

    h=1/(s(s^2-1)),
    h dq=2 ds/(s^2-1),

the individual residues at 1,-1 are 1,-1, while the field trace of h is zero. For every j>=1, (s-1)^-j has a nonzero exact higher pole at 1 and no pole at -1. This is a curve control, not a plane Keller counterexample.

(b) Original polynomial P with rational mate: P=x+x^2y, Q_rat=xy/P=y/(1+xy), J(P,Q_rat)=1. On the actual generic fibre use s=1/x:

    x=s^-1, y=p s^2-s, Q_rat=s-1/p, dQ_rat=ds.

The unramified missing point s=0 has poles in x, but NO source differential principal part. Q_rat is not polynomial on A2; its exclusion from the terminal contract is checked, not hidden.

(c) Composed shears: P=x+y^n, Q=y+P^k are automorphisms for all positive n,k, with B(U,V)=V-U^k and A(U,V)=U-B(U,V)^n. All four identities are checked separately. At their q-infinity point dQ can have a nonzero higher pole and zero residue: exactness, not a residue contradiction, is the correct outcome.

## 6. Evidence and changed implication

`python check_local.py > local-results.json` passes 2495 exact assertions (Python 3.13.5, SymPy 1.14.0). Independent symbolic differentiation is compared with the coefficient formula; higher-selector mutants are rejected; original native rows, ramified/unramified cases, same-value trace cancellation and all four shear inverse identities are tested. The proof of LC is unbounded and does not rely on the tested depths.

Decisively refuted inference: 'after all residues vanish, another local principal-part coefficient yields a new unrestricted native-column annihilator.' It does not. The finite-P transverse residue action is the next calculation; no unrestricted polynomial-plane conclusion is attached to this failed local mechanism.
