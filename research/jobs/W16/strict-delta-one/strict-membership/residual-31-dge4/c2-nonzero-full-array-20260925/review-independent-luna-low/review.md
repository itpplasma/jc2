# Independent audit: c2-nonzero full-array checkpoint

**Disposition: PASS WITH SCOPE.** The frozen packet is internally correct at the claimed finite-row and support-cut scope. It does not construct a full compatible pair or prove a general incompatibility.

## Freeze and provenance

The packet freeze resolves base `bb3bd1a3ab9a2deb78917c37715110999ae7828f`; the current checkout at review was `117ed60745402fe6964669866bd2287c9da192d9`, matching `head_at_freeze`. All seven cited inputs reproduce their recorded SHA-256 values from the resolved base. The candidate `result.md`, `check_example.py`, and `candidate.patch` match all three candidate hashes. The recorded base advance is accurately described: cited sources were unchanged from the requested base. The working tree contains unrelated concurrent edits; this review writes only its own adjacent review directory.

## Reconstructed algebra

Write `r=b_0^h-a_0^k` and `r'=h b_0^(h-1)b_0'-k a_0^(k-1)a_0'`. At row `n`, let `R_n=g_n-ell_n`; the two equations are

`R_n=h b_0^(h-1)b_n-k a_0^(k-1)a_n`,

`tau_n=n(a_0'b_n-a_n b_0')`.

Multiplying and eliminating gives exactly

`r'a_n=a_0'R_n-(h/n)b_0^(h-1)tau_n`,

`r'b_n=b_0'R_n-(k/n)a_0^(k-1)tau_n`.

This identity needs no division by `a_0`, `b_0`, or `r'`; the quotients are necessary consequences when `r' != 0`. For `n=1`, `ell_1=j_1=0`, `tau_1=kappa`; for `n=2`, `ell_2` is the displayed binomial expression and `tau_2=-j_2`. A common nonconstant factor of `a_0'` and `b_0'` would divide `a_0'b_1-a_1b_0'=kappa`, proving the stated derivative coprimality.

For the exact example `d=4,h=2,k=3`, `p=8,q=12,L=1,w=6,D=18`. With `chi=s+s^3t`, `rho=s^6(s-1)^2`, the displayed `P,Q` expand as elements of `C[t,chi]` plus the pure top terms. Each pure top coefficient has degree `2p=16` or `2q=24`; its sole nonzero top-row membership term is polynomial in `u`. All lower terms are in the ring, hence all literal membership rows hold. Exact recomputation gives `a_0=s,a_1=0,a_2=-3s^5`, `b_0=s+1,b_1=1,b_2=-3s^5`, `r=-s^3+s^2+2s+1`, `c_2=-s-3`, and both endpoint divisibilities vanish identically. The Jacobian coefficients are `[t^0]J=1` and `[t^1]J=0`.

## Omitted coefficient and support cut

Direct exact expansion of the same displayed polynomials gives

`[t^7](Q^2-P^3)=3 s^16(21s+2)`,

which is nonzero in `C[s]`; it is the first coefficient beyond the required `w=6` support. Thus the example is not a full compatible pair. It also gives `[t^20](Q^2-P^3)=3 rho^4 s^9 != 0`, while `[t^24]=0`, so `deg_t(Q^2-P^3)=20`, as stated. The prose phrase “coefficient of `t^24` cancels” is accurate: the maximal possible degree 24 term vanishes.

For a hypothetical full pair with `deg_t W=w`, the ordinary coefficients satisfy `g_n=0` for every `n>w`. Substituting `g_(w+1)=0` into the already-derived recurrence yields the displayed `n=w+1` equations. If `w+1` is beyond `p` or `q`, the corresponding coefficient is zero by array truncation. This is a valid necessary support cut on the same arrays. The example violates that cut exactly at `n=7`; it supplies no evidence that the cut is incompatible for every candidate.

## Scope limit

The calculation verifies the finite example and the formal first support equation. It does not solve all recurrence rows, the reversed full power relation, the full Jacobian identity, and all same-array membership rows simultaneously. Accordingly, the packet's stated nonclaims and its checkpoint/narrowing status are warranted. No mathematical defect found within that scope.
