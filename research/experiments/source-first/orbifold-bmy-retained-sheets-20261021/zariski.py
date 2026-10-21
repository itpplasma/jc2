"""Exact Zariski decompositions on the explicit toric infinity resolutions."""
import itertools
import sympy as s

def dot(v,w):
    return v[0]*w[0]-sum(x*y for x,y in zip(v[1:],w[1:]))

def certify(model, weight, symbol):
    T=s.Matrix([s.sympify(x).subs(symbol,weight) for x in model['T']])
    curves={k:s.Matrix(list(map(s.sympify,v))) for k,v in model['strict_primes'].items()}
    size=len(T)
    curves['U']=s.Matrix([1,-1]+[0]*(size-2))
    curves['H0']=s.Matrix([1]+[0]*(size-1))
    labels=list(curves)
    negative=[k for k,v in curves.items() if dot(v,v)<0]
    for length in range(len(negative)+1):
        for support in itertools.combinations(negative,length):
            M=s.Matrix([[dot(curves[x],curves[y]) for y in support] for x in support])
            if length and not (-M).is_positive_definite:
                continue
            coeff=M.inv()*s.Matrix([dot(T,curves[x]) for x in support]) if length else []
            if any(c<=0 for c in coeff):
                continue
            N=s.zeros(size,1)
            for x,c in zip(support,coeff):
                N+=c*curves[x]
            P=T-N
            intersections={k:s.cancel(dot(P,v)) for k,v in curves.items()}
            if any(c<0 for c in intersections.values()):
                continue
            assert all(dot(P,curves[k])==0 for k in support)
            assert T==P+N
            assert dot(T,T)==dot(P,P)+dot(N,N)
            return {'status':'pseudoeffective',
                    'P':list(map(str,P)),
                    'N_coefficients':{k:str(v) for k,v in zip(support,coeff)},
                    'P_square':str(dot(P,P)), 'N_square':str(dot(N,N)),
                    'P_intersections':{k:str(v) for k,v in intersections.items()}}
    # All nef rays lie in this rational polyhedral cone. Find an explicit
    # separating witness, rather than interpreting a failed search as a result.
    for subset in itertools.combinations(labels,size-1):
        rows=s.Matrix([[curves[k][0]]+[-x for x in curves[k][1:]] for k in subset])
        kernel=rows.nullspace()
        if len(kernel)!=1:
            continue
        for nef in (kernel[0],-kernel[0]):
            ints={k:s.cancel(dot(nef,v)) for k,v in curves.items()}
            if all(v>=0 for v in ints.values()) and dot(T,nef)<0:
                return {'status':'not pseudoeffective','nef_witness':list(map(str,nef)),
                        'T_dot_nef':str(dot(T,nef)),
                        'witness_intersections':{k:str(v) for k,v in ints.items()}}
    raise AssertionError('No Zariski certificate or separating nef witness found')
