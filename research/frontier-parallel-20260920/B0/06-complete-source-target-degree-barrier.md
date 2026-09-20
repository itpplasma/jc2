# B0 — Complete source/target ordinary-degree barrier

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **INDEPENDENT-REDERIVATION / NOVELTY-UNRESOLVED**. The degree calculation is elementary. This is a theorem about the proposed descent mechanism, not an exclusion of the RNS equation.

Continuation started from live `main@33a38cdbc37166321b371a668c277231a94923b1`. Comparison from the previous session's `cc46c7fbacfe8883fdf34857dca2f3637542cc21` changed no B0 source dependency or B0 packet. Before creation main was refreshed to `9fea85c0d81b9332af7fa31e211e1168025fc8db`; the sole intervening change was an unrelated C0 file.

## 1. Contract and exact input

Keep the literal RNS rectangles in the ORIGINAL source coordinates:

    P=x^(ru)y^(rv)+U, Q=beta*x^(su)y^(sv)+V,
    u,v>0, 1<r<s, gcd(r,s)=1, beta!=0,
    supp U subset [0,ru] x [0,rv] minus {(ru,rv)},
    supp V subset [0,su] x [0,sv] minus {(su,sv)}.

The calculation below does not require J(P,Q)=1. Applying it to B0 does not drop that hypothesis; it means this barrier is non-discriminating between Keller and non-Keller rectangular pairs.

The only non-elementary input for the strengthened target-Keller version is the already reviewed statement:

> If A,B in C[Z,T] have nonzero constant Jacobian, then their initials at a coprime unequal positive weight (r,s), with r,s>1, are monomials.

Exact source: R16 U5 `09-unequal-weight-face-certificate.md`, sections 1–2, blob `36975c96ae5fedfe1ca2e6b5731a4f69521cfda6`; independently reconstructed in R16 C0 checkpoint 7 at `ddb63071eacdfc62be91e781262de0c373500e26`, blob `3da4e499b4f02cb43c728e9e18b0313c8a7e9872`. These sources and the structural-reduction review were read in the preceding lane work. Note 03 used exactly this input in the target ring. No Kaliman normalization or different notion of minimality is introduced.

**Consumer:** rule out the entire proposed ordinary-degree-sum descent by source/target polynomial automorphisms, rather than continue looking for an operation that the literal rectangles prohibit. The remaining positive route must prove a support contradiction, or propose a different operation with a separate lawful source adapter. This result supplies no such contradiction by itself.

## 2. Exact degree formula

**Theorem 8.** Let Theta=(a(x,y),b(x,y)) be any polynomial pair with both a,b nonconstant. Let Psi=(A(Z,T),B(Z,T)) be a polynomial Keller pair in the target variables. Define

    d_a=deg a>=1, d_b=deg b>=1,
    h_Theta=u*d_a+v*d_b,
    delta_A=deg_(r,s) A, delta_B=deg_(r,s) B.

Then

    deg A(P o Theta,Q o Theta)=h_Theta*delta_A,
    deg B(P o Theta,Q o Theta)=h_Theta*delta_B.             (1)

In particular

    deg(Psi o (P,Q) o Theta)_1
      +deg(Psi o (P,Q) o Theta)_2
        >=(u*d_a+v*d_b)(r+s)
        >=(u+v)(r+s)=deg P+deg Q.                         (2)

Both conclusions apply, in particular, to arbitrary polynomial SOURCE and TARGET automorphisms.

### Proof of the source step

For every monomial x^i y^j in U,

    i*d_a+j*d_b < ru*d_a+rv*d_b=r*h_Theta,

because i<=ru and j<=rv and at least one of these inequalities is strict. The same statement holds for V with s. There is no cancellation at the maximal source degree: the unique contribution is

    in(P o Theta)=(in a)^ru*(in b)^rv,
    in(Q o Theta)=beta*(in a)^su*(in b)^sv.                 (3)

The initial forms in a,b are nonzero polynomials in a domain; their product cannot vanish. No independence assumption on a,b is used in this step. Hence the degrees after Theta are exactly r*h_Theta and s*h_Theta.

### Proof of the target step

By the reviewed target positive-face statement, in_(r,s) A is ONE nonzero monomial, say c Z^i T^j. All remaining target monomials have smaller (r,s)-weight. Substituting (3), the unique maximal contribution is

    c beta^j (in a)^[u(ri+sj)] (in b)^[v(ri+sj)],

which is nonzero and has source degree h_Theta*(ri+sj). This proves the first equality in (1), and the second is identical.

Both A and B are nonconstant, so delta_A,delta_B>=r. At least one of them depends on T, since otherwise their Jacobian would vanish. That component has weighted degree at least s. Thus delta_A+delta_B>=r+s, proving the first inequality in (2). Positivity of u,v and d_a,d_b>=1 proves the second. QED.

