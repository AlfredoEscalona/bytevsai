import json
from pathlib import Path
D=Path(__file__).resolve().parent
B=D.parent
ROOT=B.parent.parent
T=json.loads((B/'audio/timeline.json').read_text())
S={s['id']:s for s in T['scenes']}
# Exact word-boundary ranges. Line breaks are editorial, not inferred from character length.
R=[
('E-01',0,6,'Que un chat «recuerde»\\Ntu última frase'),
('E-01',7,12,'no significa que tenga\\Nmemoria real.'),
('E-01',13,17,'Por defecto,\\Nun modelo base'),
('E-01',18,22,'no conserva estado\\Nentre llamadas:'),
('E-01',23,30,'cada turno es casi como\\Nempezar de cero'),
('E-01',31,34,'con un resumen pegado.'),
('E-02',0,8,'La ventana de contexto\\Nes su mesa de trabajo,'),
('E-02',9,11,'como la RAM:'),
('E-02',12,19,'todo lo que cabe ahí\\Nen ese momento.'),
('E-02',20,28,'La memoria es el archivo\\No el disco duro:'),
('E-02',29,35,'dónde guardas datos\\Nfuera de la conversación'),
('E-02',36,39,'para traerlos cuando toca.'),
('E-03',0,6,'El error típico es\\Ninflar el contexto'),
('E-03',7,11,'con PDFs enormes\\Nesperando milagros.'),
('E-03',12,16,'Cuando la mesa se llena,'),
('E-03',17,20,'la atención se diluye,'),
('E-03',21,23,'suben los costes'),
('E-03',24,33,'y los detalles clave del medio\\Nse pierden con facilidad.'),
('E-04',0,5,'En producción suele\\Nganar la combinación:'),
('E-04',6,9,'recuperar solo lo relevante,'),
('E-04',10,13,'guardar hechos estables aparte'),
('E-04',14,17,'y limpiar el ruido.'),
('E-05',0,3,'Contexto no es memoria:'),
('E-05',4,10,'es lo que cabe\\Nsobre la mesa.'),
('E-05',11,15,'En ByteVsAI'),
('E-05',16,20,'la desmontamos\\Npaso a paso.'),
]
def ts(sec):
 c=round(sec*100);return f'{c//360000}:{c//6000%60:02}:{c//100%60:02}.{c%100:02}'
cs=[]
coverage={sid:[] for sid in S}
for i,(sid,a,b,text) in enumerate(R):
 words=S[sid]['words'];coverage[sid]+=list(range(a,b+1))
 start=words[a]['start'];end=min(words[b]['end']+.16,S[sid]['scene_end']-.03)
 if i+1<len(R):
  ns,na,_,_=R[i+1];end=min(end,S[ns]['words'][na]['start']-.015)
 assert end>start
 cs.append({'scene':sid,'word_start':a,'word_end':b,'start':start,'end':round(end,3),'text':text})
for sid,indices in coverage.items():assert indices==list(range(len(S[sid]['words']))),sid
for a,b in zip(cs,cs[1:]):assert a['end']<=b['start']
(D/'source-cues.json').write_text(json.dumps(cs,ensure_ascii=False,indent=2)+'\n')
for platform in ['reels','tiktok']:
 tpl=(ROOT/'templates'/f'subtitles-{platform}.ass').read_text()
 # Keep platform-specific safe margins; slightly smaller type for this longer script.
 tpl=tpl.replace('Style: Default,SF Compact Display,58,','Style: Default,SF Compact Display,52,')
 lines=[f"Dialogue: 0,{ts(c['start'])},{ts(c['end'])},Default,,0,0,0,,{c['text']}" for c in cs]
 (D/f'subtitles-{platform}.ass').write_text(tpl.rstrip()+'\n'+'\n'.join(lines)+'\n')
print(f'{len(cs)} cues, all {sum(len(s["words"]) for s in S.values())} spoken words covered, no overlap')
