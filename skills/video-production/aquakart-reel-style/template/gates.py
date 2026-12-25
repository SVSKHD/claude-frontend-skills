"""Mandatory Aquakart reel gates. Exit code 1 if any fails.

  python gates.py reel.mp4 timeline.json voice_only.wav [spec.json]

timeline.json: {duration, transitions:[s], scenes:[{id, lines:[{start,end,words:[[text,start,end]]}]}]}
spec.json (optional): {
  "duration": [28,32], "transition_types": ["bloom",...],
  "hook": {"words": 6, "last_line_from": .72, "until": 1.95},
  "labels": [["text", from, until]], "texts": ["all other on-screen text"],
  "logo": {"png": "seal.png (RGBA, exactly as composited)", "x": 84, "y": 236}}
A gate that cannot be measured is reported as NOT CHECKED, never as a pass."""
import json,os,re,subprocess,sys,tempfile,wave
import numpy as np

def ffmpeg():
    try: import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError: return 'ffmpeg'
def respellings():
    p=os.path.expanduser('~/.claude/skills/voice-sync/narration/pronunciation.json')
    if not os.path.exists(p): return None
    return {v['say'] for v in json.load(open(p,encoding='utf-8'))['terms'].values() if v['say'] not in v['match']}
def pops(m):   # a cut or glitch is one frame far above both sides; a fast camera move ramps up and down
    return [(round((i+1)/30,2),round(float(m[i]),1)) for i in range(2,len(m)-2) if m[i]>4 and m[i]>2.2*max(np.median(m[i-2:i]),np.median(m[i+1:i+3]),.5)]
