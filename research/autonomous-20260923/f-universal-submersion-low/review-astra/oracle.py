from pathlib import Path
import hashlib,json,subprocess
import sympy as s
p=Path(__file__).resolve().parent.parent
freeze=json.loads((p/'freeze.json').read_text())
patch=(p/'candidate.patch').read_bytes()
assert hashlib.sha256(patch).hexdigest()==freeze['patch_sha256']=='8c48d99fd4e8f9e19ec0fa377139facb1e770873237c0997fce97be525a5bcb4'
for chunk in patch.decode().split('diff --git ')[1:]:
    lines=chunk.splitlines(); name=Path(lines[0].split()[1]).name
    assert '--- /dev/null' in lines
    content='\n'.join(line[1:] for line in lines if line.startswith('+') and not line.startswith('+++'))+'\n'
    assert content.encode()==(p/name).read_bytes()
    assert hashlib.sha256(content.encode()).hexdigest()==freeze['files'][name]
print('PASS frozen patch reconstructs all three files byte for byte')
r=subprocess.run(['python3',str(p/'check.py')],capture_output=True,text=True,check=True,timeout=110)
assert r.stdout==(p/'results.txt').read_text()
print('PASS author replay matches results.txt')
x,z,w,l=s.symbols('x z w l')
G=z*z-1-4*x*x*w
# Hand-derived gradients, separate from the author minor construction.
dG=[-8*x*w,2*z,-4*x*x]
dF=[2*w*w,w+w*w/2,w+z*(1+w)+4*x*w]
lagrange=[G]+[a-l*b for a,b in zip(dF,dG)]
b=s.groebner(lagrange,l,w,x,z,domain=s.QQ)
assert list(b)==[1]
print('PASS independent Lagrange ideal over QQ lex(l,w,x,z) is [1]')
# Explicit original ambient minors, to verify the precise requested ideal too.
minors=[-8*x*w*(w+w*w/2)-4*z*w*w,
        -8*x*w*(w+z*(1+w)+4*x*w)+8*x*x*w*w,
        2*z*(w+z*(1+w)+4*x*w)+4*x*x*(w+w*w/2)]
assert list(s.groebner([G]+minors,z,x,w,domain=s.QQ))==[1]
print('PASS ambient QQ lex(z,x,w) critical ideal is [1], no localization')
# Behavioral control: same multiplier equations find the explicit mutant point.
pt={x:0,z:1,w:-s.Rational(1,2),l:-s.Rational(3,16)}
mutant_grad=[0,w+w*w/2,w+z*(1+w)]
assert G.subs(pt)==0 and all((a-l*b).subs(pt)==0 for a,b in zip(mutant_grad,dG))
print('PASS coefficient-zero mutation has critical point (0,1,-1/2)')
H=1+w*w/2; k=1+w/2
assert s.expand(w*w*(k*k-w)-(H*H-1))==0
print('PASS stationary discriminant identity')
