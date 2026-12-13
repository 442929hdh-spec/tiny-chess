import json as j,os,urllib.request as u
D=b"PPPPUZZ<UKFPPPPdUUZiZZdn}}}}PPPP#(22(<PU2UZ_2P_d2U_d2PZ_(<PP#(22<FFFFUPPFZZZFPZZFUUZFPUZFPPP<FFFPPPUKPPPKPPPKPPPKPPPKPPPUZZZPPPP<FFKFPUPFUUUPPUUKPUUFPUUFPPP<FFKdnZPddPPF<<<<22(2((#2((#2((#2((#"
MV=[0,100,320,330,500,900,0]
KN=(-33,-31,-18,-14,14,18,31,33);BI=(-17,-15,15,17);RO=(-16,-1,1,16);Q=(KN,BI,RO,BI+RO,BI+RO)
B=bytearray(128);K=[4,116];side=0;cast=0;ST=[]
N=0;BU=1e5;INF=1e9;EV=0;HC={};Z=0;TT={}
def R():k=bytes(B);HC[k]=1+HC.get(k,0)
def Y(c,q):
 w=c>6;p=c-6*w
 return(1-2*w)*(MV[p]+D[(p-1)*32+((q>>4)^(7*w))*4+min(q&7,7-(q&7))]-80)
def A(s,w):
 o=6-6*w
 for d in(15,17):
  t=s+d*(1-2*w)
  if not t&136 and B[t]==1+o:return 1
 for d in KN+BI+RO:
  t=s+d
  if not t&136 and B[t]==6-4*(d in KN)+o:return 1
 for d in BI+RO:
  t=s+d
  while not t&136:
   c=B[t]
   if c:
    if c in(5+o,3+o+(abs(d)in(1,16))):return 1
    break
   t+=d
 return 0
def G(w,cp=0):
 ms=[];f=16-32*w;o=6*(f<0)
 for q in range(128):
  c=B[q]
  if not c or(c>6)!=w:continue
  p=c-o
  if p==1:
   for d in(f,f-1,f+1):
    t=q+d
    if t&136:continue
    z=B[t]
    if(z or cp)if d==f else(not z or(z>6)==w):continue
    ms.append(q|t<<7|81920*(t>>4==7-7*w))
    if d==f and(q>>4)==1+5*w and not B[q+2*f]:ms.append(q|(q+2*f)<<7)
  else:
   for d in Q[p-2]:
    t=q+d
    while not t&136:
     z=B[t]
     if z and(z>6)!=w or not z and not cp:ms.append(q|t<<7)
     if z or p%4==2:break
     t+=d
 if not cp:
  b=112*w
  for r_,t_,e_,a_,m_ in((7,6,(5,6),(4,5,6),1),(0,2,(3,2,1),(4,3,2),2)):
   if cast>>2*w&m_ and B[b+4]==6+6*w and B[b+r_]==4+6*w and all(not B[b+x]for x in e_)and not any(A(b+x,w)for x in a_):ms.append(b+4|(b+t_)<<7)
 return ms
def U(m,r):
 global cast,side,EV
 f=m&127;t=(m>>7)&127
 if r:
  pc,z,cast,EV=ST.pop()
  B[f]=pc;B[t]=z
 else:
  x=(m>>14)&15;pc=B[f];z=B[t]
  ST.append((pc,z,cast,EV))
  npc=x+6*(pc>6)if x else pc
  EV+=Y(npc,t)-Y(pc,f)-(Y(z,t)if z else 0)
  B[f]=0;B[t]=npc
 if(k:=pc%6==0)and f&7==4 and abs(t-f)==2:
  a=f+3-7*(t<f);b=f+1-2*(t<f)
  if not r:EV+=Y(pc-2,b)-Y(pc-2,a)
  B[b if r else a]=0;B[a if r else b]=pc-2
 if k:K[pc>6]=f if r else t
 if not r:
  if k:cast&=~(3<<2*(pc>6))
  for q in(f,t):cast&=~{0:2,7:1,112:8,119:4}.get(q,0)
 side^=1
def O(ms,t=0):
 ms.sort(key=lambda m:MV[B[(m>>7)&127]%6]*10-MV[B[m&127]%6]//10+(m==t)*99999,reverse=True)
def S(d,a,b):
 global N,side
 N+=1;k=bytes(B)
 if N>BU:raise OSError
 if HC.get(k,0)>1:return 0
 if d>0:
  if d>2 and not A(K[side],side==1):
   side^=1;s=-S(d-3,-b,1-b);side^=1
   if s>=b:return b
  ms=G(side)
 else:
  st=EV*(1-2*side)
  if st>=b:return b
  if st>a:a=st
  ic=A(K[side],side==1);ms=G(side,1-ic)
 O(ms,TT.get((k,side)))
 bs=-INF;lg=0;bm=0
 for m in ms:
  U(m,0)
  if A(K[side^1],side==0):U(m,1);continue
  lg+=1
  s=-S(d-1+A(K[side],side==1),-b,-a)
  U(m,1)
  if s>bs:bs=s;bm=m
  a=max(a,s)
  if a>=b:break
 if d<=0:return-1e6+Z-d if ic and lg==0 else a
 if not lg:return A(K[side],side==1)and-1e6+Z-d
 TT[(k,side)]=bm;return bs
def main():
 global N,Z
 while(g:=H("/game",{})).get("status")!="done":
  if g.get("status")!="your_move":continue
  P(g["fen"]);N=0;B0=bytes(B);TT.clear()
  lg=[]
  for m in G(side):
   U(m,0)
   if not A(K[side^1],side==0):lg.append(m)
   U(m,1)
  bm=lg[0];bs=-INF
  for d in range(15):
   try:
    O(lg);Z=d
    nb=bm;ns=-INF
    for m in lg:
     U(m,0);s=-S(d,-INF,INF);U(m,1)
     if s>ns:ns=s;nb=m
    bm=nb;bs=ns
   except OSError:B[:]=B0;break
  m=bm;U(m,0);R()
  v="%c%d%c%d"%(97+(m&7),(m>>4&7)+1,97+(m>>7&7),(m>>11&7)+1)
  r=H("/move",{"game":g["game"],"move":v+("q"if m>>14 else"")})
def P(fe):
 global B,side,cast,EV
 p=fe.split();B[:]=bytes(128);r=7;f=0
 for c in p[0]:
  if c=='/':r-=1;f=0
  elif c<'A':f+=int(c)
  else:
   v='PNBRQKpnbrqk'.find(c)+1
   q=r*16+f;B[q]=v;f+=1
   if v%6==0:K[v//6-1]=q
 side=p[1]=='b'
 cast=sum(1<<'KQkq'.find(x)for x in p[2]if x!='-')
 EV=sum(Y(c,q)for q,c in enumerate(B)if c);R()
def H(p,b):
 try:
  x=u.urlopen(u.Request(os.getenv("MAKEFUN_ENV_URL")+p,j.dumps(b).encode()));return j.load(x)
 except:return{"error":1}
main()
