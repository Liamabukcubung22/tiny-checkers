import json,os,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 for d in range(4):
  dr=1 if d<2 else-1;df=1 if d%2 else-1
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:S[q*4+d]=a*4+(b>>1)
  a=r+2*dr;b=f+2*df
  if 0<=a<8 and 0<=b<8:J[q*4+d]=a*4+(b>>1)
A=[0,0,2,4,7,11,16,0];MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;m=A[r]
 if 1<r<6 and 1<f<6:m+=3
 if f%7==0:m-=1
 if r==0:m+=[0,0,8,0,4,0,8,0][f]
 MP[q]=m;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
M=10**5;BG=12000
TT={};KL=[-1]*256;HS=[0]*2048
C=[0,0,0]
def post(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except:return None
def jp(q,k,ds,occ,them,tk,ph,out,cr):
 a=False
 for d in ds:
  l=J[q*4+d]
  if l<0 or occ>>l&1:continue
  m=S[q*4+d]
  if not them>>m&1:continue
  a=True;t=tk|1<<m
  if not k and cr>>l&1:out.append((ph+(l,),t))
  else:jp(l,k,ds,occ&~(1<<m),them&~(1<<m),t,ph+(l,),out,cr)
 if not a and tk:out.append((ph,tk))
def gn(B,W,K,sd):
 us=(B,W)[sd];tm=(W,B)[sd];oc=B|W;cr=15<<28 if sd==0 else 15
 d0=((0,1),(2,3))[sd];d1=(0,1,2,3)
 cap=[];out=[];b=us
 while b:
  q=(b&-b).bit_length()-1;b&=b-1;k=K>>q&1
  n=len(cap)
  jp(q,k,d1 if k else d0,oc&~(1<<q),tm,0,(q,),cap,cr)
  if len(cap)==n:
   for d in d1 if k else d0:
    t=S[q*4+d]
    if t>=0 and not oc>>t&1:out.append(((q,t),0))
 return cap if cap else out
def ev(B,W,K,sd):
 m=0;p=0
 for X,sn in((B,1),(W,-1)):
  b=X
  while b:
   q=(b&-b).bit_length()-1;b&=b-1;x=q if sn>0 else 31-q
   if K>>q&1:m+=sn*175;p+=sn*KP[x]
   else:m+=sn*100;p+=sn*MP[x]
 n=(B|W).bit_count();s=m+p+int(m*(24-n)/96)
 return s if sd==0 else-s
def ap(B,W,K,sd,mv):
 ph,cp=mv;f=ph[0];t=ph[-1];F=1<<f;T=1<<t
 if sd==0:B,W=B&~F|T,W&~cp
 else:W,B=W&~F|T,B&~cp
 K&=~cp
 if K&F:K=K&~F|T
 elif t>=28 if sd==0 else t<4:K|=T
 return B,W,K
def sc(B,W,K,sd,dep,al,be,ply,qt,pl):
 C[0]+=1
 if C[1] and C[0]>C[1]:C[2]=1;return 0
 if qt>=40 or pl>=400:return 0
 mv=gn(B,W,K,sd)
 if not mv:return-M+ply
 cp=mv[0][1]!=0
 if dep<=0 and not cp:return ev(B,W,K,sd)
 if dep<0:dep=0
 ky=(B,W,K,sd,qt)
 tm=None
 e=TT.get(ky)
 if e:
  d,f,s,m0=e
  if d>=dep and(f==1 or(f==2 and s>=be)or(f==3 and s<=al)):return s
  tm=m0
 def o(m):
  if m==tm:return 1<<30
  ph,c=m
  if c:
   v=0
   while c:
    q=(c&-c).bit_length()-1;c&=c-1;v+=175 if K>>q&1 else 100
   return 1000000+v
  x=ph[0]*32+ph[-1]
  if x==KL[ply*2]:return 900000
  if x==KL[ply*2+1]:return 800000
  return HS[sd*1024+ph[0]*32+ph[-1]]
 mv.sort(key=o,reverse=True)
 a0=al;best=-M-1;bm=mv[0]
 for m in mv:
  B2,W2,K2=ap(B,W,K,sd,m)
  s=-sc(B2,W2,K2,1-sd,dep-1,-be,-al,ply+1,qt+1 if m[1]==0 else 0,pl+1)
  if C[2]:return 0
  if s>best:best=s;bm=m
  if s>al:al=s
  if al>=be:
   if m[1]==0:
    x=m[0][0]*32+m[0][-1]
    if KL[ply*2]!=x:KL[ply*2+1]=KL[ply*2];KL[ply*2]=x
    HS[sd*1024+x]+=dep*dep+1
   break
 if abs(best)<M-1000:
  if len(TT)>300000:TT.clear()
  TT[ky]=(dep,1+(best>=be)+2*(best<=a0),best,bm)
 return best
def rt(B,W,K,sd,mv,qt,pl):
 if len(mv)==1:return mv[0]
 order=list(mv);best=mv[0]
 for d in range(1,15):
  C[1]=0 if d==1 else BG;C[0]=0;C[2]=0
  res=[]
  for m in order:
   B2,W2,K2=ap(B,W,K,sd,m)
   s=-sc(B2,W2,K2,1-sd,d-1,-M-1,M+1,1,qt+1 if m[1]==0 else 0,pl+1)
   if C[2]:break
   res.append((s,m))
  if C[2]:break
  res.sort(reverse=True)
  order=[m for s,m in res];best=order[0]
  if res[0][0]>=M-1000:break
 return best
def ps(pos):
 s,c,qt=pos.split();sd=c=='w';qt=int(qt)
 B=W=K=0
 for i,ch in enumerate(s):
  if ch!='.':
   v='bBwW'.index(ch)
   if v<2:B|=1<<i
   else:W|=1<<i
   if v&1:K|=1<<i
 return B,W,K,sd,qt
while 1:
 g=post('/game',{})
 if not g or g['status']=='done':break
 while g and g['status']=='your_move':
  B,W,K,sd,qt=ps(g['position'])
  mv=gn(B,W,K,sd)
  ch=rt(B,W,K,sd,mv,qt,g['plies'])
  ms=''.join('abcdefgh'[(x%4)*2+(x//4)%2]+str(x//4+1) for x in ch[0])
  L2=g['legal_moves']
  if ms not in L2:print('MM',ms);ms=L2[0]
  g=post('/move',{'game':g['game'],'move':ms})
  if not g:g=post('/game',{})
