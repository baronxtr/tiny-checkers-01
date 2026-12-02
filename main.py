import json as j,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
M=10**5
T={}
N=L=A=0
Z={}
Y=0
G=0
K=[0]*256
S=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+(1,1,-1,-1)[d];b=f+(-1,1,-1,1)[d]
  if 0<=a<8 and 0<=b<8:S[q][d]=a*4+(b>>1)
V=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
W=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
def e(b,w,k,s):
 m=0;p=0
 for x,g in((b,1),(w,-1)):
  y=x
  while y:
   t=y&-y;q=t.bit_length()-1;y^=t
   if(k>>q)&1:m+=130*g;p+=W[q]*g if g>0 else W[31-q]*g
   else:m+=100*g;p+=V[q]*g if g>0 else V[31-q]*g
 v=m+p+m*(24-(b|w).bit_count())//96
 return v if s<1 else -v
def p(s):
 a=s.split();b=w=k=0
 for i,c in enumerate(a[0]):
  if c!='.':
   t=1<<i
   if c in'bB':b|=t
   else:w|=t
   if c.isupper():k|=t
 return b,w,k,1-(a[1]=='b'),int(a[2])
def J(a,q,g,d,o,t,n,c,z,pa):
 f=0
 for x in d:
  l=S[S[q][x]][x] if S[q][x]>=0 else -1
  if l<0 or(o>>l)&1:continue
  h=S[q][x]
  if not(t>>h)&1:continue
  f=1;v=n|(1<<h);w=pa+(l,)
  if not g and(c>>l)&1:
   mv=a|l<<5|v<<10|1<<42;z.append(mv)
   if Y:Z[mv]=w
  else:J(a,l,g,d,o&~(1<<h),t&~(1<<h),v,c,z,w)
 if not f and n:
  mv=a|q<<5|n<<10;z.append(mv)
  if Y:Z[mv]=pa
def g(b,w,k,s):
 u_=b if s==0 else w;t=w if s==0 else b;o=b|w;c=15<<28 if s==0 else 15;d=(0,1) if s==0 else(2,3);x=[];y=[];m=u_
 while m:
  z=m&-m;q=z.bit_length()-1;m^=z;n=(k>>q)&1;D=(0,1,2,3) if n else d
  for v in D:
   h=S[q][v]
   if h<0:continue
   if(o>>h)&1:
    if(t>>h)&1:
     l=S[h][v]
     if l>=0 and not(o>>l)&1:
      r=1<<h
      if not n and(c>>l)&1:
       mv=q|l<<5|r<<10|1<<42;x.append(mv)
       if Y:Z[mv]=(q,l)
      else:J(q,l,n,D,o&~z&~r,t&~r,r,c,x,(q,l))
   else:y.append(q|h<<5|(1<<42 if not n and(c>>h)&1 else 0))
 return x if x else y
def m(b,w,k,s,v):
 f=v&31;t=(v>>5)&31;c=(v>>10)&0xFFFFFFFF;r=(v>>42)&1
 if s==0:b=(b&~(1<<f))|(1<<t);w&=~c
 else:w=(w&~(1<<f))|(1<<t);b&=~c
 k&=~c
 if(k>>f)&1:k=(k&~(1<<f))|(1<<t)
 elif r:k|=1<<t
 return b,w,k,1-s
def R(b,w,k,s,q,d,z,al,be):
 global N,A
 N+=1
 if L and N>=L:A=1;return 0
 if q>=40:return 0
 if d>=128:return e(b,w,k,s)
 v=g(b,w,k,s)
 if not v:return -M+d
 if G+d>=400:return 0
 C=(v[0]>>10)!=0
 if z<=0 and not C:return e(b,w,k,s)+2*len(v)
 if z<0:z=0
 y=(b,w,k,s,q);o=T.get(y);t=0
 if o is not None:
  t=o[3]
  if o[0]>=z:
   r=o[1]
   if o[2]==0 or(o[2]==1 and r>=be)or(o[2]==2 and r<=al):return r
 k0,k1=K[2*d],K[2*d+1]
 v.sort(key=lambda mv:-10**9 if mv==t else(-(c.bit_count()*8+(c&k).bit_count()*4+((mv>>42)&1)) if(c:=(mv>>10)&0xFFFFFFFF) else(-100 if(mv>>42)&1 else(-50 if mv==k0 else(-49 if mv==k1 else 0)))))
 a0=al;B_=-M-1;bm=v[0]
 for i,mv in enumerate(v):
  nb,nw,nk,ns=m(b,w,k,s,mv);nq=0 if mv>>10 else q+1
  if i>=3 and z>=2 and not(mv>>10) and not(mv>>42)&1:
   r_=-R(nb,nw,nk,ns,nq,d+1,z-2,-al-1,-al)
   if A:return 0
   if r_>al:r_=-R(nb,nw,nk,ns,nq,d+1,z-1,-be,-al)
  else:r_=-R(nb,nw,nk,ns,nq,d+1,z-1,-be,-al)
  if A:return 0
  if r_>B_:B_=r_;bm=mv
  if r_>al:al=r_
  if al>=be:
   if not(mv>>10) and not(mv>>42)&1:
    if K[2*d]!=mv:K[2*d+1]=K[2*d];K[2*d]=mv
   break
 f=0 if B_>a0 and B_<be else(1 if B_>=be else 2)
 if len(T)>3e5:T.clear()
 T[y]=(z,B_,f,bm)
 return B_
def C(b,w,k,s,q,y,budget):
 global N,L,A,G,Z,Y
 G=y;Z.clear();Y=1;v=g(b,w,k,s);P=dict(Z);Y=0
 if len(v)==1:
  mv=v[0];return mv,P.get(mv,(mv&31,(mv>>5)&31))
 N=0;o=v;B_=v[0];d=1
 while d<=64:
  L=budget;A=0;al=-M-1;sc=[]
  for mv in o:
   nb,nw,nk,ns=m(b,w,k,s,mv);nq=0 if mv>>10 else q+1
   r_=-R(nb,nw,nk,ns,nq,1,d-1,-M-1,-al)
   if A:break
   sc.append((r_,mv))
   if r_>al:al=r_
  if A:break
  sc.sort(key=lambda t:-t[0]);o=[mv for _,mv in sc];B_=o[0]
  if sc[0][0]>=M-500:break
  d+=1
 return B_,P.get(B_,(B_&31,(B_>>5)&31))
def P(p,b):return j.load(u.urlopen(E+p,data=j.dumps(b).encode()))
while 1:
 g_=P("/game",{})
 if g_["status"]=="done":break
 while g_["status"]=="your_move":
  b,w,k,s,q=p(g_["position"]);mv,pa=C(b,w,k,s,q,g_["plies"],22e3)
  g_=P("/move",{"game":g_["game"],"move":"".join("abcdefgh"[(a&3)*2+(a>>2&1)]+str(a//4+1) for a in pa)})
