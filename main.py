import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
SN=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
JM=[];ST=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;j=[];s=[]
 for dr in(-1,1):
  for df in(-1,1):
   r2=r+dr;f2=f+df
   if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0:
    k=r2*4+(f2//2 if r2%2==0 else (f2-1)//2);s.append(k)
    r3=r+2*dr;f3=f+2*df
    if 0<=r3<8 and 0<=f3<8:
     k2=r3*4+(f3//2 if r3%2==0 else (f3-1)//2);j.append((k,k2))
 JM.append(j);ST.append(s)
VA=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i//4;c=3 if i%4 in(1,2) else 0
 VA[1][i]=100+5*r+c+(5 if r==0 else 0)
 VA[2][i]=260+c
 VA[3][i]=-(100+5*(7-r)+c+(5 if r==7 else 0))
 VA[4][i]=-(260+c)
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:t+=VA[p][i]
 return t
def dfs(b,i,p,pa,ca,out,s):
 mv=False
 for m,l in JM[i]:
  q=b[m]
  if q and (q<=2)!=(s==0) and b[l]==0 and (p%2==0 or (s==0 and l>i) or (s==1 and l<i)):
   nb=b[:];nb[i]=0;nb[m]=0;np=p
   if p==1 and l>=28:np=2
   if p==3 and l<4:np=4
   nb[l]=np
   if np!=p:out.append((tuple(pa+[l]),tuple(ca+[m])));mv=True;continue
   mv=True;dfs(nb,l,np,pa+[l],ca+[m],out,s)
 if not mv and ca:out.append((tuple(pa),tuple(ca)))
def gen(b,s):
 me=(1,2) if s==0 else(3,4);out=[]
 for i,p in enumerate(b):
  if p in me:dfs(b,i,p,[i],[],out,s)
 if out:return out
 for i,p in enumerate(b):
  if p in me:
   for k in ST[i]:
    if b[k]==0 and(p%2==0 or(s==0 and k>i)or(s==1 and k<i)):out.append(((i,k),()))
 return out
def apply(b,pa,ca):
 nb=b[:];p=nb[pa[0]];nb[pa[0]]=0
 for m in ca:nb[m]=0
 if p==1 and pa[-1]>=28:p=2
 if p==3 and pa[-1]<4:p=4
 nb[pa[-1]]=p;return nb
N=[0];BUD=20000;TT={}
class AB(Exception):pass
def sr(b,s,d,a,be,pl,nc,q):
 N[0]+=1
 if N[0]>BUD:raise AB
 if nc>=40 or pl>=400:return 0
 k=bytes(b)+bytes([s]);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=gen(b,s)
 if not ms:return -9999+pl
 if d<=0:
  st=ev(b) if s==0 else -ev(b)
  caps=[m for m in ms if m[1]]
  if not caps or q>=10:return st
  a=max(a,st)
  if a>=be:return a
  ms=caps;d=0
 else:ms=sorted(ms,key=lambda m:(-len(m[1]),-(m[0][-1]>=28 if s==0 else m[0][-1]<4)))
 best=-99999;bm=None;fl=2;a0=a
 for pa,ca in ms:
  nb=apply(b,pa,ca);v=-sr(nb,1-s,d-1,-be,-a,pl+1,0 if ca else nc+1,q+1 if d<=0 else 0)
  if v>best:best=v;bm=(pa,ca)
  if best>a:a=best
  if a>=be:fl=1;break
 if fl!=1:fl=0 if best>a0 else 2
 TT[k]=(d,fl,best,bm)
 return best
def parse(pos):
 f=pos.split();b=[0]*32
 for i,ch in enumerate(f[0]):
  b[i]={'b':1,'B':2,'w':3,'W':4}.get(ch,0)
 return b,0 if f[1]=='b' else 1,int(f[2])
def choose(b,s,legal,nc):
 if len(legal)==1:return legal[0]
 lm={}
 for mv in legal:
  idx=[]
  for j in range(0,len(mv),2):
   sq=mv[j:j+2];idx.append(SN.index(sq))
  lm[tuple(idx)]=mv
 N[0]=0;TT.clear();best=None
 try:
  for d in range(1,13):
   ms=gen(b,s)
   ms=sorted(ms,key=lambda m:(-len(m[1]),))
   bb=-99999;cur=None
   for pa,ca in ms:
    nb=apply(b,pa,ca);v=-sr(nb,1-s,d-1,-99999,99999,1,0 if ca else nc+1,0)
    if v>bb:bb=v;cur=(pa,ca)
   if cur:best=cur
 except AB:pass
 if best and best[0] in lm:return lm[best[0]]
 return legal[0]
def post(p,bo):
 r=u.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,s,nc=parse(g["position"])
  mv=choose(b,s,g["legal_moves"],nc)
  g=post("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g.get('outcome')} by {g.get('reason')}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
