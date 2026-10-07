#!/usr/bin/env python3
"""Reproducible content retrieval; scores never certify mathematical relevance.

Read every narrative/math source in both corpora. Titles and file paths are
metadata, not features. Keep immutable origins and raw source line ranges.
Bulk output goes outside the checkout. No model, network, cluster or Lean build.
"""
from __future__ import annotations
import argparse, bisect, collections, csv, hashlib, json, os, re, sqlite3, subprocess
from pathlib import Path
import numpy as np
from scipy import sparse
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.preprocessing import normalize

# Public, inspectable synonym families; not a learned semantic embedding.
CONCEPTS = {
 'valuation': r'valuat|divisorial|discrete valuation|\bdvr\b|order of vanishing',
 'boundary': r'boundar|infinity|compactif|deleted|missing prime|nonproper',
 'branch': r'branch|ramif|monodrom|dicritical|covering|deck transformation',
 'normalization': r'normaliz|integral closure|integrally closed|normal ring',
 'polynomial': r'polynomial|affine space|coordinate ring|regular function',
 'derivation': r'derivation|vector field|hamiltonian|lie bracket|commuting frame',
 'nilpotence': r'nilpotent|factorial closure|invariant kernel',
 'filtration': r'filtrat|associated graded|bigrad|weight|initial form|ree[s]? algebra',
 'jets': r'\bjet|taylor|hermite|interpolat|wronskian|multiplicity estimate',
 'determinant': r'determinant|minor|full rank|rank defect|vandermonde',
 'intersection': r'intersection|bezout|koszul|finite length|colength',
 'conductor': r'conductor|different ideal|discriminant|trace.dual',
 'differential': r'differential equation|connection|regular singular|rational system',
 'deformation': r'deformat|degenerat|specializ|flat family|lifting',
 'cohomology': r'cohomolog|serre dual|adjoint|residue theorem|riemann.roch',
 'linebundle': r'line bundle|divisor class|picard|cartier|section ring',
 'finiteextension': r'finite morphism|module.finite|finite extension|integral equation',
 'symplectic': r'symplec|volume.preserv|jacobian|divergence|area.preserv',
 'units': r'invertible|unit group|unit ideal|nonzero constant|constant determinant',
 'gluing': r'gluing|patching|intersection ring|two.chart|descent',
 'positivity': r'positiv|nonnegative|signed|equality case|rigid',
 'analytic': r'entropy|gaussian|energy|sobolev|compactness|holomorphic',
 'topology': r'fundamental group|simply.connected|covering space|homotop',
 'combinatorial': r'packing|matching|incidence|matroid|graph|collision|semigroup',
 'dynamics': r'flow|limit cycle|return map|holonomy|integrab',
 'arithmetic': r'arithmetic|height|diophantine|prime characteristic|denominator',
}
PATTERNS = {k: re.compile(v, re.I) for k,v in CONCEPTS.items()}
STOP = set(ENGLISH_STOP_WORDS) | set('begin end label ref eqref cite item theorem lemma proposition corollary proof section subsection text mathrm mathbf mathcal mathbb frac left right quad qquad fracdisplaystyle displaystyle operatorname newcommand renewcommand document title author abstract cases align aligned equation usepackage bibitem emph textbf textit leq geq cdot ldots cdots def let suppose exists forall true false fun simp exact apply intro have show rw rfl simpa by classical aesop simp_all using obtain rcases namespace variable variables import set_option noncomputable open end set integral print file source status verdict candidate review jc2 research docs result source_first cross_library'.split())

def tokens(text):
 text=re.sub(r'([a-z])([A-Z])',r'\1 \2',text)
 text=re.sub(r'\\(?:label|ref|eqref|cite|bibliography)\{[^}]*\}', ' ',text)
 terms=[w.lower() for w in re.findall(r'[A-Za-z]{3,50}',text)]
 return [w for w in terms if w not in STOP]+[f'concept_{k}' for k,p in PATTERNS.items() if p.search(text)]*3

