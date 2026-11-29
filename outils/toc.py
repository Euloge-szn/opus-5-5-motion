"""Rythme « toc toc » : raccourcit chaque blanc de la voix.
python outils/toc.py entree.wav sortie.wav [blanc_garde_s=0.09] [seuil_db=-38]
Les blancs plus longs que blanc_garde sont réduits à blanc_garde, avec un fondu de 8 ms."""
import sys, subprocess, numpy as np
sys.stdout.reconfigure(encoding="utf-8")  # accents lisibles dans le terminal Windows
src, dst = sys.argv[1], sys.argv[2]
garde = float(sys.argv[3]) if len(sys.argv) > 3 else 0.09
seuil = float(sys.argv[4]) if len(sys.argv) > 4 else -38
SR = 48000
raw = subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
x = np.frombuffer(raw, np.float32).copy()
fen = int(0.01*SR)
n = len(x)//fen
rms = np.sqrt((x[:n*fen].reshape(n,fen)**2).mean(1)+1e-12)
db = 20*np.log10(rms/ (np.abs(x).max()+1e-9))
voix = db > seuil
# blancs = suites de fenêtres sous le seuil
morceaux=[]; i=0; ancien=0; total_coupe=0
g = int(garde/0.01)
while i < n:
    if not voix[i]:
        j=i
        while j<n and not voix[j]: j+=1
        if j-i > g and i>0 and j<n:
            a=(i+g//2)*fen; b=(j-g//2)*fen
            morceaux.append(x[ancien:a]); ancien=b; total_coupe+=(b-a)/SR
        i=j
    else: i+=1
morceaux.append(x[ancien:])
f=int(0.008*SR); out=[]
for k,m in enumerate(morceaux):
    m=m.copy()
    if k>0 and len(m)>f: m[:f]*=np.linspace(0,1,f)
    if k<len(morceaux)-1 and len(m)>f: m[-f:]*=np.linspace(1,0,f)
    out.append(m)
y=np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s16le',dst],input=y.tobytes())
print(f"{len(x)/SR:.1f} s -> {len(y)/SR:.1f} s ({total_coupe:.1f} s de blancs coupés, {len(morceaux)-1} coupes)")
