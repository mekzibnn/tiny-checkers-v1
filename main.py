import os,json,urllib.request as u
N=['%s%d'%(chr(97+2*(i%4)+(i//4&1)),i//4+1) for i in range(32)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:S[i][d]=x*4+y//2
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:J[i][d]=x*4+y//2
A=[0,0,2,4,7,11,16,0];M=[0]*32;G=[0]*32
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);v=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 M[i]=v;c=min(f,7-f)+min(r,7-r);G[i]=3*c-6
TT={};ND=[0];BD=15000
class X(Exception):pass
def jm(a,s,k,dd,oc,th,tk,cr,ph,ot):
 f=0
 for d in dd:
  l=J[s][d]
  if l<0 or oc>>l&1:continue
  m=S[s][d]
  if not th>>m&1:continue
  f=1;t=tk|1<<m
  if not k and cr>>l&1:ot.append((ph+(l,),t,1))
  else:jm(a,l,k,dd,oc&~(1<<m),th&~(1<<m),t,cr,ph+(l,),ot)
 if not f and tk:ot.append((ph,tk,0))
def gn(B,W,K,sd):
 z=B if sd==0 else W;h=W if sd==0 else B;o=B|W;c=0xF0000000 if sd==0 else 15;ds=(0,1) if sd==0 else (2,3);ot=[];m=z
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;jm(s,s,K>>s&1,(0,1,2,3) if K>>s&1 else ds,o&~b,h,0,c,(s,),ot)
 if ot:return ot
 m=z
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b
  for d in (0,1,2,3) if K>>s&1 else ds:
   t=S[s][d]
   if t>=0 and not o>>t&1:ot.append(((s,t),0,0 if K>>s&1 or not c>>t&1 else 1))
 return ot
def do(B,W,K,sd,v):
 p,cp,cn=v;a=p[0];z=p[-1]
 if sd==0:B^=1<<a|1<<z;W&=~cp
 else:W^=1<<a|1<<z;B&=~cp
 if K>>a&1:K^=1<<a|1<<z
 elif cn:K|=1<<z
 return B,W,K
def ev(B,W,K,sd):
 v=0;p=0;n=0;m=B
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;n+=1
  if K>>s&1:v+=130;p+=G[s]
  else:v+=100;p+=M[s]
 m=W
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;n+=1
  if K>>s&1:v-=130;p-=G[s]
  else:v-=100;p-=M[31-s]
 return (v+p+v*(24-n)//96) if sd==0 else -(v+p+v*(24-n)//96)
def qs(B,W,K,sd,a,b,pl):
 ND[0]+=1
 if ND[0]>BD:raise X
 mv=gn(B,W,K,sd)
 if not mv:return -100000+pl
 if not mv[0][1]:return ev(B,W,K,sd)
 mv.sort(key=lambda v:-v[1].bit_count())
 v=-10**9
 for w in mv:
  s=-qs(*do(B,W,K,sd,w),1-sd,-b,-a,pl+1)
  if s>v:v=s
  if v>a:a=v
  if a>=b:break
 return v
def sr(B,W,K,sd,d,a,b,pl):
 ND[0]+=1
 if ND[0]>BD:raise X
 if d<=0:return qs(B,W,K,sd,a,b,pl)
 k=(B,W,K,sd);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==1:return e[2]
  if e[1]==2:a=max(a,e[2])
  elif e[1]==3:b=min(b,e[2])
  if a>=b:return e[2]
 mv=gn(B,W,K,sd)
 if not mv:return -100000+pl
 mv.sort(key=lambda v:(-v[1].bit_count(),-v[2]))
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 v=-10**9;bm=mv[0];o=a
 for w in mv:
  s=-sr(*do(B,W,K,sd,w),1-sd,d-1,-b,-a,pl+1)
  if s>v:v=s;bm=w
  if v>a:a=v
  if a>=b:break
 if len(TT)>150000:TT.clear()
 TT[k]=(d,3 if v<=o else 2 if v>=b else 1,v,bm)
 return v
def rt(B,W,K,sd):
 mv=gn(B,W,K,sd)
 if not mv:return None
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda v:(-v[1].bit_count(),-v[2]));bm=mv[0];ND[0]=0
 try:
  for d in range(1,40):
   v=-10**9;cu=None;a=-10**9;b=10**9
   for w in mv:
    s=-sr(*do(B,W,K,sd,w),1-sd,d-1,-b,-a,1)
    if s>v:v=s;cu=w
    if v>a:a=v
   if cu:bm=cu;mv.remove(cu);mv.insert(0,cu)
 except X:pass
 return bm
def ps(s):
 B=W=K=0
 for i,c in enumerate(s):
  if c=='b':B|=1<<i
  elif c=='B':B|=1<<i;K|=1<<i
  elif c=='w':W|=1<<i
  elif c=='W':W|=1<<i;K|=1<<i
 return B,W,K
E=os.environ['MAKEFUN_ENV_URL']
def pt(p,d):
 r=u.urlopen(u.Request(E+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'}),timeout=30)
 return json.load(r)
while 1:
 g=pt('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 s,sd,_=g['position'].split()
 B,W,K=ps(s);sd=0 if sd=='b' else 1
 try:
  mv=rt(B,W,K,sd);t=''.join(N[x] for x in mv[0])
  if t not in g['legal_moves']:raise ValueError
 except Exception:
  t=g['legal_moves'][0]
 try:g=pt('/move',{'game':g['game'],'move':t})
 except Exception:
  try:g=pt('/move',{'game':g['game'],'move':g['legal_moves'][0]})
  except Exception:pass
