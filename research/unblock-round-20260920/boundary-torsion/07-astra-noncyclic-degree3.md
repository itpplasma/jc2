# A noncyclic trigonal braid class with cyclic peripheral image

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
Author: Astra. Worktree base: `283b22ac347189899c7dbaac37fbdf410abacfbd`.
Fetched remote: `32cb3009a869b86af01a1ec0fd653856800df551`; the boundary-torsion
inputs are unchanged between these commits. No CAS or independent review is
claimed.
The noncyclic control in note 04 has an explicit marked complement group:
it is infinite cyclic. This excludes that complete nonproper divisor in every
Keller covering degree, even though its actual braid generators do not commute.
Projection degree three and covering degree mu are different integers below.
The calculation does not reduce arbitrary noncyclic trigonal curves to this one.
## 1. The curve and one common braid marking

Fix the actual target curve
    D: f(u,v)=v^3-3u^2*v-u^4-u^2=0,
    u=t^3, v=t^4+t^2.
Its normalization is A1, with inverse t=u(v+1)/(u^2+v) on a dense open set.
It has a cusp at (0,0), nodes at (1,-1), (-1,-1), and one place at infinity.
The discriminant in v is -27*u^4*(u^2-1)^2, so the complete finite exceptional
set of the monic projection is {0,1,-1}. These algebraic facts are already
checked in note 05; the marking and peripheral calculation here are new.
Use the auxiliary nodal cubic
    C: v^3-3s*v-s^2-s=0,
    s=z^3, v=z^2+z,
and the literal base change s=u^2. For 0<s<1 put r=s^(1/3). Its three roots are
    v_j=r^2*zeta^(2j)+r*zeta^j,  j=0,1,2,
    zeta=exp(2*pi*i/3).
The roots v_1,v_2 are the upper/lower left vertices of an isosceles triangle;
v_0 is its right vertex. The left pair collides at s=1. Along the real interval
from s=0 to s=1 no other collision or winding changes this marking.
Take a half-twist A between the left vertices and a half-twist B from the
lower-left to the right vertex, with positive Artin convention ABA=BAB.
A positive small loop around s=0 rotates the limiting root triangle once by
120 degrees. Thus its transported braid is alpha=AB. A positive loop around
s=1 is beta=A^2. The rotation takes the A arc to the B arc, agreeing with
alpha*A*alpha^(-1)=B. This supplies one marking, not separate conjugacy classes.
The index-two base covering u -> s=u^2 gives the based lassos
    b, a*b*a^(-1), a^2
over s-lassos a about 0 and b about 1. Their u-plane critical values are
1, -1, 0, respectively. Consequently the marked factorization for D is
    beta_+=A^2,  beta_-=B^2,  beta_0=(AB)^2.             (1)
These are genuinely noncyclic: conjugation by beta_0 cyclically permutes the
pairwise winding coordinates of pure three-strand braids, whereas A^2 has
one nonzero pair coordinate. Therefore beta_0 and beta_+ do not commute.

The positive large base loop has braid
    tau=A^2*B^2*(AB)^2=(beta*alpha)^2.
Since alpha*beta=(BA)^2 and BA=A^(-1)*(AB)*A,
    tau=(A*alpha)^(-1)*(AB)^4*(A*alpha).                 (2)
Thus the infinity braid is the (3,4) torus-knot braid in this marking. There
is no omitted finite critical value and no imposed projective infinity filling.

## 2. The marked van Kampen quotient

Let F3=<a_1,a_2,a_3> be the genuine meridians in that same regular vertical
fiber, ordered along the A,B chain. Use the Artin action
    A(a_1)=a_1*a_2*a_1^(-1), A(a_2)=a_1, A(a_3)=a_3,
    B(a_1)=a_1, B(a_2)=a_2*a_3*a_2^(-1), B(a_3)=a_2.
