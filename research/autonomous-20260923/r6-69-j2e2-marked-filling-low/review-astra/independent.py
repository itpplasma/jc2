"""Independent F2 cochain calculation without spanning-tree contraction."""
import hashlib, itertools, json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
freeze=json.loads((root/'freeze.json').read_text())
for section in ['candidate','dependencies']:
    for path,digest in freeze[section].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest,path
assert hashlib.sha256((root/'candidate.patch').read_bytes()).hexdigest()==freeze['patch_sha256']
def rank(rows):
    basis={}
    for row in rows:
        while row:
            pivot=row.bit_length()-1
            if pivot in basis:row^=basis[pivot]
            else:basis[pivot]=row;break
    return len(basis)
def cycle(cc):
    p=list(range(4))
    for a,b in zip(cc,cc[1:]+cc[:1]):p[a]=b
    return p
x=cycle([0,1]);y=cycle([0,1,2]);yi=[y.index(i) for i in range(4)]
d=[yi[x[i]] for i in range(4)]
relations=[[1,1,1,3],[1,3,-1,-3],[2,3,-2,-3],[4,4,-3,2,2],[5,5,5,-3,2,2],[4,-5,2,2,2,-3]]
results=[]
for c in [cycle([1,2,3]),cycle([1,3,2])]:
    perms=[c,d,list(range(4)),x,y]
    def lift(word,start):
        s=start;bits=0
        for letter in word:
            g=abs(letter)-1
            if letter<0:s=perms[g].index(s)
            bits ^= 1 << (4*g+s)
            if letter>0:s=perms[g][s]
        return s,bits
    rows=[]
    for word in relations:
        for s in range(4):
            end,bits=lift(word,s);assert end==s;rows.append(bits)
    unseen=set(range(4));orbits=[]
    while unseen:
        s=min(unseen);o=[]
        while s not in o:o.append(s);unseen.remove(s);s=lift([-2,-1],s)[0]
        orbits.append(o)
    assert sorted(map(len,orbits))==[1,1,2]
    # Rank(delta_0) directly from vertex incidence, no tree gauge fixing.
    coboundaries=[]
    for v in range(4):
        bits=0
        for g,p in enumerate(perms):
            for s in range(4):
                if (s==v)!=(p[s]==v):bits ^= 1 << (4*g+s)
        coboundaries.append(bits)
    r0=rank(coboundaries);assert r0==3
    dims={}
    for exponent in [12,10]:
        rr=rows.copy()
        for orbit in orbits:
            word=[-2,-1] if len(orbit)==1 else [-2,-1]*exponent+[-3]
            end,bits=lift(word,orbit[0]);assert end==orbit[0];rr.append(bits)
        dims[exponent]=20-rank(rr)-r0
    assert dims=={12:1,10:0}
    results.append(dims)
# Independent character count on W glued to E0: h,q6,q5,d,z.
# Every character of the filled manifold is counted, for all mod2 residues/twists.
checks=0
for beta5,b,twist,sign in itertools.product(range(2),range(2),range(2),[1,-1]):
    count=0
    for h,q6,q5,ds,z in itertools.product(range(2),repeat=5):
        equations=[h,q5+beta5*h,ds+q6+q5+b*h,h,sign*ds+twist*h-z]
        count += all(e%2==0 for e in equations)
    assert count==2
    checks+=1
out={'frozen_hashes':'PASS','cohomology_full_cover_actual_counterfeit':results,'all_residue_twist_parity_cases':checks}
(root/'review-astra'/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
