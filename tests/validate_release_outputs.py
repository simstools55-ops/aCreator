"""External validation of current normal article and optional learning JSON. Requires jsonschema."""
import argparse,json,sys
from pathlib import Path
from jsonschema import Draft202012Validator
p=Path(__file__).resolve().parents[1]; c=p/'distribution/02_コンテキスト'
def validate(a,l=None):
 errors=[]
 for name,obj in [('article-creator-output',a),('article-learning-record',l)]:
  if obj is None: continue
  schema=json.loads((c/(name+'.schema.json')).read_text())
  errors.extend(f'{name}: {e.json_path}: {e.message}' for e in Draft202012Validator(schema).iter_errors(obj))
 for k,v in {'format':'SIMS_ARTICLE_CREATOR_V1','contract_version':'1.4.0','product_version':(p/'VERSION').read_text().strip(),'shared_version':(p/'SHARED_VERSION').read_text().strip()}.items():
  if a.get(k)!=v: errors.append(f'{k}: expected {v}, got {a.get(k)}')
 if l is not None:
  eid=a.get('execution',{}).get('execution_id')
  if not eid or l.get('execution_id')!=eid or l.get('record_id')!=eid: errors.append('execution_id/record_id mismatch')
  if l.get('record_version')!='1.2.0': errors.append('learning version mismatch')
  if l.get('record_status')!='PROVISIONAL': errors.append('new delivery learning must be PROVISIONAL')
 return errors
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('article',type=Path);ap.add_argument('learning',type=Path,nargs='?');ap.add_argument('--html',type=Path);args=ap.parse_args()
 a=json.loads(args.article.read_text(encoding='utf-8-sig'));l=json.loads(args.learning.read_text(encoding='utf-8-sig')) if args.learning else None
 errors=validate(a,l)
 if args.html and args.html.read_text(encoding='utf-8-sig')!=a.get('article',{}).get('body_html'): errors.append('HTML mismatch')
 print('\n'.join(errors) if errors else 'PASS: supplied outputs, structural and release checks');sys.exit(bool(errors))
