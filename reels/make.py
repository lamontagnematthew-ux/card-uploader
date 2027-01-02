#!/usr/bin/env python3
"""python3 make.py specs/<key>.json [test|go]   (see README.md for the spec of each style)"""
import sys,os,io,json,re,base64,subprocess,struct,hashlib,glob
import numpy as np,soundfile as sf
from scipy.signal import resample_poly,lfilter,butter,sosfilt
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));W=os.path.abspath(H+'/../../reels-work');os.makedirs(W,exist_ok=True);M=W+'/models/';SR=44100
# ---------- voice
_t=_r=None
def tts(text,out,temp,seed):
    global _t
    import sherpa_onnx as s
    if _t is None:
        d=M+'sherpa-onnx-pocket-tts-int8-2026-01-26/';_t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(pocket=s.OfflineTtsPocketModelConfig(lm_flow=d+'lm_flow.int8.onnx',lm_main=d+'lm_main.int8.onnx',encoder=d+'encoder.onnx',decoder=d+'decoder.int8.onnx',text_conditioner=d+'text_conditioner.onnx',vocab_json=d+'vocab.json',token_scores_json=d+'token_scores.json'),num_threads=4)))
    a,sr=sf.read(H+'/voice/ref.wav',dtype='float32');a=a if a.ndim==1 else a.mean(1);g=s.GenerationConfig();g.reference_audio=a;g.reference_sample_rate=sr;g.num_steps=10;g.extra={'temperature':str(temp),'seed':str(seed),'max_reference_audio_len':'12'}
    r=_t.generate(text,g);x=np.array(r.samples);sf.write(out,x,r.sample_rate);return x,r.sample_rate
def hear(a,sr):
    global _r
    import sherpa_onnx as s
    if _r is None:d=M+'sherpa-onnx-whisper-base.en/base.en-';_r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
    a=resample_poly(a,16000,sr).astype('float32');st=_r.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(4000,'f4'),a,np.zeros(8000,'f4')]));_r.decode_stream(st);return st.result.text.strip()
NUM=set('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand and'.split())
def voice(text):
    if text=='HOOK_KEEP':return trim(*sf.read(H+'/voice/hook-keep.wav')),1.
    c=f'{W}/v-{hashlib.md5(text.encode()).hexdigest()[:12]}'
    if not os.path.exists(c+'.json'):
        best=None;ws=[w for w in re.findall("[a-z']+",text.lower()) if w not in NUM]
        for i in range(7):
            x,sr=tts(text,c+'-t.wav',.65+.03*i,i+5);h=hear(x,sr);g=re.sub("[^a-z0-9' ]",' ',h.lower());sc=sum(w in g for w in ws)/max(1,len(ws))-abs(len(g.split())-len(text.split()))*.04
            if len(x)/sr>1.2+.62*len(text.split()):sc-=.3
            if best is None or sc>best[0]+.01:best=(sc,h);os.replace(c+'-t.wav',c+'.wav')
            if sc>.97:break
        json.dump(best,open(c+'.json','w'))
    sc,h=json.load(open(c+'.json'));print(('OK   ' if sc>=.8 else 'CHECK'),round(sc,2),'| wrote:',text,'| heard:',h,flush=True)
    return trim(*sf.read(c+'.wav')),sc
