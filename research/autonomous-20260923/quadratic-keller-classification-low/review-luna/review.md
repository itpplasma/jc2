# Independent review: quadratic one-coordinate Keller classification

Reviewer: fresh Luna review. Reviewed the frozen packet at base `85621fba938716c0acd362cb6d90c9ff0d58de0c`; `proof.md` SHA-256 `02ccbdba4b99a6c01a22db2177c39906a6d5d9a000e1d80861d440b80d663248`; `candidate.patch` SHA-256 `43ce1f20340a532239f94b125e61e0a0db85b44074d6ad070d8fc0d14f3efd66`.

VERDICT: PASS

REVIEWED SCOPE: For (P=A(f)u^2+B(f)u+C(f)in\mathbb C[f,u]) with (A\ne0), and any (Q\in\mathbb C[f,u]) satisfying (J_{(f,u)}(P,Q)=k\in\mathbb C^*\), the stated normal form follows and the displayed map is a polynomial automorphism. This covers every mate degree and does not require a condition at infinity. The restriction (A\ne0) is essential to the stated argument; the theorem does not cover (\deg_uP\le1). It makes no claim that an arbitrary plane Keller pair can be put in this form.

FIRST BAD BRIDGE: none.

EVIDENCE:

1. Writing (Q=q_n(f)u^n+\cdots), the (u^{n+1}) coefficient of the Jacobian equation is (nA'q_n-2Aq_n'=0). Thus (q_n^2/A^n\in\mathbb C^*\). If (n) is even, (q_n=bA^{n/2}), and subtracting (bP^{n/2}) lowers (u)-degree while preserving the Jacobian. Degree zero is impossible for a nonzero constant Jacobian. Repeating therefore reaches odd degree, which forces each root multiplicity of (A) to be even; over (​\mathbb C), (A=a^2) for a polynomial (a\ne0). The proof then returns to the original, unreduced (Q), as required.

2. Set (t=P), (v=au+B/(2a)), and (R=C-B^2/(4a^2)). Since (f,t) are algebraically independent and (t-R) has a simple zero as a rational function of (t), (v^2=t-R) defines a quadratic extension of (\mathbb C(f,t)). Reducing powers of (v) gives a unique (Q=E(f,t)+vS(f,t)), with (E,S\in\mathbb C[f,a^{-1},t]). Differentiating at fixed (t) gives (Q_f|_t=-k/(2av)); separating the basis (1,v) yields (E_f=0), hence (E\in\mathbb C[t]), and
   \[
   (t-R)S_f-\tfrac12R'S=-\frac{k}{2a}.
   \]
   If (S=\sum_{j=0}^Ns_jt^j), the top coefficient is a nonzero constant. The recursion (s_{j-1}'=Rs_j'+(R'/2)s_j) implies (s_j=T_j(R)), where (T_j\in\mathbb C[X]) has exact degree (N-j) and nonzero leading coefficient: integrating (XT_j'+T_j/2) raises degree by one with multiplier ((h+1/2)/(h+1)\ne0). The constant coefficient equation is (aR'H(R)=k), where (H=2XT_0'+T_0) has exact degree (N). These deductions also hold for (N=0).

3. The root exclusion is on the original (f)-line, not only on the generic fibre. At a root (r) of (a), if (R) is regular, then (aR'H(R)) vanishes at (r), contradiction. If (R) has pole order (e), then (B/(2a)) has pole order (e/2). On the actual polynomial section (u=0), (t=C(f)) and (v=B/(2a)), so
   \[
   Q(f,0)=E(C(f))+\frac{B}{2a}\sum_{j=0}^NT_j(R)C(f)^j.
   \]
   The (j=0) term has pole order (Ne); every (j\ge1) term has pole order at most ((N-j)e<Ne). Thus the sum has an uncancelled pole of order (Ne), including order zero when (N=0). Multiplication by (B/(2a)) gives a pole of order ((N+1/2)e>0), which the regular term (E(C)) cannot cancel. This contradicts (Q(f,0)\in\mathbb C[f]). Hence (a) has no roots and is a nonzero constant. This argument also handles repeated roots; it does not assume (B(r)\ne0\).

4. With (a\) constant and (R\in\mathbb C[f]), write (D=\deg R\ge1\). The degree of (aR'H(R)) is (D(N+1)-1), so its being a nonzero constant forces (D=1,N=0\). Consequently (R=cf+d), (S=s\in\mathbb C^*\), and (acs=k\), giving the claimed form. Substitution in the proposed formulas gives both compositions: (W(P,Q)=v), (U(P,Q)=f), (V(P,Q)=u); and (v(U,V)=W), (P(U,V)=x), (Q(U,V)=y). No birational-to-polynomial step is being assumed.

The hostile rational-mate control is correctly calculated: for (P=f^6u^2+f^2u), (a=f^3), (R=-1/(4f^2)), one has (J(P,au+B/(2a))=aR'=1/2). Its mate has a pole on (u=0), so it tests the precise need for polynomiality and is not a counterexample to the theorem.

The proof's dimension-two input is explicit: the generic quadratic fibre (v^2=t-R), the two-variable Jacobian equation, and the original polynomial section (u=0). The cited three-dimensional normalization control only shows that smooth finite free normalization does not force lifted derivations to preserve the normalization. It supplies none of these quadratic-fibre or section hypotheses, so this proof makes no dimension-free inference and is consistent with that hostile control.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: not applicable; the full stated theorem passes.

UNNECESSARY DEPENDENCIES: The cited previously reviewed simple-root and marked-chart arguments are not needed for this theorem. The proof is self-contained under its displayed algebraic hypotheses.

NON-CLAIMS: This does not cover (A=0), produce an actual-source adapter showing some arbitrary Keller pair has a coordinate quadratic in a global source coordinate, or prove unrestricted JC2.

REOPENING CONDITION: Reopen only upon identifying a concrete algebraic error in the generic-fibre recursion or original-section pole comparison, or upon proposing a separate source adapter beyond the theorem's hypotheses.