Writing phi=AB and composing automorphisms from right to left gives
    phi(a_1)=a_1*a_2*a_1^(-1),
    phi(a_2)=a_1*a_3*a_1^(-1),
    phi(a_3)=a_1.
Monic affine van Kampen gives the complete presentation
    G=F3 / << A^2(g)g^(-1), B^2(g)g^(-1),
              phi^2(g)g^(-1) : g in F3 >>.              (3)
The node relations are [a_1,a_2]=[a_2,a_3]=1. In their quotient,
    phi^2(a_3)=a_2,  phi^2(a_2)=a_1.

The cusp relations therefore give a_3=a_2=a_1. Conversely sending all three
meridians to one infinite-order generator respects every relation. Hence

    (G; a_1,a_2,a_3) = (Z; m,m,m).                     (4)

This is an isomorphism with meridians preserved. It does not assume an abstract
passport has a polynomial source. The winding map induced by f identifies G
with Z and sends m to 1.

## 3. Peripheral circles, singularities, and infinity

The smooth part D^o has normalization

    A1_t minus {0,zeta,zeta^2,-zeta,-zeta^2}.

Further deleted regular values, if needed for an actual retained source curve,
only add base loops with the same zero-winding peripheral image.

Trivialize the normal circle bundle using the globally defined function f.
A horizontal loop is pushed off with f positive real, while its meridian has
one positive turn of f. The boundary circle-bundle group is

    pi_1(P_D)=<m,lambda_0,...,lambda_4 |
                  [m,lambda_j]=1>,

with base group free of rank five. Its inclusion in G is exactly

    m |-> m,  lambda_j |-> 1;  Gamma_D=<m>=G.           (5)

Indeed each horizontal loop has f-winding zero, and (4) identifies that
winding with the entire complement group. This fixes the peripheral images
without inferring longitudes merely from permutations.

For local meridian words, put W=a_1*a_2*a_3. At the positive node the principal-f
horizontal loops have images a_2*a_1^(-1) and a_1*a_2^(-1); at the negative
node they have images a_3*a_2^(-1) and a_2*a_3^(-1), using the transported
pair in (1). Locally f is a unit times XY: a push-off XY=epsilon makes a
turn along one branch contribute minus one turn around that same branch and
plus one around the other. These words are all 1 in (3).

At the cusp, the local (3,2) torus-knot longitude can be represented as

    lambda_0=W^2*a_1^(-6).                             (6)

The regular torus parallel has word W^2 and linking number six; subtracting
six meridians gives the principal-f, zero-linking longitude. Again (3) sends
this word to 1. Changes of connecting paths conjugate these displayed words
and their meridians together, leaving the included marked group unchanged.

For ordered normalization lassos, lambda_infinity is the inverse of the product
of the five finite horizontal loops. Thus its included image is 1. Independently,
(2) gives an infinity-knot longitude W^4*m_infinity^(-12), with the transported
strand meridian m_infinity. Its image is also 1 because W |-> m^3 and
m_infinity |-> m. Reversing the boundary orientation inverts the longitude.

The projective line at infinity is NOT filled. Its meridian has image m^(-4):
the homogeneous equation of D has degree four, and f has order -4 at the
generic point of that line. Near the unique projective point at infinity,
coordinates p=u/v, q=1/v give

    q-3*p^2*q-p^4-p^2*q^2=0,

so the smooth projective D has contact four with q=0. The local two-component
relation is (r*s)^4=(s*r)^4, with r the D meridian and s the infinity-line
meridian. The inclusion r |-> m, s |-> m^(-4) respects it. No relation m^4=1
or W=1 is added. These infinity images belong to the same affine group (3).

## 4. All-degree source obstruction

**Theorem.** The curve D above, or its image under a polynomial target
automorphism, cannot be the complete nonproper divisor of a polynomial
Keller map A2_C -> A2_C of covering degree mu>1.

