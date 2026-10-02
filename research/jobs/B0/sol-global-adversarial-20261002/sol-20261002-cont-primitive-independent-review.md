# Independent review of actual-source primitive invariant field

Verdict: PASS exact source claim ker(E:C(x,y)->C(x,y))=C(I), actual I primitive, relative algebraic closure, and geometrically integral generic fibre. No genus-zero, completeness, marked-conductor sign, or inverse conclusion follows.

Frozen author: research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-continuation-primitive-audit.md SHA256 33f4d9d1d191951ab983b7fc34c76a342ee26a217c5fe8a255f8be01b0c6ebaf. Base 1c31b4fefc97e258b4545d3ac71fca91ccdaab61; full git diff --binary HEAD SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Author lists its untracked historical inputs; the review below uses only exact Keller source hypotheses, not those preceding controls.

## Independent reconstruction by weighted scaling

Take actual P,Q with J(P,Q)=kappa nonzero and a retained preimage of a chosen centred target point. Locally u=P,v=Q are convergent coordinates. For coprime positive integers r,s, E=r u partial_u+s v partial_v and I=v^r/u^s.

Let f=g/h be an invariant meromorphic germ with nonzero convergent numerator and denominator. Write g_m,h_n for their lowest nonzero weighted-homogeneous pieces, with weights m,n. They are finite polynomials, since both weights are positive. Along the scaling map (u,v)->(lambda^r u,lambda^s v), the invariant f remains constant. For generic fixed small u,v with g_m h_n nonzero, take lambda toward zero:

    f(u,v)=lambda^(m-n)*(g_m(u,v)+O(lambda))/(h_n(u,v)+O(lambda)).

A nonzero finite constant forces m=n, and then f=g_m/h_m on an open set, hence as a meromorphic germ. The ratio is a rational weighted invariant. Differences between exponents of any same-weight monomials are integer multiples of (s,-r), so the ratio lies in C(v^r/u^s). Conversely this entire field is invariant. This proves the same local theorem without the author's holomorphic-cofactor normalization.

A rational function in C(x,y) defines a meromorphic germ even if its denominator vanishes at the retained point. An invariant rational function therefore agrees locally with a rational function of I, and the identity theorem makes this a global field equality. Thus the full invariant field is C(I), not a larger meromorphic completion or an assumed connected-fibre field.

If alpha in C(x,y) is algebraic over C(I), differentiation of its separable minimal polynomial gives E(alpha)=0. Hence alpha is in C(I). This proves relative algebraic closure directly. Characteristic zero supplies separability; the regular finitely generated extension criterion then makes the geometric generic fibre integral. No special-fibre connectedness is inferred.

If I=phi(J), differentiation forces J invariant. Hence J=psi(I) and phi composed with psi is identity. Rational-map degrees force both maps degree one. Original I=0 and I=infinity markings correspond to J=phi^-1(0) and J=phi^-1(infinity); a Moebius replacement need not fix them. The author preserves exactly these markings and does not assume them fixed.

## Independent falsifiers of omitted hypotheses

For weights (2,4), v/u^2 is invariant but not rational in v^2/u^4: coprimality is necessary. For weights (1,-1), exp(uv) is an invariant holomorphic germ but is not rational in uv: positivity is necessary. The expression exp(v^r/u^s) is excluded from convergent meromorphic germs by its essential singularity. These checks validate the carrier boundaries rather than merely mirror the proof.

The theorem closes the primitive/connected-geometric-generic adapter only for the exact actual centred Keller pencil. It leaves special members, infinity data, and the B0 marked allocation untouched. Root alone owns promotion.
