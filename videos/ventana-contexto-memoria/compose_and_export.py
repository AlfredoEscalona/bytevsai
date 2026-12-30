"""Render approved illustrated direction, word-aligned shots and platform-specific subtitles."""
import json, math, subprocess
from pathlib import Path
FF='/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg'
B=Path(__file__).resolve().parent
ROOT=B.parent.parent
V=B/'visual'; C=B/'clips'; C.mkdir(exist_ok=True)
F='/Library/Fonts/SF-Compact-Display-Bold.otf'
TL=json.loads((B/'audio/timeline.json').read_text())
S={s['id']:s for s in TL['scenes']}
FPS=30
WHITE='F5F7FA';CYAN='22D3EE';AMBER='F59E0B';GREY='A8B3BD'
def word(s,i):return S[s]['words'][i]['start']
def line(text,x,y,size,color=WHITE):return (text,x,y,size,color)
def head(kicker,title,note=''):
 out=[line(kicker,80,270,30,CYAN),line(title,80,350,76)]
 if note:out.append(line(note,80,580,33,GREY))
 return out
# start time, artwork, text layers, original logo. Artwork remains separate from exact labels.
SHOTS=[
(0,'e01',[line('Ventana de contexto',250,277,59),line('vs. memoria',250,347,65,AMBER),line('Recordar no es guardar.',80,487,68),line('CONTEXTO',105,1190,36,CYAN),line('MEMORIA EXTERNA',570,1190,34,AMBER)],True),
(word('E-01',13),'e02',head('LLAMADAS INDEPENDIENTES','El modelo no guarda\nel turno anterior.','El estado lo gestiona la aplicación.'),False),
(word('E-01',23),'e02',head('LA APLICACIÓN CONECTA LOS TURNOS','Historial o resumen.\nDe nuevo, en contexto.','No siempre es un resumen.'),False),
(S['E-02']['start'],'e02',head('CONTEXTO · AHORA','La mesa\nde trabajo.','Analogía · presupuesto de tokens')+[line('ENTRADA + SALIDA',80,1220,33,CYAN)],False),
(word('E-02',20),'e01',head('MEMORIA EXTERNA · PERSISTE','El archivo\nfuera del chat.','Datos guardados por la aplicación.')+[line('SE RECUPERAN CUANDO HACEN FALTA',80,1220,32,AMBER)],False),
(S['E-03']['start'],'e03',head('MÁS NO SIEMPRE ES MEJOR','Más contexto\nno garantiza acierto.','Esquema ilustrativo · sin métricas inventadas'),False),
(word('E-03',12),'e03',head('LA MESA SE LLENA','El ruido\ncompite con la señal.','Coste según modelo y caché.'),False),
(word('E-03',24),'e03',head('LO IMPORTANTE PUEDE PASAR DESAPERCIBIDO','¿Y el detalle\nque quedó en medio?','Depende del modelo y la tarea.')+[line('Lost in the Middle · Liu et al., 2023',80,1220,30,GREY)],False),
(S['E-04']['start'],'e04',head('DEL ARCHIVO A LA MESA','Recupera solo\nlo relevante.')+[line('ARCHIVO',90,1148,34,AMBER),line('RECUPERA',370,1148,34,CYAN),line('CONTEXTO',690,1148,34,CYAN),line('Esquema ilustrativo',80,1220,28,GREY)],False),
(word('E-04',10),'e04',head('MENOS RUIDO · MÁS FOCO','Guardar fuera.\nTraer cuando toca.')+[line('MEMORIA EXTERNA',80,1190,32,AMBER),line('CONTEXTO ÚTIL',645,1190,32,CYAN)],False),
(S['E-05']['start'],'e02',head('LA IDEA CLAVE','Contexto\nno es memoria.','Es lo que cabe sobre la mesa.'),False),
(word('E-05',11),'e01',[line('ByteVsAI',250,285,84),line('Paso a paso.',250,385,56,AMBER),line('Contexto ≠ memoria',80,535,64),line('MESA',105,1190,36,CYAN),line('ARCHIVO',680,1190,36,AMBER)],True),
]
COLOR='scale=1080:1920:out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
FLAGS=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
def run(args):subprocess.run(args,check=True)
def main():
 clip_paths=[];manifest=[]
 boundaries=[round(s[0]*FPS) for s in SHOTS]+[math.ceil(TL['total_duration']*FPS)]
 for i,(start,art,lines,logo) in enumerate(SHOTS):
  frames=boundaries[i+1]-boundaries[i];dur=frames/FPS
  path=C/f'shot-{i+1:02}.mp4'
  # Slow movement confined to illustration; typography and logo remain stable.
  z=f'1+0.025*on/{max(1,frames-1)}' if i%2==0 else f'1.025-0.025*on/{max(1,frames-1)}'
  graph=[f"[0:v]scale=1680:2988,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={frames}:s=840x1494:fps=30,pad=1080:1920:60:190:color=0x030a11,setsar=1[art]"]
  prev='art';inputs=['-i',str(V/f'{art}-art-v1.png')]
  if logo:
   inputs+=['-loop','1','-i',str(ROOT/'assets/bytevsai_logo.jpeg')]
   graph+=['[1:v]scale=150:150[logo]','[art][logo]overlay=80:266:shortest=1[base]'];prev='base'
  filters=[]
  for j,(text,x,y,size,col) in enumerate(lines):
   textpath=V/f'shot-{i+1:02}-text-{j:02}.txt';textpath.write_text(text)
   filters.append(f"drawtext=fontfile='{F}':textfile='{textpath}':x={x}:y={y}:fontsize={size}:line_spacing=12:fontcolor=0x{col}")
  filters += [COLOR,'format=yuv420p']
  graph += [f'[{prev}]'+','.join(filters)+'[out]']
  if not path.exists():
   run([FF,'-n','-v','error',*inputs,'-filter_complex',';'.join(graph),'-map','[out]','-frames:v',str(frames),'-r','30','-c:v','libx264','-threads','4','-preset','fast','-crf','16','-profile:v','high',*FLAGS,'-an',str(path)])
  clip_paths.append(path)
  manifest.append({'shot':i+1,'start':boundaries[i]/FPS,'end':boundaries[i+1]/FPS,'art':art,'logo':logo,'texts':[l[0] for l in lines]})
  print(f'Shot {i+1:02}: {dur:.2f}s',flush=True)
 (B/'evidencias/shot-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 cat=C/'concat.txt';cat.write_text('\n'.join(f"file '{p.name}'" for p in clip_paths)+'\n')
 base=B/'base_video.mp4'
 if not base.exists():run([FF,'-n','-v','error','-f','concat','-safe','0','-i',str(cat),'-c','copy',str(base)])
 for platform in ['reels','tiktok']:
  master=B/f'master-{platform}.mp4';out=ROOT/'outputs'/platform/f'{B.name}-{platform}.mp4';out.parent.mkdir(exist_ok=True,parents=True)
  ass=B/'subs'/f'subtitles-{platform}.ass'
  if not master.exists():
   run([FF,'-n','-v','error','-i',str(base),'-i',str(B/'audio/vo-master.wav'),'-map','0:v:0','-map','1:a:0','-vf',f"ass='{ass}',{COLOR}",'-r','30','-c:v','libx264','-profile:v','high','-threads','4','-preset','medium','-crf','16','-pix_fmt','yuv420p',*FLAGS,'-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-movflags','+faststart',str(master)])
  print(f'Master {platform} ready',flush=True)
  if not out.exists():
   vf='scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2:reset_sar=1:out_color_matrix=bt709:out_range=tv,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
   run([FF,'-n','-v','error','-i',str(master),'-map','0:v:0','-map','0:a:0','-vf',vf,'-r','30','-c:v','libx264','-profile:v','high','-threads','4','-preset','medium','-crf','18','-pix_fmt','yuv420p',*FLAGS,'-movflags','+faststart','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',str(out)])
  print(f'EXPORT: {out}',flush=True)
if __name__=='__main__':main()
