# Independent review: actual m=9 pencil maps on primes over Γ3

25 September 2026. **VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

## Freeze and provenance

I checked the declared base commit `286aa91d74e69f8725c4f5f8ad7f40e85d690210`,
all 11 `working_tree_inputs` in `freeze.json`, and the candidate's exact-byte
SHA-256. All input digests match. The result digest and the declared standalone
patch-payload digest both equal
`4a9b274894533a679e08755a7fe2496b4937ee4b0116fffab2f1267187e83dcc`. The
payload definition is correctly treated as the exact `result.md` bytes; it is
not a Git diff. Review is against those frozen files, irrespective of other
uncommitted workspace changes.

## Reconstructed pencil map and divisors

In the pinned common frame,
\[
H=Y^2-X(X-3/4)^2,\qquad (X,Y)=(z^2,z^3+z).
\]
Direct expansion gives
\[
H\circ\nu_3=(z^3+z)^2-z^2(z^2-3/4)^2
=\tfrac72z^4+\tfrac7{16}z^2
=\tfrac7{16}z^2(8z^2+1)=\varphi(z).
\]
Thus `H∘ν3=φ` is exact, has degree four, and as a rational function on
\(\mathbb P^1_z\) has pole divisor \(4[\infty]\). The zero divisor of \(H\)
on this normalization has degree four including the double zero at zero. The
same is true of \(H+\kappa\), since it is \(\varphi+1/16\), also degree four;
the candidate correctly retains multiplicities.

For every pinned actual prime \(B\) dominating \(\Gamma_3\), the source
correspondence audit supplies a finite normalized map
\(q_B:\widetilde B\to\widetilde\Gamma_3\) of degree \(\delta_B\). The
extension \(\bar q_B\) to smooth projective normalizations is finite of that
same degree. Since \(\nu_3\) is the normalization parametrization of
\(\Gamma_3\), lifting the composite curve map through the resolved pencil
gives the same induced pencil function:
\[
h_B=H\circ\pi\circ\nu_B=\varphi\circ\bar q_B.
\]
Consequently \(\deg h_B=4\delta_B\) and
\((h_B)_\infty=4\bar q_B^*[\infty]\), of total degree \(4\delta_B\).
The pole support and individual indices remain dependent on the actual
\(\bar q_B\), as the candidate says.

## Strict transform, section language, and source scope

The strict transform \(C_3\) is the closure of the normalized \(\Gamma_3\)
in the resolved pencil surface. Its map to the pencil base is \(\varphi\),
so it is horizontal with degree four: a 4-section, not a section. For each
actual \(B\), its normalized map factors through this same curve as
\(\overline B\to C_3\to\mathbb P^1_t\); the first map has degree
\(\delta_B\), and the composite has degree \(4\delta_B\). This correctly
distinguishes a finite parametrization of \(C_3\) from a new embedded
section. Resolving the pencil does not alter the function-field degree or
the resulting pole divisor.

The application is source-qualified: the statement concerns the actual
retained and missing height-one primes over this \(\Gamma_3\), while
preserving each prime's status, \(\epsilon_B\), signed \(s_B\), and
\(\delta_B\). No prime is grouped or discarded, and exceptional components
remain in the pre-existing full divisor sums. The exact maps are an entrance
lemma only; they do not identify pencil intersections with particular source
divisors.

## Disposition and surviving scope

**First bad bridge for an exclusion:** none in the stated claims. The invalid
step would be to apply a section-only height/intersection bound to \(B\), or
to replace its induced degree by one. The candidate explicitly repairs that
step by identifying the 4-section and the degree-\(4\delta_B\) map.

The proof is valid with the stated source scope. No pinned result gives an
upper bound or useful classification of \(\delta_B\), the pole fiber of
\(\bar q_B\), or its ramification for all actual primes. Accordingly no
height exclusion follows unless an inequality valid for a 4-section (or its
\(\delta_B\)-fold parametrization) keeps the full source and exceptional
corrections. The conditional divisor/contact and Riemann--Hurwitz ledgers
remain conditional and unchanged. No \(m=9\) exclusion or JC2 conclusion is
established.

**Surviving suffix:** for every actual \(B\mid\Gamma_3\), the normalized
finite map of degree \(\delta_B\); the restriction identity
\(h_B=\varphi\circ\bar q_B\); its degree and complete pole-divisor formula;
and the distinction between the 4-section \(C_3\) and its finite covers.

**Next source test:** constrain each actual \(\delta_B\) and the full pole
fiber/ramification of \(\bar q_B\), simultaneously over retained and
missing primes, while preserving every coefficient-times-intersection term
in the source divisor sums.
