# Exact Magnus / direct-JC2 dictionary audit

Author derivation and source-scope check, 10 September 2026; independent review pending. Primary source: Kyungyong Lee and Li Li, *On the two-dimensional Jacobian conjecture: Magnus' formula revisited, IV*, arXiv:2408.01279v1, https://arxiv.org/html/2408.01279v1 ; downloaded PDF and inspected text at /tmp/lee-li.txt. Local target: /Users/ert/proj/jc2/research/coefficient-jc2-20260910/core-reductions.md. Definitions and theorem below are source descriptions; the operator identities and obstruction analysis are independently derived here. Integrated as a candidate adapter, not a proof of JC2.

## 1. Primary definitions and exact theorem scope

The parameter set is a,b,m,n positive integers, a divides m and n, gcd(a,b)=1, 2<=a<b. R_(m,n) means augmented Newton polygon exactly Rect_(m,n), with northeast monomial coefficient 1. Its barred version means support contained in the rectangle and the northeast coefficient nonzero. Set N'=Rect_(m/a,n/a), N''=N'+((a-1)m/a,(a-1)n/a).

Lemma 4.12 constructs unique pre-generator H in R_(m/a,n/a) such that supp(P-H^a) avoids N''. Definition 4.13 calls ζ=P-H^a the inner polynomial. Factor H=β(W), with W principal, northeast-normalized, β monic Tschirnhausen of degree δ. Definition 5.2 defines innermost Z=ζ−Σ_(j=0)^((a−1)δ−1)e_j W^j by successively removing diagonal monomials x^(jm/(aδ))y^(jn/(aδ)).

Under P∈R_(m,n), Q∈R_(bm/a,bn/a), [P,Q] constant, m<=n, Theorem 5.8 says Z=0 or Z lies in barred R_(m',n'), with lattice corner (m',n') in

 R={ (s,t): 0<=t<(a−1)n/a, κ(s−c)+c<=t<=(n/m)s },
 c=a/(a+b), κ=(n−c)/(m−c).

Corollary 5.10 gives the same for ζ. Thus the **corner** lies in R; all support lies in Rect_(m',n'). Whole-support containment in R is not the theorem. Vanishing Z is Conjecture D, not Theorem 5.8.

## 2. Exact independent algebraic connection

Use bracket [f,g]=f_x g_y−f_y g_x and Hamiltonian operator H_f=[f,·]. Suppose [P,Q]=c0≠0 and degree max(P,Q)<=D. Define commuting target derivative operators

 D_1=−c0^(−1) H_Q,  D_2=c0^(−1) H_P.

They satisfy D_i(P,Q)_j=δ_ij. For formal inverse around source z and arbitrary constant target direction v=(v1,v2), formal differentiation gives

 [t^k] (P,Q)^(−1)((P,Q)(z)+tv)_i = ((v1D_1+v2D_2)^k X_i)(z)/k!.

Proof: derivative of the inverse along the target line is the vector field v1D_1+v2D_2 evaluated along its source lift. Repeat the chain rule k times; formal inverse uniqueness identifies this lift. The commuting derivations also produce all multivariate coefficients by polarization.

For identity-normalized pair at zero, v=e2 and the JC2 representative is exactly

 r_D = −(H_P^(D+1)y)(0)/(D+1)!.

