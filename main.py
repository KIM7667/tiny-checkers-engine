import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4&1)for i in range(32)]
N=[]
for i in range(32):
 t=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  r,f=R[i]+a,C[i]+b
  t.append(r*4+f//2 if 0<=r<8 and 0<=f<8 else -1)
 N.append(tuple(t))
M=(0,0,0,0,1,2,2,1,2,4,4,2,3,6,6,3,5,8,8,5,8,12,12,8,12,16,16,12,0,0,0,0)
K=(0,1,1,0,1,3,3,1,2,4,4,2,3,6,6,3,3,6,6,3,2,4,4,2,1,3,3,1,0,1,1,0)
W=[(7-i//4)*4+i%4 for i in range(32)]
def q(i):return "abcdefgh"[C[i]]+str(R[i]+1)
def P(s):
 b=[0]*32
 for i,c in enumerate(s.split()[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b
def G(p,s):return(0,1,2,3)if abs(p)==2 else(0,1)if s>0 else(2,3)
def J(b,i,p,s,h,o):
 v=0
 for d in G(p,s):
  n=N[i][d]
  if n>=0 and b[n]*s<0:
   l=N[n][d]
   if l>=0 and not b[l]:
    z=b[n];b[n]=0;b[i]=0;b[l]=p
    if abs(p)==1 and((s>0 and R[l]==7)or(s<0 and R[l]==0)):o.append(h+[l])
    else:J(b,l,p,s,h+[l],o)
    b[l]=0;b[n]=z;b[i]=p;v=1
 if not v and len(h)>1:o.append(h)
def E(b,s):
 m=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,p,s,[i],m)
 if m:return m
 for i,p in enumerate(b):
  if p*s>0:
   for d in G(p,s):
    n=N[i][d]
    if n>=0 and not b[n]:m.append([i,n])
 return m
def Y(b,m,s):
 p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(R[c]-R[a])==2:b[(R[a]+R[c])//2*4+(C[a]+C[c])//2//2]=0
 l=m[-1]
 if abs(p)==1 and((s>0 and R[l]==7)or(s<0 and R[l]==0)):p*=2
 b[l]=p
def T(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+M[i]
  elif p==-1:t-=100+M[W[i]]
  elif p==2:t+=300+K[i]
  elif p==-2:t-=300+K[W[i]]
 return t*s
O=[0];L=[6000];H={};K2={}
class Z(Exception):pass
def S(b,s,d,a,e,y):
 O[0]+=1
 if O[0]>L[0]:raise Z
 k=(bytes([x+2 for x in b]),s,d);n=H.get(k)
 if n:
  c,f,g=n
  if f==0:return c
  if f==1 and c>=e:return c
  if f==-1 and c<=a:return c
 v=E(b,s)
 if not v:return-99999+y
 if d<=0:return Q(b,s,a,e)
 if len(v)==1:
  z=b[:];Y(z,v[0],s);return-S(z,-s,d-1,-e,-a,y+1)
 def r(m):
  z=10000 if n and m==n[2] else 0
  if abs(R[m[1]]-R[m[0]])==2:z+=400*len(m)
  if abs(b[m[0]])==1 and R[m[-1]]in(0,7):z+=150
  if K2.get(y)==m:z+=90
  return-z
 v.sort(key=r);w=-999999;g=v[0];o=a
 for m in v:
  z=b[:];Y(z,m,s);c=-S(z,-s,d-1,-e,-a,y+1)
  if c>w:w=c;g=m
  if c>a:a=c
  if a>=e:K2[y]=m;break
 f=0 if w<=o else 1 if w>=e else-1
 if len(H)<200000:H[k]=(w,f,g)
 return w
def Q(b,s,a,e):
 O[0]+=1
 if O[0]>L[0]:raise Z
 v=E(b,s)
 if not v:return-99999
 t=T(b,s)
 if t>=e:return e
 if t>a:a=t
 for m in v:
  if abs(R[m[1]]-R[m[0]])==2:
   z=b[:];Y(z,m,s);c=-Q(z,-s,-e,-a)
   if c>=e:return e
   if c>a:a=c
 return a
def B(b,s):
 v=E(b,s)
 if len(v)==1:return v[0]
 p=sum(1 for x in b if x);L[0]=6000 if p>=20 else 10000 if p>=12 else 16000
 H.clear();K2.clear();w=v[0];k=bytes([x+2 for x in b])
 for d in range(1,13):
  O[0]=0
  try:
   S(b,s,d,-999999,999999,0);e=H.get((k,s,d))
   if e:w=e[2]
  except Z:break
 return w
def post(h,o):
 r=u.Request(U+h,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except u.HTTPError as e:sys.exit(h+" HTTP "+str(e.code))
def run():
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b=P(g["position"]);s=1 if g["colour"]=="black" else-1;m=B(b,s);t="".join(q(i)for i in m)
   if t not in g["legal_moves"]:sys.exit("illegal "+t)
   g=post("/move",{"game":g["game"],"move":t})
if __name__=="__main__":run()
