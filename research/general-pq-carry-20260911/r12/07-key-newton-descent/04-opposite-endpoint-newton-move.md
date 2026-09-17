# R12-07: the high-centre face has a forced common root and an exact Newton move

16 September 2026. AUTHOR PROOF; independent review pending.
This is a genuine dynamic chart transition forced by original-plane descent.
It is not, by itself, the universal terminal-to-terminal A-DESC theorem.

## 1. Exact setting

Let `P,Q in C[x,y]` be an actual polynomial Keller pair with
`J(P,Q)=kappa !=0`, and suppose an actual terminal radial chart has

    x=A(t)+z*t^R, y=t^(-H),
    R-H=S=(m+n)D>0,
    F=P(x,y), G=Q(x,y),
    J_(z,t)(F,G)=C*t^(S-1), C=-H*kappa !=0,
    F=t^(mD) h(z)+lower_t,
    G=t^(nD) k(z)+lower_t,
    deg h=mE, deg k=nE, E>0.

Assume `A` has a term above `R`, as it must in the terminal polynomial-source
interface. Put

    L=deg A>R, ell=L-R>0, a=[t^L]A !=0.

All pullbacks are finite Laurent polynomials. Define the `ell`-weight

    wt(z^q t^j)=j+ell*q.

Let `M_F,M_G` be the maximal weights of F,G. Write their actual top weighted
faces uniquely as

    in_ell(F)=t^(M_F) f(u),
    in_ell(G)=t^(M_G) g(u),
    u=z*t^(-ell).                                      (1)

Because the terminal contact rows contain nonzero terms of angular degrees
`mE,nE`,

    M_F >= mD+ell*mE>0,
    M_G >= nD+ell*nE>0.                                (2)

No coefficient fraction field or root factorization is used in defining the
faces.

## 2. Original polynomial descent forces the opposite-endpoint root

**Theorem 4.1.** The two face polynomials have the common nonzero root

    u0=-a:
    f(-a)=g(-a)=0.                                     (3)

**Proof.** Set x=0 in the exact source chart. Then

    z0(t)=-A(t)*t^(-R),
    u0(t)=z0(t)*t^(-ell)=-a+terms of strictly negative t degree.

Since P and Q are ORIGINAL polynomials,

    P(0,t^(-H)), Q(0,t^(-H)) in C[t^(-H)]

have no positive t powers. Substituting z=z0 into (1), the coefficient of
`t^(M_F)` is exactly `f(-a)`: all terms below the top weighted face have lower
weight, and every negative term of u0(t)+a lowers the t exponent. Since
`M_F>0`, this coefficient must vanish. The same argument gives `g(-a)=0`.
QED.

This theorem visibly uses original-plane polynomial descent. The Laurent
contact control

    x=t^8+z*t^6, y=t^-1,
    F=t^2(z^2+1), G=t^3(z^3+3z/2)

has constant chart Jacobian but comes from Laurent, not polynomial, source
coordinates. Here `ell=2`, the top ell-face of F is `u^2` and does NOT vanish
at `u=-1`. It therefore fails exactly the hypothesis used in the proof, rather
than serving as a counterexample to the theorem.

## 3. The exact source rules out a nonzero top-face bracket

For arbitrary polynomials f,g and integers A0,B0,

    J_(z,t)(t^A0 f(u), t^B0 g(u))
      =t^(A0+B0-ell-1)
         [ B0*f'(u)*g(u)-A0*f(u)*g'(u) ].             (4)

This follows by direct differentiation; the two terms containing
`ell*u*f'*g'` cancel.

**Theorem 4.2 (strict face and common power).** One has

    M_F+M_G>S+ell,                                     (5)

and

    M_G*f'*g-M_F*f*g'=0.                              (6)

Consequently, if `g0=gcd(M_F,M_G)`, there are a polynomial `q(u)`, nonzero
scalars lambda,mu, and

    f=lambda*q^(M_F/g0),
    g=mu*q^(M_G/g0).                                  (7)

In particular `q(-a)=0`.

**Proof.** The largest possible ell-weight of a Jacobian term is
`M_F+M_G-ell-1`. Since the exact source `C*t^(S-1)` has weight S-1,

    M_F+M_G >= S+ell.                                 (8)

