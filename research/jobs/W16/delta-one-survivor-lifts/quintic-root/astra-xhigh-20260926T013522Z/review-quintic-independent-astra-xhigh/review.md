# Independent audit of the frozen quintic exclusion

VERDICT: PASS

REVIEWED SCOPE: No pair of polynomials in the literal carrier
`I=C[t,st,s^2*t,s^3*t+s]` satisfies the frozen candidate's constant nonzero
Jacobian, strict delta-one power identity, and quintic strict-Wronskian
profile. In particular, the assigned quintic-root capsule is excluded for
every source-relevant even `d>=6`, in both `(h,k)=(2,3)` and `(3,2)`
orientations, and for the candidate's general coprime integers `h,k>=2`.
The degrees `p,q,w` are degrees in `t`. This is a conditional theorem in
the specified carrier, not a chart-admission or source-wide theorem.

FIRST BAD BRIDGE: none.

The reviewed input is the immutable `candidate-frozen.md`, SHA-256
`baa5b3d745f92ca64f4b9f3ab0d7209b7f56a97b4b64d02a8a9de7749d6926b8`,
at base `8d79d4c75b1371c08145689836c485408e20c8ab`. Its hash agrees with
the supplied freeze metadata. I reconstructed the argument rather than
using author or other reviewer agreement. No other review was consulted.

EVIDENCE:

**1. Full power identity, including the endpoints.** Work first over
`C(s)[z]`. The actual degrees give `A_0 B_0 G_0 != 0`,
`deg_z A<=p`, `deg_z B<=q`, and `deg_z G<=w`. With
`D=p+q-2=dhk-w>0`, let `R=B^h-lambda*A^k=z^D G`. Direct differentiation
gives the exact polynomial identity

```text
B^(h-1)*(k*A_z*B-h*A*B_z) = k*A_z*R-A*R_z
 = z^(D-1)*[-D*A*G+z*(k*A_z*G-A*G_z)].
```

Because `B_0!=0`, `Omega=k*A_z*B-h*A*B_z` has order exactly `D-1`,
with coefficient `Xi0=-D*A_0*G_0/B_0^(h-1)`. Its possible coefficient
at degree `p+q-1` is `(kp-hq)*A_p*B_q=0`, so `deg_z Omega<=D`.
Consequently `Omega=z^(D-1)*(Xi0+Xi1*z)` and direct differentiation in
`t` gives `F=h*P*Q_t-k*P_t*Q=t^D*Omega(s,1/t)=Xi0*t+Xi1`.
The remaining endpoint is
`Xi1=h*A_p*B_(q-1)-k*A_(p-1)*B_q`: no bottom coefficient was discarded.
All coefficients belong to `C[s]` because `Omega` does. This is an
identity of the complete polynomials, not a finite-prefix inference.

**2. Exact adapter to the assigned quintic capsule.** The base-commit
capsule gives `A_0=alpha*x^(5p/2)`, `B_0=beta*x^(5q/2)`,
`G_0=c0*x^(5w/2)`, where `x=s-s0` and all three scalar factors are
nonzero. Since `p+w-q(h-1)=2`, the preceding formula gives

```text
Xi0/kappa = C*x^5,
C = -D*alpha*c0/(kappa*beta^(h-1)) != 0.
```

More generally, the exact-system notation
`A_0=alpha*r^h`, `B_0=beta*r^k`, `G_0=c0*r^(hk-h-k)*S_ode`
gives `Xi0=-D*alpha*c0*S_ode/beta^(h-1)` directly. This verifies the
profile adapter without assuming that an ODE solution extends to a pair.
The calculation is symmetric in the required exponent orientations;
neither the lower-bound degree filter nor the ODE classification is used
to prove the obstruction once this profile is given.

**3. Euler derivation and the marked global chart.** Define `E` by the
candidate's two components. Expansion gives
`E(P)=hP`, `E(Q)=kQ`, and `div(E)=h+k=H` using only
`P_s*Q_t-P_t*Q_s=kappa`. Thus if `E(s)=a*t+b`, then necessarily
`E(t)=-(a'/2)*t^2+(H-b')*t+c(s)`, with polynomial `c`.

In the original chart `u=1/s`, `v=s^3*t+s`, the four generators of `I`
become `u^3*v-u^2`, `u^2*v-u`, `u*v-1`, and `v`. Hence this same pair
is polynomial in `u,v`; no intersection theorem or new source is needed.
Since `Q_v=Q_t/s^3` and `P_v=P_t/s^3`,

