# Independent review: B0 generic floor, ramification capacity, and toric bound

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE / REPAIRED.**

Reviewed packets:

- `44-generic-translation-degree-floor.md`
- `45-ramification-genus-degree-obstruction.md`
- `46-toric-ramification-capacity.md`

Reviewed head: `e575aa429688effc0c9ed09bf1c244d22bf4706f`.

## 1. Generic contact-degree floor

**PASS-WITH-SCOPE.**  For a nonproper component with

    deg p_alpha=n_alpha r,
    deg q_alpha=n_alpha s,

the translated contact polynomial is

    G_(alpha,c)
      =(q_alpha-c_2)^r-beta^r(p_alpha-c_1)^s.

After the independently reviewed cancellation of the top degree
`n_alpha*r*s`, the coefficient in degree

    N_alpha=n_alpha*r*(s-1)

has centre-dependent contribution

    beta^r*s*c_1*lc(p_alpha)^(s-1).

No `c_2` term can occur at that degree because

    n_alpha*s*(r-1) < n_alpha*r*(s-1)

for `r<s`, and terms containing `c_1^k`, `k>=2`, have strictly smaller
degree.  Thus outside one exceptional value of `c_1` per component,

    deg G_(alpha,c) >= n_alpha*r*(s-1).

The finitely many exceptional values can be removed simultaneously and the
resulting open set intersected with the already reviewed generic-centering
open.  Consequently, with

    W=sum_alpha m_alpha*n_alpha,
    D_c=sum_alpha m_alpha*deg G_(alpha,c),

one has

    D_c >= r(s-1)W >= (s-1)(mu-1),

using the reviewed identity `mu-1=rW-lambda_P`, `lambda_P>=0`.

Therefore the proposed terminal target

    D<=mu-2

is **incompatible with the same generic-centred frame** for every
nonbirational survivor.  It must be retired, not pursued further.

## 2. Ramification, genus, and ordinary source degree

**PASS-WITH-SCOPE.**  At the same generic centre,

    R_fin=sum_alpha kappa_alpha*d_alpha,

and the reviewed generation inequality

    r*sum_alpha m'_alpha*kappa_alpha >= mu-1

combined with the contact floor gives

    R_fin >= (s-1)(mu-1).                                  (R1)

Riemann--Hurwitz on the normalized zero-fibre factors gives

    R_fin=2G-2N+mu+N_inf,

hence

    2G+N_inf-2N >= (s-2)mu-(s-1).                         (R2)

For a plane factor of ordinary degree `delta_i`, each of the `f_i`
preimages of the generic cusp origin is an affine ((r,s))-cusp: the target
origin lies in the finite-etale open, the target cusp germ is irreducible, and
ambient etaleness identifies the source germ with it.  Thus the arithmetic
genus bound gives

    2g_i <= (delta_i-1)(delta_i-2)-f_i(r-1)(s-1).

Also `n_inf,i<=delta_i`.  The resulting upper bound

    R_fin <= delta^2-2delta-mu((r-1)(s-1)-1)

and therefore

    mu*(r(s-1)-1) <= delta^2-2delta+s-1

are correct necessary conditions.  They are not universal closures because
the right side grows quadratically with source degree.

## 3. Native toric capacity

**PASS-WITH-SCOPE / WORDING REPAIR.**  Let

    A_i=deg_x T_i,  B_i=deg_y T_i.

Polynomial-degree additivity gives

    sum_i A_i=kp,  sum_i B_i=kq.

The closure of an irreducible factor in `P1 x P1` has bidegree
((A_i,B_i)); its arithmetic genus is ((A_i-1)(B_i-1)).  The same
`f_i` affine cusp singularities therefore give

    2g_i <= 2(A_i-1)(B_i-1)-f_i M,
    M=(r-1)(s-1).

The number of normalization branches omitted from the affine plane is at most
the total boundary intersection multiplicity,

    n_inf,i <= A_i+B_i.

Hence

    R_fin
      <= 2*sum_i A_i B_i-k(p+q)-mu(M-1)
      <= 2k^2pq-k(p+q)-mu(M-1).

Together with (R1),

    mu*(r(s-1)-1)
      <= 2k^2pq-k(p+q)+s-1.                              (T)

This is a genuine native-RNS necessary inequality.

Two repairs:

1. The claim that (T) dominates the ordinary-degree bound is correct, but not
   solely because `2pq<=(p+q)^2`.  The exact difference of the two right
   sides is

       k^2(p^2+q^2)-k(p+q) >= 0

   for positive integers `k,p,q`.

2. The exact deficit

       (kp)(kq)-sum_i A_iB_i=sum_(i!=j) A_iB_j

   is strictly positive from positivity of both bidegrees only when there are
   at least **two** factors.  For a single factor it is zero.  Any later use of
   a strict cross-factor improvement must retain this condition.

Axis-degree-zero irreducible factors are not silently excluded.

## 4. Strategic consequence

The review changes the live B0 frontier.

The aggregate-contact target

    D<=mu-2

is refuted in the generic-centred frame by the independently reconstructed
degree floor.  Further componentwise coefficient cancellation is therefore
not a terminal strategy by itself.

The live universal closer is the same-source adjunction sign isolated in
B0/42--43:

    R_fin
      = sum_p (ord_p eta_i-ord_p H_i).

A theorem forcing

    ord_p eta_i <= ord_p H_i

at every finite missing point, or an aggregate effective-divisor inequality
with the same consequence, gives `R_fin<=0`.  This contradicts the reviewed
nonbirational lower bound, now sharpened to

    R_fin >= (s-1)(mu-1) > 0.

The genus and toric inequalities should be retained as auxiliary capacity
constraints and potential tools for proving that sign; they do not themselves
make B0 green.

No JC2 closure is claimed by this review.
