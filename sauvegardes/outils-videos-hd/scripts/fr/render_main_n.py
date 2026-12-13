import sys,json,subprocess; sys.path.insert(0,'/tmp/hdt')
from engine import *
steps=json.load(open('/tmp/hdt/fr/steps12n.json'))+json.load(open('/tmp/hdt/fr/steps38n.json'))
steps.sort(key=lambda s:s['t'])
for s in steps: s['cur']=tuple(s['cur']) if s['cur'] else None
caps=[tuple(c) for c in json.load(open('/tmp/hdt/fr/caps_main_n.json'))]
AUD='/home/claude/vfr/new_fr.wav'
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',AUD],capture_output=True,text=True).stdout)
render_part(steps,caps,[],dur,'/tmp/hdt/fr/v_main_n.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/hdt/fr/v_main_n.mp4','-i',AUD,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-ar','48000','-ac','1','-shortest','-movflags','+faststart','/tmp/hdt/fr/aide-fr-hd-n.mp4'],check=True)
print('ok',dur)
