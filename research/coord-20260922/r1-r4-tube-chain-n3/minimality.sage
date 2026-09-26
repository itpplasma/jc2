# Deterministic replay: for each model type tau and each coprime s < s_tau, no element of the jet space has c_s != 0.
load('models_head.sage')
ST = {(0,0):1,(1,0):2,(1,1):4,(2,0):4,(2,1):5,(2,2):7,(3,0):5,(3,1):7}
for (kp,km),st in ST.items():
    res=[]
    for s in range(1,st):
        if gcd(s,3)!=1: continue
        M = jet_rows(s,1,kp).stack(jet_rows(s,-1,km)); B = M.right_kernel().basis_matrix()
        res.append((s, all(B[i,s]==0 for i in range(B.nrows()))))
    print((kp,km),'s_tau',st,'no degree-s member below:',res)
