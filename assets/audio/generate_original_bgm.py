# -*- coding: utf-8 -*-
"""R5 original procedural BGM generator.
All melodies, envelopes and synthesis code in this file were written for this task.
No external audio, samples, melodies or commercial-game motifs are used.
"""
from pathlib import Path
import numpy as np, wave, json, hashlib, datetime

ROOT=Path(r"E:\gpt-work\01_游戏项目与版本\R5_音频与内容专项修复")
AUDIO=ROOT/"assets"/"audio"
AUDIO.mkdir(parents=True,exist_ok=True)
SR=22050

def midi(n): return 440.0*2**((n-69)/12)

def env(n, a=0.01, r=0.08, sustain=0.72):
    a=max(1,int(a*SR)); r=max(1,int(r*SR))
    e=np.ones(n)*sustain
    if a<n: e[:a]=np.linspace(0,1,a)
    if r<n: e[-r:]=np.linspace(sustain,0,r)
    return e

def tone(freq,dur,kind="tri",gain=.12,a=.01,r=.08):
    n=int(dur*SR); t=np.arange(n)/SR
    if kind=="square":
        # band-limited-ish additive square to reduce harsh aliasing
        y=sum(np.sin(2*np.pi*freq*(2*k+1)*t)/(2*k+1) for k in range(6))*0.55
    elif kind=="sine": y=np.sin(2*np.pi*freq*t)
    else:
        y=np.sin(2*np.pi*freq*t)+.22*np.sin(4*np.pi*freq*t)+.08*np.sin(6*np.pi*freq*t)
    return y*env(n,a,r)*gain

def noise(dur,gain=.03,hp=False):
    n=int(dur*SR); x=np.random.default_rng(19).normal(0,1,n)
    if hp:
        # simple one-pole high-pass difference
        x=x-np.concatenate([[0],x[:-1]])*.92
    return x*env(n,.003,.04,.5)*gain

def add(buf,start,sig):
    i=int(start*SR); j=min(len(buf),i+len(sig))
    if i>=len(buf): return
    buf[i:j]+=sig[:j-i]

def normalize(buf,peak=.82):
    m=np.max(np.abs(buf))+1e-9
    return buf*(peak/m)

def write_wav(path,buf):
    x=np.clip(buf,-1,1)
    pcm=(x*32767).astype('<i2')
    with wave.open(str(path),'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def tide():
    bpm=120; beat=60/bpm; bars=16; dur=bars*4*beat
    b=np.zeros(int(dur*SR)+SR)
    # C G Am F, bright but small; eighth-note arpeggios and soft bass pulse.
    chords=[(48,[60,64,67,72]),(43,[59,62,67,71]),(45,[57,60,64,69]),(41,[57,60,65,69])]
    melody=[76,0,79,81,79,76,74,0,72,0,74,76,79,0,76,0,
            74,0,77,79,81,79,77,0,74,72,71,0,67,0,71,0,
            69,0,72,76,77,76,72,0,69,72,74,0,72,0,69,0,
            72,74,77,79,81,0,79,77,76,74,72,0,71,72,0,0]
    for bar in range(bars):
        root,arp=chords[(bar//2)%4]
        bt=bar*4*beat
        # bass on beats, light fifth movement
        for q in range(4):
            note=root if q in (0,2) else root-12 if q==3 else root+7
            add(b,bt+q*beat,tone(midi(note),beat*.82,"tri",.11,.012,.09))
        # off-beat arpeggio sparkles
        for e in range(8):
            note=arp[(e+(bar%2)*2)%len(arp)]+12
            add(b,bt+e*beat/2,tone(midi(note),beat*.42,"sine",.045,.006,.05))
        # soft hat on offbeats
        for q in range(4):
            add(b,bt+(q+.5)*beat,noise(.055,.012,True))
        # sparse lead, two bars per phrase
        for e,m in enumerate(melody[(bar%4)*16:(bar%4)*16+16]):
            if m:
                add(b,bt+e*beat/2,tone(midi(m),beat*.72,"tri",.075,.012,.12))
    # gentle ending release and click guard
    fade=int(.08*SR); b[-fade:]*=np.linspace(1,0,fade); b[:fade]*=np.linspace(0,1,fade)
    return normalize(b[:int(dur*SR)],.78)

def rift():
    bpm=72; beat=60/bpm; bars=12; dur=bars*4*beat  # 40s
    b=np.zeros(int(dur*SR)+SR)
    # Dm - Bb - F - C, low drone + slow pad + restrained pulse + sparse lead.
    roots=[38,34,41,36]
    pads=[[50,53,57],[46,50,53],[41,45,48],[48,52,55]]
    lead=[62,0,0,65,0,69,0,0,67,0,65,0,62,0,0,0,
          58,0,0,62,0,65,0,0,64,0,62,0,58,0,0,0,
          65,0,69,0,72,0,69,0,67,65,0,64,0,0,0,0,
          60,0,64,0,67,0,72,0,71,0,67,0,64,0,0,0]
    for bar in range(bars):
        root=roots[(bar//3)%4]; chord=pads[(bar//3)%4]; bt=bar*4*beat
        # drone root+fifth, low amplitude
        for m in [root,root+7]:
            add(b,bt,tone(midi(m),4*beat*1.02,"sine",.055,.55,.7))
        # pad chord at bar start
        for m in chord:
            add(b,bt,tone(midi(m),4*beat*.98,"tri",.026,.45,.65))
        # restrained pulse every beat, stronger first
        for q in range(4):
            g=.10 if q==0 else .055
            add(b,bt+q*beat,tone(midi(root-12),beat*.55,"sine",g,.006,.16))
        # distant percussive noise swell at bar boundaries
        if bar%2==0: add(b,bt,noise(1.4,.018,False))
        # lead eighth grid, sparse
        seq=lead[(bar%4)*16:(bar%4)*16+16]
        for e,m in enumerate(seq):
            if m:
                add(b,bt+e*beat/2,tone(midi(m),beat*1.4,"sine",.06,.025,.28))
    fade=int(.12*SR); b[-fade:]*=np.linspace(1,0,fade); b[:fade]*=np.linspace(0,1,fade)
    return normalize(b[:int(dur*SR)],.8)

manifest={}
for name,fn in [("tideline_fox_lantern_loop.wav",tide),("rift_vigil_last_watcher_loop.wav",rift)]:
    x=fn(); p=AUDIO/name; write_wav(p,x)
    manifest[name]={"bytes":p.stat().st_size,"seconds":round(len(x)/SR,3),"sampleRate":SR,"channels":1,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"peak":float(np.max(np.abs(x))),"rms":float(np.sqrt(np.mean(x*x))),"source":"R5 procedural original synthesis","generatedAt":datetime.datetime.now().isoformat(timespec='seconds')}
(ROOT/"07_音乐素材与授权记录.draft.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(manifest,ensure_ascii=False,indent=2))
