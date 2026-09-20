# B0 generic-centre exact boundary/contact identities

20 September 2026. **AUTHOR-PROOF; independent review pending.**
Base: `1754eaf2f61ed5734e0da9c06d485be071128a3f`.

This packet combines generic RNS recentering with packets 33--34. It removes
the singular-contact correction from the live f_i>1 branch.

## 1. Simultaneous genericity

Use the generic-centre construction of packet 35, and strengthen the open set
of allowed centres as follows.

For every target nonproper component D_alpha and every normalized missing
divisor map

    E_j^nu -> D_alpha^nu,

delete its finite horizontal branch-value set. A translated target cusp
C_beta+c can be chosen simultaneously so that:

1. it meets every D_alpha;
2. all intersections are finite, smooth and transverse;
3. no intersection lies on another D_gamma;
4. every intersection avoids every horizontal branch value of every
   E_j^nu -> D_alpha^nu;
5. every intersection avoids the finite target image of the singular locus of
   the normal finite carrier Y and the finite exceptional closed-point set
   where the one-divisor tame completed-local model is unavailable;
6. c lies in the finite-etale target open used for the RNS recentering.

Each excluded condition is a proper algebraic subset of the two-dimensional
translation parameter space; there are finitely many components, maps and
exceptional target points.
The dominance/transversality argument of packet 35 gives a nonempty open set
after all exclusions.

Recenter at such a c and again write the cusp as C_beta.

## 2. Exact contribution of one target intersection

Fix

    y in C_beta cap D_alpha.

Its intersection multiplicity is

    I_y(C_beta,D_alpha)=1.                                (1)

Let the missing divisors over D_alpha have ramification/residue data
(e_j,f_j). Because y avoids horizontal branch values and the finite carrier's singular/
exceptional closed-point set, there are f_j distinct regular points of
E_j^nu above y and the repaired tame strictly-henselian local-cover theorem
used in the B0/33 review applies. With I=1 the normalized local base change is

    w^(e_j)=t.                                            (2)

Therefore each of those f_j points gives one finite boundary point of the
normalized zero fibre with z-ramification index e_j.

Define

    m_alpha = sum_j e_j f_j,
    F_alpha = sum_j f_j,
    kappa_alpha = sum_j (e_j-1)f_j
                = m_alpha-F_alpha.                       (3)

Then the total contributions above this single y are exactly

    boundary degree:       m_alpha,
    finite ramification:   kappa_alpha,
    number boundary points:F_alpha.                       (4)

No inequality or singular correction occurs.

## 3. Sum over the translated cusp

Let

    d_alpha =
      I_fin(D_alpha,C_beta)
      =deg(q_alpha^r-beta^r p_alpha^s)

as in packet 33. Generic transversality makes these d_alpha intersection
points distinct.

Let

    B = sum of z-ramification indices over ALL finite boundary
        points of all zero-fibre components,

    R_fin = total finite z-ramification contribution,

    n_fin = total number of finite boundary points.

Summing (4) gives the exact identities

    B     = sum_alpha m_alpha d_alpha,                    (5)
    R_fin = sum_alpha kappa_alpha d_alpha,                (6)
    n_fin = sum_alpha F_alpha d_alpha,                    (7)

and B=R_fin+n_fin term by term.

Thus packet 34's weighted contact quantity D is not merely an upper bound in a
generic centre:

    D=B.                                                   (8)

## 4. Infinity-Milnor consequence

Consume packet 34 conditionally at its stated Suzuki--Gavrilov hypotheses:

    lambda_0(T)=D-B.

Equation (8) gives

    lambda_0(T)=0.                                        (9)

Hence every infinity vanishing cycle of the special cancellation is carried by
a NONZERO value:

    lambda(T)
      =sum_(t!=0) lambda_t(T)
      =B-mu+1
      =D-mu+1.                                            (10)

In particular

    B=D>=mu-1.                                             (11)

If the separately review-gated Bodin packet proving existence of a nonzero
infinity bifurcation is accepted, then (10) strengthens to

    B=D>=mu.                                               (12)

But (12) is not used here.

## 5. Ramification branch after packet 35

Packet 35 excludes all f_i=1 when mu>1. Therefore some f_i>1 and the reviewed
B0/29 theorem forces

    R_fin>=mu-#components(T=0)>=1.                        (13)

In the generic centre this becomes the exact target-contact statement

    sum_alpha kappa_alpha
       deg(q_alpha^r-beta^r p_alpha^s) >= 1.              (14)

More generally Riemann--Hurwitz on the zero components and (6) give

    sum_i (2g_i-2+f_i+n_inf,i)
      =sum_alpha kappa_alpha d_alpha.                     (15)

The false unweighted contact comparison has therefore been completely
replaced by an exact missing-weight / permutation-defect weighted equality.

## 6. Remaining B0 red theorem

After packets 33--36, a generic-centred non-birational RNS survivor must
satisfy simultaneously

    some f_i>1,
    D=B>=mu-1,
    R_fin=sum_alpha kappa_alpha d_alpha>=1,
    d_alpha<=m'_alpha r s,

plus the reviewed monodromy generation bound

    r sum_alpha m'_alpha kappa_alpha >= mu-1.

The remaining task is no longer local contact bookkeeping. It is to prove that
the literal RNS support forces an independent upper/degree-drop constraint on

    d_alpha=deg(q_alpha^r-beta^r p_alpha^s)

or on the same infinity Milnor number lambda(T)=D-mu+1 that is incompatible
with these equalities.

No B0 or JC2 closure is claimed.
