"""Sparse all-content matching with exact feature-equivalence compression.

Compression is for retrieval only: every unit and mathematical scope remains
in the source database. Numerically different statements can share features.
"""
import collections, csv, hashlib, json, sqlite3, multiprocessing, itertools
from pathlib import Path
import numpy as np
from scipy import sparse
from sklearn.feature_extraction.text import TfidfVectorizer
import mine_math_corpus as miner


def packet(record):
 uid,corpus,text=record
 terms=' '.join(sorted(miner.tokens(text)))
 return uid,corpus,hashlib.sha256(terms.encode()).hexdigest(),terms

def prepare(db):
 db.executescript("""CREATE TABLE IF NOT EXISTS features(id INTEGER PRIMARY KEY,corpus TEXT,sha TEXT,terms TEXT);
 CREATE TABLE IF NOT EXISTS unit_features(unit_id INTEGER PRIMARY KEY,feature_id INTEGER);
 CREATE INDEX IF NOT EXISTS feature_corpus ON features(corpus);
 CREATE INDEX IF NOT EXISTS feature_unit ON unit_features(feature_id);""")
 seen={(c,h):i for i,c,h in db.execute('SELECT id,corpus,sha FROM features')};counts=collections.Counter()
 cursor=db.execute('SELECT u.id,u.corpus,u.text FROM units u LEFT JOIN unit_features f ON f.unit_id=u.id WHERE f.unit_id IS NULL ORDER BY u.id')
 at=0
 with multiprocessing.get_context('spawn').Pool(8) as pool:
  while True:
   batch=list(itertools.islice(cursor,8000))
   if not batch:break
   for uid,corpus,sha,terms in pool.imap(packet,batch,chunksize=64):
    key=(corpus,sha);fid=seen.get(key)
    if fid is None:
     row=db.execute('INSERT INTO features(corpus,sha,terms) VALUES(?,?,?)',(corpus,sha,terms));fid=row.lastrowid;seen[key]=fid;counts[corpus]+=1
    db.execute('INSERT INTO unit_features VALUES(?,?)',(uid,fid))
   at+=len(batch);db.commit()
   if at%40000==0:print(json.dumps({'stage':'feature_compression','processed_this_run':at,'new_features':dict(counts)}),flush=True)
 return seen


