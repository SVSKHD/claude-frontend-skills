import json, os, subprocess, sys, wave, numpy as np, imageio_ffmpeg
sys.path.insert(0, os.path.expanduser('~/.claude/skills/voice-sync/narration'))
from narrate import restore_captions
R=__import__('os').path.expanduser('~/work/aquakart-reel-v2/'); SR=48000
FF=imageio_ffmpeg.get_ffmpeg_exe()
raw=subprocess.run([FF,'-v','error','-i',R+'audio/narration.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
v=np.frombuffer(raw,np.float32).copy()
d=json.load(open(R+'src/words.json'))
words=[w for w in d['words'] if not (w[0].startswith('[') or w[0].endswith(']'))]
# map words to sentences by token sequence (verifies the transcript matches the timestamps)
sents=d['sentences']; k=0
for s in sents:
    toks=s['te'].split(' '); ws=words[k:k+len(toks)]
    if [w[0] for w in ws]!=toks: ws=restore_captions(ws,s['te'])   # timed on the respelled narration: put caption spelling back
    assert [w[0] for w in ws]==toks, (toks,[w[0] for w in ws]); s['words']=ws; k+=len(toks)
assert k==len(words)
LEAD, GAP, TAIL = 0.30, 0.40, 1.60
# scene boundaries: between the last word of a scene and the first of the next
cuts=[]
for a,b in zip(sents,sents[1:]):
    if a['scene']!=b['scene']: cuts.append((a['words'][-1][2]+b['words'][0][1])/2)
def shift(t): return t+LEAD+GAP*sum(1 for c in cuts if t>c)
parts=[np.zeros(int(LEAD*SR),np.float32)]; prev=0
for c in cuts:
    i=int(c*SR); seg=v[prev:i]; parts+= [seg, np.zeros(int(GAP*SR),np.float32)]; prev=i
parts+=[v[prev:], np.zeros(int(TAIL*SR),np.float32)]
voice=np.concatenate(parts); N=len(voice); dur=N/SR
for s in sents: s['words']=[[w[0],round(shift(w[1]),3),round(shift(w[2]),3)] for w in s['words']]
trans=[shift(c)+GAP/2 for c in cuts]   # centre of each inserted gap (cut point shifted lands at its start)
trans=[c+LEAD+GAP*i+GAP/2 for i,c in enumerate(cuts)]
# voice gain: bring narration to about -16 dBFS RMS of speech
act=np.abs(voice)>0.02; rms=np.sqrt(np.mean(voice[act]**2)); voice*=10**(-16/20)/rms
t=np.arange(N)/SR
# ambient pad: soft sine chord with slow swell, original/generated
freqs=[146.83,220.0,277.18,329.63,440.0]
pad=sum(np.sin(2*np.pi*f*t+i)*(0.5 if f<300 else 0.25)*(1+0.3*np.sin(2*np.pi*0.07*t+i)) for i,f in enumerate(freqs))
pad/=np.abs(pad).max()
env=np.minimum(1,t/2.0)*np.minimum(1,(dur-t)/1.5)
# ducking from voice envelope
win=int(0.05*SR); ve=np.convolve(np.abs(voice),np.ones(win)/win,'same'); duck=np.where(ve>0.01,0.45,1.0)
duck=np.convolve(duck,np.ones(int(0.25*SR))/int(0.25*SR),'same')
pad=pad*env*duck*10**(-34/20)
# whooshes: band-limited noise with swept emphasis, aligned to swoosh transitions
rng=np.random.default_rng(1); wh=np.zeros(N,np.float32)
for c in trans:
    L=int(0.6*SR); n=rng.standard_normal(L); F=np.fft.rfft(n); fr=np.fft.rfftfreq(L,1/SR)
    F*=np.exp(-((np.log(fr+1)-np.log(1200))**2)/0.8); x=np.fft.irfft(F,L); x/=np.abs(x).max()
    tt=np.linspace(0,1,L); e=np.sin(np.pi*tt)**2*(0.6+0.4*tt)
    i0=int((c-0.3)*SR); i0=max(0,i0); wh[i0:i0+L]+=(x*e*10**(-27/20))[:N-i0]
mix=voice+pad+wh
pk=np.abs(mix).max(); mix*=min(1,10**(-1.5/20)/pk)
pcm=(np.clip(mix,-1,1)*32767).astype(np.int16)
with wave.open(R+'audio/master.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
scenes=[]
for s in sents:
    if not scenes or scenes[-1]['id']!=s['scene']: scenes.append({'id':s['scene'],'lines':[]})
    scenes[-1]['lines'].append({k_:s[k_] for k_ in ('te','en','words')}|{'url':s.get('url',False),'start':s['words'][0][1],'end':s['words'][-1][2]})
bounds=[0]+trans+[dur]
for i,sc in enumerate(scenes): sc['start']=bounds[i]; sc['end']=bounds[i+1]
json.dump({'duration':dur,'transitions':trans,'scenes':scenes},open(R+'src/timeline.json','w'),ensure_ascii=False,indent=1)
print('duration %.2f  transitions %s  peak %.2f dBFS'%(dur,[round(x,2) for x in trans],20*np.log10(np.abs(mix).max())))
for sc in scenes: print(sc['id'],round(sc['start'],2),round(sc['end'],2),[ (l['start'],l['end']) for l in sc['lines']])