## 3. Equality classification

**Theorem 9.** If Theta and Psi are polynomial automorphisms, equality with the original degree sum in (2) holds exactly when:

1. Theta is affine; and
2. after possibly interchanging the two output components, Psi has the form

       A=a_0 Z+c_0,
       B=b_0 T+h(Z),
       a_0*b_0!=0, deg h<=floor(s/r).                       (4)

Here a constant or zero h is allowed. Every map (4) has its explicit triangular polynomial inverse, and output interchange is also invertible.

**Proof.** Equality in the second inequality of (2) forces d_a=d_b=1 because u,v>0. Since Theta is an automorphism, it is therefore an invertible affine map. Equality in the first inequality forces the two weighted degrees to be r and s, in one order. A polynomial of (r,s)-degree r is a_0 Z+c_0 with a_0!=0. A polynomial of weighted degree s is b_0 T+h(Z), where r*deg h<=s. The Jacobian with A forces b_0!=0. Since gcd(r,s)=1 and r>1, r does not divide s, so any Z-power in h actually has weight STRICTLY less than s. Conversely, (4) has weighted degrees r,s; together with affine Theta, formula (1) gives equality. QED.

Thus the original rectangular pair already attains the minimum ordinary degree sum in its full left/right polynomial-automorphism orbit. This is proved from literal support, not assumed as an additional minimality hypothesis.

## 4. Arbitrarily interleaved source and target moves

Source precomposition and target postcomposition commute as operations on a map:

    Psi o ((P,Q) o Theta)=(Psi o (P,Q)) o Theta.

Therefore any FINITE sequence of polynomial source and target automorphisms, including a sequence that initially increases degrees, has the form

    Psi_total o (P,Q) o Theta_total

for two polynomial automorphisms. Theorem 8 applies to the final map. It rules out a final degree sum strictly below the original one, not merely a decrease at the first step.

This strengthens note 03's target-only barrier. The suggested continuation in note 05, namely a polynomial source automorphism giving a smaller degree sum followed by target changes, is unavailable at the literal RNS frame. Note 05's mathematical results are not retracted, but this proposed descent branch must be replaced.

The theorem does not forbid changes preserving the degree sum, alternate invariant calculations, or proving a contradiction from the existence of a hypothetical pair. It does not exclude transformations involving rational maps, finite covers, division, or a non-coordinate generator; those are NOT polynomial automorphisms and need a separately proved legal adapter before they may be used in B0.

## 5. Controls and precise nonclaims

The following must not be suppressed.

- The pair P=H^r+x, Q=beta H^s+y satisfies the literal rectangles and the degree barrier, although it is generally non-Keller. Thus the barrier is not an independent source obstruction to J=1.
- A source shear Theta=(x,y+x^N), N>=2, makes h_Theta=u+Nv. The exact degree sum before any target map is (r+s)(u+Nv), strictly larger than the original one. A later target automorphism cannot lower it below the original sum.
- The legal target shear Q->Q-cP^j with rj<s preserves the original degree sum; this is covered by (4), not excluded.
- When r=1, the positive-face input no longer applies: the target shear T->T-beta Z^s has tied weighted initial terms and can cancel the leading power. This excluded parameter stratum is precisely where ordinary cancellation is possible.
- If one of u,v is zero, the strict source inequality and equality classification change. These axis-leading cases are outside the stated mixed RNS input, not silently covered.
- Nonprimitive H, all lower coefficient zeros, original axis terms, full-support aperiodic controls, and later transverse seeds are retained. No source coefficient is inverted.

No new red parent is removed. This closes an impossible proposed method and fixes the mathematical specification of the remaining proof task: a direct contradiction using the complete native equations, not a search for an ordinary-degree-lowering coordinate change inside this orbit.

## 6. Finite fresh Luna obligations

1. Check the strict monomial degree inequality for all closed rectangle edges, including zero lower coefficients.
2. Audit the reviewed positive-face input in the TARGET ring at (r,s); do not assume a monomial initial for an arbitrary non-Keller target map.
3. Verify formula (1) by its unique-leading-term proof; no CAS instance can substitute for this universal step.
4. Verify the equality characterization, including constants, component exchange, and r not dividing s.
5. Verify compression of an arbitrary finite interleaving to a single left/right composition. Test a degree-increasing source shear followed by a degree-preserving target shear.
6. Check the r=1 control and the non-Keller rectangle control at their real scopes.

No CAS script, repository gate, Lean proof, or independent review was run for this packet. It is an author proof committed through the authenticated connector. Shared dashboards remain untouched; the lane integration update will propose the exact route correction.
