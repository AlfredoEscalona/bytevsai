"""Compose direction-visual samples: real logo + exact title/labels over generated art."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent
FF = '/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg'
FONT = '/Library/Fonts/SF-Compact-Display-Bold.otf'
LOGO = ROOT / 'assets/byte-vs-ai-logo/byte-vs-ai-logo.png'


def text_filter(key, text, x, y, size, color='F5F7FA'):
    path = BASE / f'{key}.txt'
    path.write_text(text)
    return f"drawtext=fontfile='{FONT}':textfile='{path}':x={x}:y={y}:fontsize={size}:fontcolor=0x{color}:line_spacing=12"


def compose(slug, lines, opening=False):
    out = BASE / f'{slug}-muestra-v1.mp4'
    frame = BASE / f'{slug}-muestra-v1.png'
    graph = ['[0:v]scale=840:1494,pad=1080:1920:60:190:color=0x030A11,setsar=1[art]']
    if opening:
        graph += ['[1:v]scale=150:150[logo]', '[art][logo]overlay=80:266:shortest=1[base]']
        previous = 'base'
    else:
        previous = 'art'
    filters = [text_filter(f'{slug}-{i}', *line) for i,line in enumerate(lines)]
    graph += [f'[{previous}]'+','.join(filters)+',format=yuv420p[out]']
    args = [FF,'-y','-v','error','-loop','1','-framerate','30','-i',str(BASE/f'{slug}-art-v1.png')]
    if opening:
        args += ['-loop','1','-i',str(LOGO)]
    args += ['-filter_complex',';'.join(graph),'-map','[out]','-t','4','-r','30','-c:v','libx264','-profile:v','high','-crf','18','-preset','medium','-an',str(out)]
    subprocess.run(args,check=True)
    subprocess.run([FF,'-y','-v','error','-i',str(out),'-frames:v','1',str(frame)],check=True)
    print(frame)


compose('e01',[
    ('MoE: gigante, pero',250,285,46),
    ('solo enciende una parte',250,342,46,'F59E0B'),
    ('Enorme por fuera,',80,470,64),
    ('mínimo por token.',80,540,64,'F59E0B'),
    ('2-3 ENCENDIDOS POR TOKEN',80,1190,34,'F59E0B'),
    ('EL RESTO, APAGADO',590,1190,32,'22D3EE'),
    ('no encender todo el cerebro\ncada vez que te responde',80,1300,48),
],opening=True)
compose('e03',[
    ('ROUTER · RECEPCIONISTA',80,270,30,'F59E0B'),
    ('Un token entra.\nEl router elige.',80,335,72),
    ('TOKEN',90,1148,34,'22D3EE'),
    ('ROUTER',360,1148,34,'F59E0B'),
    ('2-3 EXPERTOS',610,1148,34,'F59E0B'),
    ('Esquema ilustrativo',80,1220,28,'A8B3BD'),
    ('decide qué expertos usar\npara cada token',80,1300,48),
])
compose('e04',[
    ('LA FACTURA REAL',80,270,30,'EF4444'),
    ('La memoria se paga\nentera.',80,335,72),
    ('VRAM · TODOS',90,1148,34,'EF4444'),
    ('ACTIVO · SOLO 2-3',430,1148,34,'F59E0B'),
    ('Esquema ilustrativo',80,1220,28,'A8B3BD'),
    ('ocupan VRAM aunque\nno trabajen',80,1300,48),
])
