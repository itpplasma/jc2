import sympy as sp, pickle
with open('level2_setup.pkl','rb') as f:
    d = pickle.load(f)
M2 = d['M2']
rows, cols = M2.shape
with open('M2.txt','w') as f:
    f.write(f"{rows} {cols}\n")
    for i in range(rows):
        f.write(" ".join(str(M2[i,j]) for j in range(cols))+"\n")
print("exported", rows, cols)