If equality held, every lower-face convolution would have strictly smaller
weight, so (4) would have to equal the nonzero constant C. But by (3) the
bracket in (4) vanishes at u=-a. This is impossible. Hence (5), and the
coefficient at the strictly higher source-free weight must vanish, giving
(6).

For (7), compare the multiplicity of every irreducible factor p of f and g
in (6). Logarithmic differentiation gives

    M_G ord_p(f)=M_F ord_p(g).

After dividing by g0 these coprime integers force the asserted common powers;
there are no unmatched factors. Constants are absorbed in lambda,mu. Because
f and g both vanish at -a, q does too. QED.

This repairs the temptation to treat the first high-centre escape as an
arbitrary formal recentering: the exact Keller source and original descent
force an actual common Newton root.

## 4. A legal finite Newton transition removes the leading centre term

Use the exact Laurent coordinate change

    z=-a*t^ell+v, t=t.                                 (9)

It has polynomial Laurent inverse `v=z+a*t^ell` and determinant one in the
angular/radial coordinates. Therefore the COMPLETE pair and source become

    F_new(v,t)=F(-a*t^ell+v,t),
    G_new(v,t)=G(-a*t^ell+v,t),
    J_(v,t)(F_new,G_new)=C*t^(S-1).                    (10)

The original source chart is now

    x=(A(t)-a*t^L)+v*t^R,
    y=t^(-H).                                          (11)

Thus

    deg(A-a*t^L)<deg A.                                (12)

Every coefficient row, zero stratum and opposite-end expression is transported
by the explicit inverse in (9); no row is projected away. Equivalently, with
`u=z*t^-ell`, (9) is the Newton-root substitution

    u=-a+v*t^-ell,

at the common root established in Theorem 4.2. It is therefore an actual
finite Newton chart move, not the unsupported operation of merely deleting a
term of A while pretending to keep the same valuation chart.

The positive integer `deg A` is a strict well-founded measure for repeated
applications of THIS move whenever its hypotheses remain true. The operation
may change which radial rows are exposed, so terminal-contact status is not
silently claimed to be invariant.

## 5. Identification with the retained opposite endpoint

R12-15 Theorem 5 reconstructs the full radial chain from the original H6 chart

    x=c+u_initial*t0^rho, y=t0^-h

and proves at terminal contact

    H=B*h, L=B*rho,
    u_initial=t^-L(A(t)-c)+z*t^-ell,                   (13)

where the constant coefficient of `t^-L(A-c)` is the first nonzero radial
centre `alpha_1`, and `[t^L]A=alpha_1`.

Hence the root in (9) is exactly

    z*t^-ell=-alpha_1,

for which the leading value of `u_initial` in (13) is zero. The high-centre
Newton move therefore returns to the **retained u_initial=0 endpoint** of the
complete H6 record. It does not produce a mysterious new source branch.

This explains both its legitimacy and its limitation. The H6 data at that
endpoint carry the recorded negative-defect/translated-end information. To
turn (12) into universal A-DESC one must prove that transporting through this
endpoint and re-entering an admissible terminal state strictly lowers a common
well-founded invariant; simply rerunning the old radial route can regenerate
the inherited leading centre.

## 6. Exact consequence for proposed A-DESC invariants

We now have two honest dynamic decreases at disjoint scopes:

1. note 01: at a resonant terminal key degree, a legal TARGET automorphism
   strictly lowers `deg_x K` while retaining the terminal chart;
2. this note: on the high-centre opposite-end face, a legal NEWTON chart move
   strictly lowers `deg A`, while retaining the whole original pair/source and
   both endpoint data.

Neither can be replaced by fixed-V iteration, a raw H-R decrease on the same
divisor, or arbitrary recentering. A universal lexicographic A-DESC theorem
would have to show that every nonresonant key state can be routed through the
opposite endpoint without restoring the preceding `(deg A,deg_x K)` value, or
else exclude that state by the complete endpoint/source equations. That
terminal re-entry inequality remains unproved here.

Universal H9, H10 and JC2 remain open at this checkpoint; the result is an
actual new transition plus a precise identification of its endpoint, not a
claim that the remaining re-entry problem has disappeared.
