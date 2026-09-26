# Audit of the omitted high-x-degree support

**Disposition: narrowed.** The omitted monomials with (x)-degree (v>e)
cannot enter the selected minimum-weight face. Their omission from the
definition of (r) does not leave a gap in that bridge. This only audits the
support-maximum step; it does not turn the finite second-row rejection into a
uniform new obstruction.

## Exact array setting

Retain the same source pair (P,Q\in I=\mathbb C[t,st,s^2t,c]),
(c=s+s^3t), with every literal membership row imposed, and
\(J_{s,t}(P,Q)=\kappa\ne0\). Put (x=s-a,z=1/t), and keep the full arrays
and their actual source degrees

```text
P=t^p A(x,z), Q=t^q B(x,z), W=Q^h-lambda P^k=t^w G(x,z),
p=2mh, q=2mk, w=2rho, rho=m(hk-h-k)+1.
```

The support argument uses the exact same-pair identities

```text
B^h-lambda*A^k=z^D*G,
A_x*(w*G-z*G_z)-(p*A-z*A_z)*G_x=h*kappa*z*B^(h-1),
D=p+q-2.
```

These are full-array identities, including their endpoints; the second is
the exact Jacobian relation obtained from (J(P,W)=h\kappa Q^{h-1}).
The ODE/source hypotheses give the nonzero (z=0) coefficients
\(A(x,0)=\alpha x^{\nu}+O(x^{\nu+1})\),
\(B(x,0)=\beta x^{\mu}+O(x^{\mu+1})\),
\(G(x,0)=\gamma x^{\rho}+O(x^{\rho+1})\), where
\((\nu,\mu,\rho)=(mh,mk,m(hk-h-k)+1)\) and
\(\alpha\beta\gamma\ne0\). The nonzero-J condition is retained (equivalently,
the coefficient ideal is saturated at \(\kappa\)); the later residue step
uses \(\kappa b\ne0\). No translated pair is assigned new source
membership: the literal rows continue to assert membership of the original
same (P,Q\) in (I\).

## Why (v>e) is harmless to this face

For one array with endpoint exponent (e\in\{\nu,\mu,\rho\}\), define
\(r\) as the maximum of zero and \((e-v)/i\) over its nonzero support
monomials \(x^v z^i\) with \(i>0\), across all three arrays. It is finite and
nonnegative. Every support monomial has weight at least (e\):

* if (i>0\) and (v\le e\), then \(r\ge(e-v)/i\), so \(v+ri\ge e\);
* if (i>0\) and (v>e\), then \(v+ri>e\), since \(r\ge0\);
* if (i=0\), the stated endpoint expansion has no (v<e\) term, while its
  (v=e\) term has weight (e\) and its (O(x^{e+1})\) terms have strictly
  higher weight.

Therefore the minimum-weight forms have weight exactly \(e\), and every
monomial with \(v>e\) is strictly above the face. If (r>1/2\), a term
attaining the positive maximum is necessarily a non-endpoint term and makes
at least one of the three minimum forms non-monomial. The high-(v\) terms
cannot alter those forms or the lowest-weight parts extracted from either
full identity.

The example \(c^{p-1}\in I\), whose (t^{p-1}\) coefficient has an
\(s^{3p-3}\) term, correctly shows that membership plus the (t^p\) endpoint
does not bound all transverse (x)-degrees. In the array it contributes a
term with (i=1,v=3p-3>\nu\); its weight is strictly greater than \(\nu\),
so it does not contradict the minimum-face assertion. After the single
translation \(x=y-bz\), each resulting monomial has ordinary total degree
at least (v+i>e\), so this example also does not undermine the support
inequality used for the (Yz^2\) substitution.

## Scope and next falsifier

This repairs the specific “support-maximum bridge unresolved” objection in
the collision-control result, conditional on its listed exact endpoint
orders and same-pair identities. The first known relation \([t^w]W_1=0\)
still passes in the cited prefix and is not a new obstruction. The separate
exact \(d=6,h=2,k=3\) second-row failure eliminates only its displayed
second jet; the collision packet's order-six obstruction eliminates only
its fixed lower jet. Neither is uniform over the full \(R/J/H\) system.

The next falsifier for a uniform conclusion is a genuine failure of one of
the endpoint hypotheses or full-array identities in an actually admitted
source profile, or an exact same-array solution of those identities,
\(\kappa\)-saturation, and all literal membership rows. Merely exhibiting
another high-(v\) term cannot falsify this support-face step. No promotion or
claim about source admission, other root profiles, or W16 closure is made.
