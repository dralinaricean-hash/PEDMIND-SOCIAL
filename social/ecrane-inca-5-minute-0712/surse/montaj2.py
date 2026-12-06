"""Montaj pe voce: cadrele se schimbă în pauzele dintre părțile scriptului."""
import subprocess
D = "/home/claude/ecrane0712"; VOICE = "/home/claude/voce/voce_editata.m4a"
starts = [0, 10.3, 21.9, 42.96, 63.63, 76.53]
total = 83.0; X = 0.5
durs = [starts[i + 1] - starts[i] + X for i in range(5)] + [total - starts[5]]
for p in ("fb", "ig"):
    imgs = [f"{D}/coperta_{p}.jpg"] + [f"{D}/cadru{i}_{p}.jpg" for i in range(2, 7)]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for im, d in zip(imgs, durs):
        cmd += ["-loop", "1", "-t", f"{d:.3f}", "-framerate", "30", "-i", im]
    cmd += ["-i", f"{D}/muzica.wav", "-i", VOICE]
    fc, last = [], "[0:v]"
    for i in range(1, 6):
        fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={X}:offset={starts[i]:.3f}[v{i}]"); last = f"[v{i}]"
    fc.append(f"{last}format=yuv420p[v]")
    fc.append(f"[6:a]volume=0.20,afade=t=out:st={total-2.5:.2f}:d=2.5[mu];[7:a]volume=1.0[vo];[mu][vo]amix=inputs=2:duration=first:normalize=0[a]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{total}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            f"{D}/reel-inca-5-minute-{p}.mp4"]
    subprocess.run(cmd, check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/reel-inca-5-minute-{p}.mp4", "-frames:v", "1", f"{D}/primul_cadru_{p}.jpg"], check=True)
