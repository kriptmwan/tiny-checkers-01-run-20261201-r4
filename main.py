import json,os,random,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
BUD=20000;M=10000
NN=[0];HH=[0];TT,K={},{};GN=[0];RL=[]
A=StopIteration
T=[[[]for _ in range(32)]for _ in range(4)];S1,S0,J1,J0=T
def q(r,f):return r*4+(f-r%2)//2
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 for d in(-1,1):
  if 0<=f+d<8:
   if r<7:S1[i].append(q(r+1,f+d))
   if r>0:S0[i].append(q(r-1,f+d))
  if 0<=f+2*d<8:
   if r<6:
    l=q(r+2,f+2*d);J1[i].append((l,q(r+1,f+d)))
   if r>1:
    l=q(r-2,f+2*d);J0[i].append((l,q(r-1,f+d)))
R=random.Random(987654321)
ZO=[[R.getrandbits(64)for _ in range(32)]for _ in range(5)];SK=R.getrandbits(64)
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p:
   r=i//4
   if abs(p)==1:
    w=r if p>0 else 7-r;v=100+w*3
   else:v=181-abs((i%4)*2+r%2-3)-abs(r-3)
   t+=v*(p>0 or -1)
 return s*t
def cp(B,s):
 R=[]
 def df(i,pa):
  J=J1[i]+J0[i] if abs(B[i])==2 else J1[i] if s>0 else J0[i];e=0
  for l,m in J:
   if B[m]*s<0 and not B[l]:
    e=1;p=B[i];c=B[m];B[i]=0;B[m]=0
    cr=abs(p)==1 and l//4==(7,0)[s<0]
    B[l]=2*s if cr else p
    R.append(pa+(l,))if cr else df(l,pa+(l,))
    B[l]=0;B[m]=c;B[i]=p
  if pa[1:]and not e:R.append(pa)
 for i,p in enumerate(B):
  p*s>0 and df(i,(i,))
 return R
def gn(B,s):
 c=cp(B,s)
 if c:return c
 return[(i,l)for i,p in enumerate(B)if p*s>0 for l in(S1[i]+S0[i] if abs(p)==2 else S1[i] if s>0 else S0[i])if not B[l]]
def od(mv,tm,pl):
 mv.sort(key=lambda m:-(K.get(m,0)+(500 if K.get(pl)==m else 0)+(10**9 if tm and m==tm else 0)+(1000*(len(m)+(abs(m[0]-m[1])>6)))))
 return mv
def ap(B,m,o=None):
 if o:
  cs,cr,p,e=o;B[m[-1]]=0;B[m[0]]=p
  for w,v in cs:B[w]=v
 else:
  p=B[m[0]];cs=[]
  for a,b in zip(m,m[1:]):
   if abs(a-b)>6:w=a+(b-a)//2+a//4%2;cs.append((w,B[w]));B[w]=0
  B[m[0]]=0
  cr=abs(p)==1 and m[-1]//4==(7,0)[p<0]
  e=2*(p>0 or -1)if cr else p
  B[m[-1]]=e
 HH[0]^=ZO[p+2][m[0]]
 for w,v in cs:HH[0]^=ZO[v+2][w]
 HH[0]^=ZO[e+2][m[-1]];HH[0]^=SK
 return cs,cr,p,e
def aj(v,p):return v-p if v>9000 else v+p if v<-9000 else v
def sr(B,s,d,a,b,pl):
 global TT
 NN[0]+=1
 if NN[0]>BUD:raise A()
 if RL.count(HH[0])>1:return 0
 if d>0:
  k=HH[0];e=TT.get(k);a0=a
  if e and e[0]>=d:
   v=aj(e[2],pl)
   if e[1]==0:return v
   a=max(a,v)if e[1]==1 else a;b=min(b,v)if e[1]==2 else b
   if a>=b:return v
 mv=gn(B,s)
 if not mv:return -M+pl
 if d<=0:
  if len(mv[0])==2 and abs(mv[0][0]-mv[0][1])<6:return ev(B,s)
 else:mv=od(mv,e[3] if e else None,pl)
 be=-M-1;bm=None
 for j,m in enumerate(mv):
  o=ap(B,m);RL.append(HH[0])
  x=-sr(B,-s,d-1,-b,-a,pl+1)if j==0 else -sr(B,-s,d-1,-a-1,-a,pl+1)
  if j and a<x<b:x=-sr(B,-s,d-1,-b,-a,pl+1)
  RL.pop();ap(B,m,o)
  if x>be:be=x;bm=m
  if be>a:a=be
  if a>=b:
   K[pl]=m;K[m]=K.get(m,0)+d*d
   break
 if d<=0:return be
 if len(TT)>2**18:TT={k:v for k,v in TT.items() if v[4]<GN[0]}
 v=aj(be,-pl)
 if not e or e[4]<GN[0] or e[0]<=d:TT[k]=(d,(be>=b)+2*(be<=a0),v,bm,GN[0])
 return be
def rt(B,s,ms,d,a,b):
 nb=ms[0];ns=-M-1
 for j,m in enumerate(ms):
  o=ap(B,m);RL.append(HH[0])
  x=-sr(B,-s,d-1,-b,-a,1)if j==0 else -sr(B,-s,d-1,-a-1,-a,1)
  if j and a<x<b:x=-sr(B,-s,d-1,-b,-a,1)
  RL.pop();ap(B,m,o)
  if x>ns:ns=x;nb=m
  if ns>a:a=ns
 return nb,ns
def ch(B,s,lg):
 h=SK if s<0 else 0
 for i,p in enumerate(B):h^=ZO[p+2][i]if p else 0
 HH[0]=h;GN[0]+=1;NN[0]=0;RL[:]=[h]
 ms=[tuple(q(int(b)-1,ord(a)-97)for a,b in zip(m[::2],m[1::2]))for m in lg]
 best=ms[0];sc=0;d=0
 while NN[0]<BUD:
  d+=1
  try:
   w=50 if d>=3 else M+1
   nb,ns=rt(B,s,ms,d,sc-w,sc+w)
   if abs(ns-sc)>=w:nb,ns=rt(B,s,ms,d,-M-1,M+1)
   best=nb;sc=ns
  except A:break
 return lg[ms.index(best)]
def post(p,y):
 try:
  with u.urlopen(u.Request(U+p,json.dumps(y).encode(),{"content-type":"application/json"}))as x:return json.load(x)
 except Exception:return{"status":"err"}
g=post("/game",{})
while g.get("status")=="your_move":
 f=g["position"].split();gm=g["game"]
 B=[[0,1,2,-1,-2]["bBwW".find(c)+1]for c in f[0]]
 s=2*(f[1]=="b")-1
 g=post("/move",{"game":gm,"move":ch(B,s,g["legal_moves"])})
 if g.get("status")=="err":g=post("/resign",{"game":gm})
 if g.get("status")!="your_move":g=post("/game",{})
