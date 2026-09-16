# The same slice trap in C[x,y], and why individual punctures do not yield a uniform cap

Status: AUTHOR-PROOF of the explicit original-plane calculation. The P1/P2 residue statements below are consumed at their exact stated scopes, not promoted to a degree-one theorem.

## 1. An ORIGINAL polynomial family of arbitrarily accurate slices

In C[x,y] put

    P=y+x*y^2, Z=1+2*x*y, D=J(P,-).

Direct native calculation gives

    Z^2=1+4*x*P, D(x)=-Z, D(Z)=-2*P.              (P1)

For EVERY integer N>=1 define actual polynomials

    B_N=sum_(j=1)^N (-1)^(j+1) binom(2j,j) P^(j-1)x^j,
    Q_N=-(Z/2)B_N.

Then

    J(P,Q_N)-1=(-1)^(N+1)(2N+1)binom(2N,N)P^N x^N. (P2)

Proof: apply (P1) term by term. Adjacent coefficients cancel by the central-binomial identity; only the displayed last term remains. This is also the fixed-base recurrence of X1 with t replaced by the ACTUAL polynomial P; the direct native Jacobian checker is independent of that identification.

Thus D has a polynomial slice modulo EVERY P^N in the literal source ring, including the entire nonreduced thickening, but no individual Q_N is an exact mate. The completed coefficients are compatible and give a formal slice. Finite jets, even on both components and at arbitrarily large orders, do not force a polynomial slice.

## 2. Exact nonexistence and separate component values

The original field is C(P,y), since x=(P-y)/y^2. On this field D=y^2 partial_y at fixed P, so its invariant field is C(P). Also C(P) intersect C[x,y]=C[P], by coprime numerator/denominator and Bezout in C[P]. Hence

    ker(D:C[x,y]->C[x,y])=C[P].

If D(Q)=1 for a polynomial Q, (P1) would imply

    D(Z+2P Q)=0, hence Z+2P Q=h(P) for h in C[P].   (P3)

The fibre P=0 has TWO disjoint affine components:

    y=0, on which Z=+1;
    1+xy=0, on which Z=-1.

Equation (P3) requires both h(0)=1 and h(0)=-1, impossible. No trace or sum of component values is used. This is a complete all-mate-degree contradiction in the original polynomial ring, and is a specialization of the broader theorem in note 05.

The second component is isomorphic to C*, not A1; no theorem about two A1 fibres is being transferred to it. Also D is NOT locally nilpotent: D^j(y)=j! y^(j+1). Thus this instance of the obstruction does not rely on the LND classification of B_n.

The common algebra behind (P3) and the fixed-q proof is explicit: if ker D=C[p], D(H)=a(p), and a(c)=0, a hypothetical slice s would make H-a(p)s an invariant. It would force H to have the same constant value on every component of p=c. For B_n use H=w, a=q^n; for this native example use H=Z, a=-2P. This observation is used only where those elements and component values have actually been constructed. There is no proof that every hypothetical Keller nonautomorphism supplies such an H.

## 3. Relation to the quadratic theorem's individual poles

In note 05, once the discriminant has degree one, the only rational odd primitive is

    v=-kappa/[2a_1(p-p_0)].

The two branches Z=+sqrt(gamma), Z=-sqrt(gamma) give opposite nonzero pole numerators. A single invariant u(p) cannot cancel both. This is a restricted GLOBAL polynomial-image obstruction: either branch separately admits a choice of u, but the choices disagree. It is not a claim that each higher Laurent coefficient gives a separate local de Rham class.

In particular it is distinct from the generic-P finite-Q punctures used by P2. The two branches above belong to a SPECIAL P-fibre. They are not silently identified with the set T on the generic P-normalization.

## 4. What the actual generic-P puncture calculus permits

Pins: R14-P2 note 02 at f6176582959f98af00eb45a2a3be2e765b3fa282; R15-P1 notes 02-03 at b91484183ef88ad999f395a528b1a02dda18b2c6.

At each individual missing place v, write q=q_v+s^e. The local cokernel of differentiation on unrestricted principal parts is residue-only. Every higher differential principal part is exact locally. Separate places with equal q_v remain separate summands; e=1 is not discarded.

P1's complete moment operators are

    M_l(f)=Res_v((q-q_v)^l f dq),
    M_l(D_Q f)=-l M_(l-1)(f),
    M_l(D_P f)=D_p M_l(f)+l(D_p q_v)M_(l-1)(f),
    M_l(Qf)=q_v M_l(f)+M_(l+1)(f).                 (P4)

The M_(l+1) term is essential. Dropping it would incorrectly treat the ordinary residue image as a module under multiplication by q_v.

For a genuine polynomial-source simple-pole representative with M_0(f)=g(p)!=0, the ACTUAL polynomials D_Q^r f satisfy

    M_r(D_Q^r f)=(-1)^r r! g(p),
    M_l(D_Q^r f)=0 for l>r.                        (P5)

Hence individual separation does not create a stable finite pole cap; the exact native derivation produces arbitrarily deep jets at that SAME place. This also holds for e=1. The zero stratum D_p q_v=0 does not kill (P5).

P1 further identifies the individual residue image with the derivative saturation Gamma^p of C[z_v] over p=p_v(z_v), and proves q_v(z_v) polynomial. If d_v=deg p_v>1, its finite-lattice growth is

    dim_C(Gamma^p_r/C[z_v])=r(d_v-1).

This supplies an exact unbounded mechanism, not a finite-generation theorem. These derivative iterates are arbitrary original polynomials, not automatically elements of a prepared-mate subspace with fixed caps and opposite-endpoint marks. A contradiction must constrain that latter image; it cannot forbid all of (P5).

## 5. Consequence for the synthesis

The examples identify a common mechanism in BOTH requested actual rings, and note 05 extends it unboundedly to the full affine-r sector. They do not make the general native endpoint problem disappear. No special-fibre separator H, invariant transition, or injective terminal range covering arbitrary prepared pairs has been constructed. The generic residue field C(z_v), local uniformizers, and an auxiliary angular field also remain distinct from the original C(x,y).

check_u1.py verifies (P1)-(P2) by native differentiation at N=1..8, alongside the unbounded symbolic proof. Its current total is 419 assertions; the separate quadratic checker contributes 649. No finite calibration is described as a general counterexample search or as formal verification of JC2.
