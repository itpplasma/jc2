# Independent triangular classification review

PASS exact polynomially triangularizable scope. No general triangularization theorem, arbitrary-field classification or inverse is produced.

Frozen author input: sol-20261002-cont-positive-classification.md SHA256 10ad0e9cb4ca6fcd513059d98078adc07e2ea864fb18d1e558f9f524d620f4f6 in this directory. Base 1c31b4fefc97e258b4545d3ac71fca91ccdaab61; full tracked HEAD patch empty SHA256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855. Author records initial untracked input hashes, including its precise local literature version. This independent proof requires no literature premise.

Independently reconstruct E=f(x)partial_x+[(c-f'(x))y+g(x)]partial_y with c=r+s and all finite nonempty zeros of fixed positive coprime spectrum {r,s}, 1<r<s.

A multiple root of f produces one zero with spectrum {0,c}; hence every root is simple. A simple root with f'=c has either an excluded line of zeros if g vanishes or no zero if g does not. Every other root contributes exactly one zero, forcing f' in {r,s}. Thus ALL roots, including zero-free root lines, have f' in {r,s,c}. For degree f at least two, the residue of 1/f at infinity is zero while each finite residue 1/f' is positive real. Their sum cannot vanish. Therefore f is linear.

Shift its root to u=0. The other eigenvalue b=c-a is nonzero, since the zeros are nonempty and finite, and {a,b}={r,s}. The polynomial shift v=y+h(u), with h_k=-g_k/(ka-b), is valid because coprime positive r,s both greater than one preclude ka=b for any nonnegative integer k. It exactly removes g and conjugates E to a u partial_u+b v partial_v, proving a unique zero and complex completeness.

This proof checks the full zero set instead of imposing a hypothesis on selected roots. Polynomial automorphisms have constant nonzero Jacobian, so divergence and spectra are preserved. Consequently the theorem holds for every polynomially triangularizable field, without using rational integrability.

Independent limitation checks: if a=1,b=2, the resonant g=u^2 cannot be removed by the displayed polynomial shift, so the nonresonance hypothesis is used. A root with f'=c,g!=0 is genuinely zero-free and must remain in the residue sum. Constant-divergence plus rational-integrability does not itself exhibit a polynomial triangular coordinate; this remains the source adapter. No general all-positive multiple-node or noncomplete counterexample was found or excluded.