def main(mp4,tl,voice,spec=None):
    FF=ffmpeg(); T=json.load(open(tl,encoding='utf-8')); S=json.load(open(spec,encoding='utf-8')) if spec else {}; R=[]
    def gate(n,ok,v): R.append((n,'NOT CHECKED' if ok is None else 'PASS' if ok else 'FAIL',v))
    i=subprocess.run([FF,'-hide_banner','-i',mp4,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr
    gate('stream',all(k in i for k in('h264','1080x1920','30 fps','yuv420p','aac','48000 Hz')),'; '.join(l.strip()[:90] for l in i.splitlines() if 'Stream #0' in l)[:200])
    pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',i)[-1]); lu=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',i)[-1]); gate('loudness',pk<=-1 and -18<=lu<=-14,f'{lu} LUFS, peak {pk} dBFS')
    # every frame, one pass; area averages so film grain does not count as movement
    L=S.get('logo'); lg=None
    if L: from PIL import Image; g=np.asarray(Image.open(L['png']).convert('RGBA'),np.float32); lg=(g[...,:3],g[...,3]>252,L['x'],L['y'])
    fc='[0:v]split[a][b];[a]scale=72:128:flags=area,format=rgb24[s];[b]format=rgb24'+(f",crop={lg[1].shape[1]}:{lg[1].shape[0]}:{lg[2]}:{lg[3]}:exact=1" if lg else ',crop=2:2:0:0')+'[c]'
    with tempfile.TemporaryDirectory() as D:
        subprocess.run([FF,'-v','error','-i',mp4,'-filter_complex',fc,'-map','[s]','-f','rawvideo',D+'/s','-map','[c]','-f','rawvideo',D+'/c'],check=True); q=np.fromfile(D+'/s',np.uint8).reshape(-1,128,72,3).astype(np.float32); c=np.fromfile(D+'/c',np.uint8)
    lum=(q@np.array([.2126,.7152,.0722],np.float32)).mean((1,2))/255; mv=np.abs(np.diff(q,axis=0)).mean((1,2,3)); ld=[]
    if lg: r,m,_,_=lg; c=c.reshape(len(q),*m.shape,3); ld=[float(np.abs(f.astype(np.float32)-r)[m].mean()) for f in c]
    n=len(lum); d=n/30; lo,hi=S.get('duration',[28,32]); gate('duration',lo<=d<=hi,f'{d:.2f} s, {n} frames')
    gate('opening moves from frame 1',mv[:6].mean()>=.8 and mv[:30].min()>=.3,f'first 0.2 s {mv[:6].mean():.2f}, quietest in first second {mv[:30].min():.2f}')
    gate('opening brightness',np.mean(lum[:60])>=.30,f'{np.mean(lum[:60]):.2f}')
    r=np.convolve(mv,np.ones(30)/30,'valid'); k=int(r.argmin()); gate('no static second',r.min()>=.35,f'quietest second {r.min():.2f} at {k/30:.1f} s'); gate('no repeated frames',(mv<.02).sum()==0,int((mv<.02).sum()))
    tr=T['transitions']; cut=[0,*tr,d]; ln=max(b-a for a,b in zip(cut,cut[1:])); shots=S.get('shot_changes'); 
    if shots: c2=sorted([*cut,*shots]); ln=max(b-a for a,b in zip(c2,c2[1:]))
    gate('visual change every 5 s',ln<=5.0+(0.7 if not shots else 0),f'longest {ln:.2f} s'+(' (scene cuts only)' if not shots else ''))
    pp=pops(mv); gate('no single-frame pops',not pp,pp or 'none')
    ty=S.get('transition_types'); gate('varied transitions',None if not ty else len(set(ty))>=4 and all(a!=b for a,b in zip(ty,ty[1:])) and sum('liquid' in x for x in ty)<=2,ty)
    gate('logo on every frame',None if not lg else sum(x<=8 for x in ld)==n,None if not lg else f'{sum(x<=8 for x in ld)}/{n}, worst difference {max(ld):.1f}/255')
    ls=[l for s in T['scenes'] for l in s['lines']]; wd=[w for l in ls for w in l['words']]
    gate('first word by 2 s',wd[0][1]<=2.0,wd[0][1]); gp=max((b[1]-a[2],a[2]) for a,b in zip(wd,wd[1:])); gate('no silence over 1 s',gp[0]<=1.0,f'longest {gp[0]:.2f} s at {gp[1]:.1f} s'); gate('ending length',d-wd[-1][2]<=3.2,f'{d-wd[-1][2]:.2f} s after last word')
    gate('caption order',all(a[1]<a[2]<=b[1]+.02 for a,b in zip(wd,wd[1:])),f'{len(wd)} words')
    v=wave.open(voice); sr=v.getframerate(); x=np.frombuffer(v.readframes(v.getnframes()),'<i2').reshape(-1,v.getnchannels())[:,0]/32768; db=lambda a,b:20*np.log10(np.sqrt(np.mean(x[int(a*sr):int(b*sr)]**2))+1e-9)
    e=[(round(float(db(w[1],w[2])),1),w[0]) for w in wd]; g=[round(float(db(t-.05,t+.05)),1) for t in tr]; gate('voice present in every caption word',min(e)[0]>-34,f'quietest {min(e)}'); gate('voice silent at transitions',max(g)<-45,g)
    h=S.get('hook'); gate('hook readable',None if not h else h['words']<=7 and h['until']-h['last_line_from']>=1.2,h); lb=S.get('labels'); gate('labels held 1.2 s',None if lb is None else all(b-a>=1.2 for _,a,b in lb),lb)
    bad=respellings(); txt=' '.join([w[0] for w in wd]+S.get('texts',[])); gate('no voice spelling on screen',None if bad is None else not [b for b in bad if b in txt],[b for b in bad or [] if b in txt])
    if os.environ.get('CURVE'): print('movement per second',[round(float(mv[i:i+30].mean()),2) for i in range(0,len(mv),30)])
    for n_,s,v_ in R: print(f'{s:12}{n_}: {v_}')
    return R
if __name__=='__main__': sys.exit(any(s=='FAIL' for _,s,_ in main(*sys.argv[1:5])))
