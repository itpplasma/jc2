# Independent audit: W16 equality strictness

25 September 2026. Review of the exact candidate and checker frozen below.

## Verdict

**First invalid bridge in the text; the claimed theorem has a short local repair.**
The candidate currently asserts that a zero (s_0) of \(\Delta\) makes
\(A_0(0)=B_0(0)=0\), and consequently that the common factor \(R\) has
\(R(0)=0\). This does not follow when \(r(s_0)\ne0\). Indeed, for constant
\(r=1\), the displayed differential identity (3) is satisfied by
\(\Delta(s)=(N\kappa/d)(s-s_0)\), so (3) itself allows such a root.

This false assertion is not needed. In the both-nonzero case, remove the
claims \(R(0)=0\) and \(m\ge1\). From the exact relation
\(A_0^k=cB_0^h\) and \(\gcd(h,k)=1\), write
\(A_0=aR^h, B_0=bR^k\), with \(R\in\mathbb C[z]\) nonzero and
\(\deg R\le d\). If \(R\) has a nonzero root, the argument using (2)
contradicts \(E(s_0,\rho)=\kappa\rho^N\ne0\). Therefore every root of
\(R\), if any, is zero. By the fundamental theorem of algebra this gives
\(R=c z^m\) for some \(0\le m\le d\); the case \(m=0\) is the nonzero
constant polynomial. Then \(P(s_0,t)=a' t^{h(d-m)}\) and
\(Q(s_0,t)=b' t^{k(d-m)}\). For \(m=d\) these are constants; for
\(m<d\) both exponents are at least two. In every case both (t)-derivatives
vanish at (t=0), contradicting the exact constant Jacobian. Thus the main
claim follows after this local correction, including when (r(s_0)\ne0).

The single invalid statement is in the setup of the four fibre cases. In
the exactly-one-zero cases, the later deductions \(r(s_0)=0\) are valid:
if (A_0=0), then (A_0(0)=a_0(s_0)=\alpha r(s_0)^h=0), and similarly
if (B_0=0). Both-zero is also valid. No other gap was found in the
coefficient argument.

## Reconstruction checks

1. In \(\mathbb C(s)[[z]]\), (A,B) are units because
   (a_0=\alpha r^h\) and (b_0=\beta r^k) are nonzero elements of
   \(\mathbb C(s)\). From
   \(B^h-\lambda A^k=z^N G\),
   \(X=B^h/(\lambda A^k)=1+z^N G/(\lambda A^k)\). Hence
   \((\log X)_z=N\gamma/(\lambda a_0^k)z^{N-1}+O(z^N)\).
   Since \(D/(AB)=-(\log X)_z\), (D) has order at least (N-1)
   and coefficient \(-N a_0\gamma/b_0^{h-1}\) there. Its degree is at
   most (p+q-1=N), and its degree-(N) coefficient vanishes by
   (kp=hq). Thus the exact identity (D=\Delta z^{N-1}) follows.
   This first proves \(\Delta\in\mathbb C[s]\) from the polynomial
   coefficient of (D); the rational expression for it is an equality
   in \(\mathbb C(s)\), not an illicit division in \(\mathbb C[s]\).
   The coefficient is nonzero because \(\gamma\ne0\).

2. The full Jacobian calculation is exact:
   \(J(P,Q)=t^{p+q-1}E=t^N E=\kappa\), so
   \(E=\kappa z^N\), with the stated sign.

3. The leading coefficient of
   \(J(P,W)=h\kappa Q^{h-1}\) is
   \(w a_0'\gamma-p a_0\gamma'=h\kappa b_0^{h-1}\).
   Dividing in \(\mathbb C(s)\) by the nonzero (h\alpha r^{h-1})
   gives
   \(w r'\gamma-d r\gamma'=(\kappa\beta^{h-1}/\alpha)r^{L+1}\).
   Substitution of
   \(\gamma=-(\beta^{h-1}/(N\alpha))\Delta r^L\), with
   \(w=dL+1\), yields exactly
   \(d r\Delta'-r'\Delta=N\kappa r\), including the positive sign.

4. Since \(\Delta\ne0\), it cannot be constant: if (r) is constant,
   (3) has zero left side for constant \(\Delta\) and nonzero right side;
   if (r) is nonconstant, \(r'\Delta\) has lower degree than (r),
   again contradicting (3). Over \(\mathbb C\), choose a root (s_0).

5. The four fibre cases are exhaustive. Both identically zero makes
   (s-s_0) divide (P,Q), hence divide their Jacobian. If exactly
   (A_0=0), the fibre Jacobian is (P_sQ_t=\kappa); both factors are
   nonzero constants, giving (Q_0=ct+e) and (P_s=\kappa/c).
   Differentiating the polynomial identity for (D) gives
   \(\Delta'(s_0)=h\kappa\); the (z^N) terms cancel using (kp=hq).
   Here (r) vanishes to multiplicity (m\ge1). The lowest-order terms
   of (3) imply \((d-m)h=N\), impossible since
   \(N-h(d-m)=dk+hm-1>0\). If exactly (B_0=0), the fibre Jacobian
   gives (P_0=ct+e,Q_s=-\kappa/c); differentiating gives
   \(\Delta'(s_0)=k\kappa\), and (3) would imply
   \((d-m)k=N\), impossible since \(N-k(d-m)=dh+km-1>0\).
   The both-nonzero case is as in the verdict, with the constant-(R)
   correction. This also handles arbitrary nonzero (r), including
   constant (r).

## Checker and freeze

The candidate's bounded script completed: 48 exact algebra/control checks
passed. This corroborates the displayed local expansions only; it is not an
independent proof of the universal statement and does not detect the false
inference about (r(s_0)).

Exact scope after the stated repair: for (P,Q\in\mathbb C[s,t]) with
constant nonzero Jacobian, the stated degree and leading-form hypotheses,
arbitrary nonzero (r\in\mathbb C[s]), and (\deg_t(Q^h-\lambda P^k)=dL+1),
the equality is impossible. This is only the coefficient theorem. It does
not prove chart admission, transfer to chart parameter (q>1), literal
target-ring integrality, or JC2. The lower floor and key-form reduction
remain separate dependencies.

No graph, queue, PLAN, or candidate file was changed by this review.
