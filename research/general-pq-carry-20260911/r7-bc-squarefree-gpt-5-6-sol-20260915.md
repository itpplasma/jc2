# R7-3: squarefree trace obstructions and many-point controls

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOFS, UNREVIEWED.**

**Terminal status: OPEN.** This note does not exclude the full squarefree / many-point `bc != 0` sector and does not prove B16 or `(Res_j)`. It proves uniform lemmas showing why the natural derivative-trace and Mason–Stothers shortcuts do not close the remaining sector.

```text
TERMINAL CLAIM: every complete normalized solution with d>=3 has b=0,
  at both leading roots and in both m=mu3 strata.
LANE: bc!=0; D=A for m!=0, D=A/y for m=0.
FIRST GAP: force a nonzero complete residual on the squarefree / many-
  low-multiplicity-root locus.
CHECKER: check_r7_bc_squarefree_sol.py; exact SymPy, no Groebner/CAS.
```

## 1. Setup and slope budget

Let `q` be monic of degree `d>=3`, `deg A=2d`, with `q(0)=m`, `q'(0)=0`, `A(0)=-m^2/4`, `A'(0)=b`, `[y^2]A=c`. Put

    L=3q^2-3mq+2by,
    V=3q^4/8-3mq^3/4+3byq^2/2+mc y^2q+2bc y^3,
    M=4yA'-6A+L,       E=V-AM.                            (1)

The source jets give `y^4|E`. If `lambda=lc(A)`, the leading row is

    F_d(lambda)=(6-8d)lambda^2-3lambda+3/8=0,             (2)

so `deg E<=4d-1`; both roots are retained.

