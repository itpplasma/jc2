# Perfect-square spectral split in the primitive lambda=0 square core

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This note isolates the two perfect-square overlaps left after the normalized Cantor closures in the beta=5,s=12,r=10 singular branch. The point is structural: once the spectral remainder is a square, the square identity factors and the degree-four polynomial Q splits canonically into the plus/minus congruence factors. This replaces an undifferentiated singular overlap by three finite split types.

## 1. Setup

Keep the primitive lambda=0 square core over K=C(z):

    N^2 = H Q + R,
    [N,Q]-2[H,R] = (8/3)J != 0,

with

    beta=5, g=20, s=12, deg Q=4, deg R=10.

Assume now

    R=S^2,

where, after multiplying S by a nonzero complex scalar if necessary, one of the two overlap shapes is

    S=t^5,

or

    S=t^5-tau,   tau in C*.

The sign of S is irrelevant and may be exchanged at the end.

## 2. Q is coprime to S in both overlap families

### 2.1 The zero-root square S=t^5

The same t=0 bracket argument used in the zero-root normalization applies when the coefficient c5 vanishes. If Q(z,0)=0 then t divides Q. Since R(0)=0, the identity N^2=HQ+R forces t|N. Moreover R_t is divisible by t^9, hence [H,R](z,0)=0. Therefore [N,Q](z,0)=0, contradicting the nonzero scalar bracket.

Thus

    Q(z,0) != 0,

so gcd(Q,t)=1 and hence gcd(Q,S)=1.

### 2.2 The translated square S=t^5-tau

The roots of S are five distinct nonzero complex numbers and form one orbit under the actual source-root action

    (z,t) -> (zeta z,zeta^alpha t),
    zeta^5=1, gcd(alpha,5)=1.

The polynomial Q is invariant under this combined action. If a constant linear factor t-r, with r^5=tau, divided Q in K[t], then applying the source action would force all five orbit factors t-zeta^(k alpha) r to divide Q. That is impossible because deg Q=4.

Hence gcd(Q,S)=1 also in the translated perfect-square family.

## 3. Canonical plus/minus factorization of Q

Since

    (N-S)(N+S)=H Q

and gcd(Q,S)=1, no irreducible factor of Q can divide both N-S and N+S: such a factor would divide 2S. Therefore every irreducible factor of Q belongs uniquely to one of the two signs.

Define monic coprime factors Q_- and Q_+ by assigning to Q_- exactly the prime-power factors of Q which divide N-S, and to Q_+ exactly those which divide N+S. After absorbing the leading coefficient of Q into either factor,

    Q=Q_- Q_+,
    gcd(Q_-,Q_+)=1,
    Q_- | N-S,
    Q_+ | N+S.

Thus there are A,B in K[t] with

    N-S=A Q_-,
    N+S=B Q_+.

Multiplying these equations and using (N-S)(N+S)=HQ gives

    H=A B.

Subtracting gives the exact determinant relation

    B Q_+ - A Q_- = 2S.                      (PS)

Conversely, any polynomial data A,B,Q_-,Q_+ satisfying Q=Q_-Q_+ and (PS), with

    N=(A Q_- + B Q_+)/2,
    H=A B,

satisfy N^2-HQ=S^2 identically. Thus this is an equivalence, not merely a necessary condition.

## 4. Degree allocation

Put

    e=deg Q_-.

Since deg Q=4,

    e in {0,1,2,3,4}.

Both N-S and N+S have degree 12 because deg N=12>deg S=5. Therefore

    deg A = 12-e,
    deg B = 12-(4-e)=8+e.

Their sum is 20, consistent with H=AB and deg H=20.

Exchanging S with -S exchanges the two signs and sends e to 4-e. Hence, up to this involution, only

    e=0,1,2

need be studied.

The decomposition is canonical, so the source-root action preserves Q_- and Q_+ separately (with their monic covariance factors); there is no hidden permutation ambiguity between the plus and minus factors.

## 5. Matrix form

The entire perfect-square square identity is therefore equivalent to the degree-five determinant equation

    det [[Q_-, Q_+], [B, A]] = A Q_- - B Q_+ = -2S,

with first-row total degree four and second-row degrees 8+e and 12-e.

This is the right finite object for the remaining overlap. In particular, the perfect-square branch is not another hyperelliptic Picard problem: after the discriminant splits, it becomes a polynomial 2x2 factorization problem with only three split degrees.

## 6. Frontier consequence

The beta=5,s=12,r=10 zero-root normalized e=0 and e=1 Cantor classes are already closed by exact characteristic-zero gcd certificates. The remaining degree-ten branch is now reduced to:

1. S=t^5, split degree e=0,1,2;
2. S=t^5-tau with tau!=0, split degree e=0,1,2.

For e=0 one has Q_-=1 after normalization, so Q divides N+S or N-S. Writing the corresponding polynomial quotient T gives the especially simple exact parametrization

    N = T Q +/- S,
    H = T^2 Q +/- 2 T S.

This is the cheapest next discriminator. If its high-row/source-character equations are inconsistent, move to e=1; if they survive, the surviving exact family gives the next mechanism test.

## 7. Non-claims

This note does not close any of the six split systems, prove lower-degree descent, or resolve unrestricted JC2. It is a structural reduction which must be followed by the scalar bracket and source-character equations. No smooth-Picard argument is applied to the reducible spectral curve.
