# Low endpoint row does not kill the boundary class

**Scoped control; no full-system survivor or profile verdict.** This exact
calculation tests whether the actual low-endpoint determinant alone can force
the common-root principal-part class to vanish.

Keep the complete source-frame arrays and notation from
`worker-principal-part-boundary-20260926`:

```text
H=s^6*t^3+t^2,  E=s^2*t*(s^3*t+s)^3,
P0=H^2+E,  Q0=H^3+(3/2)H*E,
r=s^6,  (d,h,k)=(3,2,3).
```

Now take the complete pair

```text
P=P0+c,  Q=Q0+t,  c=s^3*t+s.
```

Both added terms are literal generators of the unchanged intersection
`I=C[t,st,s^2*t,c]`; `verify.py` expands both complete chart transforms and
checks they are polynomials in `(u,c)`, with `u=1/s` and `t=u^3*c-u^2`.
Their t-degrees remain 6 and 9. Since only coefficients of t-degrees 0 and 1
change, the high arrays are exactly retained: `A0=s^12`, `A1=2s^6`,
`A2=1+s^11`, and `B0=s^18`, `B1=3s^12`. Thus the common face is still `U=1`
and the second coefficient is still

```text
V=(A2-U^2)/(2r)=s^5/2,
V_inf=u^3*V(1/u)=1/(2u^2).
```

This is the nonzero boundary principal part at the allowed maximum order
`m_inf-1=2` for the boundary multiplicity `m_inf=3`. It is unchanged as a
class, not just as a finite-prefix approximation.

The low coefficients now are `a0=s`, `a1=s^5+s^3`, `b0=0`, and `b1=1`.
Consequently the actual endpoint row is
`a0'*b1-a1*b0'=1`. It was zero for `(P0,Q0)`. Hence the boundary class can
coexist with the required nonzero constant in the low endpoint equation;
that endpoint equation by itself gives no uniform support or termination
law for the class. This identifies why the endpoint cancellation survives:
the common-root class is determined by the high rows through `A2`, while
literal source perturbations in degrees 0 and 1 can change the endpoint row
without changing any of those rows.

The same complete arrays still fail decisive higher equations. The exact
power residual has degree 14, with `[t^14](Q^2-P^3)=-3s^34/4`, instead of
the required degree 5. The exact Jacobian has t-degree 10 and 40 monomials;
its low coefficient is 1 but `[t^10]J=27s^27/2`, so it is not constant.
These are retained missing rows, not ignored conditions. The calculation
therefore refutes only an endpoint-only annihilation argument; it does not
show the full system permits a nonzero class, does not prove termination, and
does not establish a Keller source or W16 result.

**Next falsifier:** impose the complete power and Jacobian rows after allowing
arbitrary literal `I` changes in degrees 0 and 1, while fixing the actual
nonzero boundary class. Either derive a contradiction uniform in those low
rows, or exhibit complete same-pair arrays satisfying every row and both
endpoints. Any finite prefix remains insufficient.

Reproduction: `python3 verify.py` prints the exact checks and the retained
higher-row failures.
