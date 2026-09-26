# Stage 2 (fast): Sage's braid_in_segment with the QQbar root step replaced by a certified
# interval-Newton isolation of the d fibre roots, with a itself enclosed rigorously as a root
# of its Q-minimal polynomial.  Usage: sage fastseg.sage <name> <root idx> <i0> <i1> <coeffs>
import sys, time, os
t0=time.time()
name=sys.argv[1]; ri=int(sys.argv[2]); i0=int(sys.argv[3]); i1=int(sys.argv[4]); coeffs=[QQ(c) for c in sys.argv[5:]]
A.<z> = QQ[]; mp=A(coeffs); r0=mp.roots(ComplexField(200))[ri][0]
K.<a> = NumberField(mp, embedding=r0)
from sage.schemes.curves.zariski_vankampen import followstrand, braid_from_piecewise, newton
glist, segs, geombasis, segkeys, d = load("st1_%s.sobj"%name.replace("chk",""))
PREC=256; CIFp=ComplexIntervalField(PREC)
# rigorous enclosure of a: interval Newton on mp
aiv = CIFp(r0) + CIFp(RealIntervalField(PREC)(-1,1)*2^-150, RealIntervalField(PREC)(-1,1)*2^-150)
Na = CIFp(r0) - mp(CIFp(r0))/mp.derivative()(aiv)
assert Na.real() in aiv.real() and Na.imag() in aiv.imag(), "a not certified"
S.<AA_,X,Y,TT> = QQ[]
qS = (TT^14+14*TT^11+70*TT^8+140*TT^5+70*TT^2) + (-3*AA_/10)*(TT^10+10*TT^7+30*TT^4+20*TT) + AA_*(TT^6+6*TT^3+6) + (70-6*AA_)*TT^2
FS = (TT^4+4*TT-X).resultant(qS-Y, TT)          # F(a,x,y) over Q[a,x,y], monic deg 4 in y
cf = [FS.coefficient({Y:k}) for k in range(5)]
Iq = QQbar.gen()
def certified_roots(xq):
    xr = CIFp(xq.real()) + CIFp.gen()*CIFp(xq.imag())
    co = [c(AA_=aiv, X=xr, Y=0, TT=0) if c not in QQ else CIFp(c) for c in cf]
    CCp = ComplexField(PREC)
    pc = CCp['w']([cc.center() for cc in co]); approx = [r for r,m in pc.roots()]
    assert len(approx)==d
    Pw = CIFp['w'](co); dPw = Pw.derivative()
    res={}
    for i,r in enumerate(approx):
        sep = min(abs(r-s) for j,s in enumerate(approx) if j!=i)
        rad = RR(sep)/8
        box = CIFp(r) + CIFp(RealIntervalField(PREC)(-rad,rad), RealIntervalField(PREC)(-rad,rad))
        N = CIFp(r) - Pw(CIFp(r))/dPw(box)
        assert N.real() in box.real() and N.imag() in box.imag(), "newton fail"
        qapr = QQ(RR(r.real()).nearby_rational(max_error=rad/100)) + Iq*QQ(RR(r.imag()).nearby_rational(max_error=rad/100)) if False else QQ(r.real().exact_rational()) + Iq*QQ(r.imag().exact_rational())
        res[qapr]=box
    # boxes have radius sep/8 around distinct approximations: pairwise disjoint
    return res
def bis(g, x0, x1):
    ini = certified_roots(x0); fin = certified_roots(x1)
    strands=[followstrand(g, [], x0, x1, CC(c), 53) for c in ini]
    cs_ = [[(QQ(u[0]),QQ(u[1]),QQ(u[2])) for u in b] for b in strands]
    central = braid_from_piecewise(cs_)
    ist=[]; fst=[]
    for cs in cs_:
        ip = cs[0][1]+Iq*cs[0][2]; fp = cs[-1][1]+Iq*cs[-1][2]
        m=[c for c,iv in ini.items() if CIFp(ip) in iv]; assert len(m)==1
        ist.append([(0,m[0].real(),m[0].imag()),(1,cs[0][1],cs[0][2])])
        m=[c for c,iv in fin.items() if CIFp(fp) in iv]; assert len(m)==1,("final match",len(m))
        fst.append([(0,cs[-1][1],cs[-1][2]),(1,m[0].real(),m[0].imag())])
    return braid_from_piecewise(ist)*central*braid_from_piecewise(fst)
g=glist[0]
for i in range(i0, min(i1,len(segs))):
    fn="seg_%s_%d.sobj"%(name,i)
    if os.path.exists(fn): continue
    b=bis(g, segs[i][0], segs[i][1]); save(b, fn)
    print("seg",i,b," t=%.1f"%(time.time()-t0), flush=True)
