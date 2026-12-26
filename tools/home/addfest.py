# puts festive.js into mcsite.js (replaces any earlier copy)
import re
F='/home/claude/macquarie-site/mcsite.js';t=open(F).read();js=open('/home/claude/m/festive.js').read().strip()+'\n'
t=re.sub(r'function festive\(\)\{.*?\n(?=function start\(\))','',t,flags=re.S)
k='function start(){prep()';assert t.count(k)==1;t=t.replace(k,js+k)
if 'try{festive()' not in t:
    k="W.MCREADY=1;H.classList.add('mc','mcok');";assert t.count(k)==1;t=t.replace(k,k+"\ntry{festive()}catch(e){}")
open(F,'w').write(t);print(len(t))