```text
F/(kappa*s^3)=u^6*a(1/u)*v-u^5*a(1/u)+u^3*b(1/u)
```

is polynomial. Its `v` coefficient gives `deg a<=6`; the constant
coefficient then gives `deg b<=4` and `b4=a6`.
The chart Jacobian is exactly `J_(u,v)(P,Q)=-kappa*u`.
Inverting the two eigenfunction equations over `C(u,v)` shows that
`E(u),E(v)` belong to `u^(-1)*C[u,v]`. In particular, the constant
coefficient in `v` of the transported `E(v)` is

```text
s^3*c(s)+(2*a-s*a'/2)/s^2+s*b'-2*b-s*H.
```

Its powers `s^j` for `j>=2` vanish. Terms of degree at least five force
`deg c<=1`; the coefficients of `s^4,s^3` then force
`c(s)=-a6*s+a5/2-b3`. The `s^2` coefficient is identically zero.
For `a=C*(s-s0)^5`, this gives `deg b<=3` and `c=C/2-b3`.
Only now set `x=s-s0`. This preserves the cubic coefficient of `b`,
while the chart remains `u=1/(x+s0)`, `v=(x+s0)^3*t+x+s0`.
It is not replaced by the chart obtained from `u=1/x`.

**4. Equilibria, without an existence or spectral assumption.** Since
`h,k` are nonzero, `E=0` implies `P=Q=0`; the converse follows from
the invertible Jacobian. Differentiating `d(P,Q)*E=diag(h,k)*(P,Q)`
at an equilibrium kills the term involving the second derivatives of
`P,Q`, leaving
`d(P,Q)*dE=diag(h,k)*d(P,Q)`. Therefore `dE` is conjugate to
`diag(h,k)` and has determinant `hk>0`. This is a consequence of the
same pair, not an extra hypothesis imposed on a vector-field model.

Set `f=a*t+b`, `g=-(a'/2)*t^2+(H-b')*t+c`. For `a(x)!=0`,
`t(x)=-b/a` gives `g(x,t(x))=N/a^2`, with exactly
`N=a^2*c+a*b*b'-H*a*b-(a'/2)*b^2`. Along this curve,
`(N/a^2)'=g_x-g_t*f_x/a=-det(dE)/a`.
At a root of `N` this proves `det(dE)=-N'/a`. Every nonzero root of
`N` is consequently simple, is an actual equilibrium at `t=-b/a`,
and contributes residue `-1/(hk)` to `a/N dx`.

**5. Every exceptional finite pole.** If `b0=b(0)!=0`, the coefficient
of `x^4` in `N` is `-(5/2)*C*b0^2!=0`; thus `N` has order four and
`a/N dx` is regular at zero. If `b0=0`, put `beta=b'(0)`. On `x=0`,
`E=((H-beta)*t+c)*d_t`.

If `beta=H,c!=0`, the restrictions of the actual polynomial eigenfunctions
satisfy `c*P_0'=h*P_0` and `c*Q_0'=k*Q_0`. Comparing polynomial
degrees forces `P_0=Q_0=0`. Both `P,Q` are then divisible by `x`, so
their Jacobian vanishes on `x=0`, a contradiction. If `beta=H,c=0`,
every point of that line is an equilibrium with singular linearization,
again contradicting determinant `hk`. Thus `beta!=H`, and the line
has its actual equilibrium at `t=-c/(H-beta)`. Its triangular
linearization has diagonal entries `beta,H-beta`. The proven conjugacy
forces `beta` to be `h` or `k`, hence strictly positive.

Now the order of `N` at zero is exactly six, with coefficient
`-C*beta*(H+3*beta/2)`. The residue is exactly
`-1/[beta*(H+3*beta/2)]<0`. This also excludes `N` identically zero.
No other finite poles exist: all other zeros of `N` have already been
accounted for, and the numerator vanishes only at zero.

**6. The degree bound is global and proved.** If `deg N>=7`, then
`a/N=O(x^(-2))` at infinity, so the differential has no residue there.
Every finite residue is a strictly negative real number. There is at
least one: zero itself when `b0=0`, or a nonzero root of `N` when
`b0!=0`, because its order at zero is four and its degree is at least
seven. The latter existence uses only factorization over `C`.
The partial-fraction residue identity contradicts a zero sum of residues.
Hence `deg N<=6`. Neither surjectivity of `(P,Q)` nor a prior existence
of equilibria is assumed.

**7. Independent coefficient expansion.** Write
`b=T*x^3+B*x^2+b1*x+b0`, so `c=C/2-T`. The complete numerator is

