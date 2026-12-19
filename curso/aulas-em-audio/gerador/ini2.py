import json,subprocess,re
from segs2 import ALL
ini=json.load(open('ini.json'))
for k,S in ALL.items():
    f=f'Audio-{k}.mp3'
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    o=subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=noise=-40dB:d=0.35','-f','null','-'],capture_output=True,text=True).stderr
    ends=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    L=[len(t) for _,t in S]; tot=sum(L); acc=0; b=[0.0]
    for l in L[:-1]:
        acc+=l; est=acc/tot*d
        c=min(ends,key=lambda e:abs(e-est)) if ends else est
        if abs(c-est)>4 or c<=b[-1]*d+1: c=est
        b.append(round(c/d,5))
    b.append(1)
    ini[k]=b; print(k,round(d,1),[round(x*d,1) for x in b], len(ends))
json.dump(ini,open('ini.json','w'))
