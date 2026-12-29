---
name: export-tiktok
description: Exporta y valida un máster de ByteVsAI para TikTok. Usar al preparar el MP4 final para esta plataforma, comprobando composición y codificación.
---

# Exportar para TikTok (`ByteVsAI`)

## Objetivo
Generar un MP4 para **TikTok** a partir de `videos/<id>/master-tiktok.mp4`, con la composición ya adaptada. Puede usarse `master.mp4` si cumple las zonas seguras. Ejecutar los comandos desde la raíz del proyecto.

## Especificaciones técnicas
- **Resolución:** `1080x1920` (9:16)
- **Códec de vídeo:** H.264 (`libx264`), perfil `high`, `yuv420p`, color SDR `BT.709` (`tv`)
- **Frame rate:** `30 fps` (o `60 fps` si es demo rápida de pantalla)
- **Códec de audio:** AAC, `192 kbps`, `48 kHz`, estéreo
- **Optimización web:** `-movflags +faststart`
- **Duración:** `25–45s` como referencia editorial para tips cortos. Si se busca monetización, consultar requisitos oficiales vigentes y elegibilidad de cuenta/región antes de fijar la duración; superar un umbral de segundos no garantiza elegibilidad.
- **Salida:** `outputs/tiktok/<id>-tiktok.mp4`

## Zonas seguras de TikTok (`1080x1920`)
Leer `.agents/rules/brand.md`, única fuente de márgenes, y comprobar las cajas completas de titulares, subtítulos, código y CTA. Revisar la portada por separado. Si un elemento ya incrustado queda fuera, volver al proyecto editable y generar un máster adaptado: el comando de exportación no recoloca elementos individuales.

## Flujo de ejecución
1. Lee `MEMORY.md` y `brand.md`. Inspecciona el máster con `ffprobe`: dimensiones, FPS, duración, espacio de color y audio. Si el máster es HDR (`bt2020`, `smpte2084` o `arib-std-b67`), aplica *tone mapping* a SDR antes de usar este comando. Elige 30 fps o conserva 60 cuando el máster lo justifique.
2. Mide el audio: referencia interna `-14 LUFS` integrados (tolerancia `±1 LU`), pico máximo `-1 dBTP`. Si no cumple, prepara una mezcla corregida en `videos/<id>/` y vuelve a medir. El comando siguiente no normaliza audio.
3. Ejecuta la exportación con `ffmpeg-full`:
   ```bash
   ffmpeg_bin="/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"
   ffprobe_bin="/opt/homebrew/opt/ffmpeg-full/bin/ffprobe"
   video_id="ID-DEL-VIDEO"
   master="videos/$video_id/master-tiktok.mp4"
   output="outputs/tiktok/$video_id-tiktok.mp4"
   fps=30
   mkdir -p outputs/tiktok
   "$ffprobe_bin" -v error -show_streams -show_format -of json "$master"
   "$ffmpeg_bin" -n -i "$master" \
     -map 0:v:0 -map 0:a:0 \
     -vf "scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2:reset_sar=1:out_color_matrix=bt709:out_range=tv,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
     -r "$fps" -c:v libx264 -profile:v high -preset medium -crf 18 -pix_fmt yuv420p \
     -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
     -movflags +faststart \
     -c:a aac -b:a 192k -ar 48000 -ac 2 \
     "$output"
   ```

   Sustituir el ID y seleccionar el máster y los FPS comprobados. `-n` evita sobrescribir; usar un nombre versionado para revisiones. El ejemplo requiere audio. Para una pieza deliberadamente silenciosa, retirar el mapeo y las opciones de audio, añadir `-an` y registrar esa decisión.

## Validación y cierre

```bash
"$ffprobe_bin" -v error -show_streams -show_format -of json "$output"
"$ffmpeg_bin" -v error -i "$output" -f null -
"$ffmpeg_bin" -hide_banner -nostats -i "$output" -af "loudnorm=I=-14:TP=-1:LRA=11:print_format=json" -f null -
```

- Confirmar MP4, H.264 High, `1080x1920`, `yuv420p`, SAR `1:1`, `bt709` (`color_range=tv`, `color_space=bt709`, `color_transfer=bt709`, `color_primaries=bt709`), FPS elegidos y duración coherente con el máster.
- Si hay sonido, confirmar AAC, 48 kHz y dos canales; verificar en la salida JSON de `loudnorm` que `input_i` esté en `-14 LUFS ±1 LU` e `input_tp` en `<= -1 dBTP` (reemplazar `$output` por `$master` para la medición previa del paso 2). Los 192 kbps son un objetivo de codificación, no una igualdad exacta del bitrate medido.
- Revisar inicio, transiciones y final: márgenes, legibilidad y sincronización. Corregir fallos antes de marcar como final; si falta previsualización en la plataforma, indicarlo como pendiente.
- Actualizar `MEMORY.md` con ID, tema, estado, rutas, parámetros, comprobaciones y problemas/soluciones. Entregar la ruta y las limitaciones pendientes. Exportar no implica publicar.
