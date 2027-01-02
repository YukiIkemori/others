"""Run from anywhere; REPO = path of a mononippon checkout (env REPO, default: current directory).
tool.py dump LANG COUNTRY N     -> work/LANG/COUNTRY/<slug>.txt (text) + <slug>.en.txt (English, same line numbers) + N lists work/LANG/COUNTRY-1.list ...
tool.py try LANG COUNTRY FILE.. -> test edit files, writes nothing
tool.py apply LANG COUNTRY      -> apply work/LANG/edits/COUNTRY-*.txt (once only), then run the repository's translation check
COUNTRY 'site' = the shared texts of LANG in asiavela/site/ (dump, try, apply work the same)
tool.py check LANG COUNTRY      -> the translation check alone
Edit file: '# slug', then one edit per line: 'N old => new' (old = exact text, once in line N). ' ## FACT why' at the end when a number changes on purpose."""
import json,sys,re,glob,os,subprocess
from collections import Counter
R=os.path.abspath(os.environ.get('REPO','/tmp/w/repo' if os.path.isdir('/tmp/w/repo') else '.'));A=R+'/asiavela/content/';W=os.environ.get('WORK','/tmp/eu11/work')
SKIP={'sources','photos','routeMap','keywords','slug','review','country','lang','source','sourceModifiedAt','publishedAt','modifiedAt','lastReviewed','factCheckedOn','searchIntent','intro','name','province','address','campaign','url','href','id','type','kind','provider','status','code','checkedOn','lat','lng','mapQuery','query'}
def walk(x,p=()):
  if isinstance(x,dict):
    for k,v in x.items():
      if k not in SKIP:yield from walk(v,p+(k,))
  elif isinstance(x,list):
    for i,v in enumerate(x):yield from walk(v,p+(i,))
  elif isinstance(x,str) and ' ' in x and not x.startswith(('http','/')):yield p
def get(d,p):
  for k in p:d=d[k]
  return d
SF='content ui calendar entry-table entry-americas themes photo-copy compare alerts intro-warnings terms privacy contact contributors clarity readers'.split()
def sfile(s,l):return f'{R}/asiavela/site/'+(f'tables/{l}.json' if s=='tables' else s+'.json')
def swalk(x,l,p=()):
  if isinstance(x,dict) and l in x and 'en' in x:yield from all_(x[l],p+(l,));return
  for k,v in (x.items() if isinstance(x,dict) else enumerate(x) if isinstance(x,list) else ()):yield from swalk(v,l,p+(k,))
def all_(x,p):
  if isinstance(x,str):
    if ' ' in x and not x.startswith(('http','/')):yield p
  else:
    for k,v in (x.items() if isinstance(x,dict) else enumerate(x) if isinstance(x,list) else ()):
      if k not in('url','href','slug','id','sources','source','_note'):yield from all_(v,p+(k,))
def indent(raw):
  m=re.match(r'[{\[]\n( *)',raw);return len(m[1]) if m else None
def tag(p):
  if p[0]=='sections':return '[H]' if p[-1]=='title' else '-' if 'bullets' in p else ''
  return '['+'.'.join(map(str,p))+']'
def check(l,c):
  r=subprocess.run([sys.executable,'tools/translation_check.py',c,l],capture_output=True,text=True,cwd=R+'/asiavela')
  e=[x for x in (r.stdout+r.stderr).splitlines() if 'ERROR' in x or 'Traceback' in x];print('\n'.join(e[:60]));print('translation errors',len(e))
