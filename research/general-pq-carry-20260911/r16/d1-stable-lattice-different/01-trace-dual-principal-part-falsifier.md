# The inverse different is invisible to the proposed differential principal-part test

2026-09-16. Status: AUTHOR-PROOF / NEGATIVE-CONTROL; independent review pending.
This is the requested exact local falsifier, not a polynomial Keller counterexample.
It disproves the specific proposed implication from strict trace-dual enlargement to a nonzero principal part of f dQ. It does not disprove the unrestricted stable-lattice target.

## 1. Exact finite local algebra and its trace dual

Let k be a characteristic-zero field. Consider the finite extension of complete discrete valuation rings

    A=k[[z]], O=k[[t]], z=t^e, e>=1,
    E=k((t)), F0=k((z)), delta=(e*t^(e-1))^-1*d/dt.

Thus delta(z)=1. At a geometric finite Q-place, z=Q-a gives precisely this model after absorbing a unit into the uniformizer. For the following explicit algebra no geometric existence hypothesis is needed: it is already a concrete finite free algebra of rank e.

Define the trace-dual lattice by

    O^vee={h in E : Tr_(E/F0)(h O) subset A}.

**Theorem LD.** One has

    O^vee=(e*t^(e-1))^-1 O,
    Different_(O/A)=(e*t^(e-1)),
    disc(1,t,...,t^(e-1))=(-1)^((e-1)(e-2)/2)*e^e*z^(e-1),
    delta(O)=O^vee.                                             (1)

The last equality is equality of images as k-vector spaces, not an assertion that delta is A-linear.

**Proof.** Multiplication by t on the basis 1,t,...,t^(e-1) is the companion matrix of T^e-z. Therefore

    Tr(t^n)=e*z^(n/e) if e divides n, and 0 otherwise.

The dual basis is 1/e,t^-1/e,...,t^(-(e-1))/e: pairing t^i with t^-j/e gives delta_ij for 0<=i,j<e. Its A-span is exactly (e*t^(e-1))^-1 O. The different is its inverse, and the determinant of the trace matrix gives the displayed discriminant (also obtained from the derivative of T^e-z).

For h in O, delta(h)=h'/(e*t^(e-1)) belongs to O^vee. Conversely if f=g/(e*t^(e-1)) with g=sum_(n>=0)g_n t^n in O, put

    h=sum_(n>=0) g_n*t^(n+1)/(n+1) in O.

Then delta(h)=f. Characteristic zero makes every coefficient division legitimate. QED.

This formal antiderivative assertion is explicitly about the completed ring. No inference that an arbitrary algebraic differential has a rational primitive on a global curve is made. The polynomial submodel k[z] subset k[t], z=t^e, satisfies the same image assertion by polynomial integration.

## 2. The proposed principal part vanishes identically

Set dQ=dz=e*t^(e-1)dt and define, exactly as in R15-P1,

    Theta(f)=pp(f*dQ) in k((t))dt/k[[t]]dt.

**Corollary PP.** For every e and every f in O^vee,

    O^vee*dQ=O*dt,       Theta(f)=0.                         (2)

Moreover every f*dQ is the differential of an element of O. In particular, even when e>1 and O^vee strictly contains O,

    f=delta(t)=1/(e*t^(e-1)) notin O,
    f*dQ=dt,
    pp(f*dQ)=0, Res(f*dQ)=0.                                (3)

**Proof.** Multiply (1) by e*t^(e-1)dt. The primitive is the h explicitly constructed in the proof of LD. QED.

Thus it is not merely possible that a higher principal part cancels: EVERY differential principal part of EVERY trace-dual element is zero. The factor dQ vanishes to precisely the order that compensates for the pole allowed by the inverse different.

R15-P1's componentwise cancellation theorem gives

    0 -> PP(t) --d--> PP_Omega(t) --Res--> k -> 0.

