# Independent review: strict Wronskian vertical content

Status: **PASS WITH EXACT SCOPE; FIRST GAP RETAINED**

Audited the frozen result at `research/jobs/W16/equality-strictness/vertical-content/result.md` (SHA-256 `afd74091d5b250016ed4de679caaa28063487585379e62751fa550d2f1914e47`) and its addition patch (SHA-256 `8aaaaab27fd6a9082f5d990c339fc810bf07817b3752bee24e80443dc6f5f1a5`). Freeze base `7c5a216578e7f41fe57226079e6d3c55d95c809a` exists and is current history's ancestor; candidate source base `d8e6952f4591741faedeaf6854de2a6246be9545` is named in freeze but is not present as a commit in this checkout. Reverse `git apply --check` of the candidate patch succeeds against the working result; ordinary apply check cannot run because the added file already exists. SHA-256 of the result, patch, and all eight frozen source inputs matches `freeze.json` (including the two explicitly working-tree state reads). The base does not contain this new result path, as expected for an addition. No author or shared-state files were edited.

## Independent algebra reconstruction

Use the packet's assumptions: fixed `P,Q in C[s,t]`, `J(P,Q)=kappa != 0`, `p=dh`, `q=dk`, `h,k>=2`, `gcd(h,k)=1`, leading coefficients `alpha*r^h`, `beta*r^k`, and strict range `w=deg_t(Q^h-lambda P^k)>=dL+2`, where `L=hk-h-k`. Set `N=p+q-1`, `D=dhk-w`, `epsilon=N-D=w-dL-1`; then `D>=1`, `epsilon>=1`. For `z=t^-1`, the exact polynomial identity is `B^h-lambda A^k=z^D G`, with `A(0)=alpha*r^h`, `B(0)=beta*r^k`, `G(0)=gamma != 0`.

For `Omega=k A_z B-h A B_z`, write `X=B^h/(lambda A^k)=1+z^D G/(lambda A^k)`. Formal logarithmic differentiation at `z=0` is valid in `C(s)[[z]]` since `A(s,0),B(s,0)` are nonzero in `C(s)`. It yields order at least `D-1` and leading coefficient
`xi_0=-D alpha gamma/(beta^(h-1) r^L)`.
The degree in `z` of Omega is at most `p+q-1=N`, and the degree-N coefficient vanishes because `kp=hq`. Thus `Omega=z^(D-1)Xi`, `deg_z Xi<=N-D=epsilon`; since Omega is an actual polynomial and the division is by a monomial in `z`, `Xi in C[s,z]`. Its constant coefficient is `xi_0`, nonzero as an element of `C(s)` and polynomial in `s`; therefore `r^L | gamma`. This uses no specialization division by a possibly vanishing value of `r`.

The leading coefficient in `J(P,W)=h*kappa*Q^(h-1)` gives `w*(alpha*r^h)'*gamma-p*alpha*r^h*gamma'=0`: the target-side coefficient at degree `p+w-1` is zero since the degree difference is `epsilon>0`. Solving this polynomial identity in `C(s)` gives `gamma^d=C r^w`; combining with the displayed `xi_0` gives `xi_0^d=C_0 r^(epsilon+1)`, with nonzero constants. These are identities of polynomials after equality in the fraction field. At any root of `r` of multiplicity `m`, `ord(xi_0)=m(epsilon+1)/d` is consequently an integer.

Let `chi` be the monic gcd of Xi's z-coefficients. Since its constant coefficient is `xi_0`, every root of chi is a root of `r`. At a root `s0`, specializing the polynomial identity `Omega=z^(D-1)Xi` gives `Omega(s0,z)=0` and hence the specialized Wronskian equation (5). This specialization is legitimate without dividing by `r(s0)`.

## Specialization cases and root audit

* If both outputs vanish identically on the fibre, both partials in the Jacobian vanish there, contradiction.
* If both are nonzero, the Wronskian equation says `(A0^k/B0^h)'=0` in `C(z)`, so it is a nonzero constant. Factor multiplicities plus `gcd(h,k)=1` give `A0=aR^h`, `B0=bR^k` (degree `R<=d`). Any nonzero root rho of R makes both polynomials and their z-derivatives vanish; exact `E(s0,rho)=kappa*rho^N` rules it out. Thus every root of R is at 0 and `R=c z^m`, `1<=m<=d` (here `s0` is a root of r). Substituting back gives both specialized t-powers exponent `h(d-m)` and `k(d-m)`: both derivatives at t=0 vanish whether `m=d` or `m<d`, contradicting J. No nonzero roots are silently discarded; exact E excludes them before monomiality is concluded.
* If precisely one output is zero, restrict the Jacobian to the fibre. For `A0=0`, `B0!=0`, this is `P_s Q_t=kappa`, so `Q0=ct+e`, `P_s=kappa/c`, `c!=0`. This gives `B0=z^(q-1)(c+ez)`, `A_s=(kappa/c)z^p`. Differentiating the full power identity in s gives `Omega_s=h*kappa*z^(N-1)` (using `kp=hq`); thus `Xi_s=h*kappa*z^epsilon`. Symmetrically if `B0=0`, `A0!=0`, then `P0=ct+e`, `Q_s=-kappa/c`, and `Xi_s=k*kappa*z^epsilon`.

For these last cases the exact content-root multiplicity conclusions check out. Since epsilon>=1, the derivative polynomial has zero constant z-coefficient; differentiating `xi_0` in s at `s0` therefore gives zero. But `xi_0^d=C_0 r^(epsilon+1)` and `xi_0(s0)=0`, so `ord_{s0}(xi_0)>=2`; hence `m(epsilon+1)>=2d`. Also Xi's coefficient at z^epsilon has nonzero first derivative, while the other coefficients have zero first derivative. This makes `s0` a simple root of the gcd chi. In the A0=0 case the identity for G is `G(s0,z)=z^(w-h)(c+ez)^h`; its nonnegative exponent follows from the polynomial identity, and gamma(s0)=0 from `gamma^d=C r^w`, so in fact `w>h`. Symmetric reasoning gives `w>k`.

Conversely, a vertical zero-output fibre makes Omega specialize identically to zero directly from its definition, hence every Xi coefficient vanishes and chi has that root. Together with the exclusions above, roots of chi are exactly the one-output-zero fibres and all are simple. Over C this proves the stated squarefree product formula, including the empty-product case. The exact-J premise also rules out simultaneous zero-output fibres.

## Scope and remaining gap

The algebra proves the content formula and the listed restrictions for a fixed pair satisfying the key-form, exact-J, and strict-degree assumptions. It does not prove the content is a unit: one-output-zero vertical fibres remain possible under these equations. No construction or exclusion of such a fibre compatible with all coefficients, convolution rows, and literal chart-membership rows is supplied. This is the precise first gap. Accordingly there is no strict-degree exclusion, chart admission, `q_chart>1` transfer, target integrality, W16 closure, or JC2 conclusion. The earlier reviewed equality case does not fill this gap.

No symbolic checker was treated as proof and no tests were run. The review is a direct coefficient and specialization reconstruction.
