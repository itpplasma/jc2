# An all-tail monic-key producer at low transverse index

20 September 2026. **AUTHOR-PROOF; independent review required.**
Written after the source-uniform monodromy and unramified-control work in
this directory. The algebraic root chart and the monic-key no-cancellation
consumer are reused at their established scopes. The NEW result is an
explicit global polynomial key for arbitrary finite Laurent tails whenever
e<=min(m,n) and the two positive pole orders are coprime.

No unrestricted positive-jet or JC2 conclusion is claimed.

## 1. Exact theorem before the Keller application

Let m,n,e be positive integers with gcd(m,n)=1 and

    e<=min(m,n).                                        (1)

Let phi(z) be ANY finite Laurent polynomial with lowest exponent -n,
leading coefficient c!=0, all exponents strictly below M=m+e, and
coefficient c_m=[z^m]phi equal to zero. Use the fixed injective substitution

    x=z^-m,     y=phi(z)+z^M w

of the ORIGINAL polynomial ring B=C[x,y]. Let v be the z-adic Gauss
valuation (w is a transcendental residue variable), and put

    A_v={f in B : v(f)>=0}.

**Theorem.** There is a GLOBAL polynomial H in B, monic of y-degree m,
whose exact first term is

    H(z^-m,phi(z)+z^M w)
        =z^a (m c^(m-1) w+c_0+O(z)),
    a=m+e-(m-1)n,                                      (2)

for a constant c_0. In particular its leading residue is nonconstant.
Consequently A_v cannot contain two components of a quasi-finite
polynomial map A2 -> A2.

All supported negative, zero and positive coefficients of phi are allowed,
subject only to the explicit conditions above. There is no two-term
assumption, support cutoff, generic coefficient choice, or hidden
monomial-valuation assumption on an arbitrary divisor.

## 2. The global norm and its polynomial truncation

Form the finite Kummer norm

    N_phi(x,Y)=product_(zeta^m=1) (Y-phi(zeta z)),
    x=z^-m.                                             (3)

It is invariant under z -> zeta z, so

    N_phi in C[x,x^-1][Y]

and is monic of Y-degree m. Write

    N_phi=Y^m+sum_(j=0)^(m-1) C_j(x)Y^j.

For each coefficient split its Laurent powers of x as

    C_j=C_j^+ + C_j^-,
    C_j^+ in C[x],
    C_j^- in x^-1 C[x^-1].

Define the actual SOURCE polynomial

    H(x,y)=y^m+sum_(j=0)^(m-1) C_j^+(x)y^j.             (4)

This is coefficient truncation in the finite norm, not a fractional target
transformation. The result belongs to C[x,y] without localization.

## 3. Why the dangerous next-to-monic error vanishes

The coefficient of Y^(m-1) in (3) is

    C_(m-1)(z^-m)=-sum_(zeta^m=1) phi(zeta z)
                 =-m sum_(m divides r) c_r z^r.         (5)

Under e<=m all supported exponents satisfy r<m+e<=2m. The only possible
POSITIVE multiple of m in this interval is r=m, and its coefficient is
zero by hypothesis. Hence

    C_(m-1)^-=0.                                        (6)

All discarded coefficients therefore multiply y^j with j<=m-2. Every
nonzero discarded coefficient has z-value at least m. Since v(y)=-n,
its product with y^j has value at least

    m-nj >= m-(m-2)n.                                  (7)

The value in (7) is at least a in (2), because their difference is n-e>=0.
A term involving w in one of these discarded products has still larger
value: replacing one leading y term by z^M w raises it by M+n>0.
Thus at value a the entire discarded norm error, if present, contributes
only a CONSTANT in w. It cannot cancel the w coefficient calculated next.

## 4. The full norm has exactly the required nonconstant first residue

Substitute y=phi(z)+z^M w into (3). The factor corresponding to zeta=1 is
z^M w. For every other mth root of unity,

    phi(z)-phi(zeta z)
       =c(1-zeta^-n)z^-n+higher terms.

Coprimality of m,n makes every displayed coefficient nonzero. Therefore

    N_phi(z^-m,phi+z^M w)
       =z^(M-(m-1)n) (m c^(m-1) w+O(z)),               (8)

since product_(zeta!=1)(1-zeta^-n)=m. For m=1 the empty product is one,
and the same statement holds directly.

By (4), H is this full norm minus the discarded error. Equations (6)--(8)
prove (2), including the case when the error has the SAME value a. Its
only contribution then is c_0, while m c^(m-1) w remains nonzero.
There is no assumption that c_0 is nonzero or that the affine-linear
residue has no roots. The valuation is generic along the actual divisor,
not a premature specialization w=w_0.

## 5. The all-polynomial monic-key consumer

For completeness, the existing consumer has a short proof that covers
all signs of a. Since H is monic of y-degree m, B has the C-basis

    x^i y^j H^ell,   i,ell>=0,   0<=j<m.

Its values and leading coefficients are

    -mi-nj+a ell,      c^j theta(w)^ell,
    theta(w)=m c^(m-1)w+c_0.

