import json as j,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
S=[];J=[]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;s=[];z=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+d;b=f+e;s.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
  a=r+2*d;b=f+2*e;z.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
 S.append(tuple(s));J.append(tuple(z))
A=[0,0,2,4,7,11,16,0]
M=[0]*32;G=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 M[q]=A[r]+3*(1<r<6 and 1<f<6)-(f in(0,7))+4*(r==5)+8*(r==6)+(8*(f in(2,6))+4*(f==4))*(r==0)
 G[q]=3*(min(f,7-f)+min(r,7-r))-6
M=tuple(M);G=tuple(G)
B=W=K=D=Q=P=0
N=Z=L=0
T={}
Y=[[0]*2 for _ in range(128)]
H=[0]*2048
O=[]
def P_(p):
 global B,W,K,D,Q
 a=p.split();B=W=K=0
 for i,c in enumerate(a[0]):
  x=1<<i;B|=x*(c in'bB');W|=x*(c in'wW');K|=x*c.isupper()
 D=a[1]=='w';Q=int(a[2])
def V(n):
 m=p=0;v=B
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l
  if K>>q&1:m+=175;p+=G[q]
  else:m+=100;p+=M[q]
 v=W
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l
  if K>>q&1:m-=175;p-=G[31-q]
  else:m-=100;p-=M[31-q]
 s=m+p+m*(24-(B|W).bit_count())//96
 if D:s=-s
 return s+3*n
def U(a,b,w,t):
 v=a|(b<<5)|(w<<10)
 if(v,t)not in O:O.append((v,t))
def R(a,q,k,g,o,t,w,c):
 y=0
 for d in g:
  l=J[q][d];n=S[q][d]
  if l>=0 and not(o>>l&1)and(t>>n&1):
   y=1;u=w|(1<<n)
   if not k and c>>l&1:U(a,l,1,u)
   else:R(a,l,k,g,o&~(1<<n),t&~(1<<n),u,c)
 if not y and w:U(a,q,0,w)
def g():
 global O
 u,t=(W,B)if D else(B,W);o=B|W;c=0xF0000000>>28*D;O=[]
 v=u
 while v:
  q=(v&-v).bit_length()-1;v&=v-1
  k=K>>q&1;g_=range(4)if k else(D*2,D*2+1)
  R(q,q,k,g_,o&~(1<<q),t,0,c)
 if O:return O
 v=u
 while v:
  q=(v&-v).bit_length()-1;v&=v-1
  k=K>>q&1;g_=range(4)if k else(D*2,D*2+1)
  for d in g_:
   z=S[q][d]
   if z>=0 and not o>>z&1:O.append((q|(z<<5)|(1<<10 if not k and c>>z&1 else 0),0))
 return O
def mk(v,c):
 global B,W,K,D,Q,P
 f=v&31;t=v>>5&31;w=K>>f&1;n=w or v>>10&1
 if D==0:B^=1<<f|1<<t;W&=~c
 else:W^=1<<f|1<<t;B&=~c
 K&=~c
 if w:K^=1<<f|1<<t
 elif n:K|=1<<t
 Q=0 if c else Q+1;D^=1;P+=1
def s(d,a,b,p):
 global N,Z,B,W,K,D,Q,P
 N+=1
 if L and N>=L:Z=1;return 0
 if Q>=40:return 0
 m=g()
 if not m:return -100000+p
 if P>=400:return 0
 y=m[0][1]!=0
 if d<=0 and not y:return V(len(m))
 k=B|(W<<32)|(K<<64)|(D<<96)|(Q<<97)
 e=T.get(k);x=-1;z=0
 if e:
  x,z=e[3],e[4]
  if e[0]>=d:
   v=e[1]
   if v>99800:v-=p
   elif v<-99800:v+=p
   if e[2]==1:return v
   if e[2]==2 and v>=b:return v
   if e[2]==3 and v<=a:return v
 o=[]
 for v,c in m:
  if v==x and c==z:w=6e9
  elif c:w=5e9+c.bit_count()*8+(c&K).bit_count()*4+(v>>10&1)
  elif v>>10&1:w=4e9
  elif v|(c<<11)==Y[p][0]:w=3e9+1
  elif v|(c<<11)==Y[p][1]:w=3e9
  else:w=H[D*1024+(v&1023)]
  o.append((-w,v,c))
 o.sort();a0=a;f=-1e9;u,h=o[0][1:];r=(B,W,K,D,Q,P)
 for _,v,c in o:
  mk(v,c);w=-s(d-1,-1e9,-a,p+1);B,W,K,D,Q,P=r
  if Z:return 0
  if w>f:f=w;u=v;h=c
  if w>a:a=w
  if a>=b:
   if not c and not v>>10&1:
    if v|(c<<11)!=Y[p][0]:Y[p][1]=Y[p][0];Y[p][0]=v|(c<<11)
    H[D*1024+(v&1023)]+=d*d+1
   break
 v=f
 if v>99800:v+=p
 elif v<-99800:v-=p
 T[k]=(d,v,3 if f<=a0 else 2 if f>=b else 1,u,h)
 return f
def R_():
 global N,Z,L,B,W,K,D,Q,P
 m=g()
 if len(m)==1:return m[0]
 o=[(0,v,c)for v,c in m];b=o[0]
 for d in range(1,65):
  L=6000*(d>1);N=0;Z=0;a=-1e9;r=[]
  v0=(B,W,K,D,Q,P)
  for _,v,c in o:
   mk(v,c);w=-s(d-1,-1e9,-a,1);B,W,K,D,Q,P=v0
   if Z:break
   r.append((-w,v,c))
   if w>a:a=w
  if Z:break
  r.sort();o=r;b=(o[0][1],o[0][2])
 return b
def q(n):
 return(ord(n[1])-49)*4+(ord(n[0])-97)//2
def ch(l):
 v,c=R_();f=v&31;t=v>>5&31
 for x in l:
  s=[q(x[i:i+2])for i in range(0,len(x),2)];z=0
  for a,b in zip(s,s[1:]):
   if b in J[a]:z|=1<<S[a][J[a].index(b)]
  if s[0]==f and s[-1]==t and z==c:return x
 return l[0]
def po(a,b):
 r=u.Request(E+a,j.dumps(b).encode(),{"content-type":"application/json"})
 with u.urlopen(r)as x:return j.load(x)
while 1:
 a=po("/game",{})
 if a["status"]=="done":break
 while a["status"]=="your_move":
  P_(a["position"]);P=a["plies"];a=po("/move",{"game":a["game"],"move":ch(a["legal_moves"])})