There is no conflict: in (3) the primitive t has zero function principal part, and its differential dt has zero differential principal part. A pole of f is not a pole of f*dQ. The source dQ itself is regular, with zero principal part. Neither an ordinary residue nor any higher differential-principal-part selector can detect the strict inclusion O subsetneq O^vee by this argument.

This proves the first attempted implication in the suggested attack is false at its stated local scope. It is stronger than a counterexample to a single residue selector and does not use cancellation among different places.

## 3. Stable-lattice obstruction and exact growth, with the coefficient ring retained

Define the A-linear modules

    Gamma_r=sum_(j=0)^r A*delta^j(O).

Then the exact local formula, reconstructed in R12-01 Theorem 6, is

    Gamma_r=A*1 direct-sum sum_(a=1)^(e-1) A*t^a*z^-r,
    dim_k(Gamma_r/O)=r(e-1).                                (4)

Indeed delta^r(t^a)=product_(j=0)^(r-1)(a/e-j)*t^a*z^-r, whose coefficient never vanishes for 1<=a<e. Leibniz proves containment for every coefficient in A and every lower derivative. The invariant character A*1 acquires no negative z-power. In particular Gamma_1=O^vee.

Do not replace (4) by its O-linear span. For r>=1 and e>1 that span is

    O*Gamma_r=t^(1-re)O,                                    (5)

whose quotient length is re-1, not r(e-1). The two modules already differ for r>1. Also Gamma_infinity need not be an algebra: when e=2, (delta t)^2=1/(4z) is in none of the Gamma_r, since the invariant character has no negative z-powers.

**Theorem NSL.** If e>1, no finite full-rank A-submodule Lambda of E is delta-stable.

**Proof.** Full rank supplies z^M t in Lambda for some M>=0. Repeated differentiation gives

    delta^r(z^M t)=product_(j=0)^(r-1)(M+1/e-j)*t*z^(M-r).

Every coefficient is nonzero, and its t-valuation 1+e(M-r) tends to minus infinity. A finite A-module in E has a fixed lower bound on t-valuations, contradicting stability. QED.

This proof applies to a lattice not assumed to contain O and does not assume that multiplying a stable lattice by a denominator preserves stability. For e=1, O itself is stable. These are local theorems, not a construction of e=1 at the omitted places of an arbitrary polynomial Keller pair.

## 4. Exact scope of the falsifier

The model has a finite integral algebra, a nontrivial different, its exact trace-dual lattice, a polynomial regular Q=z=t^e, delta(Q)=1, exact regular dQ, and all componentwise principal-part identities. It therefore falsifies the proposed LOCAL inverse-different-to-principal-part contradiction with every object explicit.

It is not itself an original-plane Keller pair. A local algebra cannot encode the missing global assertion Q in C[x,y] together with the simultaneous original-source restrictions at all affine divisors. Note 02 places this same ramified algebra in the actual field C(x,y), with a polynomial first component and the actual generic-fibre source, and computes precisely the global polynomiality failure.

## 5. Sources and checking

The local trace and antiderivative proofs are supplied above. Background monogenic-different formula: Stacks Project, Section 49.12, tag 0BWB, Example 49.12.5; the associated differential-divisor formula is Lemma 49.12.6. These formulas were checked in the primary HTML source, not imported from a summary.

Exact repository inputs: R12-01/02-exact-different-growth.md at 39e33fe4faa96de370ff17f57253df5a8c3da988; R15-P1/01-original-source-local-cancellation.md at b91484183ef88ad999f395a528b1a02dda18b2c6. R10's different criterion and R12's stable-order theorem remain conditional consumers, not producers.

The accompanying check_different.py compares companion-matrix traces against an independent trace formula, verifies the entire dual Gram matrix, discriminants, regular antiderivatives, exact fractional-character growth and the module/algebra distinction. Finite regressions corroborate these all-e proofs; they do not replace them. No independent review, full repository gate, or terminal promotion is claimed.
