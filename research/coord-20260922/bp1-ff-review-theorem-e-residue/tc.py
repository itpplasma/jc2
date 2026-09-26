# Own Todd-Coxeter (HLT with coincidences) for index of a subgroup H in <X|R>.
# Words: lists of nonzero ints. Used to certify [G:<x_1>] = 1, i.e. G cyclic, independent of GAP Tietze.
def todd_coxeter(ngens, rels, hgens, maxcos=200000):
    cols = 2*ngens
    def col(a): return 2*(a-1) if a>0 else 2*(-a-1)+1
    def icol(c): return c^1
    table=[[None]*cols]; parent=[0]
    def find(c):
        while parent[c]!=c:
            parent[c]=parent[parent[c]]; c=parent[c]
        return c
    def new():
        table.append([None]*cols); parent.append(len(parent)); return len(table)-1
    queue=[]
    def coinc(a,b):
        q=[(a,b)]
        while q:
            a,b=q.pop(); a=find(a); b=find(b)
            if a==b: continue
            if a>b: a,b=b,a
            parent[b]=a
            for c in range(cols):
                t=table[b][c]
                if t is None: continue
                ic=icol(c)
                if table[t][ic]==b: table[t][ic]=None
                t=find(t)
                ta=table[a][c]
                if ta is None:
                    table[a][c]=t
                    if table[t][ic] is None: table[t][ic]=a
                else:
                    q.append((find(ta),t))
                    if table[t][ic] is None: table[t][ic]=a
    def scan_fill(c, w):
        # HLT: scan word from coset c, defining new cosets as needed
        f=c; i=0; b=c; j=len(w)-1
        while True:
            while i<=j and table[find(f)][col(w[i])] is not None:
                f=find(table[find(f)][col(w[i])]); i+=1
            if i>j:
                if find(f)!=find(c): coinc(f,c)
                return
            while j>=i and table[find(b)][col(-w[j])] is not None:
                b=find(table[find(b)][col(-w[j])]); j-=1
            if j<i:
                coinc(f,b); return
            if i==j:
                f=find(f); b=find(b)
                table[f][col(w[i])]=b; table[b][col(-w[i])]=f
                return
            if len(table)>maxcos: raise RuntimeError("coset limit")
            n=new(); f=find(f)
            table[f][col(w[i])]=n; table[n][col(-w[i])]=f
    for h in hgens: scan_fill(0,h)
    c=0
    while c<len(table):
        if find(c)==c:
            for r in rels:
                if find(c)!=c: break
                scan_fill(c,r)
            if find(c)==c:
                for g in range(cols):
                    if find(c)!=c: break
                    if table[c][g] is None:
                        n=new(); table[c][g]=n; table[n][icol(g)]=c
        c+=1
    return sum(1 for k in range(len(table)) if find(k)==k)
if __name__=='__main__':
    # self-tests: S3 = <a,b|a^2,b^2,(ab)^3>, index of <a> = 3; Z^2 index of <x> infinite -> skip; trefoil/<x1>?
    print(todd_coxeter(2,[[1,1],[2,2],[1,2,1,2,1,2]],[[1]]))       # 3
    print(todd_coxeter(2,[[1,1],[2,2],[1,2,1,2,1,2]],[[]]))        # 6
    print(todd_coxeter(2,[[1,2,-1,-2]],[[1],[2]]))                 # 1
    # <x,y| x y x = y x y, x=y ... > : braid rel + x y^-1 -> cyclic index 1
    print(todd_coxeter(2,[[1,2,1,-2,-1,-2],[1,-2]],[[1]]))         # 1
    print(todd_coxeter(3,[[1,1,1],[2,2],[3,3,3,3],[1,2,3]],[[]]))  # (2,3,4) triangle? not; skip check
