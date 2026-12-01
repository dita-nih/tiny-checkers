import os,json as j,time as t,urllib.request as q
A=[];L=[]
for s in range(32):
 r,k=divmod(s,4);c=2*k+1 if r%2==0 else 2*k
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=y=-1;p,v=r+a,c+b;u,w=r+2*a,c+2*b
  if 0<=p<8 and 0<=v<8:x=p*4+((v-1)//2 if p%2==0 else v//2)
  if 0<=u<8 and 0<=w<8:y=u*4+((w-1)//2 if u%2==0 else w//2)
  A+=[x];L+=[y]
V=(2,2,2,2,5,5,5,5,10,13,13,10,15,18,18,15,20,23,23,20,25,28,28,25,30,30,30,30,35,35,35,35)
def I(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def U(B,w,s,x,a):
 N=list(B);i=w*2+(B[w*2+1]>>s&1);N[i]^=1<<s|1<<x
 if a>=0:N[2-2*w]&=~(1<<a);N[3-2*w]&=~(1<<a)
 if x//4==7-w*7 and not B[w*2+1]>>s&1:N[i]&=~(1<<x);N[w*2+1]|=1<<x
 return tuple(N)
def J(B,w,s,p,o):
 O=B[0]|B[1]|B[2]|B[3];Y=O^(B[w*2]|B[w*2+1]);f=0;h=B[w*2+1]>>s&1
 for d in(range(4)if h else(range(2)if w==0 else range(2,4))):
  a=A[s*4+d];l=L[s*4+d]
  if a>=0 and l>=0 and Y>>a&1 and not O>>l&1:
   f=1;N=U(B,w,s,l,a)
   if l//4==7-w*7:o.append((p+[l],N))
   else:J(N,w,l,p+[l],o)
 if not f and len(p)>1:o.append((p,B))
def G(B,w):
 C=[]
 for s in I(B[w*2]|B[w*2+1]):J(B,w,s,[s],C)
 if C:return C
 O=B[0]|B[1]|B[2]|B[3];R=[]
 for s in I(B[w*2]|B[w*2+1]):
  h=B[w*2+1]>>s&1
  for d in(range(4)if h else(range(2)if w==0 else range(2,4))):
   x=A[s*4+d]
   if x>=0 and not O>>x&1:R.append(([s,x],U(B,w,s,x,-1)))
 return R
def E(B):return 100*(B[0].bit_count()-B[2].bit_count())+275*(B[1].bit_count()-B[3].bit_count())+sum(V[s]for s in I(B[0]))-sum(V[31-s]for s in I(B[2]))
N=[0];LM=12000;TT={};MT=100000
def S(B,w,d,a,b,p):
 N[0]+=1
 if N[0]>LM:raise ValueError
 m=G(B,w)
 if not m:return -MT+p
 if d<=0:
  c=[x for x in m if abs(x[0][1]//4-x[0][0]//4)==2]
  if c:m=c
  else:return E(B)if w==0 else-E(B)
 e=TT.get((B,w))
 if e:m.sort(key=lambda x:(x[0]!=e,-len(x[0])))
 else:m.sort(key=lambda x:-len(x[0]))
 bv=-MT-1;bm=None
 for pa,nB in m:
  v=-S(nB,1-w,d-1,-b,-a,p+1)
  if v>bv:bv=v;bm=pa
  if v>a:a=v
  if a>=b:break
 if len(TT)<300000:TT[(B,w)]=bm
 return bv
def M(B,w):
 N[0]=0;bt=None;d=1
 try:
  while 1:
   S(B,w,d,-MT-1,MT+1,0);bt=TT.get((B,w))
   d+=1
 except ValueError:pass
 if bt is None:
  m=G(B,w);bt=m[0][0] if m else None
 return bt
def Y(p):return ''.join(chr(97+(2*(s%4)+1 if(s//4)%2==0 else 2*(s%4)))+str(8-s//4)for s in p)
def H(u,b):
 try:
  r=q.Request(u,data=j.dumps(b).encode(),headers={'Content-Type':'application/json'})
  with q.urlopen(r,timeout=5)as x:return j.loads(x.read().decode())
 except Exception:return None
def D(p):
 B=[0,0,0,0];a=(p or'').split()
 if len(a)<2 or len(a[0])<32:return None,0
 for i,c in enumerate(a[0]):
  if c!='.':B[2*(c in'bB')+(c<'a')]|=1<<28-i//4*4+i%4
 return tuple(B),1 if a[1]=='b'else 0
def RN(u):
 u=u.rstrip('/');f=0
 while 1:
  s=H(u+'/game',{})
  if not isinstance(s,dict):t.sleep(.3);continue
  if s.get('status')=='done':return
  if s.get('status')!='your_move':f=0;t.sleep(.2);continue
  B,w=D(s.get('position',''))
  if B is None:t.sleep(.3);continue
  mv=M(B,w)
  if mv is None:H(u+'/resign',{'game':s.get('game')});continue
  m=Y(mv);L=s.get('legal_moves')
  if L and m not in L:m=L[0]
  if H(u+'/move',{'game':s.get('game'),'move':m})is None:
   f+=1
   if f>2:H(u+'/resign',{'game':s.get('game')});f=0
  else:f=0
u=os.environ.get('MAKEFUN_ENV_URL','')
if u:RN(u)
