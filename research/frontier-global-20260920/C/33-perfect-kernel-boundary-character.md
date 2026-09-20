# Central averaging does not isolate boundary homology for the perfect control

20 September 2026. AUTHOR-PROOF / EXACT-COMPUTATION, UNREVIEWED.
Astra discovery, not a review or promotion. Base HEAD/origin-main after
fetch: `ba0966ab84b0fc42e31fd8a99fdba022b14afd6d`.
C/32 SHA-256:
`51de3da5d28a0a12b90900f010b1d6fe1be984b4e744995a121fe8f6b200d446`.

## Exact obstruction and its scope

Use C/29's F=F(x,z), D=x^-1 z^-1 xz, and central automorphism
T=(alpha beta)^3. Let L_* be C/32's intersection of the kernels of
all epimorphisms F -> A5. Compactify the finite punctured-torus cover
corresponding to L_* by filling its boundary circles, and call it S_*.
Then

    dim_Q H1(S_*;Q)^T >= 4.

Consequently averaging over the finite cyclic action of T on H1(L_*;Q)
does NOT have image contained in the boundary submodule. This is an exact
countercontrol to extending C/29 by central averaging alone. It does not
show that a B3-invariant boundary character cannot extend by another
argument, and does not determine H_*/N_half or refute rational positivity.

The proof uses just one 60-element A5 quotient, never constructs F/L_*,
and performs no subgroup-degree or prime scan.

## Small quotient and central action

Take the epimorphism e:F -> A5 given by

    e(x)=(12345), e(z)=(123).

These generate A5, as in C/32. Write K=ker(e). Free-word substitution gives

    T(x)=x^-1 z^-1 x^-1 z x,  T(z)=x^-1 z^-1 x,
    T(D)=D,                 T^2=Inn(D).

In A5, e(T(w))=h e(w) h^-1, where h=(253), verified on x,z.
Thus K is T-invariant. The element d=e(D)=h^2 has order three.
The cover of the rose corresponding to K has 60 vertices and 120 edges.
It is the spine of a connected compact oriented surface with 20 boundary
circles: each boundary circle runs around D three times. Filling them
gives a closed surface S of genus 21, since

    chi(S)=60-120+20=-40.

On H1(K;Q), T^6=Inn(D^3) acts trivially because D^3 belongs to K.
The same holds on H1(S;Q). The equivariant boundary sequence is

    0 -> P -> H1(K;Q) -> H1(S;Q) -> 0,
    P = Q[A5/<d>] / Q(sum of all cosets).

The table below is an exact cellular calculation, reproduced by the
standalone Python code at the end. It retains the complete closed-surface
quotient rather than assuming it is negative under the center.

| power j | trace on H1(K;Q) | trace on P | trace on H1(S;Q) |
|---:|---:|---:|---:|
| 0 | 61 | 19 | 42 |
| 1 | 1 | 1 | 0 |
| 2 | 1 | 1 | 0 |
| 3 | 1 | 19 | -18 |
| 4 | 1 | 1 | 0 |
| 5 | 1 | 1 | 0 |

The average closed-surface trace is (42-18)/6=4. Since T^6=1, averaging
is an idempotent with image the invariant subspace, proving its dimension
is exactly four for S.

For the specification-to-code map: vertices are elements q in A5; a
positive edge (q,t) goes from q to q e(t). A based automorphism M sends
this edge to the path M(t) starting at e(M(q)). Its diagonal edge
coefficient is counted with sign, reversing the tail for negative edges.
The graph trace identity is tr(H1)=tr(C1)-tr(C0)+1, since H0 is trivial
of dimension one. Boundary circles are right cosets q<d>; their trace
is their fixed-coset count minus one. Subtracting gives the final column.

## Transfer to the characteristic perfect kernel