At a fixed value and a fixed ell, coprimality determines j modulo m and
then determines i uniquely. Terms with different ell have different
powers of the nonconstant theta and cannot cancel over C. Therefore the
value of ANY polynomial is exactly the minimum of its basis-term values.

If a<0, every nonconstant basis term has negative value, so A_v=C.
If a=0, the only allowed terms have i=j=0, so A_v=C[H].
If a>0, all terms with ell=0 except the constant have negative value, so

    A_v subset C+H B.

In the last case every pair P,Q in A_v contracts the nonempty source
curve H=0 to a point. In the first two cases its image has dimension at
most one. Thus no case admits a quasi-finite polynomial pair. This proves
the theorem for EVERY original-source polynomial, not just normal jets.

The consumer is the one already in
../frontier-essential-jets-20260920/04-monic-key-contraction-and-positive-jet-survivor.md
and
../frontier-survivor-gluing-20260919/173-key-staircase-endpoint-exclusion.md.
The new work here is production of H for the entire all-tail class (1).

## 6. Actual Keller-source consequence

Let E be an actual missing prime of a polynomial Keller source, with
its reviewed algebraic root chart and its actual transverse index e:

    x=z^-m, y=phi(z)+z^(m+e)w.

Assume BOTH global source coordinates have poles, with positive coprime
orders m,n. The generic normal form supplies the finite Laurent jet,
and the polynomial primitive/exactness theorem supplies c_m=0.
Both P and Q are in A_v because E has finite target image. A Keller map
is etale and hence quasi-finite on its original source. The theorem gives

    e>min(m,n).                                         (9)

In particular no UNRAMIFIED missing prime (e=1) can have two coprime
positive coordinate pole orders in such a chart. For e=2, coprime pole
orders both at least two are excluded; an order-one pole needs a separate
argument and is not silently covered by (9).

If a legal polynomial source shear removes all leading powers whose
exponents are multiples of m, the same result applies to the resulting
pole orders whenever they are coprime. It does not turn a polynomial
approximate root of degree greater than one into a source coordinate.

The result excludes a valuation class uniformly in all polynomial degrees
and every finite Laurent tail. It is not a theorem that every missing
valuation can be transformed into coprime polar coordinates. Higher
Puiseux stages and a bounded or vanishing companion coordinate remain.

## 7. Exact controls showing why the hypotheses cannot be dropped

### Coprimality is essential

Use the actual quasi-finite non-Keller pair

    r=x^2y^2-x,   y=y,

from note 04, and its missing chart

    x=z^-2,   y=z+z^3 w.

Make the LEGAL linear source change X=x, Y=x+y. Now

    X=z^-2,   Y=z^-2+z+z^3w.

This has m=n=2, e=1, and c_m=c_2=0. Both components of the displayed
quasi-finite pair are regular along the valuation. Thus dropping
coprimality would falsely exclude a literal polynomial-plane source.
The new norm proof fails precisely because some conjugate leading terms
coincide when gcd(m,n)>1.

### The exactness coefficient is essential

In independent source coordinates a,b take

    F(a,b)=(b-a, a+(b-a)a^2).

This is the quadratic quasi-finite non-Keller control after a linear
source change. On the exact chart

    a=z^-1,   b=z^-1-z+z^2 w

its components are (-z+z^2 w,w), hence regular with nonconstant finite
boundary image. Here m=n=e=1 but c_m=c_1=-1. Thus the c_m=0 condition
cannot be removed. Equation (5) explains exactly where it is used.

### The higher-index survivor is preserved

The existing chart x=z^-2, y=z^-3+z+z^6w has m=2,n=3,e=4 and lies
outside (1). Its reviewed nonmonic algebra and quasi-finite non-Keller
controls are not excluded. The present theorem is a producer on a new
all-tail LOW-index class, not an unsupported extension to every e.

The unramified controls of note 04 have one polar and one vanishing
coordinate, or two equal polar orders after linear mixing. They are
therefore outside this theorem and explain the precise residual geometry
left by the e=1 corollary.

Automorphisms cannot have a finite missing end. No local node, cusp or
quotient model is excluded without the ORIGINAL polynomial-basis and
normalized root-chart hypotheses. The contradiction occurs at one
qualifying generic divisor, so it does not assume transverse retained
endpoints or discard special points of E.

## 8. Exact checks and remaining implication

Finite norm/resultant spot checks were run at
(m,n,e)=(2,3,1),(3,2,2),(3,1,1),(4,3,2), with several positive and negative
Laurent coefficients in each example. The resulting initial residues were
respectively 2w, 3w+42, 3w+18 and 4w, at the proved exponents a. These are
checks of orientation and the equality case, not the proof of the theorem.

The first remaining implication is:

    a surviving actual missing valuation with noncoprime polar orders
    or a nonpolar companion -> a global polynomial key or another
    genuine source contradiction.

No finite norm calculation is being used to claim that implication. The
all-tail key above is an author proof pending independent review. Existing
reviewed nodes and controls are preserved; no full repository gate or
independent review is claimed.
