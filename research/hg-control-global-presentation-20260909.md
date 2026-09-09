# HG control: complete ideal, global submersion, and a fixed-generator obstruction

9 September 2026. Author proof with independent Sol review passed on frozen SHA-256 `8dbf987f780fdd7071a221c0a6f269441a1e31445206bbdf70780537ec1a5dc9`.
Input: jc2 `cb1936156b86f7411b3cf90ab8678901fbfc459e`, read with clean worktree;
empty patch SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The HG statement is A2 of `research/bigger-picture-screen-20260909/SURVIVORS.md`.
No terminal HG conclusion or JC2 claim is made.

## Exact full relation and its ideal

Use Darboux coordinates

    q=x-u, r=(x+u)/2, p=(y+v)/2, s=y-v.

Then `dx wedge dy-du wedge dv=dq wedge dp+dr wedge ds`.
The diagonal is `q=s=0`. The complete off-diagonal graph of
`sigma(x,y)=(-x,-y+x^-2)` is `r=0, q²p=2`; here q is automatically invertible.
Put

    k=q²p-2, h=qk, g=ks+qr.

The full relation ideal is exactly

    (h,g)=(q,s) intersection (r,k).

Indeed q and k are comaximal, with `1=(qp/2)q-k/2`.
Modulo h=qk, the polynomial ring splits into the q=0 and k=0 factors.
On the first, g=-2s; on the second, g=qr with q invertible. Hence the
quotient ring is exactly

    C[r,p] times C[q,q^-1,s].

Thus no additional zero-scheme component is suppressed. The identity, swap,
and composition maps remain those of the established full relation.

## This presentation is a global submersion

The two partial derivatives `h_q=3q²p-2` and `h_p=q³` never vanish together.
The (r,s)-gradient of g is (q,k), also nowhere zero, whereas h has zero
(r,s)-gradient. Therefore dh,dg are independent at every point of A4.

An explicit unit certificate for the Jacobian-minor ideal is available.
Write M_ij for the ordered (i,j) minor of the rows dh,dg. Put

    alpha=-1/2-3q²p/4, beta=9qp²/4.

Then `alpha*h_q+beta*h_p=1`, and

    alpha*((qp/2) M_qr-M_qs/2)
      +beta*((qp/2) M_pr-M_ps/2)=1.

No completeness or topological obstruction to a two-generator global
submersion presentation exists for this control: the displayed pair supplies it.

## Its bracket, and an all-degree obstruction with h fixed

For the standard Darboux bracket,

    {h,g}=q²(ks-qr)=2qs h-q²g,

which is not zero as a polynomial. Thus this pair does not refute HG.

The full polynomial Poisson centralizer of h is

    Ker({h,-}:C[q,p,r,s]->C[q,p,r,s])=C[h,r,s].

Proof: in the rational function field C(q,p)=C(q,h), one has
`p=(h+2q)/q³` and `{h,-}=-q³ partial_q`, with h held fixed. Its kernel is
C(h). If a rational function a(h) is polynomial in q,p, evaluating q=1
shows that a(p-2) is polynomial; hence a lies in C[h]. Expanding in the
independent monomials of r,s proves the displayed centralizer equality.

Consequently no replacement g' of ANY degree can both commute with h and
give the full relation as `(h,g')`. Write g'=G(h,r,s). Vanishing on the
off-diagonal component forces `G(0,0,s)=0` identically. But then every point
of the plane `q=r=0` satisfies h=g'=0, including all its points with s nonzero,
which do not belong to the relation. This is an exact all-degree obstruction
to retaining h as one of the two generators; it is not an obstruction to
arbitrary new pairs of generators.

## Remaining obligation

An arbitrary globally Poisson-commuting pair generating the same full ideal,
with a unit Jacobian-minor ideal, has neither been constructed nor excluded.
The result removes complete-intersection/global-submersion concerns and rules
out the natural fixed-h repair without a degree cutoff. HG remains OPEN.
All identities and the centralizer proof above are elementary author arguments;
no external theorem or bounded CAS search is a premise.