def match(args):
 out=args.output;db=sqlite3.connect(out/'corpus.sqlite');prepare(db)
 ext=db.execute("SELECT id FROM features WHERE corpus='openai' ORDER BY id").fetchall();ext_ids=[r[0] for r in ext];feature_col={fid:i for i,fid in enumerate(ext_ids)}
 queries_meta=db.execute("SELECT u.id,u.path,u.revision,u.first,u.last,f.feature_id FROM units u JOIN unit_features f ON u.id=f.unit_id WHERE u.corpus='jc2' ORDER BY u.id").fetchall()
 qids=sorted(set(r[-1] for r in queries_meta));qmap={fid:i for i,fid in enumerate(qids)}
 v=TfidfVectorizer(analyzer=str.split,min_df=3,max_df=.12,max_features=160000,dtype=np.float32,sublinear_tf=True)
 print(json.dumps({'stage':'vectorize','external_unique_features':len(ext_ids),'query_unique_features':len(qids)}),flush=True)
 cache=json.loads((out/'features.json').read_text()) if (out/'features.json').exists() else None
 if cache and cache.get('feature_ids')==ext_ids:
  v=TfidfVectorizer(analyzer=str.split,vocabulary=cache['vocabulary'],dtype=np.float32,sublinear_tf=True);v.idf_=np.array(cache['idf'],dtype=np.float32)
  external=sparse.load_npz(out/'external-features.npz')
 else:external=v.fit_transform(r[0] for r in db.execute("SELECT terms FROM features WHERE corpus='openai' ORDER BY id"))
 queries=v.transform(r[0] for r in db.execute("SELECT terms FROM features WHERE corpus='jc2' ORDER BY id"))
 assert queries.shape[0]==len(qids)
 sparse.save_npz(out/'external-features.npz',external)
 # Representative unit is only for quick retrieval; aliases remain in SQLite.
 aliases=collections.defaultdict(dict)
 for fid,group,uid in db.execute("SELECT f.feature_id,u.group_id,MIN(u.id) FROM unit_features f JOIN units u ON f.unit_id=u.id WHERE u.corpus='openai' GROUP BY f.feature_id,u.group_id"):
  aliases[feature_col[fid]][group]=uid
 groups=sorted({g for choices in aliases.values() for g in choices});gmap={g:i for i,g in enumerate(groups)}
 alias_f=[];alias_g=[]
 for col,choices in aliases.items():
  for g in choices:alias_f.append(col);alias_g.append(gmap[g])
 alias_f=np.array(alias_f,dtype=np.int32);alias_g=np.array(alias_g,dtype=np.int32)
 relation=sparse.csr_matrix((np.ones(len(alias_f),dtype=np.int8),(alias_f,alias_g)),shape=(len(ext_ids),len(groups)))
 representatives=[next(iter(aliases[i].values())) for i in range(len(ext_ids))]
 (out/'features.json').write_text(json.dumps({'vocabulary':{k:int(i) for k,i in v.vocabulary_.items()},'idf':v.idf_.tolist(),'unit_ids':representatives,'feature_ids':ext_ids,'analyzer':'pretokenized bag with concept tags'}))
 unique_matrix=np.lib.format.open_memmap(out/'unique-idea-by-source-group.npy',mode='w+',dtype=np.float16,shape=(len(qids),len(groups)))
 best={};zero=0
 for start in range(0,len(qids),24):
  scores=(queries[start:start+24]@external.T).tocsr()
  for j in range(scores.shape[0]):
   at=start+j;lo,hi=scores.indptr[j:j+2];ix=scores.indices[lo:hi];vals=scores.data[lo:hi]
   matched_relation=relation[ix];maxima=np.zeros(len(groups),dtype=np.float32)
   repeated=np.repeat(vals,np.diff(matched_relation.indptr));repeated_ix=np.repeat(ix,np.diff(matched_relation.indptr))
   np.maximum.at(maxima,matched_relation.indices,repeated);unique_matrix[at]=maxima
   chosen=[];seen_groups=set();counts=[0,0,0,0]
   for gix in np.argsort(maxima)[::-1]:
    if maxima[gix]<=0:break
    group=groups[gix]
    klass=1 if group.startswith('lean:') else 2 if group.startswith('trace:') else 3 if group.startswith('scope:') else 0
    if counts[klass]>=[8,3,2,1][klass]:continue
    possible=np.flatnonzero(matched_relation.indices==gix)
    winner=possible[np.argmax(repeated[possible])];col=int(repeated_ix[winner]);uid=aliases[col][group]
    counts[klass]+=1;chosen.append((uid,float(maxima[gix]),group))
    if counts==[8,3,2,1]:break
   best[qids[at]]=chosen
   if not chosen:zero+=1
  if start%240==0:unique_matrix.flush();print(json.dumps({'stage':'matching_unique_queries','processed':min(start+24,len(qids))}),flush=True)
 unique_matrix.flush()
 family=np.lib.format.open_memmap(out/'idea-by-source-group.npy',mode='w+',dtype=np.float16,shape=(len(queries_meta),len(groups)))
 (out/'matrix-axes.json').write_text(json.dumps({'ideas':[list(r[:5]) for r in queries_meta],'source_groups':groups,'aggregation':'maximum cosine over ALL source-unit feature classes in each group; no title/path features and no mathematical acceptance'}))
 rows=0;source_cache={}
 with (out/'matches.csv').open('w',newline='') as fp:
  writer=csv.writer(fp);writer.writerow(['idea_unit','idea_path','idea_revision','idea_first','idea_last','source_unit','score','source_group','source_path','source_first','source_last','source_kind','shared_concepts','validation'])
  for at,idea in enumerate(queries_meta):
   family[at]=unique_matrix[qmap[idea[-1]]]
   for uid,score,group in best[idea[-1]]:
    if uid not in source_cache:source_cache[uid]=db.execute('SELECT path,first,last,kind FROM units WHERE id=?',(uid,)).fetchone()
    writer.writerow([*idea[:5],uid,round(score,6),group,*source_cache[uid],'see feature synonym tags','AUTOMATED-CANDIDATE-NOT-REVIEWED']);rows+=1
 family.flush()
 summary={'idea_units':len(queries_meta),'source_units':db.execute("SELECT COUNT(*) FROM units WHERE corpus='openai'").fetchone()[0],'unique_query_features':len(qids),'unique_source_features':len(ext_ids),'source_groups':len(groups),'matrix_shape':[len(queries_meta),len(groups)],'retrieval_rows':rows,'zero_unique_query_matches':zero,'matrix_nnz':external.nnz,'vocabulary':len(v.vocabulary_),'method':'Sublinear TF-IDF plus explicit concept tags; feature-equivalent units compressed with all aliases retained; exact sparse all-query/all-source multiplication and group maxima.','limitations':['No learned semantic embeddings','No mathematical acceptance','Scores can miss remote or notation-only analogies','Feature-equivalent statements may have different parameters and scopes; inspect exact sources','Archived ideas remain historical'],'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 (out/'match-summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
