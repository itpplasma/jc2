import sympy as sp, pickle, time
t0=time.time()
with open('level2_leftnull.pkl','rb') as f:
    d = pickle.load(f)
leftnull, R2, p = d['leftnull'], d['R2'], d['p']

obstructions = []
for i,v in enumerate(leftnull):
    val = sp.expand((v.T*R2)[0,0])
    obstructions.append(val)
    print(i, "nonzero" if val!=0 else "ZERO", "nterms=", len(val.args) if val!=0 else 0, time.time()-t0)

nz = [o for o in obstructions if o!=0]
print("total obstructions:", len(obstructions), "nonzero:", len(nz))
with open('level2_obstructions.pkl','wb') as f:
    pickle.dump({'obstructions':obstructions,'p':p}, f)
