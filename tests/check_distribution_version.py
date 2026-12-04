from pathlib import Path
import re,json,sys,zipfile
p=Path(__file__).resolve().parents[1]; v=(p/'VERSION').read_text().strip(); d=p/'distribution'; c=d/'02_コンテキスト'; i=d/'01_指示/CLAUDE_PROJECT_INSTRUCTIONS.md'
assert i.read_text().splitlines()[0]==f'# aCreator Project Instructions v{v}'
for f in [i,*c.glob('*.md')]:
 s=f.read_text()
 if f.name.startswith('07_'): s='\n'.join(s.splitlines()[:5])
 assert all(x==v for x in re.findall(r'(?m)^#{1,3} (?:aCreator (?:Project Instructions )?)?v(2\.1\.[4-9])\b',s)),f
 assert all(x==v for x in re.findall(r'product_version[^\n]{0,15}?[\"` ](2\.1\.\d+)',s)),f
 assert f'v{v}' in s,f
for f in [i,c/'02_CREATOR_CONTRACTS.md']:
 assert f'product_version: "{v}"' in f.read_text(),f
 for name in ['article-creator-output.schema.json','article-learning-record.schema.json']:
  assert name in f.read_text() and (c/name).is_file()
for rel in ['CLAUDE_PROJECT_INSTRUCTIONS.md','claude/CLAUDE_PROJECT_INSTRUCTIONS.md','claude/PROJECT_INSTRUCTIONS.md']:
 assert (p/rel).read_bytes()==i.read_bytes(),rel
for rel in ['PRODUCT_IDENTITY.json','claude/PRODUCT_IDENTITY.json']:
 assert json.loads((p/rel).read_text())['current_version']==v
for rel in ['claude/PACKAGE_MANIFEST.json','claude/CLAUDE_PACKAGE_MANIFEST.json']:
 assert json.loads((p/rel).read_text())['package_version']==v
assert (p/'claude/VERSION').read_text().strip()==v
assert len(list(c.iterdir()))==9
if len(sys.argv)>1:
 with zipfile.ZipFile(sys.argv[1]) as z:
  assert z.testzip() is None
  files={f.relative_to(d).as_posix():f.read_bytes() for f in d.rglob('*') if f.is_file()}
  assert set(z.namelist())==set(files)
  assert all(z.read(n)==b for n,b in files.items())
print('Distribution version and payload checks PASS',v)
