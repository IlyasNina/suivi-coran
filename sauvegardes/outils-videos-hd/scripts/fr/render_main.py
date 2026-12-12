import sys,json,subprocess; sys.path.insert(0,'/tmp/hdt')
from engine import *
steps=json.load(open('/tmp/hdt/fr/steps12.json'))+json.load(open('/tmp/hdt/fr/steps38.json'))
steps.sort(key=lambda s:s['t'])
for s in steps: s['cur']=tuple(s['cur']) if s['cur'] else None
caps=[tuple(c) for c in json.load(open('/tmp/hdt/fr/caps_main.json'))]
SRC='/home/claude/suivi-coran/v2/aide.mp4'
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',SRC],capture_output=True,text=True).stdout)
render_part(steps,caps,[],dur,'/tmp/hdt/fr/v_main.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/hdt/fr/v_main.mp4','-i',SRC,'-map','0:v','-map','1:a','-c','copy','-shortest','-movflags','+faststart','/tmp/hdt/fr/aide-fr-hd.mp4'])
print('ok',dur)
