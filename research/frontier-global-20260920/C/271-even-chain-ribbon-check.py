"""Exact bounded A-even ribbon regression; the all-size proof is in the packet.

Independent representations: signed flags/midpoint insertions versus symbolic
triangular words/Nielsen substitutions. No finite permutation enumeration.
"""
def red(w):
    out=[]
    for x in w:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)
def inv(w): return tuple(-x for x in reversed(w))
def mul(*ws): return red(x for w in ws for x in w)
def subst(w,images):
    return mul(*(images[x-1] if x>0 else inv(images[-x-1]) for x in w))
def eps(i): return -1 if (i//2)%2==0 else 1

def ribbon(m):
    ends={1:(1,1),2*m-2:(m-1,m-1)}
    core={1:(1,),m:(2*m-2,)}
    for i in range(2,m):
        ends[2*i-2]=(i-1,i); ends[2*i-1]=(i,i-1)
        core[i]=(2*i-2,2*i-1)
    labels={1:1,2*m-2:m,**{2*i-1:i for i in range(2,m)}}
    owner={i:(i-1)%2 for i in core}
    edge_owner={e:i for i,es in core.items() for e in es}
    at={j:((j,j+1) if j%2 else (j+1,j)) for j in range(1,m)}
    def end(e,initial=False):
        a,b=ends[abs(e)]
        if e<0:a,b=b,a
        return a if initial else b
    def word(es):
        return red(labels[abs(e)]*(1 if e>0 else -1)
                   for e in es if abs(e) in labels)
    def cycle(v,x,sgn=1):
        es=core[v] if sgn==1 else inv(core[v])
        j=next(j for j,e in enumerate(es) if end(e,True)==x)
        return es[j:]+es[:j]
    rotations=[]
    for x,(a,b) in at.items():
        ao=next(e for e in core[a] if end(e,True)==x)
        ai=next(e for e in core[a] if end(e)==x)
        bo=next(e for e in core[b] if end(e,True)==x)
        bi=next(e for e in core[b] if end(e)==x)
        rotations.append((ao,bo,-ai,-bi))
    sig={r[j]:r[(j+1)%4] for r in rotations for j in range(4)}
    boundary=[];cur=1
    while cur not in boundary:
        boundary.append(cur);cur=sig[-cur]
    assert cur==1 and len(boundary)==4*m-4
    qs=[];opposite=[]
    for i in range(1,m+1):
        j=i-1; edge=boundary[j]
        assert edge_owner[abs(edge)]==i
        sign=-1 if edge>0 else 1
        assert sign==eps(i)
        start=end(edge,True);tail=word(boundary[:j]);es=cycle(i,start,sign)
        qs.append(mul(tail,word(es),inv(tail)))
        other=1-owner[i];insert=[]
        w=at[start][other];ts=-sign if other==0 else sign
        insert.extend(cycle(w,start,ts))
        for k,e in enumerate(es):
            insert.append(e)
            if k==len(es)-1:continue
            x=end(e);w=at[x][other];ts=-sign if other==0 else sign
            insert.extend(cycle(w,x,ts))
        opposite.append(mul(tail,word(insert),inv(tail)))
    return qs,opposite,word(boundary)

def check(m):
    q_flags,opp_flags,boundary_raw=ribbon(m)
    q_formula=[];raw_in_q=[];tail=()
    for i in range(1,m+1):
        q_formula.append(mul(tail,(eps(i)*i,),inv(tail)))
        converted_tail=subst(tail,raw_in_q)
        raw_in_q.append(mul(inv(converted_tail),(eps(i)*i,),converted_tail))
        if i==1:tail=(1,)
        elif eps(i)==1:tail=mul(tail,(-i,))
    assert q_flags==q_formula
    ident=[(i,) for i in range(1,m+1)]
    assert [subst(w,raw_in_q) for w in q_flags]==ident
    assert [subst(w,q_flags) for w in raw_in_q]==ident
    opposite=[]
    for i in range(1,m+1):
        opposite.append(mul((i-1,) if i>1 else (), (i,),
                            (-(i+1),) if i<m else ()))
    assert [subst(w,raw_in_q) for w in opp_flags]==opposite
    S=[(i,) if i%2 else opposite[i-1] for i in range(1,m+1)]
    T=[opposite[i-1] if i%2 else (i,) for i in range(1,m+1)]
    inverses=[]
    for colour in (1,0):
        images=[]
        for i in range(1,m+1):
            images.append((i,) if i%2==colour else
                          mul((-(i-1),) if i>1 else (), (i,),
                              (i+1,) if i<m else ()))
        inverses.append(images)
    for first,second in ((S,inverses[0]),(T,inverses[1])):
        assert [subst(w,first) for w in second]==ident
        assert [subst(w,second) for w in first]==ident
    delta=subst(boundary_raw,raw_in_q)
    assert subst(delta,S)==delta and subst(delta,T)==delta
    assert opposite[0]==(1,-2) and opposite[-1]==(m-1,m)
    assert opposite[0]!=(1,2)                # Wrong leaf sign.
    assert [subst(w,S) for w in S]!=ident    # Wrong transport inverse.
    if m>=4:
        bad=list(S);bad[1]=(2,-3)           # Dropped left insertion.
        assert subst(opp_flags[1],raw_in_q)!=bad[1]

if __name__=='__main__':
    for m in range(2,66,2):check(m)
    print('PASS m=2,4,...,64: one boundary; first m flags visit the chain')
    print('PASS: triangular raw basis and mutual inverse substitutions')
    print('PASS: midpoint ribbon insertions equal both Nielsen tables')
    print('PASS: inverse automorphisms; based boundary; both endpoint words')
    print('PASS: wrong leaf sign, wrong inverse, dropped insertion rejected')
    print('Scope: exact bounded regression, not the all-N geometric proof')