```text
N = (C/2)*(T-C)^2*x^10
  - (C/2)*(B^2+2*T*(H+b1))*x^8
  - C*(B*H+2*B*b1+2*T*b0)*x^7
  - C*(3*B*b0+H*b1+3*b1^2/2)*x^6
  - C*(H+4*b1)*b0*x^5 - (5*C/2)*b0^2*x^4.
```

In particular, the degree-nine coefficient vanishes even before setting
`T=C`. Since `C!=0`, the degree bound gives, in order,
`T=C`, `b1=-H-y/2`, `b0=B*(H+y)/(2*C)`, with `y=B^2/C`, and
`c=-C/2`. The resulting expression is `N=C*x^4*q(x)`, where

```text
q=A2*x^2+A1*x+A0,
A2=-H^2/2-5*H*y/2-15*y^2/8,
A1=(3*H+2*y)*b0,
A0=-5*b0^2/2.
```

All divisions use the stated `C!=0`. If `b0=0`, then either `B=0`
or `y=-H`. These imply respectively `b1=-H` or `b1=-H/2`, contrary
to the previously proved `b1 in {h,k}`. Thus `b0!=0`, `A0!=0`, and
all roots of `q` are nonzero. This does not assume real `B,C`, or `y`.

**8. Exhaustion of the residual degrees.** At any root of `q`, the
equilibrium determinant is `-q'(x)/x=hk`.

If `q` has degree two, its roots must be distinct because every nonzero
root of `N` is simple. The polynomial `q'+hk*x`, of degree at most
one, vanishes at both roots. Thus `A1=0`, `A2=-hk/2`. Since `b0!=0`,
`y=-3H/2`; substitution gives `A2=-31H^2/32` and
`hk=31H^2/16`, contradicting `hk<=H^2/4`.

If `q` has degree one, `A2=0` says
`15*y^2+20*H*y+4*H^2=0`, so
`y/H=(-10+sqrt(40))/15` or `(-10-sqrt(40))/15` is real.
Its root is `-A0/A1`, and the determinant there is
`A1^2/A0=-(2/5)*(3H+2y)^2<0`: the factor is real and nonzero.
This contradicts `hk>0`. If `q` has degree zero, `A1=A2=0` would
again give `y=-3H/2`, where `A2` is nonzero. The identically zero
case was already excluded by `A0!=0`. These cases exhaust all residual
polynomials over `C`.

**9. Exact oracle and controls.** A fresh symbolic calculation starts
from the vector field and computes `N` by substituting `t=-b/a` into
its second component, and computes the determinant by differentiating
both components. It also differentiates the coordinate transport and
the Euler and power identities. It does not inspect repository text to
decide mathematical correctness. All 32 checks passed in SymPy 1.14.0
using exact arithmetic. The source, output, and hashes are embedded in
`provenance.json`; the calculation supports the universal proof above.

The positive control is the polynomial automorphism `P=x+t^2,Q=t` with
weights `2,3`; it verifies Euler conjugacy without the selected carrier.
The negative control is a vector field with `C=1,H=5,T=1/2,B=b1=0,
b0=1/2`: it has an equilibrium at `(-1,0)` with determinant `21/4`,
not `hk=6`. Thus the permitted vector-field shape alone does not supply
the required spectrum. Deliberate mutations of the determinant sign,
the coefficient `15/8`, and the chart constant `C/2` are detected.
An initial control-point setup error was corrected before this final run;
its failed assertion and correction are recorded in the provenance.

REPLACEMENT ARGUMENT: none required. The expansions above make the
candidate's compressed calculations explicit without changing hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES: the whole proof, with exactly the
selected-carrier and same-pair hypotheses stated above.

UNNECESSARY DEPENDENCIES: Coprimality and even `d>=6` are not used in
the Euler/residue obstruction after the strict affine Wronskian and its
quintic coefficient have been derived. The proof needs no finite row
cutoff, approximate solution, global inverse, source admission, full ODE
classification, or external theorem about Keller maps. Integer positive
exponents and `D>0` suffice for the power reduction in the reviewed scope;
positive real weights suffice for its subsequent Euler obstruction.

NON-CLAIMS: This review does not exclude other ODE profiles, prove that an
arbitrary Keller source admits this marked chart, transfer the result to
other carriers, establish literal-ring integrality, close W16, or prove
JC2. No authoritative state is promoted. No author files or shared files
were changed; there were no subagents, commits, pushes, or host operations.

REOPENING CONDITION: None is needed for this conditional exclusion. Any
broader application requires its own same-pair, same-chart adapter and
source-coverage proof; this review supplies neither by implication.