if len(sys.argv)<4:sys.exit(__doc__)
m0,l,c=sys.argv[1:4];T=f'{W}/{l}/{c}'
if m0=='dump':
  os.makedirs(T,exist_ok=True);os.makedirs(f'{W}/{l}/edits',exist_ok=True);B=[[0,[]] for _ in range(int(sys.argv[4]) if len(sys.argv)>4 else 1)];S=[]
  if c=='site':
    for s in SF+['tables']:
      raw=open(sfile(s,l)).read();d=json.loads(raw);e=d if s!='tables' else json.load(open(sfile(s,'en')));P=list(all_(d,()) if s=='tables' else swalk(d,l))
      if json.dumps(d,ensure_ascii=False,indent=indent(raw)).strip()!=raw.strip():print('WARNING: layout of',s,'would change on writing')
      json.dump(P,open(f'{T}/{s}.idx','w'));t=u=''
      for i,p in enumerate(P):
        q=p
        if s!='tables':
          for j,k in enumerate(p):
            if k==l and 'en' in get(d,p[:j]):q=p[:j]+('en',)+p[j+1:];break
        t+=f"{i} [{'.'.join(map(str,p))}] {get(d,p)}".replace('\n','⏎')+'\n'
        try:u+=f'{i} {get(e,q)}'.replace('\n','⏎')+'\n'
        except (KeyError,IndexError,TypeError):u+=f'{i} (no English)\n'
      open(f'{T}/{s}.txt','w').write(t);open(f'{T}/{s}.en.txt','w').write(u);S.append((len(t),s))
  for f in sorted(glob.glob(f'{A}{c}/{l}/*.json')) if c!='site' else []:
    d=json.load(open(f));s=os.path.basename(f)[:-5];q=f'{A}{c}/en/{s}.json';e=json.load(open(q if os.path.exists(q) else f'{A}{c}/{s}.json'));P=list(walk(d))
    json.dump(P,open(f'{T}/{s}.idx','w'));t=u=''
    for i,p in enumerate(P):
      t+=f'{i} {tag(p)} {get(d,p)}'.replace('\n','⏎')+'\n'
      try:u+=f'{i} {get(e,p)}'.replace('\n','⏎')+'\n'
      except (KeyError,IndexError,TypeError):u+=f'{i} (no English)\n'
    open(f'{T}/{s}.txt','w').write(t);open(f'{T}/{s}.en.txt','w').write(u);S.append((len(t),s))
  for k,s in sorted(S,reverse=True):b=min(B);b[0]+=k;b[1].append(s)
  for i,b in enumerate(B,1):open(f'{W}/{l}/{c}-{i}.list','w').write(' '.join(sorted(b[1])));print(c,i,b[0]//1000,'k chars',len(b[1]),'guides')
elif m0=='check':check(l,c)
else:
  files=sys.argv[4:] if m0=='try' else sorted(glob.glob(f'{W}/{l}/edits/{c}-*.txt'))
  if m0=='apply' and os.path.exists(f'{T}/applied'):sys.exit('already applied: a second run would insert additions twice')
  N=r'\d(?:[\d,.:]*\d)?';L=lambda t:re.findall(r'\]\(([^)]+)\)',t)
  CC='USD EUR GBP THB JPY SGD INR PHP IDR VND KRW TWD MYR HKD MOP CNY RMB NPR LKR MVR KZT KGS UZS MNT BND BTN LAK KHR RM CLP CHF AUD CAD'.replace(' ','|')
  CU=lambda t:set(re.findall(r'\b(?:'+CC+r')\b|[¥€£₩₹฿]|\b[A-Z]{0,2}\$',t))
  docs={};EN={};ok=bad=skip=0
  for ef in files:
    s=None
    for ln,x0 in enumerate(open(ef),1):
      x0=x0.rstrip('\n')
      if not x0.strip():continue
      if x0.startswith('# '):s=x0[2:].strip();continue
      def no(m):
        global bad;bad+=1;print(f'{os.path.basename(ef)}:{ln} {s}: {m} | {x0[:80]}')
      m=re.match(r'(\d+) (.*)',x0)
      if not m or ' =>' not in x0:no('unreadable');continue
      r,_,fact=m[2].partition(' ## ');old,_,new=r.partition(' =>');new=new[1:] if new.startswith(' ') else new
      old=old.replace('⏎','\n');new=new.replace('⏎','\n');ix=f'{T}/{s}.idx'
      if not os.path.exists(ix):no('no such guide');continue
      P=json.load(open(ix));k=int(m[1])
      if k>=len(P):no('no such line');continue
      if s not in docs:docs[s]=json.load(open(sfile(s,l) if c=='site' else f'{A}{c}/{l}/{s}.json'))
      x=get(docs[s],P[k][:-1]);cur=x[P[k][-1]]
      if not old or cur.count(old)!=1:no(f'old text found {cur.count(old) if old else 0}x');continue
      z=re.sub('  +',' ',cur.replace(old,new)).strip()
      if not z:no('line would be empty');continue
      if z.count('**')!=cur.count('**'):no('number of ** changed');continue
      if z.count('|')!=cur.count('|') or z.count('\n')!=cur.count('\n'):no('table or line breaks changed');continue
      if L(z)!=L(cur):no('links changed');continue
      if re.findall(r'\{\w*\}',z)!=re.findall(r'\{\w*\}',cur):no('placeholder changed');continue
      if CU(z)!=CU(cur) and not fact:no(f'currency changed {CU(z)^CU(cur)}');continue
      a,b=Counter(re.findall(N,cur)),Counter(re.findall(N,z))
      if a!=b and not fact:no(f'numbers changed: lost {dict(a-b)} new {dict(b-a)}; add ## FACT why if meant');continue
      if s not in EN:EN[s]=dict(v.split(' ',1) for v in open(f'{T}/{s}.en.txt').read().split('\n') if ' ' in v)
      en=EN[s].get(str(k),'').replace('⏎','\n')
      if z==en.strip() and cur!=z and len(z)>12:skip+=1;continue
      if fact and 'iso' not in fact:
        nn=lambda q:set(re.findall(r'\d+',re.sub(r'(?<=\d)[.,\u00a0\u202f ](?=\d{3}\b)','',q)))
        miss=(nn(en)&nn(cur))-nn(z)
        if miss:no(f'number in the English lost: {sorted(miss)}; keep it in digits');continue
      if P[k]==['description'] and len(z)>170 and len(z)>len(cur):no('description over 170');continue
      if P[k]==['title'] and len(z)>len(cur)+8:no('page title much longer');continue
      x[P[k][-1]]=z;ok+=1
  print('ok',ok,'bad',bad,'skipped (would equal the English)',skip)
  if m0=='apply':
    if bad:sys.exit('fix the bad edits first; nothing written')
    for s,d in docs.items():
      fn=sfile(s,l) if c=='site' else f'{A}{c}/{l}/{s}.json';raw=open(fn).read();ind=indent(raw) if c=='site' else 2 if raw.startswith('{\n  "') else 1
      open(fn,'w').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else ''))
    open(f'{T}/applied','w').write(str(ok));check(l,c) if c!='site' else print('site written; the full build + validate come when all languages are united')
