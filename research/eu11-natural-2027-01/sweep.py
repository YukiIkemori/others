import json,re,glob,collections,sys
CS=sys.argv[1].split();W='--write' in sys.argv
S={'sources','name','address','url','slug','keywords','query','mapQuery','routeMap','id','photos','review','intro','href'}
Cn=collections.Counter()
R=[(r'(?:Transportreiseführer|Verkehrsreiseführer|Verkehrsführer|Verkehrsguide|Transportguide)(?!s)','Verkehrsratgeber'),(r'(?:Einreise-Reiseführer|Einreiseführer|Einreiseguide)(?!s)','Einreise-Ratgeber'),
(r'Reisekostenführer(?!s)','Reisekosten-Ratgeber'),(r'(?:Unterkunftsguide|Unterkunftsratgeber|Unterkunftsführer)(?!s)','Unterkunfts-Ratgeber'),
(r'(?<=[\w)*”“]) ([;,])(?= )',r'\1'),(r'(?<=\w) \.(?= [A-ZÄÖÜ]|$)','.'),(r'\bLimousine-Bus\b','Flughafenbus'),(r'\ban Wochentagen\b','montags bis freitags'),(r'\bAn Wochentagen\b','Montags bis freitags'),
(r'\bTorzeiten\b','Einlasszeiten'),(r'Tal der Burgen','Tal der Schlösser'),(r'\beinfache Einreise\b','einmalige Einreise'),(r'\bWalboot','Walbeobachtungsboot'),
(r'\b([Ll])aut (Frankreich|Kanada|Großbritannien|Deutschland)(?= [a-zäöü(]|[.;)])(?! und | sowie | oder )',lambda m:m[1]+'aut '+{'Frankreich':'den französischen Reisehinweisen','Kanada':'den kanadischen Reisehinweisen','Großbritannien':'den britischen Reisehinweisen','Deutschland':'Auswärtigem Amt'}[m[2]])]
T=(r'\b((?:um|Um|gegen|Gegen|ab|Ab|bis) \d\d:\d\d)(?=[ .;)]|$)(?! (?:Uhr|bis|und \d|oder \d|–|-|\|))',r'\1 Uhr')
def fx(x):
  for p,r in R:
    x,n=re.subn(p,r,x);Cn[p[:40]]+=n
  if '|' not in x:x,n=re.subn(T[0],T[1],x);Cn['Uhr']+=n
  return x
def w(x):
  if isinstance(x,dict):return {a:(v if a in S else w(v)) for a,v in x.items()}
  if isinstance(x,list):return [w(v) for v in x]
  return fx(x) if isinstance(x,str) and ' ' in x else x
for c in CS:
  for f in glob.glob(f'/tmp/w/repo/asiavela/content/{c}/de/*.json'):
    raw=open(f).read();d=json.loads(raw);e=w(d)
    if W and e!=d:open(f,'w').write(json.dumps(e,ensure_ascii=False,indent=2 if raw.startswith('{\n  "') else 1)+('\n' if raw.endswith('\n') else ''))
for k,v in Cn.most_common():print(v,k)
