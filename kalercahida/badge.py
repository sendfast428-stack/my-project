import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);assert im.shape[:2]==(1024,1024),im.shape
c=im[10:930,52:972];n=920;y,x=np.mgrid[0:n,0:n];d=np.hypot(x-459.5,y-459.5)
a=np.clip(459-d,0,1)*255
c=np.where((d>444)[...,None],255,c)          # thin white rim
o=cv2.resize(np.dstack([c,a]).astype(np.uint8),(168,168),interpolation=cv2.INTER_AREA)
P=16;b=np.zeros((168+2*P,168+2*P,4),np.float32)
sh=np.zeros(b.shape[:2],np.float32);cv2.circle(sh,(100,104),82,.42,-1);sh=cv2.GaussianBlur(sh,(0,0),6)
fa=np.zeros_like(sh);fa[P:-P,P:-P]=o[...,3]/255;fc=np.zeros(b.shape[:2]+(3,),np.float32);fc[P:-P,P:-P]=o[...,:3]
A=fa+sh*(1-fa);b[...,:3]=fc*fa[...,None]/np.maximum(A,1e-4)[...,None];b[...,3]=A*255
cv2.imwrite(sys.argv[2],b.clip(0,255).astype(np.uint8))
