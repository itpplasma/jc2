# Generic secants force conductor away from the actual denominator zeros

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Result: genuine
narrowing for the noninjective case; no source exclusion is claimed.

Keep one hypothetical polynomial Keller pair
`P,Q in S=C[x,y]`, `J(P,Q)=kappa in C*`, its target ring
`R=C[P,Q]`, source field `L=Frac(S)`, and the actual normalization
`R subset A subset S` with `X=Spec(S)` open in `Y=Spec(A)`. Retain the
complete boundary `Y\X=union_i M_i`, with the actual distinct primes
`p_i=I(M_i)`. Assume the admitted boundary is nonempty and fix the reviewed
finite list `b=intersection_i p_i=(g_1,...,g_m)` and its actual common
denominator `D_b in A subset S`. No endpoint is moved to a cover field, and
no missing prime is selected or omitted.

Let

```text
E = {(a,b) in X x X : P(a)=P(b), Q(a)=Q(b), a != b}
sigma:E -> G_aff(1,2),   (a,b) |-> the source line through a,b.
```

If `E` is nonempty, `sigma` is dominant. Indeed, `E` is smooth of pure
dimension two because `F x F` is etale and `E` is its inverse image of the
target diagonal with the source diagonal removed. For a fixed affine source
line `ell`, restrict the actual pair to `(p(t),q(t))`. Its derivative never
vanishes, since `DF` is invertible. The finite map `ell -> Gamma=F(ell)` lifts
to a finite unramified map from `A^1` to the smooth normalization of `Gamma`.
It is finite etale. Compactly supported Euler characteristic gives
`1=degree*chi_c(Gamma_tilde)`, hence its degree is one. Collisions on `ell`
can therefore occur only at singular points of `Gamma`, a finite set, so
every fiber of `sigma` is finite. Since source and line variety both have
dimension two, `sigma` is dominant; by constructibility its image contains
a nonempty open subset. This uses the full pair and counts a coincident
image only as a singular point, not as extra ramification.

Now let `C=V_X(D_b)_red` and form the actual endpoint incidence
`E_C={(a,b) in C x X : F(a)=F(b), a!=b}`. Etaleness makes `F` quasi-finite,
so `dim(E_C)<=1`; its image under the joining-line map has closure of
dimension at most one in `G_aff(1,2)`. A line in the open subset of
`sigma(E)` outside this closure has at least one collision `(a,b)` and
neither endpoint belongs to `C`. The endpoint statement is symmetric:
if either endpoint were in `C`, ordering it first would put the joining line
in the excluded image. The actual line lies in `X` and, as a source line,
is closed in `Y`; thus it meets none of the actual missing primes `M_i`.

The line restriction is its own normalization, as above. Consequently the
collision at `F(a)=F(b)` gives at least two distinct branches of the reduced
image curve. The extended conductor on `ell` has positive order at the
parameters of those branches. In the exact factorization
`phi(P,Q)=s H(s,t)` for this line `ell=(s=0)`, its conductor ideal is
`(H(0,t))`; hence `deg_t H(0,t)>=2`. But `D_b|ell` is nonzero at both
collision endpoints. The prior generic-separation argument strengthens
this to coprimality of the full divisors:

```text
gcd(D_b|ell, H(0,t)) = 1,
deg(D_b|ell)=deg(D_b)>0,
deg(H(0,t))=2*delta_aff(Gamma)>=2.                 (1)
```

Thus in the noninjective case a generic source line can have both a positive
common-denominator zero divisor and positive conductor length, but their
supports are disjoint. The full conductor is forced to live away from the
zeros of the actual denominator on this line. This is a same-source
length-and-support constraint; it rules out paying for the denominator
zeros by conductor or line ramification. It does not give an upper bound on
`deg H`, and does not imply the denominator cancels globally.

The unchanged full polynomial pair `(P,Q)` has exact nonzero Jacobian, and
the complete endpoint equations are
`P(a)=P(b), Q(a)=Q(b), a!=b`. Boundary membership is checked against every
actual `p_i`: the selected line is contained in `X` and disjoint from every
`M_i`; the collision endpoints are additionally outside `V_X(D_b)`. No
chart admission, surrogate curve, or source-to-cover adapter is used.

**Limit and next falsifier.** The proof is conditional on `E` being
nonempty. In that case it proves generic secant incidence, so a
dimension-drop proof of an outside line cannot work. It does not decide
whether the constructible secant image omits exceptional lines, nor whether
`E` is empty (the injective case). A future argument connecting the two
disjoint divisors in (1) must use a new full-pair relation, rather than a
ramification or conductor charge at the zeros of `D_b`.

**Evidence status:** proof-level synthesis of the fixed-divisor separation
and finite-fiber secant arguments in the sibling results
`astra-xhigh-20260926T013522Z/result.md` and
`luna-unrestricted-secant-dominance-20260926/result.md`. No independent
review is attached to this synthesis; it is not a promotion. No computational
verifier is required for the geometric proof, and none was run.
