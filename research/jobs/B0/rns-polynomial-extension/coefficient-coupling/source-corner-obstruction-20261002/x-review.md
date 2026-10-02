VERDICT: INDEPENDENT-PASS-WITH-SCOPE

REVIEWED SCOPE:
Fresh independent audit of `x-pole-exclusion.md` as an actual-source
valuation argument. Exact base commit:
`c1c29825dff433d08cee155457c924f756b33006`.
Frozen proof-only three-path patch SHA256:
`1cf187443247f52f13942bcd0214bd34aafc8a61d2dbea7269640fe5361f0fbc`.
I reproduced this digest with `git diff --binary BASE --` the three frozen
proof paths. Candidate SHA256:
`0b0501ee58530e556b18dafdb040181f3d71dc181111e48cadb1e5cc0e9a44ec`.
Freeze record SHA256:
`a4ee1185bee23941c9af12d52975bf6fa44884839c8e525c7b247a6ad03ad009`.

Relevant committed input hashes were verified: mathematical contract
`9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`,
edge-strip theorem `8109f93be5ccc9db1f34f92e87d08f07427a3fb4f62e935d1bd3a9c47fe71252`,
odd-remainders `9be4e5e311dad99410361688efb39fcb6be457367f25be8988ea68337e7779cf`,
and graded-field `0993ba2633265a751ad30c9103fcf161d0e52d90fb7b9c61bc9d4e1daeba48ba`.

FIRST BAD BRIDGE: None for the claimed exclusion. The proof establishes
only that an extension of the ordinary-degree restriction cannot have
x a pole and y a zero when the actual P has the stated heavier x corner
m>n. It does not exclude the symmetric family.

INDEPENDENT RECONSTRUCTION:

1. **Valuation setup and two-form order.** Since J(P,Q) is a nonzero
constant, P,Q are algebraically independent and L/K is finite separable.
The restriction w of the divisorial ordinary-source valuation v remains
discrete with residue transcendence degree one; its normalized value
satisfies v|K=e0 w. Residue extensions are separable in characteristic
zero. For the rational top form omega=dP wedge dQ, the tame formula is
`ord_nu(omega)=e ord_w(omega)+(e-1)`: after choosing a target
uniformizer and separating residue parameter, the uniformizer contributes
e-1 and the residue differential is nonzero at the generic point.
At ordinary infinity, x=1/t, y=z/t gives `ord_v(dx wedge dy)=-3`.
Applying the formula first to v and then to nu yields exactly
`ord_nu(dx wedge dy)=-1-2c`, with `c=e/e0`, and
`nu(P)=-(m+n)c`. Also `ord_w(omega)=-1-2/e0` is integral, so e0 divides
2. This auxiliary consequence is valid and is not used in the contradiction.

2. **Valuative derivative inequality.** At a divisorial valuation centered
at (u,y)=(0,0), resolve to a smooth model and take local coordinates
(t,z) at its generic divisor, with t a uniformizer and z separating on
the divisor. If `nu(u)=alpha` and `nu(G)=gamma`, writing their pullbacks
as powers of t times units gives
`nu(u_t)>=alpha-1`, `nu(u_z)>=alpha`,
`nu(G_t)>=gamma-1`, and `nu(G_z)>=gamma`.
The inverse Jacobian chain rule
`partial_y G=(u_t G_z-u_z G_t)/Jloc`, with
`ord(Jloc)=ord(du wedge dy)=A_nu-1`, proves
`nu(partial_y G)>=gamma-(A_nu-alpha)`. Possible numerator cancellation
only raises the order. Iteration is legitimate for the actual successive
rational derivatives. If `f(0,y)=lambda*y^N`, then
`partial_y^N f=lambda*N!+u*partial_y^N h` for polynomial h; this is a
unit because nu(u)>0 and the characteristic is zero. Therefore
`nu(f)<=N(A_nu-alpha)`. This argument handles arbitrary-depth
cancellation and nonreduced f; it does not assume generic Newton roots.
The calibration `u=t, y=t+t^k z, f=(y-u)^N` has
`alpha=1`, `A_nu=k+1`, and `nu(f)=kN`, so equality holds for every k>=1.

3. **Actual P adapter and sign.** For the actual polynomial,
`f(u,y)=u^m P(1/u,y)` lies in C[u,y] and its boundary value is
`lambda*y^n`, because the coefficient of x^m in P is exactly
`lambda*y^n`. Thus the inequality applies with N=n, retaining all lower
source terms. With x=1/u,
`ord(du wedge dy)=ord(dx wedge dy)+2alpha=2alpha-1-2c`, hence
`A_nu-alpha=alpha-2c`. Also
`nu(f)=m alpha-(m+n)c`. Substitution simplifies to
`(m-n)alpha<=(m-n)c`, so m>n gives `alpha<=c`.
Applying the same derivative inequality to G=y, whose y-derivative is 1,
gives `alpha-b>=2c`. Since b>0 and c>0, alpha>2c, contradicting
alpha<=c. No coefficient or branch was discarded.

4. **Opposite family.** If instead y has a pole and x a zero, clearing by
t^n with t=1/y gives boundary `lambda*x^m`; the same calculation now
has N=m and yields `alpha>=c` because m>n reverses the sign on division.
That is compatible with `alpha-b>=2c`, so it gives no contradiction.
The packet correctly does not apply the heavy-axis proof with reversed
sign. For the primitive 2:3 case, the earlier graded-field classification
of every other extension uses its both-poles uniqueness and its unit-axis
exclusions; after this new x-pole/y-zero exclusion it leaves y-pole/x-zero.
That classification is a separate dependency, not a consequence of the
new theorem for arbitrary Keller pairs.

CONDITIONAL SUFFIX THAT SURVIVES:
The universal e0|2 consequence; the derivative inequality for divisorial
valuations centered at the origin; exclusion of the full x-pole/y-zero
family for any actual Keller pair with this strict m>n source component;
and the stated conditional primitive 2:3 classification after importing
the exact graded-field theorem.

REPLACEMENT ARGUMENT: None needed. The derivative proof supplies the
complete argument at the first potential cancellation bridge.

NON-CLAIMS: No exclusion of y-pole/x-zero places for a general pair;
no bound on the aggregate `sum e_i f_i`, uniqueness of w-extension,
`mu` upper bound, finiteness, inverse, or JC2 result. The attached
replacement-obstruction and root-source-carrier paths were not promoted
by this review; the reviewed decisive claim is the x-pole exclusion.

REOPENING CONDITION: To remove the remaining family, provide a genuinely
new argument with the correct opposite sign or additional actual-source
input. The present heavy-x inequality alone cannot do so.