def chunks(text, limit=3800):
 """Cover every source line, splitting long physical lines without data loss."""
 lines=text.splitlines();start=0;parts=[];size=0
 for i,line in enumerate(lines):
  if parts and size+len(line)>limit:
   yield start+1,i,'\n'.join(parts);start=i;parts=[];size=0
  if len(line)>limit:
   if parts:yield start+1,i,'\n'.join(parts);parts=[];size=0
   for at in range(0,len(line),limit):yield i+1,i+1,line[at:at+limit]
   start=i+1
  else:parts.append(line);size+=len(line)+1
 if parts:yield start+1,len(lines),'\n'.join(parts)

ENV = re.compile(r'\\(begin|end)\{([\w*]+)\}')
CLAIM_ENVS = set()
CLAIM = re.compile(r'^(?:theorem|lemma|proposition|corollary|claim|fact|definition|remark|example|observation|assumption|hypothesis|thm|lem|prop|cor|defn|rem)[\w*]*$',re.I)

def tex_claims(text):
 stack=[]
 custom=set(re.findall(r'\\newtheorem\*?\{([^}]+)\}',text))
 for m in ENV.finditer(text):
  kind,name=m.groups()
  if kind=='begin':stack.append((name,m.start()))
  elif stack and stack[-1][0]==name:
   _,at=stack.pop()
   if CLAIM.match(name) or name in custom or name in CLAIM_ENVS or name=='proof':
    yield text.count('\n',0,at)+1,text.count('\n',0,m.end())+1,name,text[at:m.end()]

def commit(repo):
 return subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()

class Index:
 def __init__(self,path):
  self.db=sqlite3.connect(path)
  self.db.execute('PRAGMA journal_mode=WAL')
  self.db.executescript('''
  CREATE TABLE IF NOT EXISTS files(corpus TEXT,path TEXT,revision TEXT,sha TEXT,bytes INTEGER,units INTEGER,disposition TEXT);
  CREATE TABLE IF NOT EXISTS units(id INTEGER PRIMARY KEY,corpus TEXT,path TEXT,revision TEXT,sha TEXT,first INTEGER,last INTEGER,kind TEXT,group_id TEXT,text TEXT);
  CREATE INDEX IF NOT EXISTS unit_corpus ON units(corpus);
  ''')
  self.seen_files=set(self.db.execute('SELECT corpus,path,sha FROM files'))
  self.origins={(a,b,c):d for a,b,c,d in self.db.execute('SELECT corpus,path,revision,sha FROM files')}
  self.count=collections.Counter(dict(self.db.execute('SELECT corpus,COUNT(*) FROM units GROUP BY corpus')))
 def add(self,corpus,path,revision,raw,group,source_sha=None):
  sha=source_sha or hashlib.sha256(raw).hexdigest();key=(corpus,path,sha)
  origin=(corpus,path,revision)
  if origin in self.origins:
   if self.origins[origin]!=sha:raise ValueError('source bytes changed at recorded revision: '+path)
   return
  self.origins[origin]=sha
  if key in self.seen_files:
   self.db.execute('INSERT INTO files VALUES(?,?,?,?,?,?,?)',(corpus,path,revision,sha,len(raw),0,'same path and bytes already indexed'))
   return
  self.seen_files.add(key)
  try:text=raw.decode('utf-8')
  except UnicodeDecodeError:
   self.db.execute('INSERT INTO files VALUES(?,?,?,?,?,?,?)',(corpus,path,revision,sha,len(raw),0,'binary; not narrative mathematics'));return
  records=list(chunks(text))
  units=[(a,b,'pdf-extracted-text' if path.endswith('.pdf') else 'content',t) for a,b,t in records if len(re.findall(r'[A-Za-z]{3,50}',t))>=8]
  if path.endswith('.tex'):
   units += [(a,b,kind,t) for a,b,kind,t in tex_claims(text)]
  if path.endswith('.lean'):
   breaks=[m.start() for m in re.finditer('\n',text)]
   declarations=list(re.finditer(r'(?m)^(?:(?:private|protected|noncomputable)\s+)*(theorem|lemma|def|abbrev|instance|axiom)\s+([^\s(:]+)',text))
   for i,m in enumerate(declarations):
    end=declarations[i+1].start() if i+1<len(declarations) else len(text)
    assign=text.find(':=',m.end(),end)
    if assign>=0:end=assign
    units.append((bisect.bisect_left(breaks,m.start())+1,bisect.bisect_left(breaks,end)+1,'lean-'+m.group(1),text[m.start():end]))
  for a,b,kind,t in units:
   self.db.execute('INSERT INTO units(corpus,path,revision,sha,first,last,kind,group_id,text) VALUES(?,?,?,?,?,?,?,?,?)',(corpus,path,revision,sha,a,b,kind,group,t))
  self.db.execute('INSERT INTO files VALUES(?,?,?,?,?,?,?)',(corpus,path,revision,sha,len(raw),len(units),'indexed' if units else 'no informative textual unit'))
  self.count[corpus]+=len(units)
 def save(self):self.db.commit()

