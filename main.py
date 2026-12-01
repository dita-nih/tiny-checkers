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
def H(u,b=None):
 try:
  r=u if b is None else q.Request(u,data=j.dumps(b).encode(),headers={'Content-Type':'application/json'})
  with q.urlopen(r,timeout=5)as x:y=x.read().decode()
 except Exception:return None
 try:return j.loads(y)
 except Exception:return y if y.strip()else None
C={'r':0,'R':1,'b':0,'B':1,'w':2,'W':3}
def D(v):
 if isinstance(v,dict):
  for k in('board',):
   if k in v:return D(v[k])
  return None,None
 if isinstance(v,list)and isinstance(v[0],(list,str)):
  B=[0,0,0,0]
  for r in range(8):
   for c in range(8):
    if(r+c)%2 and v[r][c]in C:B[C[v[r][c]]]|=1<<(r*4+((c-1)//2 if r%2==0 else c//2))
  return tuple(B),None
 return None,None
W={'red':0,'r':0,'black':0,'b':0,'dark':0,'white':1,'w':1,'light':1}
def RN(u):
 B=None;k=0;g=None;po=None;u=u.rstrip('/')
 while True:
  s=None
  for u2 in((g,)if g else(u,u+'/state',u+'/game')):
   s=H(u2)
   if s is not None:g=u2;break
  if s is None:return
  b,w=D(s) if isinstance(s,(dict,list))else(None,None)
  if isinstance(b,tuple):B=b
  ov=False
  if isinstance(s,dict):
   for kk in('turn','side','to_move','color'):
    v=s.get(kk)
    if isinstance(v,str)and v.lower()in W:w=W[v.lower()];break
   ov=any(s.get(kk)is True for kk in('done','over','game_over'))or s.get('status')in('done','finished','over','win','loss','draw','resigned','ended')or s.get('winner')is not None
  if ov:
   k+=1
   if k>=3:return
   t.sleep(.3);continue
  k=0
  if B is None:t.sleep(.3);continue
  if w is None:w=0
  mv=M(B,w)
  if mv is None:t.sleep(.3);continue
  r=None
  for u2 in([po or u,u+'/move']):
   r=H(u2,{'move':Y(mv)})
   if r is not None:po=u2;break
  if r is not None:
   b2=D(r)[0]if isinstance(r,(dict,list))else None
   if isinstance(b2,tuple):B=b2
  else:t.sleep(.2)
u=os.environ.get('MAKEFUN_ENV_URL','')
if u:RN(u)