The minus sign follows by comparing F(G_[D])−Y with the first omitted homogeneous inverse term; identity linear part makes these negatives. If the inner construction applies to P and P=α(W)+Z, then the exact substitution is

 r_D = −[(H_(α(W))+H_Z)^(D+1)y](0)/(D+1)!
     = −[(α'(W) H_W+H_Z)^(D+1)y](0)/(D+1)!.

This is a noncommutative operator power; replacing it with a binomial expansion is invalid without checking commutators. In particular it is not a linear coefficient extraction from Z.

Rectangular coordinates normally do not have identity linear part. The identity remains exact after accounting for normalization: put A=DF(z), K_z(X)=A^(−1)(F(z+X)−F(z)), and v=Ae2=(P_y(z),Q_y(z)). Then

 r_D(K_z)=−(L_z^(D+1)y)(z)/(D+1)!,
 L_z=c0^(−1)(Q_y(z) H_P−P_y(z) H_Q).

The coefficients P_y(z), Q_y(z) in this operator are held CONSTANT under its action. Consequently inserting P=α(W)+Z gives the exact formula

 L_z=c0^(−1){Q_y(z)[α'(W)H_W+H_Z]−P_y(z)H_Q}.

This is an actual coefficient/inner-remainder dictionary, with every normalization factor specified. It supplies no sign, support, or vanishing conclusion on its own.

There is also an exact single-equation connection carrying all mixed Jacobian layers:

 [Z,Q]+α'(W)[W,Q]=c0,
 [ζ,Q]+aH^(a−1)[H,Q]=c0.

## 3. The first obstruction to a proposed vanishing equivalence

Under the nonzero-Jacobian hypotheses, neither Z nor ζ can vanish.

Proof for Z: Z=0 implies P=α(W), with α=β^a+Σe_j z^j and deg α=aδ>=2. Therefore c0=[P,Q]=α'(W)[W,Q]. W is nonconstant and α' has positive degree, so α'(W) is a nonunit in C[x,y], contradicting the product being a nonzero constant. For ζ=0 use α(z)=z^a and W=H. This argument is also precisely the mechanism of Lee–Li Lemma 4.8 and Lemmas 5.4–5.5.

Hence an inner-vanishing theorem on a nonzero-Jacobian candidate would EXCLUDE that candidate. It would not prove that an extant candidate has a polynomial inverse by identifying its residual with Z. This is logically compatible with Lee–Li's program: their hypotheses also admit constant Jacobian zero, and their conjectural conclusion eliminates the nonzero-Jacobian stratum.

A single pointwise scalar r_D=0 is only one inverse-jet equation. The local project proves that its FULL translated/conjugated orbit generates the residual ideal. One must not replace that universal/orbit condition by its value in a single frame. In particular no deduction Z=0 from one scalar value has been established here.

The strongest exact set-theoretic bridge available from these inputs is:

 If every rectangular constant-Jacobian pair with the above nondividing degree ratio has Z=0, then no such pair has nonzero Jacobian. Lee–Li Proposition 3.7 plus Proposition 2.4 then give JC2. By the plane automorphism inverse-degree bound, every normalized degree<=D Keller pair has inverse degree<=D, hence every r_D vanishes on complex Keller points. Hilbert's Nullstellensatz then gives r_D^N∈I_D for some N; rational faithful flatness gives membership over Q as required by the project.

This is a conditional implication from Lee–Li Conjecture D to the project's certificate premise, not an established all-degree certificate. It passes through all degrees and arbitrary polynomial source automorphisms in the rectangular reduction. No bounded-degree coefficient substitution or explicit cofactor compiler follows from it. The existence of a principal-generator factorization also changes with coefficient strata; it has not been constructed as one global polynomial operation on the unreduced universal coefficient ring.

## 4. Magnus truncation versus inverse truncation

Lee–Li Theorem 10.3, for direction w=(u,v), d=w-deg P>0 and e=w-deg Q, expresses Q_(e−μ) using constants times coefficients of fractional powers of P_d+P_(d−1)t+..., for 0<=μ<=d+e−u−v−1. These are source weighted expansions at the leading form, in a ring admitting roots and inverses of that leading form. The inverse representative is an ordinary inverse Taylor coefficient at a finite nonsingular source point. The exact operator formula above relates it to the same polynomial P; it does not identify either truncation index or coefficient with a Magnus coefficient. This is the first additional calculation any coefficient-level transport proposal must supply.

The subsequent Newton/Wronskian follow-through is in newton-wronskian-descent.md.

## 5. A stronger exact warning about one scalar (independent proof)

For EVERY identity-normalized complex polynomial map of degree<=D, D>=2, an invertible complex linear conjugation can make the single scalar r_D zero. No Keller hypothesis is needed.

Proof. Let E=E_(D+1) be the homogeneous degree D+1 first residual vector. Under conjugation by T it transforms to T^−1 E(TY). If some v has E(v) not parallel to v, choose T with first column E(v), second column v. Then T^−1 E(v)=e1, so its second component, the transformed r_D, is zero. Otherwise E(v) is parallel to v identically. The polynomial identity xE_2−yE_1=0 and coprimality of x,y give E=h(x,y)(x,y), with h homogeneous of degree D. If h=0 any T works. Otherwise a positive-degree binary homogeneous polynomial over C has a nonzero projective zero v; choose any invertible T with second column v. Then E(v)=0 and again r_D is zero.

This proves the distinction between a pointwise representative and its orbit is essential. If a hypothetical rectangular Keller counterexample existed, a normalized conjugate could have r_D=0 while its original rectangular inner Z remained nonzero by Section 3. Thus a coordinate-insensitive assertion that one representative vanishing forces the original inner polynomial to vanish would itself exclude all possible counterexamples; it cannot be taken as a formal change-of-variables identity. The project's universal vanishing of r_D on all coefficient points is much stronger than choosing one such frame.
