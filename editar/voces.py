# Genera ../voz/{es,en}-N.mp3 y voz.json con los títulos y párrafos de fuente.html. Dos voces gratis de Microsoft: Ava y Brian.
# La voz cambia cuando cambia el tema, no en cada pantalla. El reparto es REPARTO, una letra por pantalla (1 a 13).
# Correr desde esta carpeta: uv run --with edge-tts==7.3.1 voces.py   (necesita ffmpeg)
import asyncio,json,os,re,subprocess,tempfile,edge_tts
REPARTO='BBAABBBAABBAA'
VOZ={'A':'en-US-AvaMultilingualNeural','B':'en-US-BrianMultilingualNeural'}
RITMO={'es':'-5%','en':'+0%'};PAUSA={'es':.8,'en':.7}
# cómo se dice, cuando no conviene leerlo tal cual está escrito
DICHO={'es':[('2020','dos mil veinte'),('2022','dos mil veintidós'),('el 13 de','el trece de')],'en':[]}
E=re.findall(r"h:'([^']+)',p:'([^']+)',d:",open('fuente.html').read());EN=json.load(open('en.json'));assert len(E)==14==len(REPARTO)+1,len(E)
os.makedirs('../voz',exist_ok=True);D=tempfile.mkdtemp();ANIOS={'es':[],'en':[]};sem=asyncio.Semaphore(6)
dur=lambda f:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def dicho(t,l):
    for a,b in DICHO[l]: t=t.replace(a,b)
    return re.sub('[«»“”]','',t)
async def di(t,l,i,k):
    f=f'{D}/{l}{i}{k}'
    async with sem:
        with open(f+'.mp3','wb') as o:
            async for x in edge_tts.Communicate(dicho(t if l=='es' else EN[t],l),VOZ[REPARTO[i-1]],rate=RITMO[l],boundary='WordBoundary').stream():
                if x['type']=='audio': o.write(x['data'])
                elif i==1 and k=='p': ANIOS[l].append((x['text'],x['offset']/1e7))
    # saca el silencio de las dos puntas
    c='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04';subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.mp3','-af',f'{c},areverse,{c},areverse',f+'.wav'],check=True)
async def main():
    await asyncio.gather(*[di(x,l,i,k) for l in RITMO for i,e in enumerate(E) if i for k,x in zip('hp',e)])
    R={}
    for l in RITMO:
        R[l]=[None]
        for i in range(1,len(E)):
            o=f'../voz/{l}-{i}.mp3';a,b=f'{D}/{l}{i}h.wav',f'{D}/{l}{i}p.wav'
            subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-i',b,'-filter_complex',f'[0]apad=pad_dur={PAUSA[l]}[t];[t][1]concat=n=2:v=0:a=1,loudnorm=I=-16:TP=-1.5,aresample=24000,apad=pad_dur=0.2','-b:a','64k',o],check=True)
            # [segundo en que el título se corre al costado, duración total]; la página le suma 0,35 al primero
            R[l].append([round(dur(a)+PAUSA[l]-.35,2),round(dur(o),2)])
    # segundo del párrafo 1 en que se nombra 2022: ahí cambia el mapa
    for l,p,m in (('es','veintidós',.5),('en','2022',0)): R[l][1].append(round([t for w,t in ANIOS[l] if p in w][-1]-m,2))
    json.dump(R,open('voz.json','w'));print(R,{l:round(sum(x[1] for x in R[l][1:])) for l in R})
asyncio.run(main())
