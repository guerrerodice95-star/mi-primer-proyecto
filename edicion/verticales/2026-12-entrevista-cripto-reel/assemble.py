import json, subprocess, soundfile as sf, numpy as np
ANS = [(2.08,4.45),(6.58,13.5),(16.88,20.45),(23.22,26.45),(28.56,32.5),(35.28,46.16)]
GAPS = [(0.0,2.08),(4.45,6.58),(13.5,16.88),(20.45,23.22),(26.45,28.56),(32.5,35.28)]
PAUSE = [0.25,0.35,0.5,0.3,0.4,0.3]
LEAD = [0.05,0.15,0.15,0.15,0.15,0.15]
Q = [sf.info(f"q{i+1}.wav").duration for i in range(6)]
import math
F=lambda x: round(round(x/0.04)*0.04,2)
ANS=[(F(a),F(b)) for a,b in ANS]; GAPS=[(F(a),F(b)) for a,b in GAPS]
segs=[]; qpos=[]; t=0.0; table=[]
for i in range(6):
    need = math.ceil((LEAD[i]+Q[i]+PAUSE[i])/0.04)*0.04; gs,ae = GAPS[i][0], ANS[i][0]; avail = ae-gs
    qstart = t + LEAD[i]
    if need <= avail:
        segs.append((ae-need, ae, False)); table.append(("listen", t, t+need)); t += need
    else:
        x = F(need-avail); assert x < avail-0.05, (i, x, avail)
        segs.append((gs, gs+x, True)); table.append(("listen", t, t+x)); t += x
        segs.append((gs, ae, False)); table.append(("listen2", t, t+avail)); t += avail
    qpos.append((qstart, qstart+Q[i]))
    a0,a1 = ANS[i]; segs.append((a0,a1,False)); table.append(("answer", t, t+(a1-a0), a0)); t += a1-a0
DUR = round(t, 3)
# video: crop band, 30 fps, per-segment trim (+reverse)
parts=[]; fc=[]
for k,(a,b,rev) in enumerate(segs):
    fc.append(f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS{',reverse' if rev else ''},crop=1728:1404:0:834,setsar=1[v{k}]")
    fc.append(f"[0:a]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS{',areverse' if rev else ''},afade=t=in:d=0.01,afade=t=out:st={max(0,b-a-0.012):.3f}:d=0.012[a{k}]")
fc.append("".join(f"[v{k}][a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][a]")
open("fc.txt","w").write(";\n".join(fc))
subprocess.run(["ffmpeg","-v","error","-y","-i","src/raw.mp4","-filter_complex_script","fc.txt","-map","[v]","-map","[a]","-c:v","libx264","-crf","17","-preset","fast","-pix_fmt","yuv420p","-c:a","pcm_s16le","assembled.mov"],check=True)
# voice track = his audio + interviewer questions
his,sr = sf.read("assembled_a.wav") if False else (None,None)
subprocess.run(["ffmpeg","-v","error","-y","-i","assembled.mov","-vn","-ac","1","-ar","48000","his.wav"],check=True)
his,sr = sf.read("his.wav"); out = his.copy()
import scipy.signal as ss
for i,(s,e) in enumerate(qpos):
    q,qsr = sf.read(f"q{i+1}.wav"); q = ss.resample_poly(q, 2, 1) if qsr==24000 else q
    q = q/np.max(np.abs(q))*0.78
    k=int(s*sr); out[k:k+len(q)] += q[:len(out)-k]
sf.write("voice.wav", np.clip(out,-1,1), sr)
json.dump({"DUR":DUR,"segs":table,"qpos":qpos,"Q":Q}, open("timeline.json","w"), indent=1)
print("DUR",DUR); [print(r) for r in table]; print("Q", [ (round(a,2),round(b,2)) for a,b in qpos])
