"""Small content/coverage oracles for the corpus miner, not mathematical reviews."""
import importlib.util
from pathlib import Path
import sqlite3
import sys
sys.path.insert(0,str(Path(__file__).parents[1]/'scripts'))
import math_corpus_match as matching
import tempfile
import unittest
import contextlib, io, json
import subprocess
from types import SimpleNamespace

PATH=Path(__file__).parents[1]/'scripts/mine_math_corpus.py'
SPEC=importlib.util.spec_from_file_location('miner',PATH)
m=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(m)

class CorpusTests(unittest.TestCase):
 def index(self,path):
  idx=m.Index(path);self.addCleanup(idx.db.close);return idx

 def test_snapshot_reader_ignores_dirty_checkout_bytes(self):
  with tempfile.TemporaryDirectory() as d:
   repo=Path(d)
   subprocess.run(['git','init','-q',d],check=True)
   p=repo/'proof.tex';p.write_text('committed mathematical hypotheses')
   subprocess.run(['git','-C',d,'add','proof.tex'],check=True)
   subprocess.run(['git','-C',d,'-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','fixture'],check=True)
   rev=m.commit(repo);p.write_text('uncommitted DIFFERENT hypotheses')
   self.assertEqual(list(m.archived_files(repo,rev,['proof.tex'])),[('proof.tex',b'committed mathematical hypotheses')])

 def test_chunks_cover_long_lines_and_last_line(self):
  text='first\n'+'z'*30+'\nlast'
  parts=list(m.chunks(text,limit=10))
  self.assertEqual(''.join(t.replace('\n','') for _,_,t in parts),'first'+'z'*30+'last')
  self.assertEqual(parts[-1][1],3)
 def test_nested_claim_and_custom_environment(self):
  text='\\newtheorem{bridge}{Bridge}\n\\begin{bridge}\nA\\begin{align}x=y\\end{align}B\n\\end{bridge}'
  claims=list(m.tex_claims(text))
  self.assertEqual(len(claims),1)
  self.assertEqual(claims[0][:3],(2,4,'bridge'))
  self.assertIn('x=y',claims[0][3])
 def test_short_formula_claim_is_retained(self):
  with tempfile.TemporaryDirectory() as d:
   idx=self.index(Path(d)/'corpus.sqlite')
   idx.add('openai','preprints/A/claim.tex','a'*40,b'\\begin{lemma}x=y\\end{lemma}','A')
   self.assertEqual(idx.db.execute("select kind from units where kind='lemma'").fetchone(),('lemma',))
 def test_duplicate_bytes_keep_both_provenances(self):
  with tempfile.TemporaryDirectory() as d:
   idx=self.index(Path(d)/'corpus.sqlite');text=b'An actual polynomial derivation preserves the full normalization and all boundary valuations.'
   idx.add('jc2','research/a.md','a'*40,text,'a');idx.add('jc2','research/a.md','b'*40,text,'a')
   self.assertEqual(idx.db.execute('select count(*) from files').fetchone()[0],2)
   self.assertEqual(idx.db.execute('select count(*) from units').fetchone()[0],1)
 def test_lean_header_keeps_hypothesis_separate_from_proof(self):
  with tempfile.TemporaryDirectory() as d:
   idx=self.index(Path(d)/'corpus.sqlite')
   idx.add('openai','lean/OAI/A/Main.lean','a'*40,b'theorem plain (h : True) : True := by exact h\n','lean:A')
   text=idx.db.execute("select text from units where kind='lean-theorem'").fetchone()[0]
   self.assertIn('(h : True)',text);self.assertNotIn('exact h',text)
 def test_synonyms_bridge_without_same_literal(self):
  a=set(m.tokens('a discrete valuation ring'))
  b=set(m.tokens('the order of vanishing'))
  self.assertIn('concept_valuation',a&b)
 def test_paths_and_titles_not_required_to_find_content(self):
  with tempfile.TemporaryDirectory() as d:
   idx=self.index(Path(d)/'corpus.sqlite')
   idx.add('openai','preprints/Unrelated-heading/section.tex','a'*40,b'A trace-dual basis clears the conductor denominator in a finite extension.','Unrelated-heading')
   text=idx.db.execute('select text from units').fetchone()[0]
   self.assertIn('concept_conductor',m.tokens(text))
   self.assertNotIn('unrelated',m.tokens(text))

 def test_feature_compression_keeps_parameterized_sources_distinct(self):
  a=matching.packet((1,'openai','A polynomial has degree 2 and vanishing order 3.'))
  b=matching.packet((2,'openai','A polynomial has degree 7 and vanishing order 9.'))
  self.assertEqual(a[2:],b[2:])
  with tempfile.TemporaryDirectory() as d:
   idx=self.index(Path(d)/'corpus.sqlite')
   idx.add('openai','preprints/A/lemma.tex','a'*40,b'\\begin{lemma}A polynomial has degree 2 and vanishing order 3.\\end{lemma}','A')
   idx.add('openai','preprints/B/lemma.tex','a'*40,b'\\begin{lemma}A polynomial has degree 7 and vanishing order 9.\\end{lemma}','B')
   self.assertEqual(idx.db.execute("select count(*) from units where kind='lemma'").fetchone()[0],2)
 def test_resume_fails_if_snapshot_bytes_change(self):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'corpus.sqlite';idx=self.index(path)
   idx.add('jc2','research/a.md','a'*40,b'A polynomial derivation preserves every complete boundary branch.','a');idx.save();idx.db.close()
   idx=self.index(path)
   with self.assertRaisesRegex(ValueError,'source bytes changed'):
    idx.add('jc2','research/a.md','a'*40,b'A DIFFERENT polynomial derivation changes every complete boundary branch.','a')

 def test_filtered_query_returns_the_selected_alias_provenance(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d);idx=self.index(out/'corpus.sqlite')
   text=b'\\begin{lemma}A polynomial has degree 2 and vanishing order 3.\\end{lemma}'
   idx.add('openai','lean/A/statement.tex','a'*40,text,'lean:A')
   idx.add('openai','preprints/B/statement.tex','a'*40,text,'B');idx.save()
   selected=idx.db.execute("select id from units where path like 'preprints/%' and kind='lemma'").fetchone()[0]
   representative=idx.db.execute("select id from units where path like 'lean/%' and kind='lemma'").fetchone()[0]
   idx.db.execute('create table unit_features(unit_id integer,feature_id integer)')
   idx.db.executemany('insert into unit_features values(?,1)',[(representative,),(selected,)]);idx.save()
   v=m.TfidfVectorizer(analyzer=str.split,vocabulary={'polynomial':0})
   matrix=v.fit_transform(['polynomial']);m.sparse.save_npz(out/'external-features.npz',matrix)
   (out/'features.json').write_text(json.dumps({'vocabulary':v.vocabulary_,'idf':v.idf_.tolist(),'unit_ids':[representative],'feature_ids':[1]}))
   capture=io.StringIO()
   with contextlib.redirect_stdout(capture):
    m.query(SimpleNamespace(output=out,text='polynomial',source_prefix='preprints/',count=1,excerpt=200,min_chars=0))
   result=json.loads(capture.getvalue())[0]
   self.assertEqual(result['unit'],selected)
   self.assertEqual(result['path'],'preprints/B/statement.tex')

if __name__=='__main__':unittest.main()
