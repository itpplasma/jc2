# The central end fibre forces every missing residue degree to be one

23 September 2026. ChatGPT connector session. **AUTHOR-PROOF; independent
review required.** Read source base `e0a0211c7253999c5506388e1dae6072dd1a9013`,
refreshed to `827092b880452a8117444864cf4b86f4e44c39db`. No authoritative
status is changed. This is a proposed closure of the coprime irreducible
residue-degree cell R4, not unrestricted JC2.

## 0. Exact statement and dependencies

Let F:X=A^2_C -> A^2_C be a polynomial Keller map. Let

    X -> Y --pi--> A^2

be its actual finite normalization, of degree mu>1. Assume the COMPLETE
reduced nonproper set C is irreducible, with a finite birational polynomial
parametrization of coprime degrees 2<=r<s. Let M_i be every actual missing
prime of Y\X, and assume the established original-source property
`M_i^nu=A^1`. Write e_i for its normal index and f_i for its degree over
`C^nu=A^1`.

**Theorem R.** Every f_i equals one. Neither smoothness of Y nor smoothness
of M_i is assumed. In particular, within this exact coprime irreducible
source contract, the R4 alternative f_i>=2 is impossible.

Inputs from the repository, all kept at their original scope:

* C/201--202 actual finite normalization/open-plane interface; C/31 local
  retention and Euler stratification; C/284--285 same-tube transport.
* The normalized boundary-line property (genus-drop Theorem A / G0).
* The coprime polynomial end is the marked T(r,s) knot; its exterior
  surjects onto the affine complement group. This is the exact outer-end
  input reconstructed in the two-prime proof, section 1, and its independent
  review, section 1. It does NOT assume any missing residue degree.

The already reviewed regular-fibre argument is not claimed as new. The
additional step is to read its action on MERIDIAN CYCLES at each missing
end, rather than only on individual sheets or a one-prime cap.

## 1. The central fibre acts trivially on every sheet

Put V=A^2\C, G=pi_1(V,b), and let rho:G->Sym(Omega) be the connected
source-cover monodromy. The base point lies in the actual normal circle
bundle P of C near its unique end. Let h be the positive regular Seifert
fibre of the marked T(r,s) exterior, based there.

The exterior inclusion is onto G. Therefore z=rho(h) is central in the
transitive group rho(G). If z has order o, every orbit of <z> on Omega has
exactly o elements: an element of rho(G) carrying one sheet to another
conjugates their z-actions identically. In particular o divides mu.

Let R be the actual RETAINED subset at the base normal circle, of size d.
Since h is in P, same-tube transport preserves R. A missing unramified
sheet is not inserted into R merely because its meridian fixes it.
Centrality shows that z also preserves every transported branch-retained
set rho(g)R. It preserves the fixed set of each local group as well.
Consequently it preserves the set counted by each actual local source
fibre cardinal n_p in C/31. Hence o divides d and each n_p.

Use a finite stratification by the smooth curve and its exceptional points;
the source Euler identity is

    1 = mu*chi(A^2\C) + d*chi(C^o) + sum_p n_p.         (1)

Every term on the right is divisible by o. Thus o=1, i.e.

    rho(h)=id_Omega.                                    (2)

This proof works with arbitrary numbers of missing primes and arbitrary
e_i,f_i. It never uses d=mu-sum e_i: before proving residue one the correct
identity is d=mu-sum e_i f_i.

For clarity, the exterior surjectivity has a direct geometric explanation.
A generic monic projection gives van Kampen generators on an affine fibre
with base modulus as large as desired. The fibre lies outside a chosen
large ball. The polynomial end collar retracts the exterior to the link
complement. Thus the outer-exterior image contains those generators. No
surjectivity from a peripheral torus alone is asserted.

## 2. Cycle transport is the residue cover at infinity

Choose a circle in C^nu=A^1 outside every finite exceptional or branch
value of the finitely many maps M_i^nu->C^nu. Its image lies in the smooth
end of C. The map

    psi_i:M_i^nu=A^1 -> C^nu=A^1

