"""Montaj Reel: python3 montaj.py [voce.(m4a|mp3|wav)]
Duratele cadrelor sunt proporționale cu segmentele scriptului aprobat (număr de cuvinte)."""
import subprocess, sys, json
D = "/home/claude/ecrane0712"
voice = sys.argv[1] if len(sys.argv) > 1 else None
words = [15, 30, 46, 31, 14]           # cadrele 1–5, după scriptul aprobat
if voice:
    vd = float(json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", voice]))["format"]["duration"])
else:
    vd = 52.0
durs = [vd * w / sum(words) for w in words]
durs[0] += 0.6                          # intrare înainte de voce
durs.append(5.0)                        # cadrul final
X = 0.5                                 # crossfade
total = sum(durs) - X * (len(durs) - 1)
for p in ("fb", "ig"):
    imgs = [f"{D}/coperta_{p}.jpg"] + [f"{D}/cadru{i}_{p}.jpg" for i in range(2, 7)]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for im, d in zip(imgs, durs):
        cmd += ["-loop", "1", "-t", f"{d:.3f}", "-framerate", "30", "-i", im]
    cmd += ["-i", f"{D}/muzica.wav"]
    if voice: cmd += ["-i", voice]
    fc, last, off = [], "[0:v]", 0
    for i in range(1, len(imgs)):
        off += durs[i - 1] - X
        fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[v{i}]"); last = f"[v{i}]"
    fc.append(f"{last}format=yuv420p[v]")
    m = len(imgs)
    if voice:
        fc.append(f"[{m}:a]volume=0.22,afade=t=out:st={total-2:.2f}:d=2[mu];[{m+1}:a]adelay=600|600,volume=1.0[vo];[mu][vo]amix=inputs=2:duration=first:normalize=0[a]")
    else:
        fc.append(f"[{m}:a]volume=0.5,afade=t=out:st={total-2:.2f}:d=2[a]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            f"{D}/reel-incа-5-minute-{p}.mp4".replace("а", "a")]
    subprocess.run(cmd, check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/reel-inca-5-minute-{p}.mp4", "-frames:v", "1", f"{D}/primul_cadru_{p}.jpg"], check=True)
print("durate:", [round(x, 1) for x in durs], "total", round(total, 1))