def trim(a,q):
    a=resample_poly(a,SR//300,q//300);z=np.where(abs(a)>.012)[0];a=a[max(z[0]-300,0):z[-1]+2500];return a/np.sqrt((a[abs(a)>.02]**2).mean())*.17
# ---------- pictures
CARDS=json.load(open(H+'/cards.json'))
def enc(im,q=88):b=io.BytesIO();im.save(b,'JPEG',quality=q);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def hi(s,w=1400):
    if s not in CARDS:sys.exit(f'unknown card {s}; pick from cards.json')
    c=Image.open(f'{H}/cards/{s}.jpg').convert('RGB');return c if w==1400 else c.resize((w,int(w*1.395)),Image.LANCZOS)
def art(s,w=900):c=hi(s);a,b=c.size;return enc(c.crop((int(a*.118),int(b*.128),int(a*.878),int(b*.512))).resize((w,int(w*.70)),Image.LANCZOS))
def bg(k):
    f=f'{H}/bg/{k}.jpg'
    if not os.path.exists(f):sys.exit('unknown bg '+k)
    return enc(Image.open(f),80)
# ---------- sounds
r=np.random.default_rng(4)
def pop(f=450):t=np.arange(int(.13*SR))/SR;return np.sin(2*np.pi*(f*t+f*.09*(1-np.exp(-40*t))))*np.exp(-32*t)
def hit():t=np.arange(int(.5*SR))/SR;return np.sin(2*np.pi*(52*t+3.4*(1-np.exp(-26*t))))*np.exp(-7*t)+r.normal(size=len(t))*np.exp(-45*t)*.25
def whoosh(d=.35):t=np.arange(int(d*SR));return sosfilt(butter(2,[400,4200],'bp',fs=SR,output='sos'),r.normal(size=len(t)))*np.sin(np.pi*t/len(t))**2
def tick():t=np.arange(int(.04*SR))/SR;return np.sin(2*np.pi*1900*t)*np.exp(-130*t)
def ding():t=np.arange(int(.7*SR))/SR;return (np.sin(2*np.pi*1046*t)+.5*np.sin(2*np.pi*1568*t))*np.exp(-6*t)
BASE='''body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;background:#000;font-family:Anton;text-transform:uppercase}section{position:absolute;inset:0;display:none;overflow:hidden}section *{position:absolute;box-sizing:border-box}section span,section br{position:static}.c{left:0;width:1080px;text-align:center;line-height:1.1}.fit{white-space:nowrap}.ft{font-family:Inter;font-weight:700;font-size:28px;letter-spacing:10px;top:1690px;opacity:.85;color:#fff}.y{color:#ffd400}.bg{left:-60px;top:-100px;width:1200px;height:2120px;object-fit:cover}'''
JS='''const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),bk=x=>{x=cl(x);return 1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)},io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},$=(e,s)=>[...e.querySelectorAll(s)],E=$(document,'section');
window.fit=()=>E.forEach(e=>{e.style.display='block';$(e,'[data-w]').forEach(b=>{let n=0,fs=parseFloat(getComputedStyle(b).fontSize);const mw=+b.dataset.w,o=b.style.width;b.style.width='max-content';b.style.whiteSpace='nowrap';const w=b.getBoundingClientRect().width;b.style.width=o;if(w>mw)b.style.fontSize=fs*mw/w+'px'});e.style.display='none'});
window.f=t=>{const c=S.findLastIndex(s=>t>=s-1e-6),u=t-S[c];E.forEach((e,i)=>e.style.display=i==c?'block':'none');G(E[c],c,u,(S[c+1]||D)-S[c],t)};'''
FT='<div class="c ft">CARDS BY MATTHEW</div>'
two=lambda a,b,top,fs,col='#ffd400':f'<div class="c t" data-w=1000 style="top:{top}px;font-size:{fs}px;color:#fff">{a}<br><span style="color:{col}">{b}</span></div>'
def build(key,says,gaps,css,secs,G,beat,fx,mode):
    z=[voice(s) for s in says];v=[a for a,_ in z];bad=[s for s,(a,c) in zip(says,z) if c<.8]
    if bad:print('WARNING: reword these lines, the voice did not say them clearly:',bad)
    st=[0]
    for a,g in zip(v,gaps):st.append(round(st[-1]+len(a)/SR+g,3))
    D=round(st.pop(),2);n=int(D*SR);vx=np.zeros(n);x=np.zeros(n)
    def put(b,s,t,g):i=int(max(t,0)*SR);s=s[:n-i];b[i:i+len(s)]+=s*g
    for a,t in zip(v,st):put(vx,a,t+.05,1)
    end=[t+len(a)/SR for a,t in zip(v,st)];fx(lambda s,t,g:put(x,s,t,g),st,end,D)
    bf=f'{H}/beats/{beat}.mp3'
    if not os.path.exists(bf):sys.exit('unknown beat '+beat)
    raw=subprocess.run(['ffmpeg','-v','error','-i',bf,'-t',str(D+.5),'-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout
    m=np.frombuffer(raw,'f4').reshape(-1,2)[:n].astype(float).copy();m=np.pad(m,((0,n-len(m)),(0,0)));m/=np.sqrt((m**2).mean());k=np.exp(-1/(SR*.09));env=np.minimum(lfilter([1-k],[1,-k],abs(vx))/.05,1)
    m*=(.15*10**(-9*env/20))[:,None];q=int(.5*SR);m[-q:]*=np.linspace(1,0,q)[:,None];y=np.tanh((m+(x*.55)[:,None]+(vx*1.25)[:,None])*1.15);sf.write(f'{W}/{key}.wav',y*.89/abs(y).max(),SR)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.set_content(f'<meta charset=utf-8><style>{BASE}{css}</style>'+''.join(f'<section>{s}</section>' for s in secs));g.add_script_tag(content=f'const S={st},D={D},EN={end};'+JS+G);g.evaluate("document.fonts.ready");g.evaluate("Promise.all([...document.images].map(i=>i.decode()))");g.wait_for_timeout(400);g.evaluate('fit()')
        T=[.3];
        for i in range(len(st)):T+=[(st+[D])[i+1]-.1]
        R=Image.new('RGB',(1620,576*-(-len(T)//5)))
        for i,t in enumerate(T):g.evaluate(f'f({t})');R.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((324,576)),(i%5*324,i//5*576))
        R.save(f'{W}/{key}.jpg');print('frames to look at:',f'{W}/{key}.jpg','length',D)
        if mode=='go':
            out=f'{W}/{key}.mp4';e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',f'{W}/{key}.wav','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out],stdin=subprocess.PIPE)
            for i in range(int(D*30)):g.evaluate(f'f({i/30})');e.stdin.write(g.screenshot(type='jpeg',quality=93))
            e.stdin.close();e.wait();pack(out,key,D)
        b.close()
def pack(f,key,d):
    br=int(1.40e6*8/d-100000);o=f'{W}/up-{key}.mp4';b=['ffmpeg','-y','-v','error','-i',f,'-vf','scale=900:1600:flags=lanczos','-c:v','libx264','-preset','veryslow','-pix_fmt','yuv420p','-b:v',str(br)]
    subprocess.run(b+['-pass','1','-passlogfile',f'{W}/{key}','-an','-f','mp4','/dev/null'],check=True);subprocess.run(b+['-pass','2','-passlogfile',f'{W}/{key}','-c:a','aac','-b:a','96k','-movflags','+faststart',o],check=True)
    q=open(o,'rb').read()
    if len(q)>1.52e6:sys.exit('too big, shorten the reel')
    a=struct.pack('>I',len(q))+q;h=-(-len(a)//2400);os.makedirs(H+'/out',exist_ok=True);Image.frombytes('RGB',(800,h),a.ljust(2400*h,b'\0')).save(f'{H}/out/{key}.png');print('ready to upload:',f'reels/out/{key}.png',len(q),'bytes')
# ---------- styles
def keep(s,mode):
    a=s['card'];ep=s['ep'];im=[enc(Image.open(f'{H}/angles/{a}-{i}.jpg')) for i in (1,2,3)];B=s.get('bg','forest0')
    css='.ph{left:0;top:395px;width:1080px}.sh{inset:0;background:linear-gradient(rgba(0,0,0,.72),rgba(0,0,0,.05) 32%,rgba(0,0,0,.05) 66%,rgba(0,0,0,.75))}.tag{font-family:Inter;font-weight:700;font-size:34px;letter-spacing:9px;color:#ffd400;top:150px}.h1{font-size:126px;top:198px;color:#fff}.h2{font-size:92px;top:340px;color:#ffd400}.w{left:0;width:1080px;text-align:center;line-height:1;color:#fff;-webkit-text-stroke:20px #101010;paint-order:stroke;text-shadow:0 12px 26px rgba(0,0,0,.6)}.w.y{color:#ffd400}.cd{left:60px;top:210px;width:960px;border-radius:40px;box-shadow:0 30px 80px #000}'
    hd=lambda t,x,y:f'<div class="c tag">{t}</div><div class="c h1" data-w=980>{x}</div><div class="c h2" data-w=980>{y}</div>{FT}'
    secs=[f'<img class=bg src="{bg(B)}" style="filter:brightness(.6)"><img class=cd src="{enc(hi(a,960))}"><div style="inset:0;background:rgba(0,0,0,.28)"></div><div class="w y" data-t=0 style="top:420px;font-size:310px">keep it</div><div class=w data-t=.45 style="top:780px;font-size:150px">or</div><div class="w y" data-t=.6 style="top:970px;font-size:310px">sell it?</div>']+[f'<img class=ph src="{im[i]}"><div class=sh></div>'+h for i,h in enumerate([hd(f'EPISODE {ep}',s['name'],s['set']),hd('WHAT WE KNOW','listed at '+s['price'],s['joke']),hd('YOU DECIDE','keep it or sell it?','comment your vote')])]
    G='''function G(e,c,u,d,t){if(c==0){const q=eo(u/.55);e.querySelector('.cd').style.transform=`scale(${1.3-.3*q+.015*u}) rotate(${(1-q)*-7+Math.sin(u*2)*1.5}deg)`;$(e,'.w').forEach(s=>{const a=u-s.dataset.t;s.style.visibility=a<0?'hidden':'visible';s.style.transform=`scale(${.5+.5*bk((a+.05)/.17)}) rotate(${(1-cl(a/.2))*-6}deg)`});return}e.querySelector('.ph').style.transform=`scale(${1.06-.06*eo(u/.3)+.02*u})`}'''
    def fx(p,st,en,D):
        p(hit(),0,.45);p(hit(),.6,.5)
        for t in st[1:]:p(whoosh(),t-.2,.16);p(hit(),t,.25)
    L=s['says'];assert len(L)==3;build(s['key'],['HOOK_KEEP']+L,[.3,.2,.25,1.0],css,secs,G,s['beat'],fx,mode)
def fine(s,mode):
    C=s['cards'];assert len(C)==3;im=[enc(hi(c['card'])) for c in C]
    css='.z{left:0;top:0;width:1400px;height:1953px;transform-origin:0 0}.hl{width:0;height:42px;left:150px;background:rgba(255,225,0,.5);mix-blend-mode:multiply}.v{inset:0;background:radial-gradient(transparent 45%,rgba(0,0,0,.75)),linear-gradient(rgba(0,0,0,.85),transparent 30%,transparent 62%,rgba(0,0,0,.9))}.s{top:1330px;font-size:104px;color:#ffe100}'
    cd=lambda i:f'<div class=z><img src="{im[i]}" style="left:0;top:0;width:1400px"><div class=hl style="top:1725px"></div><div class=hl style="top:1767px"></div></div><div class=v></div>'
    secs=[cd(0)+two(*s['hook'],170,150,'#ffe100')]+[cd(i)+f'<div class="c s" data-w=1000>{C[i]["text"]}</div>{FT}' for i in range(3)]+['<div class=v></div>'+''.join(f'<img src="{im[i]}" class=q style="left:{40+i*340}px;top:640px;width:320px;border-radius:14px">' for i in range(3))+f'<div class="c" data-w=1000 style="top:250px;font-size:170px;color:#fff">{s["end"][0]}</div><div class="c s" data-w=1000 style="top:1180px">{s["end"][1]}</div><div class="c ft" style="top:1560px">comment 1, 2 or 3</div>']
    G='''const cam=(z,x,y,s)=>z.style.transform=`translate(${540-x*s}px,${960-y*s}px) scale(${s})`;
function G(e,c,u,d,t){if(c==4){$(e,'.q').forEach((q,i)=>q.style.transform=`translateY(${(1-eo((u-i*.1)/.35))*900}px) rotate(${(i-1)*4}deg)`);return}const z=e.querySelector('.z');if(c==0){const q=io(u/d);cam(z,700,980-240*q,.74+.3*q);$(e,'.t').forEach(x=>x.style.transform=`scale(${.7+.3*bk((u+.08)/.2)})`);return}const q=io((u-.12)/.75);cam(z,700,620+1145*q,.9+.05*q+.012*u);const h=$(e,'.hl');h[0].style.width=1100*cl((u-.95)/.5)+'px';h[1].style.width=1100*cl((u-1.45)/.5)+'px';const s=e.querySelector('.s');s.style.opacity=u>.95?1:0;s.style.transform=`scale(${.6+.4*bk((u-.95)/.2)})`}'''
    def fx(p,st,en,D):
        p(hit(),0,.5);[(p(whoosh(.6),t+.1,.2),p(hit(),t+.95,.4)) for t in st[1:4]];p(hit(),st[4],.5)
    build(s['key'],[s['hook_say']]+[c['say'] for c in C]+[s['end_say']],[.12,.35,.35,.35,1.1],css,secs,G,s['beat'],fx,mode)
def badge(s,mode):
    C=s['cards'];assert len(C)==4;K=s.get('color','#c8102e')
    css='.lan{left:515px;top:-500px;width:50px;height:920px;background:%s}.clip{left:490px;top:395px;width:100px;height:60px;border-radius:12px;background:#9aa0a6}.bd{left:130px;top:440px;width:820px;height:1130px;border-radius:44px;background:#fff;box-shadow:0 30px 70px rgba(0,0,0,.5);overflow:hidden;color:#111}.hd{left:0;top:0;width:820px;height:130px;background:%s;color:#fff;font-family:Inter;font-weight:800;font-size:40px;letter-spacing:9px;line-height:130px;text-align:center}.bd img{left:80px;top:170px;width:660px;height:462px;border-radius:18px}.nm{left:0;width:820px;text-align:center;top:650px;font-size:130px;line-height:1.1}.jb{left:50px;width:720px;top:825px;font-size:70px;line-height:1.1;text-align:center;color:%s;text-wrap:balance}.br{left:160px;top:1010px;width:500px;height:70px;background:repeating-linear-gradient(90deg,#111 0 5px,#fff 5px 9px,#111 9px 11px,#fff 11px 18px)}.w{transform-origin:540px -500px;inset:0}.t{text-shadow:0 6px 0 #111,0 10px 30px rgba(0,0,0,.6)}'%(K,K,K)
    bd=lambda c:f'<img class=bg src="{bg(c["bg"])}"><div class=w><div class=lan></div><div class=bd><div class=hd>{s["badge"]}</div><img src="{art(c["card"])}"><div class=nm data-w=760>{c["name"]}</div><div class=jb>{c["text"]}</div><div class=br></div></div><div class=clip></div></div>{FT}'
    mini=''.join(f'<div class=q style="left:{70+(i%2)*480}px;top:{560+(i//2)*480}px;width:460px;height:440px;background:#fff;border-radius:26px;overflow:hidden;color:#111"><img src="{art(c["card"])}" style="left:20px;top:20px;width:420px;height:294px;border-radius:12px"><div data-w=420 style="left:0;width:460px;text-align:center;top:325px;font-size:76px;line-height:1.2">{c["name"]}</div></div>' for i,c in enumerate(C))
    fr=lambda h:f'<img class=bg src="{bg(s["bg"])}"><div style="inset:0;background:rgba(0,0,0,.35)"></div>'+two(*h,190,130)+mini
    secs=[fr(s['hook'])]+[bd(c) for c in C]+[fr(s['end'])+f'<div class="c ft" style="top:1600px">{s.get("foot","tag them")}</div>']
    G='''function G(e,c,u,d,t){if(c==0||c==5){$(e,'.q').forEach((q,i)=>q.style.transform=`scale(${bk((u-i*.07+.12)/.22)}) rotate(${[-3,2,2,-3][i]}deg)`);return}const w=e.querySelector('.w');w.style.transform=`translateY(${-1900*(1-eo(u/.3))}px) rotate(${9*Math.exp(-1.9*u)*Math.cos(6.2*u)}deg)`;const j=e.querySelector('.jb'),a=u-.95;j.style.opacity=a>0?1:0;j.style.transform=`scale(${1+.9*(1-eo(a/.16))}) rotate(-2deg)`}'''
    def fx(p,st,en,D):
        for i in range(4):p(pop(420+70*i),i*.07,.2);p(pop(420+70*i),st[5]+i*.07,.2)
        p(hit(),0,.4);[(p(whoosh(),t-.08,.2),p(hit(),t+.95,.45)) for t in st[1:5]]
    build(s['key'],[s['hook_say']]+[c['say'] for c in C]+[s['end_say']],[.1,.35,.35,.35,.35,1.3],css,secs,G,s['beat'],fx,mode)
def hilo(s,mode):
    C=s['cards'];assert len(C)==4 and len(s['says'])==7;A=[enc(hi(c['card'],900)) for c in C];P=[float(c['price'].strip('$')) for c in C];col=s.get('colors',['#d7263d','#1b4dd8','#6a1fc2','#0b8a4a']);u1,u2=int(P[1]>P[0]),int(P[2]>P[1])
    css='.p{left:0;width:1080px;height:960px;overflow:hidden}.p img{left:45px;width:440px;border-radius:20px;box-shadow:0 20px 50px rgba(0,0,0,.45)}.n,.l,.pr{left:505px;width:460px;text-align:center}.n{font-size:88px;color:#fff;line-height:1.1}.l{font-family:Inter;font-weight:700;font-size:30px;letter-spacing:5px;color:rgba(255,255,255,.85)}.pr{font-size:140px;color:#ffe100;line-height:1.1}.vs{left:465px;top:885px;width:150px;height:150px;border-radius:50%;background:#fff;color:#111;font-size:76px;line-height:150px;text-align:center}.ar{left:525px;width:420px;height:120px;border-radius:60px;color:#111;background:#fff;font-size:58px;line-height:120px;text-align:center}'
    def pn(i,low,pr,rv=0):o=960 if low else 0;a=(120,105,222,255) if low else (190,330,450,490);return f'<div class=p style="top:{o}px;background:{col[i]}"><img src="{A[i]}" style="top:{a[0]}px"><div class=n data-w=440 style="top:{a[1]}px">{C[i]["name"]}</div><div class=l style="top:{a[2]}px">listed at</div><div class="pr{" rv" if rv else ""}" style="top:{a[3]}px" data-v="{P[i]}">{pr}</div></div>'
    btn='<div class="ar a1" style="top:1400px">▲ higher</div><div class="ar a2" style="top:1540px">▼ lower</div><div class=vs>vs</div>';T='<div class="c" style="top:110px;font-size:60px;color:#fff">higher or lower?</div>'
    rd=lambda i,rv:pn(i,0,C[i]['price'])+pn(i+1,1,'?',rv)+btn+T
    secs=[pn(0,0,C[0]['price'])+pn(1,1,'?')+btn+'<div style="inset:0;background:rgba(0,0,0,.55)"></div><div class="c big" style="top:640px;font-size:250px;color:#fff;line-height:1.05"><span style="color:#3ddc68">higher</span><br>or <span style="color:#ff4b3e">lower</span></div>',rd(0,0),rd(0,0),rd(0,1),rd(1,0),rd(1,1),rd(2,0)]
    G='const UP={3:%d,5:%d};'%(u1,u2)+'''function G(e,c,u,d,t){if(c==0){e.querySelector('.big').style.transform=`scale(${1.5-.5*eo(u/.25)+.02*u})`;return}const P=$(e,'.p'),an={1:1,4:1,6:1}[c];P.forEach((p,i)=>{p.style.transform=an?`translateY(${(i?1:-1)*960*(1-eo(u/.32))}px)`:'none'});$(e,'.p img').forEach((x,i)=>x.style.transform=`rotate(${i?2:-2}deg) scale(${1+.025*Math.sin(t*3+i)})`);const a=[e.querySelector('.a1'),e.querySelector('.a2')],pl=Math.floor(t*4)%2;a.forEach((x,i)=>x.style.transform=`scale(${(c==2||c==4||c==6)&&pl==i?1.08:1})`);if(c in UP){const w=UP[c]?0:1;a[w].style.background='#3ddc68';a[w].style.transform='scale(1.12)';a[1-w].style.opacity=.3}const r=e.querySelector('.rv');if(r){r.textContent='$'+(r.dataset.v*eo(u/.7)).toFixed(2);r.style.transform=`scale(${1+.25*Math.exp(-6*Math.max(0,u-.6))*(u>.6)})`}}'''
    def fx(p,st,en,D):
        p(hit(),0,.5)
        for i in (1,4,6):p(whoosh(),st[i]-.05,.2);p(hit(),st[i]+.25,.35)
        for i in (2,4,6):
            t=en[i]
            while t<(st+[D])[i+1]-.05:p(tick(),t,.5);t+=.25
        for i in (3,5):p(ding(),st[i]+.6,.25)
    build(s['key'],s['says'],[.1,.15,1.0,.6,1.0,.6,1.5],css,secs,G,s['beat'],fx,mode)
def rank(s,mode):
    Q=s['cards'];assert sorted(c['slot'] for c in Q)==[1,2,3,4,5];A=[art(c['card'],700) for c in Q];I=[enc(hi(c['card'],800)) for c in Q];cc=s.get('colors',['#2b3a67','#0c1022'])
    css='section{background:radial-gradient(circle at 50%% 25%%,%s,%s 75%%)}.rw{left:60px;width:960px;height:150px;border-radius:22px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.22)}.no{left:0;top:0;width:140px;height:144px;line-height:140px;text-align:center;font-size:104px;color:#ffd400}.in{left:150px;top:0;right:0;height:144px;overflow:hidden;border-radius:0 18px 18px 0;background:#111}.in img{right:0;top:-70px;width:420px}.in div{left:26px;top:24px;font-size:76px;color:#fff;line-height:1.15}.cd{left:330px;top:250px;width:420px;border-radius:18px;box-shadow:0 20px 60px rgba(0,0,0,.6)}'%tuple(cc)
    def sec(c):
        rows=''
        for n in range(1,6):
            i=[q['slot'] for q in Q].index(n);rows+=f'<div class=rw style="top:{890+(n-1)*164}px"><div class=no>{n}</div>'+(f'<div class="in{" nw" if i==c-1 else ""}"><img src="{A[i]}"><div data-w=350>{Q[i]["name"]}</div></div>' if i<=c-1 or c==6 else '')+'</div>'
        if c==0:return two(*s['hook'],110,96)+''.join(f'<img class=cd src="{I[i]}" style="left:{70+i*135}px;top:430px;width:300px;rotate:{(i-2)*5}deg">' for i in range(5))+rows
        if c==6:return two(*s['end'],110,96)+f'<img class=cd src="{I[4]}" style="top:410px;width:320px;left:380px">'+rows
        return f'<div class="c t" data-w=1000 style="top:110px;font-size:110px;color:#fff">{s.get("last_title","oh no") if c==5 else Q[c-1]["name"]}</div><img class=cd src="{I[c-1]}">{rows}'
    G='''function G(e,c,u,d,t){e.querySelector('.t').style.transform=`scale(${.75+.25*bk((u+.06)/.2)})`;if(c==0||c==6)return;const a=Math.max(.9,EN[c]-S[c]-.45),n=e.querySelector('.nw'),k=e.querySelector('.cd'),q=io((u-a)/.3);k.style.transform=`translate(0,${-700*(1-eo(u/.28))+q*500}px) scale(${1-.75*q}) rotate(${Math.sin(t*2)*2}deg)`;k.style.opacity=1-cl((u-a-.15)/.15);n.style.opacity=u>a+.22?1:0;n.style.transform=`scaleX(${eo((u-a-.2)/.2)})`;n.style.transformOrigin='0 0';n.parentNode.style.borderColor=u>a+.22?'#ffd400':'rgba(255,255,255,.22)'}'''
    def fx(p,st,en,D):
        p(hit(),0,.45)
        for i in range(1,6):a=max(.9,en[i]-st[i]-.45);p(whoosh(.3),st[i]-.05,.16);p(hit(),st[i]+a+.25,.5)
        p(pop(500),st[6],.25)
    build(s['key'],[s['hook_say']]+[q['say'] for q in Q]+[s['end_say']],[.1,.4,.4,.4,.4,.6,1.4],css,[sec(c) for c in range(7)],G,s['beat'],fx,mode)
def tf(s,mode):
    """hook, then question/answer x3, then one question with no answer"""
    C=s['cards'];assert len(C)==4;X,Y,Wd=190,520,700
    css='.sh{inset:0;background:linear-gradient(rgba(0,0,0,.75),rgba(0,0,0,.1) 32%,rgba(0,0,0,.1) 70%,rgba(0,0,0,.75))}.cd{left:190px;top:520px;width:700px;border-radius:30px;box-shadow:0 30px 80px rgba(0,0,0,.7)}.tag{font-family:Inter;font-weight:700;font-size:34px;letter-spacing:9px;color:#ffd400;top:140px}.q1{top:195px;font-size:110px;color:#fff;text-wrap:balance;left:50px;width:980px;line-height:1.12}.st{left:90px;width:900px;text-align:center;top:830px;font-size:280px;line-height:1.1;border:16px solid;border-radius:36px;background:rgba(10,10,10,.82)}.fa{top:1240px;font-size:84px;color:#fff;text-shadow:0 4px 0 #111,0 8px 30px #000}'
    base=lambda c:f'<img class=bg src="{bg(c["bg"])}" style="filter:brightness(.7)"><div class=sh></div><img class=cd src="{enc(hi(c["card"],900))}">'
    Qs=lambda i:base(C[i])+f'<div class="c tag">{"question "+str(i+1) if i<3 else "no answer on this one"}</div><div class="c q1">{C[i]["claim"]}</div>{FT}'
    def An(i):k='#3ddc68' if C[i]['answer'] else '#ff4b3e';return base(C[i])+f'<div class="c tag">{s.get("source","it is on the card")}</div><div class="c q1">{C[i]["claim"]}</div><div class=st style="color:{k};border-color:{k}">{"true" if C[i]["answer"] else "false"}</div><div class="c fa" data-w=1000>{C[i]["fact"]}</div>{FT}'
    secs=[base(C[0])+'<div style="inset:0;background:rgba(0,0,0,.45)"></div><div class="c big" style="top:560px;font-size:280px;color:#fff;line-height:1.05"><span style="color:#3ddc68">true</span><br>or <span style="color:#ff4b3e">false</span></div>'+f'<div class="c" data-w=1000 style="top:1250px;font-size:90px;color:#ffd400">{s["hook"]}</div>'];says=[s['hook_say']];gaps=[.15]
    for i in range(3):secs+=[Qs(i),An(i)];says+=[C[i]['say'],C[i]['answer_say']];gaps+=[.9,.45]
    secs.append(Qs(3)+'<div class="c fa" style="top:1480px;color:#ffd400">true or false? comment it</div>');says.append(C[3]['say']);gaps.append(1.5)
    G='''function G(e,c,u,d,t){const k=e.querySelector('.cd');if(c==0){e.querySelector('.big').style.transform=`scale(${1.5-.5*eo(u/.25)+.02*u})`;k.style.transform=`scale(${1.2+.03*u}) rotate(-4deg)`;return}const an=c%2==0&&c<7;k.style.transform=an?`scale(${1+.05*eo(u/.3)})`:`translateY(${1300*(1-eo(u/.32))}px) rotate(${3*Math.sin(u*1.6)}deg)`;if(an){const s=e.querySelector('.st');s.style.transform=`scale(${1+1.6*(1-eo(u/.18))}) rotate(-7deg)`;const f=e.querySelector('.fa');f.style.opacity=u>.35?1:0}}'''
    def fx(p,st,en,D):
        p(hit(),0,.5)
        for i in range(1,8):
            if i%2 or i==7:
                p(whoosh(),st[i]-.05,.2);t=en[i]
                while t<(st+[D])[i+1]-.05:p(tick(),t,.5);t+=.25
            else:p(hit(),st[i],.6);p(ding(),st[i]+.05,.15)
    build(s['key'],says,gaps,css,secs,G,s['beat'],fx,mode)
if __name__=='__main__':
    s=json.load(open(sys.argv[1]));mode=sys.argv[2] if len(sys.argv)>2 else 'test';{'keep':keep,'fine':fine,'badge':badge,'hilo':hilo,'rank':rank,'tf':tf}[s['style']](s,mode)
