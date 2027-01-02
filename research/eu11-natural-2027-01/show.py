# show.py LANG COUNTRY < error lines: print English and LANG text of each
import sys,re,json
A='/tmp/w/repo/asiavela/content/';l,c=sys.argv[1:3]
K={'p':'paragraphs','b':'bullets','q':'question','a':'answer','t':'table'}
for x in sys.stdin:
  m=re.match(r'ERROR \w+/([\w-]+): ([^ ]+): (.*)',x)
  if not m:continue
  print('##',m[1],m[2],m[3][:120])
  for L in('en',l):
    try:
      d=json.load(open(f'{A}{c}/{L}/{m[1]}.json'));
      for p in re.findall(r'[^.\[\]]+',m[2]):
        if p.isdigit():d=d[int(p)];continue
        q=re.fullmatch(r'([pb])(\d+)',p)
        if q:d=d[K[q[1]]][int(q[2])];continue
        d=d[p] if p in d else d[K[p]] if K.get(p) in d else d
      print(L,d if isinstance(d,str) else json.dumps(d,ensure_ascii=False)[:1500])
    except Exception as e:print(L,repr(e))
