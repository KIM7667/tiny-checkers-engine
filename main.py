import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4&1) for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
N=[]
for i in range(32):
 t=[]
 for k in range(4):
  r,f=R[i]+D[k][0],C[i]+D[k][1]
  t.append(r*4+f//2 if 0<=r<8 and 0<=f<8 else -1)
 N.append(tuple(t))
G={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
V=(0,100,300)
M=[0,2,2,0,1,4,4,1,2,6,6,2,3,8,8,3,4,10,10,4,6,12,12,6,9,15,15,9,14,20,20,14]
K=[0,1,1,0,1,3,3,1,2,4,4,2,3,6,6,3,3,6,6,3,2,4,4,2,1,3,3,1,0,1,1,0]
W=[(7-i//4)*4+i%4 for i in range(32)]
def q(i):return F[C[i]]+str(R[i]+1)
def P(s):
 b=[0]*32
 for i,c in enumerate(s.split()[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b
def A(b,c,p,s,h,o):
 v=0
 for d in G[p]:
  n=N[c][d]
  if n>=0 and b[n]*s<0:
   l=N[n][d]
   if l>=0 and b[l]==0:
    z=b[n];b[n]=0;b[c]=0;b[l]=p
    w=abs(p)==1 and ((s>0 and R[l]==7) or (s<0 and R[l]==0))
    if w:o.append(h+[l])
    else:A(b,l,p,s,h+[l],o)
    b[l]=0;b[n]=z;b[c]=p;v=1
 if not v and len(h)>1:o.append(h)
def E(b,s):
 m=[]
 for x,p in enumerate(b):
  if p*s>0:A(b,x,p,s,[x],m)
 if m:return m
 for x,p in enumerate(b):
  if p*s>0:
   for d in G[p]:
    n=N[x][d]
    if n>=0 and b[n]==0:m.append([x,n])
 return m
def Y(b,h,s):
 p=b[h[0]];b[h[0]]=0
 for a,c in zip(h,h[1:]):
  if abs(R[c]-R[a])==2:
   for d in range(4):
    n=N[a][d]
    if n>=0 and R[n]==(R[a]+R[c])//2 and C[n]==(C[a]+C[c])//2:b[n]=0;break
 l=h[-1]
 if abs(p)==1 and ((s>0 and R[l]==7) or (s<0 and R[l]==0)):p=2*s
 b[l]=p
def T(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=V[abs(p)]+(M[i] if p==1 else M[W[i]] if p==-1 else K[i] if p==2 else K[W[i]])
   t+=v if p>0 else -v
 return t*s
O=[0];L=[12000];H={};J={}
def S(b,s,d,a,e,y):
 O[0]+=1
 if O[0]>L[0]:raise Z()
 k=(bytes([x+2 for x in b]),s,d)
 n=H.get(k)
 if n is not None:
  c,f,m=n
  if f==0:return c
  if f==1 and c>=e:return c
  if f==-1 and c<=a:return c
 v=E(b,s)
 if not v:return -100000+y
 if d<=0:return Q(b,s,a,e)
 if len(v)==1:
  z=b[:];Y(z,v[0],s);return -S(z,-s,d-1,-e,-a,y+1)
 def r(m):
  z=10000 if n is not None and m==n[2] else 0
  for x,c in zip(m,m[1:]):
   if abs(R[c]-R[x])==2:z+=500
  if y in J and m==J[y]:z+=100
  return -z
 v.sort(key=r)
 w=-1000000;g=v[0];o=a
 for m in v:
  z=b[:];Y(z,m,s)
  c=-S(z,-s,d-1,-e,-a,y+1)
  if c>w:w=c;g=m
  if c>a:a=c
  if a>=e:J[y]=m;break
 f=0 if w<=o else 1 if w>=e else -1
 if len(H)<200000:H[k]=(w,f,g)
 return w
def Q(b,s,a,e):
 O[0]+=1
 if O[0]>L[0]:raise Z()
 t=T(b,s)
 if t>=e:return e
 if t>a:a=t
 v=E(b,s)
 if not any(abs(R[m[j+1]]-R[m[j]])==2 for m in v for j in range(len(m)-1)):return a
 for m in v:
  if not any(abs(R[m[j+1]]-R[m[j]])==2 for j in range(len(m)-1)):continue
  z=b[:];Y(z,m,s)
  c=-Q(z,-s,-e,-a)
  if c>=e:return e
  if c>a:a=c
 return a
class Z(Exception):pass
def B(b,s):
 v=E(b,s)
 if len(v)==1:return v[0]
 p=sum(1 for x in b if x)
 L[0]=6000 if p>=20 else 10000 if p>=12 else 16000
 H.clear();J.clear()
 w=v[0]
 k=bytes([x+2 for x in b])
 for d in range(1,13):
  O[0]=0
  try:
   S(b,s,d,-1000000,1000000,0)
   e=H.get((k,s,d))
   if e:w=e[2]
  except Z:break
 return w
def post(h,o):
 r=u.Request(U+h,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except u.HTTPError as e:sys.exit(f"{h}: HTTP {e.code} {e.read().decode(errors='replace')}")
def run():
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b=P(g["position"]);s=1 if g["colour"]=="black" else -1
   m=B(b,s);t="".join(q(i) for i in m)
   if t not in g["legal_moves"]:sys.exit(f"illegal {t} not in {g['legal_moves']} pos {g['position']}")
   g=post("/move",{"game":g["game"],"move":t})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":run()
