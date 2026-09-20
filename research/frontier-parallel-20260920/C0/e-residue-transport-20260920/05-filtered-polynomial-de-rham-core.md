# E continuation: the filtered polynomial correction class

20 September 2026. **AUTHOR-PROOF / AUTHOR-REPAIR; fresh Luna review required for this revision.**
Authoring route: GPT-6 Astra Pro. Original authoring snapshot: `cefdd4148f0bad3754df1905c4257dd896d2d8c6`. Repair snapshot: `76ef17b5e6e6271f2b86f740d118bd46f600a4a2`; freshly read old blob `f46eda4d9097a6c1cd092450c8695e70128e15a8`. No mathematical CAS, gate, Lean or independent review of this revision is claimed.

This revision repairs the omitted unit derivative in the local formula, restores legible formulas, and withdraws the unsupported identification with a Rees construction using only finite missing valuations. The original bounded quotient is retained. The old scoped review does not automatically certify these repairs.

## 1. One original source and the complete bounds

Use one polynomial Keller source S=C[x,y], t=P, q=Q, J(P,Q)=1. Put k=C(t) and take the actual smooth projective generic P-fibre with its COMPLETE affine boundary. Keep every finite omitted point, every q-pole, and all residue-field degrees. Set

    E=sum_(q-poles a) m_a*a,
    Z=sum_(finite omitted b) e_b*b,
    Kq=div(dq)=Z-E-Sigma,
    Fcal=L(Kq+Z-E), Acal=L(Kq+Z), Bcal=L(Kq+2Z-E).

The finite bounds are v_b(f),v_b(a)>=1-2e_b. At a q-pole of order m the bounds are v_a(f)>=2m+1 and v_a(a)>=m+1. Unramified finite omissions e_b=1 are included. D0(t)=1,D0(q)=0 and Dq(t)=0,Dq(q)=1 are the original polynomial Keller derivations.

## 2. Exact infinity formula and its scope

After finite separable coefficient splitting, at a q-pole write

    q=u(t,z)*z^(-m), u a unit.

Let delta_z differentiate coefficients while fixing z. Since D0(q)=0,

    D0(z)=z*delta_z(u)/(m*u-z*u_z),
    Dq=z^(m+1)/(z*u_z-m*u)*partial_z.                  (1)

The denominators are units. Therefore

    v_a(D0 f)>=v_a(f),
    v_a(Dq a)>=v_a(a)+m.                              (2)

The earlier formula with denominator m*u was missing z*u_z. It has the same valuation consequence but is not the correct equality for a general unit u(t,z).

It follows that D0 preserves the Fcal infinity thresholds, and Dq maps the Acal infinity thresholds into those of Fcal. Hence, in a strict equation

    D0 f=g+Dq a, f,g in Fcal, a in Acal,               (3)

the generic infinity inequalities are already satisfied once f and a have the stated bounds. This does not supply the required GLOBAL a: the finite principal parts must still be realizable by a differential obeying its infinity restrictions.

The density connection associated with Vc=D0+cDq is different. It is Dc(f)=D0f+Dq(c*f); the product c*f may violate Acal's infinity threshold. Likewise the unnormalized Hamiltonian has high-pole target coefficients. Neither of their defects can be attributed to D0 alone. The correction to the nonprojectable Hamiltonian residue formula is in packet 10.

## 3. The exact finite polynomial quotient

Define the complete polynomial lattices

    M_F=S intersect Fcal, M_A=S intersect Acal,
    M_B=S intersect Bcal.

They are finite free C[P]-modules by the source-basis argument in packet 03, reconstructed independently in packet 12. In particular both the finite and infinity constraints occur in their definitions. The local derivative bounds give

    D0(M_F) subset M_B, Dq(M_A) subset M_B.

The precise two-term complex is

    M_A --Dq--> M_B/M_F.

Its degree-one cohomology and the distinguished class are

    C_pol=M_B/(M_F+Dq M_A),
    Theta(f)=[D0f].                                   (4)

The map Theta is C[P]-linear: the extra p'(P)f in D0(p(P)f) lies in M_F. The generic quotient has dimension one; its evaluation on Theta(f) is the complete residue functional

    Lambda(f)=sum_b Tr_(kappa(b)/k)
                      (delta(alpha_b)*Res_b(f dq)).   (5)

Packet 01 proves this through the complete differential principal parts, and packet 03 retains the possible finite-parameter torsion. This statement does not claim that the quotient or its distinguished element vanishes.

Ordinary H2_dR(A2)=0 supplies unrestricted polynomial ONE-FORM primitives. It neither gives a Dq-primitive of every coefficient nor places a chosen primitive in M_A. In fact the ambient primitive of D0f*dP wedge dQ is already f*dQ. The substantive issue is the constrained decomposition (3), not the existence of an ambient primitive.

## 4. Withdrawn Rees identification

The previous version proposed a multi-Rees module using only the finite missing divisorial valuations and treated its homogeneous cohomology as (4). That identification was not established: M_F,M_A,M_B additionally impose every q-pole bound, and the derivations have different valuation shifts.

A valid Rees presentation would have to include those infinity constraints, specify the shifted differential on each graded term, and prove that its selected graded piece is exactly the complex in (4). No such presentation or Rees finite-generation/exactness theorem is asserted here. The explicit finite quotient (4) is the retained mathematical object.

## 5. What the later source construction supplies

Packet 11 proves that the bounded forms f*dq represent every compact generic-fibre de Rham class, not just holomorphic forms. Packet 12 constructs a simultaneous bounded polynomial connection on exactly

    Mstar=S intersect rho^(-1)(Kflat),

with ONE fixed base multiplier h(P):

    h(P)D0 f=T_h f+Dq A(f),
    T_h(Mstar) subset Mstar, A(Mstar) subset M_A.

This does not prove Theta(f)=0 for arbitrary f in M_F. Nonflat residue directions remain outside that maximal domain. The operator T_h is a module connection, not a derivation on S or a compactified source flow.

## 6. Remaining source implication and controls

The open source step is an INDEPENDENT whole-plane argument forcing a strict bounded correction for a selected nonflat residue class, or another incompatible source evaluation. Describing that class by (4)--(5) is not its annihilation.

The localized hyperelliptic and quartic controls can have nonzero Lambda and genuine parameter/infinity defects. Their nonplane hypothesis is not erased. They refute ambient-exactness-only or finite-stability-only shortcuts, not a future theorem genuinely using the entire polynomial Keller source.

Finite Luna obligations: rederive (1) with z-dependent u; verify the derivative shifts and inclusion in M_B; keep the complete infinity constraints in (4); distinguish an ambient polynomial one-form primitive from a relative Dq primitive; and do not restore the withdrawn Rees equivalence without its missing graded-source proof. No E or JC2 completion is claimed.