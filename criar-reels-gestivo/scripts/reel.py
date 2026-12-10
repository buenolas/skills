"""Preview and render an approved Gestivo Reel from its scene manifest."""
import argparse
import html
import json
import math
import os
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path
from urllib.parse import quote

FPS = 30
WIDTH, HEIGHT = 1080, 1920


def read_manifest(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    root = path.parent
    scenes = data["scenes"]
    if not scenes:
        raise ValueError("Inclua pelo menos uma cena.")
    if not any(scene.get("show_logo") for scene in scenes):
        raise ValueError("Marque pelo menos uma cena com show_logo para aplicar o logo.")
    for scene in scenes:
        duration = scene["duration"]
        if not math.isfinite(duration) or duration < 0.2:
            raise ValueError("Cada cena precisa durar pelo menos 0,2 segundo.")
        if not 1 <= len(scene["headline"]) <= 4:
            raise ValueError("Use de uma a quatro linhas de título por cena.")
        if not scene.get("voice") and not scene.get("audio"):
            raise ValueError(f"Cena sem locução: {scene['image']}")
        for card in scene.get("cards", []):
            if not 0 <= card.get("at", 0) < duration:
                raise ValueError(f"Cartela fora do tempo da cena: {scene['image']}")
        for key in ("image", "audio"):
            if key in scene and not (root / scene[key]).is_file():
                raise FileNotFoundError(root / scene[key])
        zoom = scene.get("zoom", [1.0, 1.08])
        if len(zoom) != 2 or any(not 1 <= value <= 1.35 for value in zoom):
            raise ValueError("O zoom deve ter dois valores entre 1 e 1,35.")
    if not (root / data["logo"]).is_file():
        raise FileNotFoundError(root / data["logo"])
    return data


def storyboard(path, data):
    escape = html.escape
    figures = []
    elapsed = 0
    for index, scene in enumerate(data["scenes"], 1):
        start = round(elapsed * FPS)
        elapsed += scene["duration"]
        end = round(elapsed * FPS)
        logo = (
            f'<img class="logo" src="{escape(quote(data["logo"]))}" alt="Gestivo">'
            if scene.get("show_logo") else ""
        )
        lines = "<br>".join(
            escape(line) if i == 0 else f"<strong>{escape(line)}</strong>"
            for i, line in enumerate(scene["headline"])
        )
        cards = "".join(
            f'<p class="card">{escape(card["text"]).replace(chr(10), "<br>")}</p>'
            for card in scene.get("cards", [])
        )
        caption = escape(scene.get("action", ""))
        voice = escape(scene.get("voice", "Locução gravada."))
        figures.append(
            f'<figure><div class="frame"><img class="art" src="{escape(quote(scene["image"]))}" '
            f'alt="Cena {index}"><div class="copy">{logo}<h2>{lines}</h2>{cards}</div></div>'
            f'<figcaption>{start/FPS:g}–{end/FPS:g} s · Cena {index}<p>{caption}</p>'
            f'<p>{voice}</p></figcaption></figure>'
        )
    output = path.with_name("storyboard.html")
    title = escape(data["title"])
    output.write_text(f"""<!doctype html>
<html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
* {{ box-sizing:border-box }}
body {{ margin:0; background:#111827; color:#f8fafc; font:16px/1.4 Inter,Arial,sans-serif }}
main {{ max-width:1200px; margin:auto; padding:28px 22px }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,245px),1fr)); gap:24px }}
figure {{ margin:0 }}
.frame {{ position:relative; overflow:hidden; aspect-ratio:9/16; container-type:inline-size }}
.art {{ width:100%; height:100%; object-fit:cover }}
.copy {{ position:absolute; inset:8% 13% auto 7%; text-shadow:0 1px 4px #111827 }}
.logo {{ width:38% }}
h2 {{ margin:.15em 0 .45em; font-size:6.2cqw; line-height:1.1 }}
strong {{ color:#a3e635 }}
.card {{ display:table; margin:.35em 0; padding:.22em .4em; background:#ddf7ec; color:#0f3d4a; font-size:3.3cqw; text-shadow:none }}
figcaption {{ padding-top:8px }}
</style><main><h1>{title}</h1><p>{round(elapsed*FPS)/FPS:g} segundos</p>
<div class="grid">{''.join(figures)}</div></main></html>
""", encoding="utf-8")
    return output


def encoder():
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        return ffmpeg
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def choose_font(font):
    if font:
        return font
    windows = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    for candidate in (
        windows / "Inter-Bold.ttf",
        windows / "segoeuib.ttf",
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("Informe um arquivo de fonte com --font.")


def command(ffmpeg, cwd, *args):
    subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", "-y", *map(str, args)],
                   cwd=cwd, check=True)


def text_layer(temp, name, value, y, size, accent=False, card=False, at=0):
    filename = name + ".txt"
    (temp / filename).write_text(value, encoding="utf-8")
    color = "0x0F3D4A" if card else ("0xA3E635" if accent else "0xF8FAFC")
    size = min(size, int(860 / max(1, max(map(len, value.splitlines()))) / .68))
    layer = (f"drawtext=fontfile=font.ttf:textfile={filename}:fontsize={size}:"
             f"fontcolor={color}:x=80:y={y}:expansion=none:line_spacing=8")
    if card:
        layer += ":box=1:boxcolor=0xDDF7EC:boxborderw=12"
    if at:
        layer += f":enable='gte(t,{at:g})'"
    return layer


def render_visual(ffmpeg, root, temp, data, scene, frames, index):
    start, end = scene.get("zoom", [1.0, 1.08])
    zoom = f"{start}+({end}-{start})*(1-cos(PI*on/{frames-1}))/2"
    graph = (f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,"
             f"zoompan=z='{zoom}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':"
             f"d={frames}:s={WIDTH}x{HEIGHT}:fps={FPS},setsar=1")
    inputs = ["-i", root / scene["image"]]
    logo = scene.get("show_logo")
    if logo:
        inputs.extend(["-i", root / data["logo"]])
        graph += "[base];[1:v]scale=365:-1[logo];[base][logo]overlay=x=74:y=130"
    layers = []
    y = 260 if logo else 165
    for line_index, line in enumerate(scene["headline"]):
        layers.append(text_layer(temp, f"title-{index}-{line_index}", line, y, 66,
                                 accent=line_index > 0))
        y += 77
    y += 17
    for card_index, card in enumerate(scene.get("cards", [])):
        for line_index, line in enumerate(card["text"].splitlines()):
            layers.append(text_layer(temp, f"card-{index}-{card_index}-{line_index}", line,
                                     y, 36, card=True, at=card.get("at", 0)))
            y += 58
    if y > 920:
        raise ValueError(f"Texto demais na cena {index + 1}; reduza as linhas.")
    graph += "," + ",".join(layers) + ",format=yuv420p[v]"
    clip = temp / f"video-{index:03}.mp4"
    command(ffmpeg, temp, *inputs, "-filter_complex_threads", 2, "-filter_complex", graph,
            "-map", "[v]", "-frames:v", frames, "-an", "-c:v", "libx264", "-preset",
            "veryfast", "-crf", 20, "-threads", 3, clip)
    return clip


def render_voice(ffmpeg, root, temp, scene, frames, index, tts, style):
    source = temp / f"voice-{index:03}.wav"
    if scene.get("audio"):
        command(ffmpeg, temp, "-i", root / scene["audio"], "-ac", 1, "-ar", 48000,
                "-c:a", "pcm_s16le", source)
    else:
        spoken = scene.get("spoken", scene["voice"]).replace("PDV", "pê dê vê")
        wav, _ = tts.synthesize(spoken, voice_style=style, lang="pt", total_steps=8)
        pcm = (wav.reshape(-1).clip(-1, 1) * 32767).astype("<i2")
        with wave.open(str(source), "wb") as output:
            output.setparams((1, 2, tts.sample_rate, 0, "NONE", "not compressed"))
            output.writeframes(pcm.tobytes())
    with wave.open(str(source), "rb") as audio:
        seconds = audio.getnframes() / audio.getframerate()
    target = frames / FPS
    rate = max(1, seconds / (target - .15))
    if rate > 1.35:
        print(f"Cena {index + 1}: locução a {rate:.2f}×; confira o ritmo.", flush=True)
    track = temp / f"audio-{index:03}.wav"
    command(ffmpeg, temp, "-i", source, "-af",
            f"aresample=48000,atempo={rate:.5f},adelay=60,apad,atrim=duration={target:.8f}",
            "-ac", 1, "-c:a", "pcm_s16le", track)
    return track


def render(path, data, options):
    root = path.parent
    output = options.output.resolve() if options.output else root / "gestivo-reel.mp4"
    if output.exists():
        raise FileExistsError(f"Escolha outro arquivo com --output: {output}")
    ffmpeg = encoder()
    tts = style = None
    with tempfile.TemporaryDirectory(prefix=".gestivo-render-", dir=root) as directory:
        temp = Path(directory)
        shutil.copyfile(choose_font(options.font), temp / "font.ttf")
        if any(not scene.get("audio") for scene in data["scenes"]):
            os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
            os.environ.setdefault("HF_HOME", str(temp / "hf"))
            from supertonic import TTS
            tts = TTS(model_dir=options.model_dir or temp / "model", auto_download=True)
            style = tts.get_voice_style(voice_name="F1")
        videos, tracks = [], []
        elapsed = previous_frame = 0
        for index, scene in enumerate(data["scenes"]):
            elapsed += scene["duration"]
            end_frame = round(elapsed * FPS)
            frames = end_frame - previous_frame
            previous_frame = end_frame
            videos.append(render_visual(ffmpeg, root, temp, data, scene, frames, index))
            tracks.append(render_voice(ffmpeg, root, temp, scene, frames, index, tts, style))
            print(f"Cena {index + 1}/{len(data['scenes'])} montada.", flush=True)
        for name, files in (("video", videos), ("audio", tracks)):
            (temp / f"{name}.txt").write_text(
                "\n".join(f"file '{file.name}'" for file in files), encoding="ascii"
            )
        final = temp / "final.mp4"
        command(ffmpeg, temp, "-f", "concat", "-safe", 1, "-i", "video.txt",
                "-f", "concat", "-safe", 1, "-i", "audio.txt", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=9",
                "-c:a", "aac", "-ar", 48000, "-b:a", "160k", "-t", f"{end_frame/FPS:.8f}",
                "-movflags", "+faststart", final)
        shutil.move(final, output)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["storyboard", "render"])
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--approved", action="store_true")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--font", type=Path)
    parser.add_argument("--model-dir", type=Path)
    options = parser.parse_args()
    if options.mode == "render" and not options.approved:
        parser.error("A montagem requer aprovação explícita da versão apresentada.")
    path = options.manifest.resolve()
    data = read_manifest(path)
    print(storyboard(path, data) if options.mode == "storyboard" else render(path, data, options))


if __name__ == "__main__":
    main()

