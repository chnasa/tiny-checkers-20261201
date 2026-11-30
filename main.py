import json,os,sys,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
M=100000
K=200
T=0
S=[[(r+a)*4+(f+b)//2 if 0<=r+a<8 and 0<=f+b<8 and(r+a+f+b)%2==0 else -1 for a,b in((1,-1),(1,1),(-1,-1),(-1,1))]for q in range(32)for r in[q//4]for f in[q%4*2+r%2]]
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
D=((0,1),(2,3),(0,1,2,3),(0,1,2,3))
G=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
def j(q,e,d,o,t,a,s,v,C,p):
 y=0
 for x in d:
  n=S[q][x];z=S[n][x] if n>=0 and t>>n&1 else -1
  if z<0 or o>>z&1:continue
  y=1;c=a|1<<n
  if not e and C>>z&1:v.append((s|z<<5|1024,c,p+(z,)))
  else:j(z,e,d,o&~(1<<n),t&~(1<<n),c,s,v,C,p+(z,))
 if not y and a:v.append((s|q<<5,a,p))
def g(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;C=15<<28-28*s;v=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;e=k>>q&1;d=D[e*2+s];j(q,e,d,o&~l,t,0,q,v,C,(q,))
 if v:return list(dict.fromkeys(v))
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;e=k>>q&1;d=D[e*2+s]
  for x in d:
   n=S[q][x]
   if n>=0 and not o>>n&1:v.append((q|n<<5|1024 if not e and C>>n&1 else q|n<<5,0,(q,n)))
 return v
def v(b,w,k,s):
 a=p=0
 for m,u in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;e=k>>q&1;q=q if u>0 else 31-q;a+=u*(K if e else 100);p+=u*(G[q]if e else P[q])
 n=b.bit_count()+w.bit_count();c=a+p+a*(24-n)//96
 return c if s==0 else -c
def mk(b,w,k,i,mv,c):
 f=mv&31;t=mv>>5&31;e=k>>f&1;n=e or mv>>10&1
 if i==0:B=(b^1<<f)|1<<t;W=w&~c
 else:W=(w^1<<f)|1<<t;B=b&~c
 z=k&~c
 if e:z^=(1<<f)|(1<<t)
 elif n:z|=1<<t
 return B,W,z
def Z(a,b):return a-b if a>M-128 else a+b if a<-M+128 else a
class H:
 def __init__(s):
  s.N=0;s.a=0;s.t={};s.l=[-1]*258;s.h=[0]*2048
 def n(s,b,w,k,i,d,A,B,p,q,y):
  s.N+=1
  if s.L and s.N>=s.L:s.a=1;return 0
  if q>=40:return 0
  z=g(b,w,k,i)
  if not z:return -M+p
  if y>=400:return 0
  if d<=0 and not z[0][1]:return v(b,w,k,i)
  if d<0:d=0
  u=(b,w,k,i,q,y if y>272 else 0);e=s.t.get(u);X=-1;Y=0
  if e:
   X,Y,r,D,f=e
   if D>=d:
    t=Z(r,p)
    if f==1 or f==2 and t>=B or f==3 and t<=A:return t
  o=[]
  for mv,c,_ in z:
   if mv==X and c==Y:t=600000
   elif c:t=500000+c.bit_count()*8
   elif mv&1024:t=400000
   elif mv==s.l[p*2]:t=300001
   elif mv==s.l[p*2+1]:t=300000
   else:t=s.h[i*1024+(mv&1023)]
   o.append((-t,mv,c))
  o.sort();A0=A;B2=-M-1;W2,C2=z[0][:2]
  for _,mv,c in o:
   r=-s.n(*mk(b,w,k,i,mv,c),i^1,d-1,-B,-A,p+1,0 if c else q+1,y+1)
   if s.a:return 0
   if r>B2:B2,W2,C2=r,mv,c
   if r>A:A=r
   if A>=B:
    if not c and not mv>>10&1:
     if s.l[p*2]!=mv:s.l[p*2+1]=s.l[p*2];s.l[p*2]=mv
     s.h[i*1024+(mv&1023)]+=d*d+1
    break
  f2=3 if B2<=A0 else 2 if B2>=B else 1
  r=Z(B2,-p)
  s.t[u]=(W2,C2,r,d,f2)
  return B2
 def r(s,b,w,k,i,q,y):
  z=g(b,w,k,i)
  if len(z)==1:return z[0]
  o=[(mv,c,0,p)for mv,c,p in z];B2=o[0][:2];s.L=0;s.N=0
  for d in range(1,65):
   s.L=0 if d==1 else 24000 if T<8e6 else 8000
   A=-M-1;O=[]
   for mv,c,_,p in o:
    r=-s.n(*mk(b,w,k,i,mv,c),i^1,d-1,-M-1,-A,1,0 if c else q+1,y+1)
    if s.a:break
    O.append((r,mv,c,p))
    if r>A:A=r
   if s.a:break
   O.sort(key=lambda t:-t[0]);o=[(mv,c,r,p)for r,mv,c,p in O];B2=o[0][:2];s.d=d
   if o[0][2]>=M-128:break
  return B2[0],B2[1],o[0][3]
def parse(p):
 a=p.split();b=w=k=0
 for i,ch in enumerate(a[0]):
  if ch!=".":
   if ch in"bB":b|=1<<i
   else:w|=1<<i
   if ch in"BW":k|=1<<i
 return b,w,k,a[1]=="w",int(a[2])
def post(p,d):
 q=R.Request(U+p,json.dumps(d).encode())
 with R.urlopen(q) as r:return json.load(r)
if __name__=="__main__":
 while 1:
  Q=post("/game",{})
  if Q["status"]=="done":break
  while Q["status"]=="your_move":
   b,w,k,s,q=parse(Q["position"])
   try:
    h=H();mv,c,p=h.r(b,w,k,s,q,Q["plies"]);T+=h.N
    m="".join("abcdefgh"[(x%4)*2+(x//4)%2]+str(x//4+1)for x in p)
   except Exception:
    m=Q["legal_moves"][0]
   try:Q=post("/move",{"game":Q["game"],"move":m})
   except Exception:Q=post("/move",{"game":Q["game"],"move":Q["legal_moves"][0]})
 print("done",Q.get("wins"),Q.get("draws"),Q.get("losses"),file=sys.stderr)
