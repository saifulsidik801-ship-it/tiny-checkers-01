import json,os,sys,urllib.request,urllib.error
U=os.environ.get('MAKEFUN_ENV_URL','')
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+' HTTP '+str(e.code))
F='abcdefgh'
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d in range(4):
  a=r+(1 if d<2 else -1);c=f+(-1 if d%2==0 else 1)
  if 0<=a<8 and 0<=c<8:S[i][d]=a*4+(c>>1)
  a+=(1 if d<2 else -1);c+=(-1 if d%2==0 else 1)
  if 0<=a<8 and 0<=c<8:J[i][d]=a*4+(c>>1)
M=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 M[i]=r*6+(4 if 2<=f<=5 else 0)+(8 if r==0 else 0)
 K[i]=6 if 2<=f<=5 else 0
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+M[i]
  elif p==2:s+=300+K[i]
  elif p==3:s-=100+M[31-i]
  elif p==4:s-=300+K[31-i]
 return s
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def D(p,s):return(0,4)if p%2==0 else(0,2)if s==0 else(2,4)
def _c(b,i,p,s,pa,o):
 a,z=D(p,s);g=0
 for d in range(a,z):
  m=S[i][d];j=J[i][d]
  if m>=0 and j>=0 and b[m] and (b[m]-1)//2!=s and not b[j]:
   g=1;q=b[m];b[m]=0;b[i]=0
   if p==1 and j>=28:b[j]=2;o.append(tuple(pa+[j]));b[j]=0
   elif p==3 and j<4:b[j]=4;o.append(tuple(pa+[j]));b[j]=0
   else:b[j]=p;_c(b,j,p,s,pa+[j],o);b[j]=0
   b[i]=p;b[m]=q
 if not g and len(pa)>1:o.append(tuple(pa))
def caps(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:_c(b,i,p,s,[i],o)
 return o
def moves(b,s):
 c=caps(b,s)
 if c:return c,1
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   a,z=D(p,s)
   for d in range(a,z):
    j=S[i][d]
    if j>=0 and not b[j]:o.append((i,j))
 return o,0
def ap(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(a//4-z//4)==2:c[(a+z)//2+((a//4)&1)]=0
 t=m[-1]
 if p==1 and t>=28:c[t]=2
 elif p==3 and t<4:c[t]=4
 else:c[t]=p
 return c
INF=10**6;N=[0];BUD=20000;TT={}
class X(Exception):pass
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>BUD:raise X
 k=(bytes(b),s);e=TT.get(k)
 if e and e[0]>=d:
  _,f,v,mm=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 ms,cp=moves(b,s)
 if not ms:return -9998+pl
 if d<=0 and not cp:return ev(b)if s==0 else -ev(b)
 oa=a;bm=e[3]if e else None
 if bm and bm in ms:ms.remove(bm);ms.insert(0,bm)
 else:ms.sort(key=lambda m:(-len(m),m[0]))
 bs=-INF;bb=None
 for m in ms:
  v=-sr(ap(b,m),1-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bb=m
  if v>a:a=v
  if a>=be:break
 if abs(bs)<9000:TT[k]=(d,1 if a>=be else 0 if bs>oa else 2,bs,bb)
 return bs
def choose(b,s,legal):
 if len(TT)>200000:TT.clear()
 ms,cp=moves(b,s)
 if len(ms)==1:m=ms[0]
 else:
  N[0]=0;bm=ms[0]
  for d in range(2,18,2):
   try:
    a=-INF;bb=bm
    for x in ms:
     v=-sr(ap(b,x),1-s,d-1,-INF,-a,1)
     if v>a:a=v;bb=x
    bm=bb
   except X:break
  m=bm
 t=''.join(nm(i)for i in m)
 return t if t in legal else legal[0]
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b=['.bBwW'.index(c)for c in g['position'].split()[0]]
  g=post('/move',{'game':g['game'],'move':choose(b,0 if g['colour']=='black' else 1,g['legal_moves'])})
 print('game',g.get('game'),g.get('outcome'),'by',g.get('reason'),file=sys.stderr)
