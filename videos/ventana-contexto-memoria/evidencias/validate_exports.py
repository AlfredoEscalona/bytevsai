import json,struct,subprocess,re
from pathlib import Path
D=Path(__file__).resolve().parent;B=D.parent;ROOT=B.parent.parent
FF='/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg';FP='/opt/homebrew/opt/ffmpeg-full/bin/ffprobe'
def atoms(path):
 result=[]
 with path.open('rb') as f:
  size=path.stat().st_size
  while f.tell()+8<=size:
   start=f.tell();n,kind=struct.unpack('>I4s',f.read(8))
   if n==1:n=struct.unpack('>Q',f.read(8))[0]
   if n==0:n=size-start
   if n<8:break
   result.append(kind.decode('ascii',errors='replace'));f.seek(start+n)
 return result
report={}
for plat in ['reels','tiktok']:
 p=ROOT/'outputs'/plat/f'{B.name}-{plat}.mp4'
 meta=json.loads(subprocess.check_output([FP,'-v','error','-show_streams','-show_format','-of','json',str(p)],text=True))
 (D/f'{plat}-ffprobe.json').write_text(json.dumps(meta,indent=2)+'\n')
 v=next(s for s in meta['streams'] if s['codec_type']=='video');a=next(s for s in meta['streams'] if s['codec_type']=='audio')
 assert (v['width'],v['height'])==(1080,1920)
 assert v['codec_name']=='h264' and v['profile']=='High' and v['pix_fmt']=='yuv420p'
 assert v['sample_aspect_ratio']=='1:1' and v['r_frame_rate']=='30/1'
 assert all(v[k]=='bt709' for k in ['color_space','color_transfer','color_primaries']) and v['color_range']=='tv'
 assert a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==2
 assert 45<=float(meta['format']['duration'])<=55
 subprocess.run([FF,'-v','error','-i',str(p),'-f','null','-'],check=True)
 measured=subprocess.run([FF,'-hide_banner','-nostats','-i',str(p),'-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
 stats=json.loads(measured.stderr[measured.stderr.rfind('{'):measured.stderr.rfind('}')+1])
 (D/f'{plat}-loudnorm.json').write_text(json.dumps(stats,indent=2)+'\n')
 assert -15<=float(stats['input_i'])<=-13 and float(stats['input_tp'])<=-1,stats
 box=atoms(p);assert box.index('moov')<box.index('mdat')
 for stamp,label in [(0,'frame0'),(1.0,'apertura'),(34.0,'detalle'),(41.0,'recuperacion'),(48.5,'cierre')]:
  out=D/f'{plat}-{label}.png'
  if not out.exists():subprocess.run([FF,'-n','-v','error','-ss',str(stamp),'-i',str(p),'-frames:v','1',str(out)],check=True)
 report[plat]={'path':str(p.relative_to(ROOT)),'duration':float(meta['format']['duration']),'lufs':float(stats['input_i']),'true_peak_dbtp':float(stats['input_tp']),'size_bytes':p.stat().st_size,'technical_checks':'pass','decode':'pass','faststart':True,'audio_listening':'pending: active model cannot perceive returned audio','in_app_preview':'pending'}
 print(plat,report[plat],flush=True)
# Subtitle textual fidelity, all scenes accounted for.
cues=json.loads((B/'subs/source-cues.json').read_text());segments=json.loads((B/'audio/vo_segments.json').read_text())
def norm(s):return re.findall(r'\w+',s.replace('\\N',' ').casefold())
for seg in segments:
 text=' '.join(c['text'] for c in cues if c['scene']==seg['id'])
 assert norm(text)==norm(seg['sub']),(seg['id'],norm(text),norm(seg['sub']))
report['subtitles']={'cues':len(cues),'text_fidelity':'pass','word_boundary_alignment':'pass; generated TTS boundaries, no independent listening verification'}
(D/'validation-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
