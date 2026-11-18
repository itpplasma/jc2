# Independent review of the ramified missing-curve restriction

**Pass at the stated scope.** A fresh reviewer reconstructed equations (1)–(6), the degree comparison, and the genus-two example against the frozen proof. The reviewed Git blob is 2c52bf4e06349f89e94a930ff2845fe0b2278e12. Its SHA-256 is `088e22b500fbd02853aa1cc5274b115232fff9e12bef3c50b7328df914aa2cbb`. [Reviewed proof](result.md)

| Step | Independent check |
|---|---|
| Change of source coordinates | Minimizing the sum of the two output degrees rules out each strictly decreasing shear. Affine-linear adaptation at each prime preserves that minimum and the leading binary form up to linear substitution. |
| Leading forms at an affine missing curve | For pole order $M$ and vanishing order $a<M$, set $g=\gcd(M,a)$, $p=M/g$, $q=a/g$. Regularity of both outputs forces cancellation at the same nonzero residue of $X^qY^p$. Gwoździewicz's line theorem and the constant Jacobian put the weighted leading forms within the hypotheses of the polynomial cofactor calculation. |
| Common direction and ramification | Equation (2) forces the exponent of the vanishing coordinate to exceed that of the polar coordinate. The ordinary leading form of $P$ has a unique linear factor of multiplicity greater than half its degree. This identifies the regular direction at every prime with $M>a$. Projectivity forces a pole of that coordinate. Normality, the balanced-case exclusion, and the local volume calculation give $e\ge a-M+1\ge2$ at every such pole. |
| Degree on a general target line | For a missing curve of residue degree $f_E$ whose image has degree $\delta_E$, there are $f_E\delta_E$ transverse intersections on that curve. Distinct primes sharing an image contribute separately. Equations (5) and (6) follow by counting poles on the completed inverse image of the line. The multiplicity computation at the fixed source point and the conditional sheet bound $\mu\le51$ follow. Borisov's Theorem 3.5(1) gives residue degree one at target infinity. |
| Genus-two comparison | The reviewer recovered the Jacobian $J(h,T)=-6h^3$, six simple branch points, four punctures, a degree-six map on $h=c\ne0$, and the affine orders $(M,a,e)=(1,3,6)$. The first reading requested the generic target-infinity valuation. In the revised proof an Eisenstein equation for $t^{-1}$ gives ramification index six and source pole order ten, below the Keller lower bound fourteen. |

The reviewer also checked a mixed-weight cofactor independently. For $U=XY^3$, $h=X^2Y(U-1)^3$, and $T=XY(U-1)$, the determinant $J(T,h)$ equals $h$.

The restriction excludes the distribution in which every affine missing prime has $M>a$ in a minimizing frame. The existence of a polynomial Keller pair with a prime satisfying $a>M$ remains open.
