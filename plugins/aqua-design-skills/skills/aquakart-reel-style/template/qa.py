import subprocess, json, wave, numpy as np, imageio_ffmpeg
from PIL import Image
R=__import__('os').path.expanduser('~/work/aquakart-reel-v2/'); M=R+'out/aquakart-hair-hardwater-telugu.mp4'; FF=imageio_ffmpeg.get_ffmpeg_exe()
W,H=1080,1920; rep={}
info=subprocess.run([FF,'-hide_banner','-i',M],capture_output=True,text=True).stderr
rep['streams']=[l.strip() for l in info.splitlines() if 'Stream' in l or 'Duration' in l]
vd=subprocess.run([FF,'-hide_banner','-i',M,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
rep['audio']=[l.split('] ')[1] for l in vd.splitlines() if 'max_volume' in l or 'mean_volume' in l]
# decoded frames
p=subprocess.Popen([FF,'-v','error','-i',M,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
x,y,w,h=52,60,168,168; ref=None; ld=[]; motion=[]; prev=None; n=0; picks={}
tl=json.load(open(R+'src/timeline.json')); want={int(round(t*30)) for t in (0.5,1.6,4.5,7.03,9.0,12.5,14.3,16.0,18.8,21.5,23.62,25.0,28.0,31.5,34.46,36.0,38.6,40.9)}
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3)
    c=a[y+16:y+h-16,x+16:x+w-16].astype(np.int16)
    if ref is None: ref=c
    ld.append(float(np.abs(c-ref).mean()))
    sm=a[::8,::8].astype(np.int16)
    if prev is not None: motion.append(float(np.abs(sm-prev).mean()))
    prev=sm
    if n in want: picks[n]=Image.fromarray(a.copy()).resize((270,480))
    n+=1
rep['frames_decoded']=n; rep['logo_chip_meanabsdiff_max']=round(max(ld),2); rep['frames_logo_ok(<=2)']=sum(d<=2 for d in ld)
mo=np.array(motion); tr=[int(t*30) for t in tl['transitions']]
non=[(i+1,round(v,1)) for i,v in enumerate(mo) if not any(abs(i+1-t)<=10 for t in tr)]
non.sort(key=lambda z:-z[1]); rep['largest_frame_jumps_outside_transitions']=non[:5]
rep['median_frame_delta']=round(float(np.median(mo)),2)
ks=sorted(picks); s=Image.new('RGB',(270*6,480*3),'white')
for i,k in enumerate(ks): s.paste(picks[k],((i%6)*270,(i//6)*480))
s.save(R+'out/contact-sheet.png')
# caption sync: voice energy inside each highlighted word vs the inserted silences
with wave.open(R+'audio/master.wav') as wv: sr=wv.getframerate(); au=np.frombuffer(wv.readframes(wv.getnframes()),np.int16).astype(np.float32)/32768
def rms(t0,t1): s_=au[int(t0*sr):int(t1*sr)]; return float(20*np.log10(np.sqrt(np.mean(s_**2))+1e-9))
wr=[(wd[0],round(rms(wd[1],wd[2]),1)) for sc in tl['scenes'] for l in sc['lines'] for wd in l['words']]
rep['words']=len(wr); rep['quietest_words_dBFS']=sorted(wr,key=lambda z:z[1])[:3]
rep['transition_gap_rms_dBFS']=[round(rms(t-0.15,t+0.15),1) for t in tl['transitions']]
json.dump(rep,open(R+'out/qa-report.json','w'),ensure_ascii=False,indent=1); print(json.dumps(rep,ensure_ascii=False,indent=1))
