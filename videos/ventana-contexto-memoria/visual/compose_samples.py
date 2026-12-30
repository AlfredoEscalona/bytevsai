"""Compose short video layout proofs and extract their first frame; preserve art sources."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
FF = '/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg'
FONT = '/Library/Fonts/SF-Compact-Display-Bold.otf'
LOGO = ROOT / 'assets/bytevsai_logo.jpeg'


def text_filter(key, text, x, y, size, color='F5F7FA'):
    path = BASE / f'{key}.txt'
    path.write_text(text)
    return f"drawtext=fontfile='{FONT}':textfile='{path}':x={x}:y={y}:fontsize={size}:fontcolor=0x{color}:line_spacing=12"


def compose(slug, lines, opening=False):
    out = BASE / f'{slug}-muestra-v1.mp4'
    frame = BASE / f'{slug}-muestra-v1.png'
    graph = ['[0:v]scale=840:1494,pad=1080:1920:60:190:color=0x030a11,setsar=1[art]']
    if opening:
        graph += ['[1:v]scale=150:150[logo]', '[art][logo]overlay=80:266:shortest=1[base]']
        previous = 'base'
    else:
        previous = 'art'
    filters = [text_filter(f'{slug}-{i}', *line) for i,line in enumerate(lines)]
    graph += [f'[{previous}]'+','.join(filters)+',format=yuv420p[out]']
    args = [FF,'-n','-v','error','-loop','1','-framerate','30','-i',str(BASE/f'{slug}-art-v1.png')]
    if opening:
        args += ['-loop','1','-i',str(LOGO)]
    args += ['-filter_complex',';'.join(graph),'-map','[out]','-t','4','-r','30','-c:v','libx264','-profile:v','high','-crf','18','-preset','medium','-an',str(out)]
    subprocess.run(args,check=True)
    subprocess.run([FF,'-n','-v','error','-i',str(out),'-frames:v','1',str(frame)],check=True)
    print(frame)


compose('e01',[
    ('Ventana de contexto',250,277,59),
    ('vs. memoria',250,347,65,'F59E0B'),
    ('Recordar no es guardar.',80,487,68),
    ('CONTEXTO',105,1190,36,'22D3EE'),
    ('MEMORIA EXTERNA',570,1190,34,'F59E0B'),
    ('Que un chat recuerde tu última frase\nno significa que tenga memoria real.',80,1300,48),
],opening=True)
compose('e04',[
    ('DEL ARCHIVO A LA MESA',80,270,30,'F59E0B'),
    ('Recupera solo\nlo relevante.',80,335,88),
    ('ARCHIVO',90,1148,34,'F59E0B'),
    ('RECUPERA',370,1148,34,'22D3EE'),
    ('CONTEXTO',690,1148,34,'22D3EE'),
    ('Esquema ilustrativo',80,1220,28,'A8B3BD'),
    ('Recuperar solo lo relevante,\nguardar hechos estables aparte.',80,1300,48),
])
