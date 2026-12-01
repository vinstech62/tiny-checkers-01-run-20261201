import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except e.HTTPError as x:sys.exit(f"{p} {x.code}")
def S2(n):return F[n&7]+str(n//8+1)
def N2(s):return (ord(s[1])-49)*8+ord(s[0])-97
def BD(p):
 b=[0]*64
 for i,c in enumerate(p.split()[0]):
  r=i//4;f=(i%4)*2+r%2;b[r*8+f]=".bBwW".index(c)
 return b
def JM(b,i,p):
 f=i&7;ds=(7,9,-7,-9)if p%2==0 else((7,9)if p==1 else(-7,-9));o=[]
 for d in ds:
  if d in(9,-7)and f>5:continue
  if d in(7,-9)and f<2:continue
  j=i+d;l=j+d
  if 0<=l<64 and b[j] and(b[j]-1)//2!=(p-1)//2 and not b[l]:
   q=b[:];q[j]=0;q[i]=0;q[l]=p
   if(p==1 and l>55)or(p==3 and l<8):o.append([l])
   else:
    s=JM(q,l,p);o+=[[l]+x for x in s] if s else[[l]]
 return o
def GN(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for t in JM(b,i,p):c.append(S2(i)+"".join(map(S2,t)))
 if c:return c,1
 m=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   ds=(7,9,-7,-9)if p%2==0 else((7,9)if s==0 else(-7,-9))
   for d in ds:
    f=i&7
    if d in(9,-7)and f>6:continue
    if d in(7,-9)and f<1:continue
    j=i+d
    if 0<=j<64 and not b[j]:m.append(S2(i)+S2(j))
 return m,0
def AP(b,m):
 q=b[:];a=N2(m[:2]);p=b[a];q[a]=0
 for k in range(2,len(m),2):
  x=N2(m[k:k+2]);y=N2(m[k-2:k])
  if abs(x//8-y//8)==2:q[(x+y)//2]=0
 z=N2(m[-2:]);q[z]=2 if p==1 and z>55 else 4 if p==3 and z<8 else p
 return q
def EV(b,s):
 v=0;n=0
 for i,p in enumerate(b):
  if p:
   r=i//8;f=i%8;n+=1
   if p==1:v+=100+6*r+(3 if 2<=f<6 else 0)+(8 if r==6 else 3 if r==0 else 0)
   elif p==3:v-=100+6*(7-r)+(3 if 2<=f<6 else 0)+(8 if r==1 else 3 if r==7 else 0)
   elif p==2:v+=300+7-abs(f-3)-abs(r-3)
   else:v-=300+7-abs(f-3)-abs(r-3)
 if abs(v)>=100:v+=(24-n)*(1 if v>0 else-1)
 return v+4 if s==0 else 4-v
TT={};ND=[0];MX=14000
class Z(Exception):pass
def SR(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>MX:raise Z
 ms,cp=GN(b,s)
 if not ms:return -9999+pl
 if d<=0:
  if not cp:return EV(b,s)
  d=1
 k=(bytes(b),s);t=TT.get(k)
 if t and t[0]>=d:
  _,v,fl,bm=t
  if fl==0:return v
  if fl==1:
   if v>=be:return v
   a=max(a,v)
  elif v<=a:return v
  else:be=min(be,v)
 ms.sort(key=lambda m:(len(m),int(m[-1])if s==0 else 8-int(m[-1])),reverse=True)
 if t and t[3] in ms:ms.remove(t[3]);ms.insert(0,t[3])
 a0=a;bv=-99999;bm=ms[0]
 for m in ms:
  v=-SR(AP(b,m),1-s,d-1,-be,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:break
 if len(TT)>200000:TT.clear()
 TT[k]=(d,bv,1 if bv>=be else 2 if bv<=a0 else 0,bm)
 return bv
def CH(pos,legal):
 b=BD(pos);s=0 if pos.split()[1]=="b" else 1
 ms,cp=GN(b,s)
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda m:(len(m),int(m[-1])if s==0 else 8-int(m[-1])),reverse=True)
 ND[0]=0;best=ms[0]
 for d in(2,4,6,8):
  try:
   a=-99999
   if best in ms:ms.remove(best);ms.insert(0,best)
   for m in ms:
    v=-SR(AP(b,m),1-s,d-1,-99999,-a,1)
    if v>a:a=v;best=m
  except Z:break
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":CH(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
