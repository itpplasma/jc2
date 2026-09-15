# R8-4 handoff: quadratic-cover spectral norm

Branch: `worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Proof commit: `e6d9b457a04766605e19ae1193ad8302a7090c58`.
Checker commit: `2c0c39c7ec52b1c8b92d692fba393602dd7563e5`.
Status: AUTHOR PROOF, unreviewed; terminal bc!=0 claim OPEN.

Scope: full corrected normalized m=0, bc!=0, d>=4, both leading roots.
Put D=A/y, S=q/y and H=4D'-2(D-b)/y+3S^2. The original square gives

    8DH=3yS^4+12bS^2+16bc.

On the cover z^2=1-(4c/(3b))y define

    P(z)=2b+(3b/(4c))(1-z)S(y(z))^2.

NEW global identity:

    P(z)P(-z)=(2b/c)D(y(z))H(y(z)).

Also gcd(P(z),P(-z)) is 1 or z; there is NO common nonbranch root.
If gcd(D,H)=1, the divisor splits spectrally:

    P=kappa U V,
    D(y(z))=delta U(z)U(-z),   deg U=2d-1,
    H(y(z))=eta   V(z)V(-z),   deg V=2d-2.

If D and H share a root, P has a multiple root on the corresponding
sheet (at the branch point, the multiplicity is the sum of the two
multiplicities). Hence the many-point problem is reduced to two exact
fallbacks: prohibit the degree-(2d-1) spectral half-factor U, or prohibit
the explicit discriminant/multiple-root locus of P.

Checker `check_r8_bc_quadratic_cover.py`: 10 PASS, 0 FAIL, 0.071 s in
the author replay; symbolic original-square identity, cover norm,
resultant sheet-coprimality, branch order and leading coefficient.

Consumers: Route B/global-divisor, CI/Fitting and coefficient-space lanes.
Useful next target: derive the Bethe/Stieltjes equations for selected roots
of U by differentiating D=delta U U(-z) and combining with P=kappa UV.
A nonzero global sum/resultant of those equations would close the coprime
many-simple-root sector. General m!=0 is not covered by this handoff.
