## 3. The actual A1 adapter

The reviewed common-face theorem supplies precisely the source monicity,
Laurent shift, and weight bound required by ST. In its notation

    f=h^a, d=ag, s_i=a*m_i.

Substitution into (ST) cancels a and gives (CF). An actual Keller Q would
be a rational mate and is contradicted. The other output gives the same
root bound; it is not necessary to posit a new source chart.

Ambient normalizer smoothness, residue degree one, an abstract coordinate
on a nodal curve, a unit leading eliminant coefficient, or regularity of
lifted derivations on the integral closure are NOT hypotheses of ST.
For applying it to the universal W16 source, the source-normalization and
singular-chart adapters retain exactly their reviewed scopes.

This is a source-faithful transfer of the finite parameter-onset method
from the reviewed Danielewski time-form work into Lane A. Its additional
step is Section 2.4: all places away from u=0 are controlled using the actual
monic source, including u=infinity / x=0. A theorem about a time form in an
unrelated surface field would not provide that step.

The result excludes an unbounded common-face class, but leaves (1).
Neither the finite correction congruence nor this theorem forces all roots
to obey (CF). No universal unit-leading eliminant or target descent is claimed.

## 4. Exact all-degree source family and a different behavioral oracle

For any integer a>=2, put on the ORIGINAL source plane

    P_a(s,t)=(s*t)^a-s.                                (11)

This is a submersion, not merely a polynomial whose critical points already
exclude a mate. Its two derivatives are

    P_s=a*s^(a-1)*t^a-1, P_t=a*s^a*t^(a-1).

If P_t=0 then s=0 or t=0, and P_s=-1. An explicit all-degree Bezout
certificate is

    A*P_t-B*P_s=1,
    A=a^(a-1)*s^(a*(a-2))*t^(a*a-a+1),
    B=sum_(j=1)^a binom(a,j)*P_s^(j-1).

Indeed `A*P_t=(P_s+1)^a` and `B*P_s=(P_s+1)^a-1`.

Use the linear source coordinates `x=s+t,y=t` and normalize by the
constant (-1)^a:

    P=(-1)^a*(((x-y)*y)^a-(x-y)).

It is monic of y-degree 2a. The substitutions

    q=a, e=a-1, n=2a-1,
    x=u^(-a), y=u^(2a-1)*c+u^(a-1), beta(w)=-w^a       (12)

give a genuine polynomial pullback with boundary

    A(c,0)=(-1)^a*a*c.

To verify this uniformly, first use the unrotated x0=u^(-a). Then
`x0*y=u^(-1)+u^(a-1)c`, so the negative constant term of `(x0*y)^a-x0`
cancels. Replacing x0 by x0-y changes `(x0*y)^a` by terms with smallest
u-exponent a-1>0 and changes -x0 by +y, also of positive order.
Thus the rotated pullback remains polynomial with the stated boundary.
Its leading c-coefficient is `u^(n*2a)` and the chart determinant is
`Jac_(c,u)(x,y)=a*u^(a-2)`.

For weight eta=q=a the initial polynomial is

    f(Z)=Z^a*(Z-1)^a.

Both multiplicities meet (ST) with equality, and ST excludes every rational
mate. This is an infinite family of smooth source first outputs with a
nonconstant boundary restriction and unbounded q,e and source degree.
It supplies no second output, no Keller map, and no assertion that a chosen
finite surface is the actual normalization of a pair.

There is a separate, explicit all-degree oracle for the conclusion, which
does not use the onset bound. On P_a=T set

    z=s*t, s=z^a-T, t=z/(z^a-T).

These give the generic fibre field k(z), and

    ds/(P_a)_t = dz/(z^a-T).                           (13)

The denominator has a distinct nonzero root for each a-th root of T.
At such a root r its residue is `1/(a*r^(a-1))`, which is nonzero.
Thus (13) has no rational primitive. It also shows why treating the equality
case of (ST) as holomorphic would be wrong.
