import sympy as sp, pickle, time
t0=time.time()
with open('level2_setup.pkl','rb') as f:
    d = pickle.load(f)
M2, R2, p, unknowns2 = d['M2'], d['R2'], d['p'], d['unknowns2']

rank = M2.rank()
print("M2 shape", M2.shape, "rank", rank, time.time()-t0)

leftnull = M2.T.nullspace()
print("left nullspace dim (obstruction count):", len(leftnull), time.time()-t0)

with open('level2_leftnull.pkl','wb') as f:
    pickle.dump({'leftnull':leftnull,'R2':R2,'p':p}, f)
