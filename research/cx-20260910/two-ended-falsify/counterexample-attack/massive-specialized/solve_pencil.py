"""Solver-first generation from the exact low-aggregate tail pencil."""
import argparse,json,math
from fractions import Fraction as Q
import sympy as s
import refine

def fm(alpha,beta,a,b,c,sx,sy,rows=None):
    rows=rows or list(range(1,9))
    n=6*beta;root=[0]*(beta+1);root[0]=1;root[alpha]=b;root[beta]=a;f=[1]
    for _ in range(6):f=refine.multiply(f,root,n)
    for r,v in enumerate(c):f[r+2]+=v
    f[n]+=sx;f[n-1]+=sy
    out=[[Q(0)]*8 for _ in range(8)]
    for col,h in enumerate((*refine.HS[:7],0)):
        k0=beta*(9-h);vals=refine.series(f,Q(9-h,6),k0+max(rows))
        for row,l in enumerate(rows):out[row][col]=vals[k0+l]
    return out

def pencil(alpha,beta,a,b,c,rows=None):
    zero=fm(alpha,beta,a,b,c,0,0,rows);mx=fm(alpha,beta,a,b,c,1,0,rows);my=fm(alpha,beta,a,b,c,0,1,rows)
    # Exact row reduction of the four fixed columns, carrying the other
    # columns and both low-aggregate derivatives as an augmented block.
    mat=[]
    for i in range(8):
        mat.append([zero[i][j] for j in range(3,7)]+[zero[i][j] for j in (0,1,2,7)]+[mx[i][j]-zero[i][j] for j in (0,1,2,7)]+[my[i][j]-zero[i][j] for j in (0,1,2,7)])
    rank=0
    for col in range(4):
        pivot=next((i for i in range(rank,8) if mat[i][col]),None)
        if pivot is None:continue
        mat[rank],mat[pivot]=mat[pivot],mat[rank];v=mat[rank][col];mat[rank]=[q/v for q in mat[rank]]
        for i in range(8):
            if i!=rank:
                v=mat[i][col]
                if v:mat[i]=[q-v*r for q,r in zip(mat[i],mat[rank])]
        rank+=1
    X,Y=s.symbols('X Y')
    if rank!=4:return None,{'fixed_column_rank':rank}
    rows=[]
    for row in mat[4:]:
        denominators=[v.denominator for v in row[4:]];scale=math.lcm(*denominators)
        integers=[int(v*scale) for v in row[4:]];divisor=math.gcd(*integers)
        integers=[v//divisor for v in integers]
        rows.append([integers[j]+X*integers[4+j]+Y*integers[8+j] for j in range(4)])
    det=s.Poly(s.det(s.Matrix(rows)),X,Y);content,primitive=det.primitive()
    return primitive,{'fixed_column_rank':rank,'pencil':rows}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--alpha',type=int,default=5);ap.add_argument('--beta',type=int,default=9);ap.add_argument('--high',default='[1,0,0,0,0,0]');args=ap.parse_args()
    c=json.loads(args.high);poly,meta=pencil(args.alpha,args.beta,1,1,c)
    if poly is None:print(json.dumps(meta));return
    print('degree',poly.total_degree(),'terms',len(poly.terms()),flush=True)
    print(s.factor(poly.as_expr()),flush=True)
if __name__=='__main__':main()
