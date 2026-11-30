import subprocess, numpy as np, sys
from PIL import Image
W,H=1080,1320; SRC=sys.argv[1]; DST=sys.argv[2]
DG=np.array([38,38,40],dtype=np.float32)          # dark gray background
ref=np.asarray(Image.open(sys.argv[3]).convert('RGB')).astype(np.float32)
bg=np.array([251,251,247],dtype=np.float32)
dist=np.abs(ref-bg).max(2)
protect=np.zeros((H,W),np.float32); protect[:285]=np.clip((dist[:285]-14)/20,0,1)   # header photos + flag: keep original
dec=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","14","-preset","slow","-pix_fmt","yuv420p",DST],stdin=subprocess.PIPE)
n=0
while True:
    buf=dec.stdout.read(W*H*3)
    if len(buf)<W*H*3: break
    a=np.frombuffer(buf,np.uint8).reshape(H,W,3).astype(np.float32)
    C=a.max(2)-a.min(2)
    w=np.clip((C-22)/38,0,1)                        # 0 = neutral (bg/text/grid) -> invert, 1 = coloured lines -> keep
    lum=a.mean(2,keepdims=True)
    inv=DG+(251-lum)*((236-DG)/251)                 # white -> dark gray, black -> light
    inv=np.clip(inv+(a-lum)*0.0,0,255)
    lift=np.clip(125-lum,0,None)*0.85
    col=np.clip(a+lift,0,255)
    out=col*w[...,None]+inv*(1-w[...,None])
    out=out*(1-protect[...,None])+a*protect[...,None]
    enc.stdin.write(np.clip(out,0,255).astype(np.uint8).tobytes()); n+=1
enc.stdin.close(); enc.wait(); print("frames",n)
