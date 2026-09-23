from pathlib import Path
import hashlib,json,difflib
p=Path('research/autonomous-20260923/campaign-r7-delta'); new=(p/'proof.md').read_text(); old=new.replace(r'+\left(5-\frac{b(3b+4)}4\right)u_{\rm inf}^7',r'-\frac{b(3b+4)}4u_{\rm inf}^7')
a='''Thus `v2-v1=2e*u_inf^6-b(3b+4)u_inf^7/4+O(u_inf^8)`: on every open stratum
`e!=0`, so the two branches have contact exactly six. This explicitly
includes the boundary pair; it prevents losing or gaining a fibre at infinity
during transport.'''
b='''Thus `v2-v1=2e*u_inf^6+O(u_inf^7)`: on every open stratum `e!=0`, so the
two branches have contact exactly six. This explicitly includes the boundary
pair; it prevents losing or gaining a fibre at infinity during transport.'''
old=old.replace(a,b)
start=old.index('`b=-1,e=0`: the singular point'); end=old.index('\n\nThese cases exhaust',start)
old=old[:start]+'''`b=-1,e=0`: the local fibre at `x=-1` has curve labels `[C1,C1,C2]` and
GAP gives local-meridian subgroup index `1`; `b=-2,e=0`: the local fibre at
`x=0` has labels `[C2,C1,C2]` and the same exact index `1`. The tangent lines
are respectively `dy=±i dx` and `dx=0`, and `dy=±sqrt(2)dx` and `dx=0`;
thus the local branches are smooth and pairwise transverse as required by
LG. No sampled group is used at the A4 point or the N2 tangency point.'''+old[end:]
start=old.index('| `A`: `(-1,0)`;'); end=old.index('\n',start)
old=old[:start]+'''| `A`: `(-1,0)`; `B`: `(-2,0)` | Ordinary triple point: a node of one cubic plus a smooth branch of the other, with three distinct tangents | In this packet, exact Sirocco marked braid presentations plus GAP prove the local meridians at the triple point have index one in the full affine complement (`b-1-generation.log`, `b-2-generation.log`). All branches at the point are smooth. The reviewed Lemma LG then excludes every transitive actual-source action using the owning-branch OB rule and the `mu-1 >= m_K` source Euler budget. |'''+old[end:]
assert hashlib.sha256(old.encode()).hexdigest()=='1f9750819a510a11546e62c7fd240230fedcccd77c217a3661dd975d9999a94c',hashlib.sha256(old.encode()).hexdigest()
(p/'review-astra/v1-v2.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='proof-v1',tofile='proof-v2')))
f=json.loads((p/'freeze.json').read_text()); bad=[]
for group in ['files','inputs']:
 for n,h in f[group].items():
  if hashlib.sha256(Path(n).read_bytes()).hexdigest()!=h: bad.append(n)
assert not bad,bad
out={'base':f['base_commit'],'proof_sha256':hashlib.sha256(new.encode()).hexdigest(),'patch_sha256':hashlib.sha256((p/'candidate.patch').read_bytes()).hexdigest(),'freeze_sha256':hashlib.sha256((p/'freeze.json').read_bytes()).hexdigest(),'verified_files':len(f['files'])+len(f['inputs']),'mismatches':bad,'old_proof_reconstruction_hash_verified':True}
(p/'review-astra/v2-input-check.json').write_text(json.dumps(out,indent=2)+'\n'); print(out)