Assume `bc!=0`, set `D=A` for `m!=0`, `D=A/y` for `m=0`, and suppose `D` is squarefree and `D|V`. At a root `alpha` of `D`, the genuine slope equation

    V'(alpha)=A'(alpha)(4 alpha A'(alpha)+L(alpha))        (3)

is exactly `E'(alpha)=0`.

**Lemma 1.** If (3) holds at `r` distinct roots of `D`, then on (2), `E=0` already for

    m!=0: r>=deg(D)-4;          m=0: r>=deg(D)-2.          (4)

Without (2), one extra root suffices. Proof: if `C` is the product of the selected simple roots, then `y^4DC|E`; at (4) its degree is at least `4d`, exceeding `deg E`. This is a verification theorem, not an exclusion.

## 2. Correct derivative cofactor

Use the reviewed R3 parametrization

    G(t)=2m-4bt-(8mc/3)t^2-(16bc/3)t^3,
    f=tG,       H=q(f)-G.

If squarefree `a=a_*` satisfies `H=aK` and `D(f)=aJ`, then in `C[t]/(a)`

    H'=a'K=q'(f)f'-G',       D'(f)f'=a'J.                 (5)

Thus `H=0 mod a` may not be differentiated into `H'=0 mod a`; the cofactor survives. No division by `f'` is made.

Define

    S=3G^2H'-8A'(f)(4fA'(f)+3G^2-3mG+2bf).               (6)

Direct ambient differentiation of `V`, followed by `(y,q)=(f,G)`, gives

    S=8E'(f) mod a.                                       (7)

Since `a` is squarefree, the full trace family `Tr(t^kS)=0`, `0<=k<deg a`, is equivalent to `S=0 mod a`; a single trace is not. Example: in `C[t]/(t^2-1)`, nonzero `t` has trace zero.

## 3. Natural scalar trace is automatic

Set

    m!=0: P=V, U=A, W=M, n=4d, N=2d;
    m=0 : P=V/y^3, U=A/y, W=M/y^2, n=4d-3, N=2d-1.       (8)

On (2), `lc(P)=3/8` and `lc(U)lc(W)=lambda((8d-6)lambda+3)=3/8`. If `P` is squarefree, define in `C[y]/(P)`

    Pi=U'W/P', Xi=UW'/P', delta=1-Pi-Xi.                  (9)

**Theorem 2.** On (2), regardless of `E=0` or `D|V`,

    Tr(Pi)=N, Tr(Xi)=n-N, Tr(delta)=0.                    (10)

Proof: for squarefree `P` of degree `n` and leading coefficient `p_n`, Lagrange interpolation gives

    sum R(alpha)/P'(alpha)=[y^(n-1)]R/p_n,

for `deg R<=n-1`. Apply to `U'W` and `UW'`. Thus the unweighted derivative trace is the leading equation in disguise.

## 4. All-degree zero-prefix squarefree control

For every `d>=3` and either root `lambda` of (2), take

    m=0, b=c=1, q=y^d, A=lambda y^(2d)+y^2+y,
    N=2d-1,
    U=A/y=lambda y^N+y+1,
    P=V/y^3=3y^(2N-1)/8+3y^(N-1)/2+2.                    (11)

These satisfy the source jets and leading equation. Both `U` and `P` are squarefree. Expanding the independent square equation gives

    E=-K_d y^(2d+2)-J_d y^(2d+1)-2y^4,                   (12)
    K_d=(8d-4)lambda+3, J_d=(8d-6)lambda+3/2,

so this is explicitly not a solution.

**Theorem 3.** For `delta` from (9),

    Tr(y^k delta)=0, 0<=k<=2d-3,
    Tr(y^(2d-2)delta)=-(8/3)(2d-1)K_d != 0.               (13)

Proof: `delta=(E/y^3)'/P'`; `deg P=4d-3` and `(E/y^3)'` has degree `2d-2`. The residue formula above gives (13). Moreover

    F_d(-3/(8d-4))=3(d^2-d+1)/(2(2d-1)^2)!=0,

so `K_d` is nonzero at both leading roots. A repeated root of `U` would force `lambda=-(N-1)^(N-1)/N^N`, incompatible with either leading root; a repeated root of `P` forces a positive real root satisfying a negative odd-power equation. Hence squarefreeness is uniform.

This control is intentionally off `D|V` and off the full high-row locus; it only disproves a fixed-prefix trace shortcut.

## 5. Full derivative traces are a triangular row change

Assume the Route-A high rows, so

    E=sum_{ell=4}^{2d} E_ell y^ell.                        (14)

Put `s=0` for `m!=0`, `s=3` for `m=0`, so `P-UW=E/y^s`, and expand

    1/P=(8/3)y^(-(4d-s)) sum_{r>=0}h_r y^-r, h_0=1.       (15)

**Theorem 4.** On the squarefree-`P` locus, for `4<=j<=2d`,

    T_j:=Tr(y^(4d-j)delta)
       =(8/3) sum_{ell=j}^{2d}(ell-s)E_ell h_(ell-j).      (16)

Also `Tr(y^kdelta)=0` automatically for `0<=k<2d`. The matrix in (16) is triangular with diagonal `(8/3)(j-s)`, hence

    (T_4,...,T_(2d))=(E_4,...,E_(2d))                     (17)

as ideals in this same coefficient-ring presentation. Proof: use `Tr(R/P')=[y^-1]R/P` with `R=y^(4d-j)(E/y^s)'` and (15). Defining `T_j` by the polynomial right side extends (17) across discriminant zero.

This does not identify this `E`-row scheme with the controller's exact `C_d` scheme off the zero locus. It does show that this derivative-trace family cannot strengthen the residual rows it merely repackages.

## 6. Étale-factor and Mason controls

For `m=0`, set `b=c=1`, `q=y^d`. Then

    G=-4t(1+4t^2/3), f=tG,
    H=q(f)-G=GK,
    K=t^dG^(d-1)-1.                                      (18)

`K` has degree `4d-3`, avoids `tG`, and is squarefree for every `d`: a hypothetical multiple root forces `t^2=-(2d-1)/((4d-3)(4/3))`, so `t` is purely imaginary while the remaining factor is positive real; `K+1=0` is then impossible. On roots of `K`, `f` is injective because equal `f` values imply equal nonzero `G=q(f)` and hence equal `t=f/G`. Selecting any `2d-1` roots constructs squarefree `a_*` and `D_0` with

    a_*|H, a_*|D_0(f), gcd(a_*,tG)=1,
    C[t]/(a_*) ~= C[y]/(D_0), D_0|V.                      (19)

Scaling `A=lambda yD_0` realizes either leading root, but the prescribed `A` source jets and slopes are not imposed.

For `m!=0`, take `m=b=c=1`,

    q_p(y)=y^d+p y^2+1,
    G=2-4t-(8/3)t^2-(16/3)t^3,
    f=tG,
    H_p=f^d+p f^2+1-G.                                    (20)

On `f!=0`, roots satisfy `p=R(t)=-(f^d+1-G)/f^2`. `R` is nonconstant for every `d>=3`, hence has finitely many critical values; away from them `H_p` is squarefree. The same injectivity argument yields `2d` selected roots and the analogue of (19), with either leading root after scaling `A=lambda D_0`. Again the missing `A` source jets and slopes are load-bearing.

For the `m=0` three-term identity

    X-K-1=0, X=t^dG^(d-1),                                (21)

`rad X` has degree `3` and `K` is squarefree of degree `4d-3`, so

    max(deg X,deg K)=4d-3 < deg rad(XK)=4d.               (22)

Mason–Stothers is satisfied. Generically in the `m!=0` pencil, `q_p(f)`, `G`, `H_p` can all be chosen squarefree and pairwise coprime; their radical degree is `8d+3` while the maximum degree is `4d`. Thus squarefreeness alone gives no Mason contradiction.

## 7. Status

Both leading roots and both `m` strata are retained in every theorem where claimed; no division by `m,b,c,f'` occurs. Nonsquarefree `P` is not discarded from the terminal problem. Known `b=c=0` solutions and hostile bracket controls are unaffected.

**FIRST GAP remains:** none of the results forces a slope equation or residual row to fail on every complete source/degree/factor locus. The squarefree/many-point `bc!=0` sector is OPEN. The actionable conclusion is negative but exact: do not spend another lane on unweighted traces or a fixed prefix of this derivative-trace family; on the high-row locus the complete family is already the residual system in triangular coordinates. A successful trace or Mason argument must use an additional invariant forced by the full source and slope equations.

No heavy CAS job is required for these results.
