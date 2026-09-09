# Follow-through: what the larger object proves and where it still stops

9 September 2026. Companion to DIAGONAL.md. Author deductions, not independent review. No unrestricted JC2, HC4 or DC2 proof. Current S8/S9 assignments in PLAN.md are not replaced by this packet.

## 1. The precise Stafford comparison

The finished Stafford38 guide builds a SINGLE quotient, proves a particular Euler multiplication surjective, obtains filtered characteristic-support avoidance, and applies an independently stated geometric coisotropic theorem. Generalizing the geometric statement made a reusable exclusion possible; merely rewriting the target was not its terminal step.

The analogous JC2 attempt here replaces a selected inverse jet, source curve or boundary divisor by the entire relative diagonal algebra

    B_d=R_d[X,Z]/(F(X)-F(Z)),
    K_d=B_d/(det M_F).

It includes arbitrary coefficient specializations and nilpotent thickenings while retaining TWO active source coordinates. Lemma D and Theorems U/K are proved in DIAGONAL.md. They identify the exact obstruction but do not exclude it.

The available concrete payoff is that the old nilpotent-ring inverse-degree obstruction is not a counterexample to this formulation: the SAME specialization has an exact unit-ideal certificate. A full proof would construct that certificate for every d, or prove the equivalent separatedness theorem by a genuinely plane-specific argument.

## 2. Attempt A: generalize to all dimensions, or to all symplectic dimensions

This enlargement is false, not a difficult positive conjecture in this setting. Use the same explicit three-variable control retained by the repository. In variables (x,y,z), let h=1+xy and

    F1=h^3 z+y^2 h(4+3xy),
    F2=y+3x h^2 z+3xy^2(4+3xy),
    F3=2x-3x^2 y-x^3 z.

Its determinant is -2 and the points

    a=(1,-3/2,13/2), b=(-1,3/2,13/2)

both map to (-1/4,0,0). These identities were rechecked exactly in this packet. The normalized map phi=(F3/2,F2,F1) has derivative I at zero and determinant one.

The exact polynomial cotangent lift

    (X,p) -> (phi(X), Dphi(X)^(-T) p)

preserves the Liouville form, since (Dphi^(-T)p)^T dphi=p^T dX. Its inverse-Jacobian entries are polynomial because det Dphi=1. Nonetheless (a,0) and (b,0) collide. Thus polynomiality, exact symplecticity, preservation of the canonical one-form, and nondegeneracy do not supply an ALL-DIMENSIONAL replacement theorem.

This is a control, not a new construction credited to this run. It does not disprove a two-active-variable relative theorem or a genuinely four-dimensional symplectic theorem. The primary 2026 source [MY] records this Keller control and its Hessian lift; the latter is not needed for the calculations here.

## 3. Attempt B: stabilize by adjoining identity coordinates

**Lemma S.** For any Keller F and any m>=0,

    K_(F x id_m) is isomorphic to K_F[T_1,...,T_m].

Proof. The extra fiber-product equations are T_i-U_i=0, and the enlarged divided-difference matrix is block diagonal with M_F and I_m. Its determinant is unchanged. Eliminate U_i to get exactly the displayed polynomial extension. QED.

Consequently simple stabilization does not make a nonzero collision defect vanish. A successful higher-dimensional proof must use a genuinely new property of the enlarged object, not claim that adding variables decreases the obstruction.

## 4. Attempt C: contract to the identity and lift the vanishing defect

For a normalized Keller map F=X+sum_(r>=2)F_r(X), set

    F_tau(X)=tau^(-1)F(tau X)
            =X+sum_(r>=2)tau^(r-1)F_r(X).

This is an ACTUAL polynomial Keller family with det DF_tau=1 and F_0=id. It is source-rescaling, not the already refuted amplitude interpolation.

**Theorem H (exact escape algebra).** The off-diagonal algebra of this entire family satisfies

    K_(F_tau) is isomorphic to K_F tensor_Q Q[tau,tau^(-1)].

In particular K_(F_tau)/(tau^N)=0 for EVERY N>=1, whether or not K_F is zero.

Proof. Its divided-difference determinant is b_tau=1+tau r for an actual polynomial r, since the tau=0 map is the identity. The defining relation b_tau=0 in the off-diagonal algebra gives tau*(-r)=1. Thus tau is ALREADY a unit; no localization is being assumed. Change coordinates U=tau X, V=tau Z. The equations become F(U)-F(V)=0, and the divided-difference matrix obeys

    M_(F_tau)(X,Z)=M_F(tau X,tau Z).

