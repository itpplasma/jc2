# Cross-chart pole budget: exact Xi narrowing and first missing input

Disposition: conditional algebraic narrowing; no source exclusion. This packet
retains the same actual q=1 pair throughout and assumes G=gcd(d,deg r)>=3.
It does not construct that pair. The job capsule asks for a specified coefficient
combination forced by J=kappa but does not name one. Xi is the concrete named
combination available in its inputs. The calculation below exhausts its elementary
pole budget; an additional forced combination or inequality is the first missing
input to the requested new obstruction.

## Setup

Use exactly the corrected chart-transport hypotheses and notation:
P,Q in C[s,t] intersect C[u,c], J(P,Q)=kappa!=0,
u=1/s, t=u^2(uc-1), z=1/t, epsilon=N-D>=1,
Xi(s,z)=sum_{i=0}^epsilon xi_i(s) z^i, xi_0!=0,
H=k P_c Q-h P Q_c. Put v=uc-1, n=deg_z Xi<=epsilon,
M=deg_s Xi, chi=content_s Xi, and Xi=chi Psi, with chi monic.
The reviewed vertical-content theorem makes chi squarefree and its roots exactly
the one-output-zero fibres. None is discarded here.

## Exact degree and all-row bound

The corrected identity gives the stronger polynomial identity

    H = -sum_{i=0}^epsilon u^(3+2(epsilon-i)) xi_i(1/u) v^(epsilon-i).

The c^epsilon coefficient is -u^(3+3epsilon)xi_0(1/u), nonzero.
Consequently deg_c H=epsilon EXACTLY. In particular, Xi has order zero at
generic c=infinity: its limiting value is xi_0(1/u). The prior upper bound
D-1 was valid but not sharp. This says nothing about isolated points on that
infinity divisor.

Write H=sum_{j=0}^epsilon h_j(u)c^j. Every h_j is polynomial because every
membership row for P and Q is imposed; differentiation and multiplication then
make H polynomial. Substituting back gives

    F(s,t):=t^epsilon Xi(s,1/t)=-s^3 H(1/s,s^3 t+s),
    xi_i(s)=-sum_{j=epsilon-i}^epsilon binom(j,epsilon-i)
                s^(3+2(epsilon-i)+j) h_j(1/s).

Every monomial on the right has exponent at most 3+3epsilon-2i. Negative
powers cancel since xi_i belongs to C[s]. Thus, for every nonzero xi_i,

    deg_s xi_i <= 3+3epsilon-2i.                         (B)

This uses all H rows as consequences of all original membership rows. It does
not assert a converse for P,Q. For i=0, the reviewed equation
xi_0^d=C r^(epsilon+1) reduces (B) exactly to deg r<=3d, already known.
For i>0 it bounds unforced coefficients; no lower degree demand on those
coefficients has been established here. G>=3 does not sharpen this calculation.

## Full principal divisors

Divisors below are codimension-one divisors on explicitly named surfaces.
No claim about exceptional divisors on a resolution is made.

On P1_s x P1_z, let C_Psi be the closure of the affine zero divisor of Psi,
with every irreducible multiplicity retained. Let B_s and B_z denote the
respective infinity divisors. Then

    div(Xi)=sum_{a:chi(a)=0} V(s-a)+C_Psi-M B_s-n B_z.

Here C_Psi includes every affine non-content root. Psi is primitive over C[s]
so has no whole vertical fibre. xi_0!=0 means z=0 is not a divisor component;
zeros of xi_0 on z=0 are points, already on the displayed zero curves.

On the source affine chart C[s,t], set

    X(s,t)=t^n Xi(s,1/t)=sum_{i=0}^n xi_i(s)t^(n-i).

Its degree in t is n, and X(s,0)=xi_n(s)!=0. Writing X=chi X_prim gives

    div(Xi)=sum_{a:chi(a)=0} V(s-a)+div(X_prim)-n V(t).

On P1_s x P1_t this acquires exactly -M B_s and no t=infinity term.
This retains the entire affine zero curve, the t=0 pole and all content
fibres, including a possible content root a=0.

On the reciprocal affine chart C[u,c], put a0=3+2epsilon. Exactly,

    div(Xi)=div(H)-a0 V(u)-epsilon V(v).

All nonzero content roots a contribute the fibre V(u-1/a) with multiplicity
one inside div(H). A content root s=0 is outside this affine chart and has
NOT been declared absent. Actual u and v orders are
ord_u H-a0 and ord_v H-epsilon. In fact ord_v H=epsilon-n, since the
least power of v in the expansion above has nonzero coefficient over C(u).
Thus the exact v pole is n, consistent with the source t=0 pole.

For a complete reciprocal compactification choose P1_u x P1_c. Let K be the
closure of the entire affine zero divisor of H, including u, v, all content
fibres present there, and all other affine irreducible factors. Put b=deg_u H,
and B_u=(u=infinity), B_c=(c=infinity). Since deg_c H=epsilon and

    div(v)=closure(V(v))-B_u-B_c,

one obtains the full identity

    div(Xi)=K-a0 V(u)-epsilon closure(V(v))
                  +(3+3epsilon-b) B_u + 0 B_c.          (D)

This explicitly retains both infinity divisors. It does not identify B_u with
the entire s=0 source fibre: the rational coordinate transformation between
these product compactifications has indeterminacy points. For example each
content factor s-a becomes (1-au)/u: when a!=0 it contributes V(1-au)-V(u),
and when a=0 it contributes B_u-V(u). The primitive and transition factors
supply the rest of (D). Consequently neither the a=0 content contribution
nor any content contribution at base infinity has been silently removed.

## What remains missing

(B) is a valid degree bound and (D) is a complete divisor formula on the
specified compactification. Neither is a new strict-source obstruction: the
only forced endpoint coefficient xi_0 reproduces the old leading membership
bound, while the other coefficients and zero curves remain undetermined.
An attempted negative pole budget must supply a same-pair consequence of the
full nonzero-J system forcing extra zeros or a sharper bound on some named
combination. The capsule supplies neither that combination nor such an
inequality. Omitting div(X_prim), the v pole, the u boundary, or the content
would manufacture the sought contradiction. This packet returns that precise
missing input, not a no-go theorem for every possible cross-chart invariant.