is a finite polynomial map of degree f_i. The inverse of the exterior of
this circle has a SINGLE end in M_i^nu, and its circle covering has degree
f_i. Its monodromy is consequently one f_i-cycle. This follows directly
from the leading term of a polynomial at infinity, or from the local
coordinate form t=alpha*u^(-f_i)*(1+O(u)) near u=0.

Let T be the boundary torus of a small normal tube over that circle. Let
m be its positive normal meridian, and let ell be any normal push-off of
the normalized circle traversed once. On the sheets associated to M_i,
rho(m) has exactly f_i cycles, each of length e_i. These cycles are the
points of psi_i^{-1}(t) over a point of the normalized target circle:
locally the normal cover is z->z^(e_i), one such cover for each of the
f_i points. Transport by ell permutes these cycles exactly as psi_i does.
Thus ell induces one f_i-cycle on this set of meridian cycles.

The regular Seifert fibre h projects to the normalized end circle once,
with one of the two orientations. Indeed the T(r,s) action

    (Z_1,Z_2) -> (exp(ir theta)Z_1, exp(is theta)Z_2)

parametrizes the knot once when gcd(r,s)=1. Its nearby regular fibre is
a normal push-off with the same once-around projection. Therefore in
pi_1(T)=Z^2, for some integer kappa,

    h = ell^(+1 or -1) m^kappa.                         (3)

The meridian m acts trivially on the SET of its own cycles. Equations
(2)-(3) imply that ell acts trivially on those cycles. Its action on the
M_i part is a single f_i-cycle, so

    f_i=1.                                             (4)

This holds for every missing prime separately. All the loops and cycles
belong to the same actual normalizer cover. Singularities at finite points
of Y or M_i are avoided by the end circle; no smoothness of the whole
normalizer was inserted.

## 3. Equivalent peripheral-orbit reading

The group generated by the two peripheral torus loops acts transitively
on the e_i f_i sheets of the connected torus above the unique end of M_i.
Since h acts trivially and m,h generate pi_1(T), the same orbit is a
single m-cycle, of size e_i. Hence e_i f_i=e_i, again giving f_i=1.
The coefficient of ell in (3) being a UNIT is essential. This is exactly
where a general iterated/cabled end cannot be substituted without proof.

## 4. Controls and limits

The all-r finite models in `corank_one_residue.md`, section 4, have

    U=ab,   J(U,V)=(a-b^(2r-1))^r,
    mu=2r^2,    e=r+1,    f=r.

Their single branch image has primitive T(2,2r-1) type. They are not a
counterexample to this theorem: the etale source obtained by deleting
the critical curve is A^1 x G_m, with Euler characteristic zero, not A^2.
Its end-fibre monodromy really can have order r. In fact the source action

    (a,b) -> (zeta^(-1)a,zeta*b),      zeta^r=1,

fixes BOTH polynomials U,V and is free off the deleted critical curve.
It is the one-turn lift of the target weighted fibre, and permutes the r
residue sheets. Thus the failure is exactly (1), not a missing f=1
assumption disguised in the torus calculation.

Other scope limits:
- An abstract permutation passport without the source Euler identity is
  not excluded; it can have h acting by a nontrivial residue cycle.
- Nonprimitive/special infinity may have an iterated-torus end, with no
  single central regular fibre generating the normalized end circle.
- Reducible C has a multicomponent link; this proof does not assert the
  same central, once-around fibre simultaneously for its components.
- The theorem neither makes Y smooth nor supplies a Stein cap at a singular
  point. R5 is not closed by it. No universal JC2 conclusion is claimed.

## 5. Evidence status and integration

This is an author derivation from the stated actual-source inputs. The
permutation/lattice tests in `check_multicap.py` exercise the cycle quotient,
including f>1 controls, but are not independent review of the topology.
An independent reviewer must reconstruct (1), the once-around coefficient
in (3), and the identification of meridian cycles with the normalized
boundary map. No graph or registry is promoted by this contribution.
