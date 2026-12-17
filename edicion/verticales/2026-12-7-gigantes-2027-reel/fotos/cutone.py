import sys, cv2, numpy as np
from PIL import Image
from rembg import remove, new_session
k,f,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
im=Image.open(f).convert('RGB'); W,H=im.size
if a>=0:
    g=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2GRAY)
    fs=[r for r in casc.detectMultiScale(g,1.08,5,minSize=(40,40)) if a*W<=r[0]+r[2]/2<=b*W]
    x,y,w,h=max(fs,key=lambda r:r[2]*r[3])
else:
    x,y,w,h=730,140,320,320
cx,cy=x+w/2,y+h*0.62; s=w*1.75
big=(int(cx-s),int(cy-s),int(cx+s),int(cy+s))
pad=Image.new('RGB',(big[2]-big[0],big[3]-big[1]),(0,0,0)); pad.paste(im.crop((max(0,big[0]),max(0,big[1]),min(W,big[2]),min(H,big[3]))),(max(0,-big[0]),max(0,-big[1])))
valid=Image.new('L',pad.size,0); valid.paste(255,(max(0,-big[0]),max(0,-big[1]),max(0,-big[0])+min(W,big[2])-max(0,big[0]),max(0,-big[1])+min(H,big[3])-max(0,big[1])))
k2=min(1,900/pad.size[0]); pad=pad.resize((int(pad.size[0]*k2),)*2,Image.LANCZOS); valid=valid.resize(pad.size); s*=k2
cut=remove(pad,session=new_session('birefnet-portrait'))
al=np.asarray(cut.getchannel('A')).astype(float)*np.asarray(valid).astype(float)/255; cut.putalpha(Image.fromarray(al.astype(np.uint8)))
c=pad.size[0]/2; q=s/2*1.02
cut.crop((int(c-q),int(c-q*0.98),int(c+q),int(c+q*1.02))).resize((460,460),Image.LANCZOS).save(f'../cut_{k}.png'); print(k,'ok')