Proof. For that same hypothetical source, its complement cover gives a
transitive action rho:G -> S(Omega), |Omega|=mu. Equation (4) forces

    rho(m)=(0 1 ... mu-1), H=Stab(0)=<m^mu> ~= Z.

Every actual retained sheet is fixed by a target meridian, since the map is
locally an analytic isomorphism at retained points. A mu-cycle has no fixed
sheet when mu>1, so the actual retained subset R_D must be empty.

But f(P,Q) is a nonconstant polynomial: P,Q are algebraically independent.
Its zero locus has a curve component, and a Keller map contracts no curve.
That component therefore dominates D and supplies an actual retained sheet.
This contradicts R_D being empty. QED.

The source record is consequently explicit up to its impossible retention:

    G=Gamma_D=Z, H=mu*Z, rho(m) a mu-cycle,
    R_D=empty, #retained peripheral orbits=0,
    retained filling quotient H_fill=H=Z.

In particular, using the same record, source filling also contradicts pi_1(A2)=1.
The component-count identity of note 06 would give c=0 and H^ab=Z^0, whereas
H^ab=Z. Neither note 06 nor a new boundary-homology adapter is needed for the
elementary retained-sheet contradiction proved here.

## 5. An actual marked cover control

For any mu>=2, take the concrete finite normal surface

    Y_mu: w^mu=f(u,v),  X_mu=Y_mu minus {w=0}.

Eisenstein at the irreducible divisor f proves connectedness. The singular
set of Y_mu is confined to the three points over the singularities of D;
the hypersurface is normal. The restriction X_mu -> A2 minus D is finite
etale. Label its sheets by w_j=zeta_mu^j*w_0. Its action, subgroup, and every
peripheral image are precisely those in sections 3-4. The single prime
E={w=0} has generic ramification mu, residue degree one, and no retained
sheet. For mu=3 this is an explicit degree-three marked realization.

Here w is a nonconstant unit on X_mu, and pi_1(X_mu)=Z. Thus X_mu is not A2.
At target infinity the same monodromy gives rho(m_line)=rho(m)^(-4); for mu=3
it is again a three-cycle. This control includes infinity rather than deleting
its relations. It is not a polynomial-plane Keller counterexample.

## 6. Controls, scope, and the next gap

- Common-power/cyclic adapter: (1) fails its braid hypothesis, while (4)
  supplies a different marked-group adapter. There is no contradiction with CB.
- Nodal cubic: the auxiliary C has braids alpha and A^2. Their relations also
  identify all three meridians, recovering Z without importing its boundary CAS.
- Localized Jacobian-one cusp/node controls: they are not counterexamples to
  the source theorem. The known localized cubic has a cusp/trefoil complement,
  not (3), and its source filling leaves a nontrivial group. Local etaleness
  alone does not force either (1) or the polynomial retained-sheet argument.
- Automorphisms have no nonproper divisor. For a degree-one cover of this
  auxiliary complement, the one sheet can be retained and its meridian fills H.
- The cusp, both distinct nodes, and the unique infinity place are included.
  No ordinary-node approximation replaces the cusp relation phi^2=1.
- Adding another target component changes the complete complement and its
  monodromy. This note does not exclude D as one component of a larger divisor.
  Nonmonic projections, other trigonal braids, and arbitrary higher-degree
  curves remain outside its scope.

**FIRST UNSUPPORTED IMPLICATION:** an arbitrary hypothetical Keller nonproper
divisor admits a complete marked presentation forcing every transitive
degree-mu>1 action to have no retained fixed sheet on some required component.
No such universal source-to-peripheral adapter is proved here.

Finite Luna tasks: independently reconstruct alpha=AB and beta=A^2 from the
displayed root paths; verify the index-two marking and Artin quotient (3);
check the principal-f node/cusp longitudes and the infinity-line word m^(-4);
then audit the actual retained-sheet implication separately. A deliberate
mutation deleting the cusp relations leaves a noncyclic quotient of F3 and
must not be reported as Z. No new degree sweep is requested.

**Verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
