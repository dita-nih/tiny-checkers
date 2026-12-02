import os,json,time,urllib.request as H
N=[];S=[];J={};W=[];V=[]
for i in range(32):
 r=8-i//4;f=2*(i%4)+1-(i//4)%2;S.append(chr(97+6-2*(i%4)+(i//4)%2)+str(i//4+1));c=min(f,7-f);W.append((r-1)*5+c*2);V.append((8-r)*5+c*2);p=(i//4)%2;n=[]
 for j,o in enumerate((-4,-3,4,5)):
  k=i+o-p;n.append(k if 0<=k<32 and(j%2 or not p or i%4)and(j%2==0 or p or i%4<3)else -1)
 N.append(n)
for i in range(32):
 for j in range(4):
  x=N[i][j]
  if x>=0 and N[x][j]>=0:J[(i,N[x][j])]=x
D=30000;K=[0];T={}
class X(Exception):pass
def B(x):
 while x:
  l=x&-x;yield l.bit_length()-1;x^=l
u=lambda x:bin(x).count('1')
def P(p):
 t=[0]*4
 for i,c in enumerate(p[:32]):
  k='wWbB'.find(c)
  if k>=0:t[k]|=1<<i//4*4+3-i%4
 return(*t,1 if p[33:34]=='b' else 0)
def A(b,s,d,l):
 a,c,e,g=b;z=J.get((d,l),-1)
 if z>=0:
  if s:a&=~(1<<z);c&=~(1<<z)
  else:e&=~(1<<z);g&=~(1<<z)
 if s:
  if e>>d&1:
   e&=~(1<<d);e|=1<<l
   if l>27:e&=~(1<<l);g|=1<<l
  else:g&=~(1<<d);g|=1<<l
 else:
  if a>>d&1:
   a&=~(1<<d);a|=1<<l
   if l<4:a&=~(1<<l);c|=1<<l
  else:c&=~(1<<d);c|=1<<l
 return a,c,e,g
def Y(b,s,m):
 b=b[:4]
 for x,y in zip(m,m[1:]):b=A(b,s,x,y)
 return(*b,1-s)
def C(b,s,q,p,o):
 a,c,e,g=b
 if s:m,n,f=e,g,(2,3);t=a|c
 else:m,n,f=a,c,(0,1);t=e|g
 d=(0,1,2,3) if n>>q&1 else f;z=a|c|e|g;F=0
 for j in d:
  x=N[q][j]
  if x<0 or not t>>x&1:continue
  y=N[x][j]
  if y<0 or z>>y&1:continue
  F=1;v=A(b,s,q,y)
  if not n>>q&1 and((s==0 and y<4)or(s==1 and y>27)):o.append(tuple(p+[y]))
  else:C(v,s,y,p+[y],o)
 if not F and len(p)>1:o.append(tuple(p))
def G(b):
 a,c,e,g,s=b
 if s:m,n,f=e,g,(2,3)
 else:m,n,f=a,c,(0,1)
 z=a|c|e|g;o=[]
 for q in [*B(m),*B(n)]:C(b[:4],s,q,[q],o)
 if o:return o
 r=[]
 for q in B(m):
  for j in f:
   x=N[q][j]
   if x>=0 and not z>>x&1:r.append((q,x))
 for q in B(n):
  for j in range(4):
   x=N[q][j]
   if x>=0 and not z>>x&1:r.append((q,x))
 return r
def E(b):
 a,c,e,g,s=b;o=a|c|e|g;t=100*(u(a)-u(e))+275*(u(c)-u(g))
 for i in B(a):t+=W[i]
 for i in B(e):t-=V[i]
 for k,w in((c,4),(g,-4)):
  for i in B(k):
   for n in N[i]:
    if n>=0 and not o>>n&1:t+=w
 return t if s==0 else -t
def Z(b,A_,B_,p):
 K[0]+=1
 if K[0]>D:raise X
 s=b[4];v=E(b)
 if v>=B_:return B_
 if v>A_:A_=v
 m=[x for x in G(b) if len(x)>2]
 if not m or p>12:return A_
 m.sort(key=len,reverse=True)
 for y in m:
  v=-Z(Y(b,s,y),-B_,-A_,p+1)
  if v>A_:
   A_=v
   if A_>=B_:break
 return A_
def R(b,d,A_,B_,p,P,O=None):
 if b in P:return 0,None
 P.add(b);K[0]+=1
 if K[0]>D:raise X
 s=b[4];m=O if O is not None else G(b)
 if not m:P.discard(b);return -100000+p,None
 if d==0:
  v=Z(b,A_,B_,p);P.discard(b);return v,None
 t=T.get(b)
 if t is not None and t in m:m=[t]+[x for x in m if x!=t]
 elif m and len(m[0])>2:m=sorted(m,key=len,reverse=True)
 u,v=-10**9,m[0]
 for y in m:
  w,_=R(Y(b,s,y),d-1,-B_,-A_,p+1,P);w=-w
  if w>u:u,v=w,y
  if u>A_:A_=u
  if A_>=B_:break
 T[b]=v;P.discard(b);return u,v
def M(b,H_=None):
 K[0]=0
 if len(T)>300000:T.clear()
 m=G(b)
 if not m:return None
 z=m[0]
 for d in range(1,13):
  P=set(H_ or());P.discard(b)
  try:
   _,y=R(b,d,-10**9,10**9,0,P,m)
   if y is not None:z=y
  except X:break
 return z
def q(U,p,y):
 r=H.Request(U+p,data=json.dumps(y).encode(),headers={'Content-Type':'application/json'})
 with H.urlopen(r,timeout=5) as z:return json.load(z)
def main():
 U=os.environ.get('MAKEFUN_ENV_URL','');n=set();c=None;z=time.sleep
 while 1:
  try:g=q(U,'/game',{})
  except Exception:z(.5);continue
  s=g.get('status')
  if s=='done':return
  if s!='your_move':z(.5);continue
  e=g.get('game')
  if e!=c:c=e;n=set()
  l=g.get('legal_moves') or [];b=P(g.get('position',''));n.add(b);m=M(b,n)
  if m is None:
   try:q(U,'/resign',{'game':e})
   except Exception:pass
   continue
  v=''.join(S[x] for x in m)
  if l and v not in l:v=l[0]
  o=0
  for _ in range(3):
   try:q(U,'/move',{'game':e,'move':v});o=1;break
   except Exception:
    z(.3)
    try:
     h=q(U,'/game',{})
     if h.get('status')=='done' or h.get('game')!=e:o=1;break
    except Exception:pass
  if not o:
   try:q(U,'/resign',{'game':e})
   except Exception:pass
if __name__=='__main__':main()
