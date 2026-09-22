import json, itertools

def mono_str(c,i,j):
    parts=[]
    s = str(c) if c>=0 else "("+str(c)+")"
    parts.append(s)
    if i: parts.append("x^%d"%i if i>1 else "x")
    if j: parts.append("w^%d"%j if j>1 else "w")
    return "*".join(parts)

def poly_str(terms):
    s = "+".join(mono_str(c,i,j) for c,i,j in terms if c!=0)
    return s if s else "0"

def eval_at_x0(terms):
    d={}
    for c,i,j in terms:
        if i==0 and c!=0:
            d[j]=d.get(j,0)+c
    return d

def combine(dA,dB,sign):
    keys=set(dA)|set(dB)
    return {k: dA.get(k,0)+sign*dB.get(k,0) for k in keys}

def degree_of(d):
    nz=[k for k,v in d.items() if v!=0]
    return max(nz) if nz else -1

# Force B(0,w) nonzero: always include a pure-w term in B, plus a genuine x-mixing term.
A_shapes = [
    [(1,0,2),(1,1,1)],
    [(1,0,3),(1,1,1)],
    [(1,0,2),(1,2,1)],
    [(1,0,3),(2,1,0)],
    [(1,0,2),(1,1,2)],
    [(2,0,2),(1,1,1),(1,2,0)],
]
B_shapes = [
    [(1,0,2),(1,1,1)],       # w^2+xw
    [(1,0,3),(1,1,1)],       # w^3+xw
    [(1,0,2),(1,1,2)],       # w^2+xw^2
    [(1,0,2),(2,2,1)],       # w^2+2x^2w
    [(1,0,3),(1,2,1)],       # w^3+x^2w
    [(2,0,2),(1,1,1),(1,1,2)],
]

candidates=[]
for A in A_shapes:
    for B in B_shapes:
        dA0=eval_at_x0(A); dB0=eval_at_x0(B)
        dplus=degree_of(combine(dA0,dB0,1)); dminus=degree_of(combine(dA0,dB0,-1))
        Bnonconst = any((i>0 or j>0) and c!=0 for c,i,j in B)
        B0nonzero = len(dB0)>0
        if Bnonconst and B0nonzero and dplus>=2 and dminus>=2:
            candidates.append({"A":A,"B":B,"dplus":dplus,"dminus":dminus})

print(len(candidates))
json.dump(candidates, open("/tmp/claude-1000/-home-ert-proj-jc2/7b93ecd1-ebe1-4b21-bff3-3e8ae54780d7/scratchpad/fmix/candidates2.json","w"))

lines=["ring r=0,(x,z,w),dp;",
       "poly S=z^2-1-4*x^2*w;",
       "poly Sx=diff(S,x); poly Sz=diff(S,z); poly Sw=diff(S,w);"]
for idx,c in enumerate(candidates):
    Astr=poly_str(c["A"]); Bstr=poly_str(c["B"])
    lines.append(f'poly A={Astr}; poly B={Bstr};')
    lines.append('poly Fx=diff(A,x)+z*diff(B,x); poly Fz=B; poly Fw=diff(A,w)+z*diff(B,w);')
    lines.append('poly M1=Sx*Fz-Sz*Fx; poly M2=Sx*Fw-Sw*Fx; poly M3=Sz*Fw-Sw*Fz;')
    lines.append('ideal I=S,M1,M2,M3; ideal G=std(I);')
    lines.append(f'if(G[1]==1){{ print("SURVIVOR {idx}"); }} else {{ print("REJECT {idx}"); }}')
lines.append("exit;")
open("/tmp/claude-1000/-home-ert-proj-jc2/7b93ecd1-ebe1-4b21-bff3-3e8ae54780d7/scratchpad/fmix/run2.sing","w").write("\n".join(lines))