def git_files(repo,revision=None):
 cmd=['git','-C',str(repo)]
 cmd += ['ls-tree','-r','--name-only','-z',revision] if revision else ['ls-files','-z']
 return [s.decode() for s in subprocess.check_output(cmd).split(b'\0') if s]

SUFFIXES={'.md','.tex','.jsonl','.yaml','.yml','.json'}
def jc_paths(paths):
 return [s for s in paths if (s.startswith(('docs/','research/')) or s=='PLAN.md') and Path(s).suffix in SUFFIXES]

def archived_files(repo,revision,paths):
 process=subprocess.Popen(['git','-C',str(repo),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 for path in paths:
  process.stdin.write((revision+':'+path+'\n').encode());process.stdin.flush()
  header=process.stdout.readline().split();assert len(header)==3,header
  n=int(header[2]);raw=process.stdout.read(n);assert process.stdout.read(1)==b'\n'
  yield path,raw
 process.stdin.close();assert process.wait()==0;process.stdout.close()

def build(args):
 out=args.output;out.mkdir(parents=True,exist_ok=True)
 idx=Index(out/'corpus.sqlite')
 orev=commit(args.openai);jrev=commit(args.jc2)
 paths=git_files(args.openai,orev)
 selected=[p for p in paths if (p.startswith('preprints/') and p.endswith(('.tex','.bib'))) or (p.startswith('lean/') and p.endswith('.lean')) or (p.startswith(('lean/docs/','reasoning_traces/')) and p.endswith(('.md','.tex','.pdf')))]
 for path,raw in archived_files(args.openai,orev,[p for p in selected if p.endswith('.tex')]):
  CLAIM_ENVS.update(re.findall(r'\\newtheorem\*?\{([^}]+)\}',raw.decode()))
 for i,(path,raw) in enumerate(archived_files(args.openai,orev,selected)):
  parts=Path(path).parts
  group=parts[1] if parts[0]=='preprints' else 'lean:'+('/'.join(parts[2:4]) if len(parts)>3 else parts[-1])
  if parts[0]=='reasoning_traces':group='trace:'+parts[-1]
  if path.startswith('lean/docs/'):group='scope:'+parts[-1]
  source_sha=None
  if path.endswith('.pdf'):
   source_sha=hashlib.sha256(raw).hexdigest()
   raw=subprocess.check_output(['pdftotext','-layout','-','-'],input=raw)
   extracted=out/'extracted-traces';extracted.mkdir(exist_ok=True)
   (extracted/(Path(path).stem+'.txt')).write_bytes(raw)
  idx.add('openai',path,orev,raw,group,source_sha)
  if i%10000==0:idx.save();print(json.dumps({'stage':'external','files_read':i,'units':dict(idx.count)}),flush=True)
 idx.db.execute("UPDATE units SET group_id='trace:'||path WHERE path LIKE 'reasoning_traces/%'")
 idx.db.execute("UPDATE units SET group_id='scope:'||path WHERE path LIKE 'lean/docs/%'")
 idx.save();print(json.dumps({'stage':'external_done','files_read':len(selected),'units':dict(idx.count)}),flush=True)
 for path,raw in archived_files(args.jc2,jrev,jc_paths(git_files(args.jc2,jrev))):
  idx.add('jc2',path,jrev,raw,path)
 for revision in args.archive:
  paths=jc_paths(git_files(args.jc2,revision))
  for path,raw in archived_files(args.jc2,revision,paths):idx.add('jc2',path,revision,raw,path)
  idx.save();print(json.dumps({'stage':'archive_done','revision':revision,'files':len(paths),'units':dict(idx.count)}),flush=True)
 idx.save()
 coverage={'openai_revision':orev,'jc2_revision':jrev,'archives':args.archive,'units':dict(idx.count),'files':{},'tokenizer':'content-only words and explicit 26 concept synonym families; no metadata title/path features','pdf_line_ranges':'pdftotext -layout output in extracted-traces, pinned original PDF SHA256 retained','mathematical_acceptance':False}
 for corpus in ['openai','jc2']:
  coverage['files'][corpus]=dict(idx.db.execute('SELECT disposition,COUNT(*) FROM files WHERE corpus=? GROUP BY disposition',(corpus,)).fetchall())
 coverage['external_manuscripts']=idx.db.execute("SELECT COUNT(DISTINCT group_id) FROM units WHERE corpus='openai' AND path LIKE 'preprints/%'").fetchone()[0]
 (out/'coverage.json').write_text(json.dumps(coverage,indent=2)+'\n')
 print(json.dumps(coverage,indent=2),flush=True)

def match(args):
 from math_corpus_match import match as run_match
 run_match(args)

def query(args):
 out=args.output;db=sqlite3.connect(out/'corpus.sqlite');features=json.loads((out/'features.json').read_text())
 v=TfidfVectorizer(analyzer=str.split,vocabulary=features['vocabulary'],dtype=np.float32,sublinear_tf=True);v.idf_=np.array(features['idf'],dtype=np.float32)
 a=v.transform([' '.join(sorted(tokens(args.text)))]);external=sparse.load_npz(out/'external-features.npz');scores=(a@external.T).tocsr()
 order=np.argsort(scores.data)[::-1];seen=set();result=[]
 for k in order:
  row=db.execute('SELECT u.id,u.path,u.revision,u.first,u.last,u.kind,u.group_id,u.text FROM units u JOIN unit_features f ON u.id=f.unit_id WHERE f.feature_id=? AND u.path LIKE ? AND length(u.text)>=? ORDER BY u.id LIMIT 1',(features['feature_ids'][int(scores.indices[k])],args.source_prefix+'%',getattr(args,'min_chars',0))).fetchone()
  if row is None:continue
  if row[6] in seen:continue
  seen.add(row[6]);result.append(dict(unit=row[0],score=float(scores.data[k]),path=row[1],revision=row[2],lines=row[3:5],kind=row[5],group=row[6],excerpt=row[7][:args.excerpt]))
  if len(result)>=args.count:break
 db.close();print(json.dumps(result,indent=2,ensure_ascii=False))

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['build','match','query'])
 p.add_argument('--output',type=Path,required=True);p.add_argument('--openai',type=Path,default=Path('/home/ert/proj/openai-math'));p.add_argument('--jc2',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--archive',action='append',default=[]);p.add_argument('--text',default='');p.add_argument('--count',type=int,default=5);p.add_argument('--excerpt',type=int,default=900);p.add_argument('--source-prefix',default='');p.add_argument('--min-chars',type=int,default=0)
 args=p.parse_args();globals()[args.command](args)
if __name__=='__main__':main()
