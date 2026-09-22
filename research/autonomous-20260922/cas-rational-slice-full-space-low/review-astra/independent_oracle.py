"""Independent curve-discriminant and divisor-residue oracle; finite checks only."""
import hashlib, json, pathlib, subprocess, tempfile
import sympy as s
root=pathlib.Path(__file__).resolve().parent.parent
receipt=json.loads((root/'freeze.json').read_text())
for name, digest in receipt['sha256'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest, name
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['git','apply',str(root/'candidate.patch')],cwd=tmp,check=True)
    for name in ('proof.md','check.py','results.json'):
        replay=pathlib.Path(tmp)/'research/autonomous-20260922/cas-rational-slice-full-space-low'/name
        assert replay.read_bytes()==(root/name).read_bytes()
x,t,z=s.symbols('x t z')
rows=[]
for g in range(1,6):
    j=2*g+1
    f=x*(t-x**j)
    disc=s.factor(s.discriminant(f,x))
    assert disc!=0
    # Curve-coordinate differential of q, reduced modulo Y^2=f.
    Y=s.symbols('Y')
    q=-Y/(j*t*x**(g+1))
    derivative=s.diff(q,x)+s.diff(q,Y)*s.diff(f,x)/(2*Y)
    residual=s.together(derivative-1/(2*Y*x**(g+1)))
    numerator=s.fraction(residual)[0]
    assert s.rem(numerator,Y**2-f,Y)==0
    assert s.rem(s.fraction(s.together(derivative+1/(2*Y*x**(g+1))))[0],Y**2-f,Y)!=0
    # Distinct simple zero-fibre components, evaluated in their function fields.
    U=x*(z*z+x**(2*g))
    residues=[]
    for sign in (1,-1):
        branch=sign*s.I*x**g
        assert s.expand(U.subs(z,branch))==0
        assert s.diff(U,z).subs(z,branch)!=0
        residues.append(s.simplify((-z/(j*x**g)).subs(z,branch)))
    assert residues[0]!=residues[1]
    # Infinity local equation V^2=t*r^(2g+1)-1 has two nonsingular branches.
    r,V=s.symbols('r V')
    F=V**2-t*r**j+1
    for v in (s.I,-s.I):
        assert F.subs({r:0,V:v})==0
        assert s.diff(F,V).subs(V,v)!=0
        assert (-V/(j*t)).subs(V,v)!=0
    rows.append({'g':g,'discriminant':str(disc),'u_q_residues':[str(a) for a in residues]})
print(json.dumps({'freeze_replayed':True,'sympy':s.__version__,'cases':rows},indent=2))
