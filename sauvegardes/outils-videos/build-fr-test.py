import subprocess,numpy as np,wave,sys
SRC=sys.argv[1]; OUT=sys.argv[2]; FPS=30; SR=48000
d=[wave.open(f'/tmp/fr/a/x{i}.wav').getnframes()/SR for i in (1,2,3)]
TA0,PA,TB0,PB,TC0=191.7,195.2,201.1,207.0,210.6
EA=round(d[0]+1.0-5.0,1); EB=round(d[1]+1.1-9.5,1)
print('durées',d,'ajouts',EA,EB)
fa,fb=int(round(PA*FPS)),int(round(PB*FPS)); na,nb=int(round(EA*FPS)),int(round(EB*FPS))
# nombre d'images source
info=subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',SRC],capture_output=True,text=True).stdout.strip(); N=int(info)
idx=list(range(0,fa))+[fa]*(na+1)+list(range(fa+1,fb))+[fb]*(nb+1)+list(range(fb+1,N))
print('images',N,'->',len(idx),len(idx)/FPS)
# audio
raw=subprocess.run(['ffmpeg','-v','error','-i',SRC,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16)
cut=lambda a,b:x[int(a*SR):int(b*SR)] if b else x[int(a*SR):]
z=lambda s:np.zeros(int(round(s*SR)),np.int16)
mix=np.concatenate([cut(0,PA),z(EA),cut(PA,PB),z(EB),cut(PB,None)])
def norm(i):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/fr/a/x{i}.ogg','-af','volume=-6dB,loudnorm=I=-18:LRA=7:TP=-3.0','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(r,np.int16)
starts=[TA0+0.5, TB0+EA+0.55, TC0+EA+EB+0.45]
mix=np.concatenate([mix,z(5)])
for i,s in zip((1,2,3),starts):
    c=norm(i); k=int(s*SR); mix[k:k+len(c)]=np.clip(mix[k:k+len(c)].astype(int)+c.astype(int),-32768,32767).astype(np.int16)
    print('audio',i,round(s,2),'->',round(s+len(c)/SR,2))
total=len(idx)/FPS; mix=mix[:int(total*SR)+SR//2]
with wave.open('/tmp/fr/mix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(mix.tobytes())
dec=subprocess.Popen(['ffmpeg','-v','error','-i',SRC,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
FS=540*960*3
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-i','/tmp/fr/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','22','-pix_fmt','yuv420p','-r','30','-movflags','+faststart','-c:a','aac','-b:a','96k','-shortest',OUT],stdin=subprocess.PIPE)
cur_i=-1;cur=None
for j in idx:
    while cur_i<j:
        b=dec.stdout.read(FS)
        if len(b)<FS: break
        cur=b; cur_i+=1
    enc.stdin.write(cur)
enc.stdin.close(); enc.wait(); print('ok')
