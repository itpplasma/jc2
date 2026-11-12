# Decide the normal-form systems of normal_form.sage by a Groebner basis over Q (Singular slimgb), and export them for Maple.
# Usage: sage decide.sage m case [export.mpl]
import sys, time
load('normal_form.sage')
m=int(sys.argv[1]); case=sys.argv[2]
S,E,info,_=nf_system(m,case)
print(info); sys.stdout.flush()
if len(sys.argv)>3 and sys.argv[3].endswith('.mpl'):
    with open(sys.argv[3],'w') as fh:
        fh.write('with(Groebner):\nE:=[%s]:\nV:=[%s]:\n'%(',\n'.join(str(e) for e in E),','.join(str(v) for v in S.gens())))
        fh.write('tStartMpl:=time(): G:=Basis(E,tdeg(op(V))): printf("%s: Maple Groebner basis over Q = [1]: %%a (%%.1f s)\\n", evalb(G=[1]), time()-tStartMpl);\n'%info.split(':')[0])
    print('exported',sys.argv[3]); sys.exit(0)
t0=time.time()
alg=sys.argv[4] if len(sys.argv)>4 else 'libsingular:slimgb'
G=S.ideal(E).groebner_basis(alg)
print('%d unknowns, %d equations; Groebner basis over Q (%s) = [1]: %s (%.1f s)'%(S.ngens(),len(E),alg,G==[S(1)],time.time()-t0))
