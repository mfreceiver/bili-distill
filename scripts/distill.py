"""Prepare a local, time-aligned evidence pack for a multimodal LLM."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from transcript import archive


def run(*args):
    return subprocess.check_output(args, text=True)


def seconds(stamp):
    h, m, s = stamp.replace(',', '.').split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


def captions(path):
    content = path.read_text(encoding='utf-8-sig').strip()
    if not content:
        raise ValueError('Empty SRT')
    for block in re.split(r'\n\s*\n', content):
        lines = block.splitlines()
        if lines[0].isdigit():
            lines.pop(0)
        a, b = lines[0].split(' --> ')
        if not lines[1:] or not 0 <= seconds(a) < seconds(b):
            raise ValueError(f'Invalid SRT cue: {lines[0]}')
        yield seconds(a), seconds(b), ' '.join(lines[1:])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('video', type=Path)
    p.add_argument('bvid')
    p.add_argument('--page', type=int, default=1)
    p.add_argument('--start', type=int, default=0)
    p.add_argument('--end', type=int)
    p.add_argument('--step', type=int, default=15)
    p.add_argument('--srt', type=Path, help='full video subtitles')
    p.add_argument('--model', default='base')
    p.add_argument('--transcript-only', action='store_true', help='skip frames, accepts audio-only input')
    args = p.parse_args()
    duration = float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                         '-of', 'csv=p=0', args.video))
    start = args.start
    end = duration if args.end is None else min(duration, args.end)
    if not (0 <= start < end and args.step > 0 and args.page > 0
            and re.fullmatch(r'BV[A-Za-z0-9]{10}', args.bvid)):
        p.error('Invalid BVID, page or interval')
    out = Path('work') / f'{args.bvid}-p{args.page}-{start}-{end:g}'
    out.mkdir(parents=True, exist_ok=True)
    if args.srt:
        rows = captions(args.srt)
        source = 'srt'
    else:
        from faster_whisper import WhisperModel
        wav = out / 'speech.wav'
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-i', args.video,
            '-t', str(end-start), '-vn', '-ar', '16000', '-ac', '1', wav)
        model = WhisperModel(args.model, device='cpu', compute_type='int8')
        import numpy as np
        import wave
        with wave.open(str(wav)) as stream:
            audio = np.frombuffer(stream.readframes(stream.getnframes()), dtype="<i2").astype("float32") / 32768
        segments, _ = model.transcribe(audio, language='zh', vad_filter=True)
        rows = ((start+s.start, start+s.end, s.text.strip()) for s in segments)
        source = 'faster-whisper/' + args.model

    def link(t):
        return f'https://www.bilibili.com/video/{args.bvid}/?p={args.page}&t={int(t)}'

    events = []
    for a, b, text in rows:
        if a < end and b > start and text:
            events.append(dict(start=max(start, a), end=min(end, b), source=source, text=text))
    path = archive(args.bvid, args.page, start, end, duration, source, events)
    if args.transcript_only:
        print(path)
        return
    print(f'Transcript: {path}', file=sys.stderr)
    for t in range(start, int(end+0.999999), args.step):
        frame = out / f'{t}.jpg'
        run('ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', args.video,
            '-frames:v', '1', '-q:v', '2', frame)
        if not frame.is_file():
            raise RuntimeError(f'No frame at {t}s')
        events.append(dict(start=t, source='frame', image=frame.name))
    events.sort(key=lambda e: e['start'])
    with (out/'timeline.md').open('w') as f:
        print(f'# {args.bvid} P{args.page} · {source}\n', file=f)
        for i, e in enumerate(events):
            t = int(e['start'])
            e.update(id=f'E{i:04}', url=link(t))
            body = e['text'] if 'text' in e else f"![{t}]({e['image']})"
            print(f"[{e['id']} {t//3600:02}:{t//60%60:02}:{t%60:02}]({link(t)}) {body}\n", file=f)
    (out/'events.json').write_text(json.dumps(events, ensure_ascii=False, indent=2))
    print(out/'timeline.md')


if __name__ == '__main__':
    main()
