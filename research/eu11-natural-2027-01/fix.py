# fix.py LANG < lines "country/slug<TAB>old<TAB>new": one exact replacement anywhere in the raw JSON
import sys,json,os
A=os.environ.get('REPO','/tmp/w/repo')+'/asiavela/content/';l=sys.argv[1]
for x in sys.stdin.read().splitlines():
  if not x.strip():continue
  g,o,n=x.split('\t');c,s=g.split('/');f=f'{A}{c}/{l}/{s}.json';t=open(f).read()
  e=lambda q:json.dumps(q,ensure_ascii=False)[1:-1]
  if t.count(e(o))!=1:print('COUNT',t.count(e(o)),g,o[:60]);continue
  t=t.replace(e(o),e(n));json.loads(t);open(f,'w').write(t)
