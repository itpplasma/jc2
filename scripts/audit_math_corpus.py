#!/usr/bin/env python3
"""Audit source bytes, retrieval provenance and sampled numerical scores.

This certifies declared retrieval artifacts, never a theorem or applicability.
"""
import argparse, collections, csv, hashlib, json, math, sqlite3
from pathlib import Path
import numpy as np
from scipy import sparse
import mine_math_corpus as miner


def audit(out, repo, external):
 db=sqlite3.connect(out/'corpus.sqlite');coverage=json.loads((out/'coverage.json').read_text())
 checked=0
 for corpus,checkout in [('openai',external),('jc2',repo)]:
  revisions=[r[0] for r in db.execute('SELECT DISTINCT revision FROM files WHERE corpus=?',(corpus,))]
  for revision in revisions:
   expected=dict(db.execute('SELECT path,sha FROM files WHERE corpus=? AND revision=?',(corpus,revision)))
   for path,raw in miner.archived_files(checkout,revision,list(expected)):
    assert hashlib.sha256(raw).hexdigest()==expected[path],(revision,path)
    checked+=1
    if checked%20000==0:print(json.dumps({'stage':'source_hash_audit','checked':checked}),flush=True)
 source_count=db.execute("SELECT COUNT(*) FROM units WHERE corpus='openai'").fetchone()[0]
 assert source_count==coverage['units']['openai']
 axes=json.loads((out/'matrix-axes.json').read_text());groups=axes['source_groups']
 matrix=np.load(out/'idea-by-source-group.npy',mmap_mode='r')
 expected_queries=db.execute("SELECT id,path,revision,first,last FROM units WHERE corpus='jc2' ORDER BY id").fetchall()
 assert axes['ideas']==[list(r) for r in expected_queries]
 assert matrix.shape==(len(expected_queries),len(groups))
 manuscript_groups=[g for g in groups if not g.startswith(('lean:','trace:','scope:'))]
 assert len(manuscript_groups)==722
 assert np.isfinite(matrix).all() and (matrix>=0).all() and (matrix<=1.001).all()
 summary=json.loads((out/'match-summary.json').read_text())
 assert summary['matrix_shape']==list(matrix.shape)
 # Independently check candidate provenance against source and query records.
 source_meta={uid:(p,a,b,k,g) for uid,p,a,b,k,g in db.execute("SELECT id,path,first,last,kind,group_id FROM units WHERE corpus='openai'")}
 query_meta={r[0]:r[1:] for r in expected_queries};rows=0
 with (out/'matches.csv').open(newline='') as fp:
  for r in csv.DictReader(fp):
   q=int(r['idea_unit']);s=int(r['source_unit'])
   assert query_meta[q]==(r['idea_path'],r['idea_revision'],int(r['idea_first']),int(r['idea_last']))
   assert source_meta[s]==(r['source_path'],int(r['source_first']),int(r['source_last']),r['source_kind'],r['source_group'])
   assert r['validation']=='AUTOMATED-CANDIDATE-NOT-REVIEWED'
   rows+=1
 assert rows==summary['retrieval_rows']
 # Compute query weights directly from raw source and documented TF/IDF rule.
 # Recompute group maxima from SQL aliases, independently of matcher relation arrays.
 cache=json.loads((out/'features.json').read_text());vocab=cache['vocabulary'];idf=cache['idf']
 source=sparse.load_npz(out/'external-features.npz');fmap={f:i for i,f in enumerate(cache['feature_ids'])}
 group_features=collections.defaultdict(set)
 for fid,g in db.execute("SELECT DISTINCT f.feature_id,u.group_id FROM unit_features f JOIN units u ON f.unit_id=u.id WHERE u.corpus='openai'"):
  group_features[g].add(fmap[fid])
 comparisons=0;largest_error=0
 for at in [0,len(expected_queries)//7,len(expected_queries)//3,len(expected_queries)//2,len(expected_queries)-1]:
  text=db.execute('SELECT text FROM units WHERE id=?',(expected_queries[at][0],)).fetchone()[0]
  counts=collections.Counter(miner.tokens(text));weights={vocab[t]:(1+math.log(n))*idf[vocab[t]] for t,n in counts.items() if t in vocab}
  norm=math.sqrt(sum(w*w for w in weights.values()));dense=np.zeros(source.shape[1],dtype=np.float64)
  if norm:
   for col,w in weights.items():dense[col]=w/norm
  sample=list(np.argsort(matrix[at])[-5:])+[0,len(groups)//2,len(groups)-1]
  for gi in sample:
   features=sorted(group_features[groups[gi]])
   dots=source[features].dot(dense);expected=float(max(dots,default=0))
   error=abs(expected-float(matrix[at,gi]));largest_error=max(largest_error,error)
   assert error<=0.0006,(at,groups[gi],expected,float(matrix[at,gi]))
   comparisons+=1
 result={'status':'PASS','source_file_origins_hash_checked':checked,'source_units':source_count,'query_units':len(expected_queries),'manuscript_groups':len(manuscript_groups),'matrix_shape':list(matrix.shape),'retrieval_rows_provenance_checked':rows,'independent_group_score_comparisons':comparisons,'largest_float16_score_error':largest_error,'mathematical_certification':False}
 db.close();return result


if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True)
 p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--external',type=Path,default=Path('/home/ert/proj/openai-math'))
 a=p.parse_args();r=audit(a.output,a.repo,a.external)
 (a.output/'integrity.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2),flush=True)
