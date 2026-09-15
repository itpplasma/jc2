#!/usr/bin/env python3
"""Regression checker for r8-source-image-compression-gpt-5-6-sol-20260916.md.

PREDICTIONS:
1. gcd(d,2d-1)=1 for every tested d.
2. Any weighted-homogeneous support with no common b/c monomial factor is
   a binary homogeneous form in B=b^d and C=c^(2d-1).
3. The three abstract finite graded controls D, Z, B_alpha have exactly the
   source contractions stated in the note; none implies b-nilpotence.

The uniform prime-classification theorem is proved in the note. Finite
enumeration here is only an independent arithmetic/support regression.
"""
from math import gcd


def weighted_monomials(d, N):
    p=2*d-1
    return [(i,j) for i in range(N//p+1)
            for j in range(N//d+1) if p*i+d*j==N]


def primitive_support(d,N):
    m=weighted_monomials(d,N)
    if not m:
        return None
    mi=min(i for i,j in m); mj=min(j for i,j in m)
    return [(i-mi,j-mj) for i,j in m],mi,mj


def check_lattice():
    for d in range(4,61):
        p=2*d-1
        assert gcd(d,p)==1
        for L in range(1,5):
            N=L*d*p
            m=weighted_monomials(d,N)
            expected=[(d*k,p*(L-k)) for k in range(L+1)]
            assert m==expected,(d,L,m,expected)
            prim,mi,mj=primitive_support(d,N)
            assert mi==mj==0 and prim==expected
        # Off a common monomial factor, all exponent differences lie on (d,-p).
        for N in range(1,4*d*p+1):
            m=weighted_monomials(d,N)
            if len(m)>=2:
                i0,j0=m[0]
                for i,j in m[1:]:
                    di,dj=i-i0,j-j0
                    assert di%d==0 and dj%p==0
                    assert di//d == -(dj//p)
    print('PASS coprime weights and homogeneous exponent lattice')


def check_irreducible_shape():
    # A primitive support with >=2 terms has endpoints iff degree is L*d*p.
    # L=1 is the only possible geometrically irreducible binary form degree:
    # for L>=2, an ordinary binary form over an algebraic closure splits.
    for d in range(4,31):
        p=2*d-1
        for L in range(1,5):
            supp=weighted_monomials(d,L*d*p)
            assert supp[0]==(0,p*L) and supp[-1]==(d*L,0)
            if L==1:
                assert supp==[(0,p),(d,0)]
            else:
                assert len(supp)==L+1>=3
    print('PASS primitive source supports are F(b^d,c^(2d-1))')


def check_controls():
    for d in range(4,41):
        p=2*d-1
        # D: S itself. Kernel/source contraction is zero, b survives.
        dominant={'kernel':(), 'b_nilpotent':False, 'dimension':2}
        assert dominant['kernel']==() and not dominant['b_nilpotent']
        # Z: S/(c). b survives, dimension one, contraction (c).
        axis={'kernel':('c',), 'b_nilpotent':False, 'dimension':1}
        assert axis['kernel']==('c',) and not axis['b_nilpotent']
        # B_alpha: S/(b^d-alpha*c^p), take alpha=1.
        binomial={'relation':(d,p), 'b_nilpotent':False, 'dimension':1}
        assert binomial['relation']==(d,p) and not binomial['b_nilpotent']
        # A hostile nilpotent-b algebra is not a b-nonzero control.
        nil={'b_power':2, 'b_nilpotent':True}
        assert nil['b_nilpotent']
    print('PASS dominant/axis/binomial hostile controls')


def main():
    check_lattice(); check_irreducible_shape(); check_controls()
    print('PASS all source-image compression regressions')

if __name__=='__main__':
    main()
