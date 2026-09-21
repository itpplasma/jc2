# Ordinary graph-dual unions with arbitrary finite mutual contacts

21 September 2026. Author composition, pending fresh dependency and final
review. Sector theorem only; no unrestricted JC2 conclusion.

Let D be the reduced union of finitely many DISTINCT monic ordinary graph-
dual components of degrees n_i>=4. Their finite mutual contacts are
arbitrary: tangencies, multiple-component points, and collisions at the
components' intrinsic ordinary nodes or cusps are allowed. Then D cannot
be the complete nonproper divisor of a plane Keller map of degree mu>1.

Frozen new inputs:

1. Branch-product action/retention transport:
   `/tmp/astra-branch-product-perturbation-v2.md`, SHA256
   36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f.
2. Actual perturbation geometry:
   `/tmp/codex-mutual-contact-perturbation-geometry.md`, SHA256
   677438419c2b3fe15b64c7626b9a68e41a10ea5d1461e933d632a5ce071c06f2.
3. Reviewed C/156--159 generic marked-core construction and C/164--165
   original-source nonpositive mutual-contact correction, at research main
   c315bd8848e1fb6fb13e08163fbd46093142008e.

Suppose such an actual Keller map existed. Its actual source supplies C126's
missing-branch separation. At each contact ball the distinct branch-normal
images therefore commute. Input 1 identifies their commutator quotient with
the product of individual branch knot groups, and transports both the
permutation action and actual retained systems across a branch-preserving
perturbation whenever the marked collar/exterior diagrams are supplied.

Input 2 supplies exactly those diagrams for a small generic vertical shift
of the fixed component shapes. Infinity is resolved over T_0, which contains
the original tuple; the full finite pairs are NOT asserted isotopic through
the contact degeneration. Only exterior/collar pairs and individual branch
pairs are identified. The perturbed tuple belongs to T_fin.

Consequently there is a representation of the perturbed complement on the
same Omega, with the same full image as the original transitive action,
and glued retained local systems with the same intrinsic test sets. No
Keller map, algebraic source, or Euler value over the perturbed target is
asserted. Its genuine jointly generating marked cores from C/156--159 give
representations alpha_i:B_(n_i)->Sym(Omega). The image and retained-test
identifications are exactly input 1 section 6's three conditions.

Evaluate Euler solely on the ORIGINAL source. C/164--165 and input 1's
representation-level consumer give

    chi(X_0)=-mu*(h-1)+sum_i |T_i|+sum_p C_p,
    C_p<=0,  T_i subset Fix(alpha_i(B_(n_i))).

The alpha-images jointly generate the original transitive image; hence
no sheet belongs to every T_i. Thus sum_i |T_i|<=mu*(h-1) and chi(X_0)<=0,
contradicting X_0=C^2. For a single component use the already reviewed
C/84--85 exclusion; the new composition concerns h>=2.

No source factorization through a tuple-root quotient, marked product,
embedded core in the original special group, or source Euler descent is
used. The component shapes remain ordinary graph duals with monic graph
polynomials. Higher intrinsic singularities, non-graph-dual components,
nonprimitive/special infinity and unrestricted geometric coverage remain
outside this statement. Any failure of the new transport or geometry
inputs leaves this composition conditional.