Therefore its determinant equation becomes b_F(U,V)=0 and gives exactly the stated Laurent extension. As tau is a unit, each quotient by tau^N is zero. QED.

For the normalized three-variable control phi, the sections X=a/tau and Z=b/tau give distinct colliding points at every tau!=0. The checker verifies the scaling identity of the divided-difference matrices there and their zero determinant. These are literal points on the nonempty escape component of an actual Keller family, not just the toy algebra Q[tau,tau^(-1)].

This kills the inference

    all infinitesimal neighborhoods of F_0 have no collisions
      => the whole polynomial family has no collisions.

It also explains the failure of a naive Stafford-style Nakayama step. K is finitely presented as an ALGEBRA, not known finite as a module over the completed coefficient base. Algebra finite presentation and tau-surjectivity are not the filtered monic/support hypotheses used in Stafford38. Even finite-module Nakayama requires the correct local/Jacobson hypothesis; it cannot be applied globally at a parameter a component never meets.

Theorem K in DIAGONAL.md identifies the same issue universally: the entire off-diagonal factor is the intersection of all powers of the nonlinear-coefficient ideal. It is precisely the part that formal completion cannot see.

## 5. The strengthened statement still worth attacking

The surviving conjectural producer is:

    For every d, the universal TWO-variable collision algebra B_d
    is separated for the nonlinear-coefficient ideal m_d.

Equivalent certificate target, over the raw coefficient ring:

    1 = A_1(P(X)-P(Z)) + A_2(Q(X)-Q(Z))
        + A_3 det M + sum C_beta [X^beta](det DF-1).

This is not a proved new theorem or an independent restriction on JC2. It is the precise analogue of seeking a general support-exclusion theorem for one canonical quotient. All coefficients, closed strata and nilpotents remain in the same object. The exact nilpotent repair permits the universal inverse to have degree greater than d; the field degree bound must not be imposed at a nonreduced point.

Next mathematical test, rather than another inventory:

- Try a plane-specific two-generator/Koszul identity yielding the displayed unit certificate, simultaneously in the coefficient variables. No degree-d inverse truncation is imposed on its witnesses.
- If a filtered or coisotropic argument is proposed, first construct the ACTUAL module and verify filtration boundedness, monic-symbol and support-avoidance hypotheses. Formal vanishing from Theorem H cannot stand in for any one of them.
- A proposed induction must decrease a named finite invariant on this canonical object and must keep already imposed coefficient tests. Source/target automorphisms merely transport the collision relation; stabilization and identity homotopy have the exact behavior above, not an assumed decrease.
- Retain S8's degree-dependent radical certificate work: the nilpotent repair converts such certificates to a polynomial inverse and then to a diagonal unit certificate. The new target is an alternative, not evidence that the old terminal gap is closed.

No arbitrary-degree unit certificate or separatedness proof was obtained. No four inverse identities for an arbitrary complex Keller pair are therefore claimed. The requested analogy has been tested beyond a change of notation, with an exact obstruction to the most tempting completion argument.

## 6. Sources and executed evidence

[ST], [MK], and [EX] are identified in DIAGONAL.md. Bezoutian approaches to injectivity are prior art; their use here is not a novelty claim. The status of a universal diagonal unit certificate is OPEN.

[MY] Guowu Meng and Liang Yang, A five-variable counterexample to the Hessian conjecture, and the low-dimensional status of the Jacobian and Hessian conjectures, arXiv:2607.22198v1, https://arxiv.org/html/2607.22198v1 . The primary source records the underlying 2026 three-variable counterexample; the exact formulas above were independently recomputed, not copied code or prose.

[DP] Adrien Dubouloz and Karol Palka, The Jacobian Conjecture fails for pseudo-planes, arXiv:1701.01425v2, https://arxiv.org/html/1701.01425v2 . Its abstract and introduction were checked as a boundary on replacing A2 with arbitrary smooth affine surfaces. No theorem about all contractible or all factorial surfaces is inferred here, and those examples are not premises of Theorem U.

Run `python -I research/stafford-generalization-20260909/check_diagonal.py`. The evidence covers the explicit nilpotent lift, an exact unit certificate on that test, the normalized three-variable Jacobian and collision, the matrix identity underlying the symplectic lift, and actual Laurent collision sections in the Keller homotopy. No six-variable determinant expansion, independent reviewer, parallel agent, or full repository test suite is claimed.
