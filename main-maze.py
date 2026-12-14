import sys,glob
g=glob.glob('/input/*.in')
s=(open(g[0]).read() if g else sys.stdin.read()).splitlines()
it=iter(x for x in s if x.strip()!='')
t=int(next(it));o=[]
for _ in range(t):
 R,C=map(int,next(it).split());gs=''.join(next(it) for _ in range(R))
 S=gs.index('S');E=gs.index('E')
 seen=bytearray(R*C);q=[S];seen[S]=1;h=0;d=0;ans=-1
 while h<len(q):
  n=len(q)
  while h<n:
   u=q[h];h+=1
   if u==E:ans=d;h=len(q);break
   r,c=divmod(u,C)
   if c>0 and not seen[u-1] and gs[u-1]!='#':seen[u-1]=1;q.append(u-1)
   if c<C-1 and not seen[u+1] and gs[u+1]!='#':seen[u+1]=1;q.append(u+1)
   if r>0 and not seen[u-C] and gs[u-C]!='#':seen[u-C]=1;q.append(u-C)
   if r<R-1 and not seen[u+C] and gs[u+C]!='#':seen[u+C]=1;q.append(u+C)
  else:
   d+=1;continue
  break
 o.append(str(ans))
r='\n'.join(o)
if g:open('/output/'+g[0].split('/')[-1][:-3]+'.out','w').write(r)
else:print(r)
