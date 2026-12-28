import sys,os
from film import *
v=Film(sys.argv[2]);k=v.k;os.makedirs(f'fx{k}',exist_ok=True);a=38 if k=='B' else 43;b=round(v.end*30)+1
F_=[i for i in range(v.T*30) if i%3==1 and a<=i<=b]
if v.k!='B' or 1:F_+=[i for i in range(b,v.T*30)] if int(round(v.end,4)*30)!=int(round(v.end,4)*30+.05) else []
print(len(F_),F_[:3],F_[-3:],v.end,flush=True)
for i in F_:
    o=f'fx{k}/{i:03d}.png'
    if not os.path.exists(o):cv2.imwrite('t'+k+'.png',v.frame(i/30,True)[...,::-1],[1,1]);os.replace('t'+k+'.png',o)
print('done',k,flush=True)
