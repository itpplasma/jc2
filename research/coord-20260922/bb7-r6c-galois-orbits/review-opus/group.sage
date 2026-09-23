# Reviewer oracle step 3: own Hurwitz action on the free group F_4, ZvK relators x_i = beta(x_i),
# GAP Todd-Coxeter index of <x_1> and abelian invariants; all 8 convention variants.
import pickle,sys
xb,words,mult=pickle.load(open(sys.argv[1],'rb')); d=4
def red(w):
    o=[]
    for g in w:
        if o and o[-1]==-g: o.pop()
        else: o.append(g)
    return o
def inv(w): return [-g for g in reversed(w)]
def gen_act(s,variant):
    # automorphism of F_d for Artin generator s (|s|=i, 1-based), as images of generators
    i=abs(s); im={j:[j] for j in range(1,d+1)}
    A = (variant==0)
    pos = (s>0)
    if A==pos: im[i]=[i,i+1,-i]; im[i+1]=[i]
    else:      im[i]=[i+1]; im[i+1]=[-(i+1),i,i+1]
    return im
def apply(im,w):
    o=[]
    for g in w: o+= im[g] if g>0 else inv(im[-g])
    return red(o)
def act(word,x,variant,rev,flip):
    ws = list(reversed(word)) if rev else word
    if flip: ws=[(d-abs(s))*(1 if s>0 else -1) for s in ws]
    for s in ws: x=apply(gen_act(s,variant),x)
    return x
Fr=libgap.FreeGroup(d); g=Fr.GeneratorsOfGroup()
def toG(w):
    e=Fr.One()
    for s in w: e=e*(g[s-1] if s>0 else g[-s-1]**-1)
    return e
for variant in (0,1):
  for rev in (False,True):
    for flip in (False,True):
      rels=[]
      for w in words:
        for i in range(1,d+1):
          r=red(act(w,[i],variant,rev,flip)+[-i])
          if r: rels.append(toG(r))
      G=Fr/rels; gens=G.GeneratorsOfGroup()
      ab=G.AbelianInvariants()
      try: idx=G.Index(G.Subgroup([gens[0]]))
      except Exception as e: idx='enumeration overflow (index not 1)'
      nq=len(G.GQuotients(libgap.SymmetricGroup(3)))
      print("variant",variant,"rev",rev,"flip",flip," nrels",len(rels)," maxlen",max(r.Length() for r in rels)," [G:<x1>]",idx," ab",ab," #epi->S3",nq)
