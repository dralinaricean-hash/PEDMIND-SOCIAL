import numpy as np, wave
SR=44100; BPM=80; beat=60/BPM; bar=3*beat
N={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def hz(n):
    name,o=n[:-1],int(n[-1]); return 440*2**((N[name]+12*(o+1)-69)/12)
mel=[[('E5',1),('A5',1),('C6',1)],[('A5',2),('F5',1)],[('G5',1),('E5',1),('G5',1)],[('G#5',2),('B5',1)],
     [('A5',1),('C6',1),('E6',1)],[('D6',2),('C6',1)],[('B5',1),('G#5',1),('E5',1)],[('A5',3)],
     [('C6',1),('A5',1),('F5',1)],[('D6',1),('B5',1),('G5',1)],[('E6',2),('D6',1)],[('C6',1),('B5',1),('A5',1)],
     [('A5',1),('C6',1),('F6',1)],[('E6',1),('D6',1),('B5',1)],[('C6',3)]]
ch=[('A2',['A4','C5','E5']),('F2',['A4','C5','F5']),('C3',['G4','C5','E5']),('E2',['G#4','B4','E5']),
    ('A2',['A4','C5','E5']),('D3',['A4','D5','F5']),('E2',['G#4','B4','D5']),('A2',['A4','C5','E5']),
    ('F2',['A4','C5','F5']),('G2',['G4','B4','D5']),('C3',['G4','C5','E5']),('A2',['A4','C5','E5']),
    ('F2',['A4','C5','F5']),('G2',['G4','B4','D5']),('C3',['G4','C5','E5'])]
T=len(mel)*bar+4.0; out=np.zeros(int(T*SR)); rng=np.random.default_rng(7)
def tine(f,t0,amp,dec=1.8):
    t0=max(0.0,t0)
    n=int(min(dec*3,T-t0)*SR); t=np.arange(n)/SR
    s=np.zeros(n)
    for k,a,dk in [(1,1.0,1.0),(2.0,0.28,0.55),(3.98,0.14,0.3),(5.4,0.07,0.18)]:
        s+=a*np.sin(2*np.pi*f*k*t+rng.uniform(0,6))*np.exp(-t/(dec*dk))
    s*=np.minimum(1,t/0.003)*(1+0.03*np.sin(2*np.pi*5*t))
    i=int(t0*SR); out[i:i+n]+=amp*s[:len(out)-i]
def bass(f,t0,amp):
    n=int(2.6*SR); t=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t))*np.exp(-t/1.2)*np.minimum(1,t/0.01)
    i=int(t0*SR); out[i:i+n]+=amp*s[:len(out)-i]
for b,(m,(bn,arp)) in enumerate(zip(mel,ch)):
    t0=b*bar; warm=b>=8
    bass(hz(bn),t0,0.22 if warm else 0.16)
    for j,n in enumerate(arp[1:] if b%2 else arp[:2]):
        tine(hz(n),t0+(j+1)*beat+rng.uniform(-.01,.01),0.10 if warm else 0.08,1.4)
    tt=t0
    for n,d in m:
        tine(hz(n),tt+rng.uniform(-.008,.008),0.30*(0.9+0.2*rng.random()),2.0); tt+=d*beat
# final arpeggio
fe=len(mel)*bar-0.3
for j,n in enumerate(['C5','E5','G5','C6','E6']): tine(hz(n),fe+0.12*j,0.18,2.5)
# simple reverb
ir_n=int(2.2*SR); ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR/0.55); ir[0]=0
from scipy.signal import fftconvolve
wet=fftconvolve(out,ir)[:len(out)]; wet/=np.abs(wet).max()+1e-9
mix=out/np.abs(out).max()*0.8+wet*0.18
L=int(T*SR); fade=int(2.5*SR); mix[-fade:]*=np.linspace(1,0,fade)
mix=mix/np.abs(mix).max()*0.85
st=np.stack([mix,np.roll(mix,int(0.012*SR))*0.98],1)
with wave.open("reel/music.wav","w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
print("len",T)