Since L_* is contained in K, the covering map between the punctured
surfaces extends after compactification to a positive-degree map
S_* -> S, possibly branched over the filled punctures. It commutes with
T on homology: all maps are induced by the same free-group automorphism,
which fixes D. The resulting homomorphism H1(S_*;Q) -> H1(S;Q) is
surjective. One proof is that pullback on H1 cohomology is injective:
the nondegenerate intersection pairing multiplies by the positive degree.
Dualizing gives the asserted surjection.

If m is the order of D in F/L_*, then T^(2m)=Inn(D^m) acts trivially
on H1(L_*;Q) and on H1(S_*;Q). Also 3 divides m. Thus all these
surjections are modules for a common finite cyclic group. Over Q,
averaging a preimage proves surjectivity on invariant subspaces.
It follows that H1(S_*;Q)^T surjects onto the four-dimensional space
H1(S;Q)^T. Applying the same argument to the boundary exact sequence
for S_* proves that the central average on H1(L_*;Q) has nonzero image
in H1(S_*;Q). This proves the claimed failure of the boundary projection.

The exact remaining problem is whether some nonzero B3-invariant functional
on the boundary submodule extends to H1(L_*;Q), annihilating all contained
half-twists. The central argument no longer provides that extension:
its quotient invariant space is demonstrably nonzero. No claim is made
that nonvanishing of this quotient itself obstructs every extension.

## Reproduction of the finite trace certificate

This Python 3 code uses only integer permutation and free-word operations.
It was executed during discovery and returned the table above and 4.
Independent review of both this implementation and its interpretation is
still required. No repository gate or general homology test is claimed.

```python
from collections import deque
from fractions import Fraction
I = tuple(range(5))
def mul(p,q): return tuple(p[q[i]] for i in range(5))
def inv(p): return tuple(p.index(i) for i in range(5))
def wi(w): return [-t for t in w[::-1]]
def red(w):
    r=[]
    for t in w:
        if r and r[-1]==-t: r.pop()
        else: r.append(t)
    return r
x=(1,2,3,4,0); z=(1,2,0,3,4)
gens={1:x,2:z,-1:inv(x),-2:inv(z)}
def ev(w):
    p=I
    for t in w: p=mul(p,gens[t])
    return p
D=[-1,-2,1,2]; d=ev(D)
assert mul(mul(d,d),d)==I and d!=I
words={I:[]}; queue=deque([I])
while queue:
    u=queue.popleft()
    for t in (1,2,-1,-2):
        v=mul(u,gens[t])
        if v not in words:
            words[v]=words[u]+[t]; queue.append(v)
assert len(words)==60
T={1:[-1,-2,-1,2,1],2:[-1,-2,1]}
def sub(w,M):
    return red([s for t in w for s in
                (M[t] if t>0 else wi(M[-t]))])
h=(0,4,1,3,2)
assert mul(h,h)==d
assert all(ev(T[t])==mul(mul(h,gens[t]),inv(h)) for t in (1,2))
faces=[]; faceof={}
for p in words:
    if p in faceof: continue
    face={p,mul(p,d),mul(mul(p,d),d)}
    index=len(faces); faces.append(face)
    for v in face: faceof[v]=index
assert len(faces)==20
traces=[]
for j in range(6):
    k=j//2
    M={t:red(D*k+(T[t] if j%2 else [t])+wi(D)*k)
       for t in (1,2)}
    vertex={p:ev(sub(w,M)) for p,w in words.items()}
    tr0=sum(vertex[p]==p for p in words); tr1=0
    for p in words:
        for t in (1,2):
            v=vertex[p]
            for s in M[t]:
                nv=mul(v,gens[s]); tail=v if s>0 else nv
                if abs(s)==t and tail==p: tr1+=1 if s>0 else -1
                v=nv
    trH=tr1-tr0+1
    fixed=sum(faceof[vertex[next(iter(f))]]==i
              for i,f in enumerate(faces))
    trP=fixed-1
    traces.append(trH-trP)
    print(j,trH,trP,trH-trP)
print(Fraction(sum(traces),6))
```
