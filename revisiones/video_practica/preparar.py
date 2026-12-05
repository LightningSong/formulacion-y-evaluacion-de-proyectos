from pathlib import Path
import json, wave, zipfile, xml.etree.ElementTree as ET
from array import array
import os
os.chdir(Path(__file__).parent)
guion=json.loads(Path('guion.json').read_text(encoding='utf8'))
fps=15
clock=0
scenes=[]
audio=bytearray()
for name,lines in guion:
    cues=[]
    start=clock
    for i,line in enumerate(lines):
        moments=[]
        for j in range(2):
            with wave.open(f'toma/{name}-{i}-{j}.wav') as w:
                hz=w.getframerate()
                assert w.getnchannels()==1 and w.getsampwidth()==2 and hz%fps==0
                samples=array('h',w.readframes(w.getnframes()))
            first=next(k for k,v in enumerate(samples) if abs(v)>100)
            last=next(k for k in range(len(samples)-1,0,-1) if abs(samples[k])>100)
            pcm=samples[max(0,first-hz//40):last+hz//16].tobytes()
            moments.append(clock)
            size=hz//fps*2
            n=(len(pcm)+size-1)//size+(1 if j==0 else 4)+(12 if j==1 and i==len(lines)-1 else 0)
            audio+=pcm+b'\0'*(size*n-len(pcm))
            clock+=n
        cues.append(dict(start=moments[0],hit=moments[1],end=clock,sub=line[0]+' '+line[1]))
    scenes.append(dict(name=name,start=start,end=clock,cues=cues))
with wave.open('voz.wav','wb') as out:
    out.setparams((1,2,hz,0,'NONE','not compressed'))
    out.writeframes(audio)
doc=next(Path('../../entregables/APF Word').glob('APF3*.docx'))
with zipfile.ZipFile(doc) as z:
    tb=ET.fromstring(z.read('word/document.xml')).findall('.//{*}tbl')[-1]
rows=[[float(''.join(c.itertext()).replace(',','').replace('−','-')) for c in r.findall('{*}tc')] for r in tb.findall('{*}tr')[1:]]
Path('timeline.json').write_text(json.dumps(dict(fps=fps,frames=clock,scenes=scenes,cash=[[r[5],r[6],r[8]] for r in rows]),ensure_ascii=False),encoding='utf8')
print(clock,'frames;',round(clock/fps),'seconds')
