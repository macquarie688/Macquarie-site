import cv2,numpy as np
C={'d':(95,35,325,435),'y':(200,85,350,455)}
for n,(x,y,w,h) in C.items():
    im=cv2.imread(n+'.png')[y:y+h,x:x+w]; im=cv2.resize(im,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(n+'3.png',im)
    g=im.copy()
    for k in range(0,im.shape[1],100): cv2.line(g,(k,0),(k,im.shape[0]),(0,200,0) if k%500 else (0,0,255),1); cv2.putText(g,str(k),(k+2,12),0,.45,(255,0,0),1)
    for k in range(0,im.shape[0],100): cv2.line(g,(0,k),(im.shape[1],k),(0,200,0) if k%500 else (0,0,255),1); cv2.putText(g,str(k),(2,k+12),0,.45,(255,0,0),1)
    cv2.imwrite(n+'g.png',g); print(im.shape)
