import cv2, numpy as np, subprocess
import sys
FPS=30; W,H=1080,1920; SW,SH=1080,1350
IG=len(sys.argv)>1 and sys.argv[1]=="ig"
SC=1140/1350 if IG else 1.0; DW,DH=int(SW*SC),int(SH*SC); X0=(W-DW)//2; Y0=240 if IG else (H-SH)//2
OUT="reel/reel_ig.mp4" if IG else "reel/reel_fb.mp4"
DUR=[5.0,7.0,7.5,8.0,10.0]; XF=0.6
def load(p): return cv2.imread(p)
segs=[]
for i in range(1,6):
    full=load(f"reel/full{i}.png"); bg=load(f"reel/bg{i}.png")
    big=cv2.resize(bg,(int(SW*H/SH)+2,H)); x=(big.shape[1]-W)//2; big=big[:,x:x+W]
    small=cv2.resize(big,(W//4,H//4)); small=cv2.GaussianBlur(small,(0,0),12); back=cv2.resize(small,(W,H))
    cream=np.full_like(back,(247,250,252)); back=cv2.addWeighted(back,0.45,cream,0.55,0)
    segs.append((bg,full,back))
def frame(i,t,d):
    bg,full,back=segs[i]
    if i==0: a=1.0
    else: a=float(np.clip((t-0.8)/0.8,0,1))
    sl=cv2.addWeighted(full,a,bg,1-a,0) if a<1 else full
    z=1.0+0.03*(t/d)
    M=np.float32([[z,0,(1-z)*SW/2],[0,z,(1-z)*SH/2]])
    sl=cv2.warpAffine(sl,M,(SW,SH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    out=back.copy()
    if SC!=1.0: sl=cv2.resize(sl,(DW,DH),interpolation=cv2.INTER_AREA)
    out[Y0:Y0+DH,X0:X0+DW]=sl
    # soft shadow lines at slide edges
    return out
starts=[]; s=0
for d in DUR: starts.append(s); s+=d-XF
TOT=starts[-1]+DUR[-1]; nf=int(round(TOT*FPS))
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
   "-i","reel/music.wav","-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",
   "-c:a","aac","-b:a","192k","-af",f"afade=t=out:st={TOT-2.5}:d=2.5","-t",f"{TOT}","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
for k in range(nf):
    t=k/FPS; act=[i for i in range(5) if starts[i]<=t<starts[i]+DUR[i]]
    if len(act)==1: f=frame(act[0],t-starts[act[0]],DUR[act[0]])
    else:
        a,b=act[0],act[1]; w=(t-starts[b])/XF
        f=cv2.addWeighted(frame(a,t-starts[a],DUR[a]),1-w,frame(b,t-starts[b],DUR[b]),w,0)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print("dur",TOT,"starts",starts)
