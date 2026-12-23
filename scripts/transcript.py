"""Keep time-aligned speech independently of frames and disposable media."""
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory


def stamp(ms):
    seconds, millis = divmod(ms, 1000)
    return f'{seconds//3600:02}:{seconds//60%60:02}:{seconds%60:02},{millis:03}'


def archive(bvid, page, start, end, duration, source, events):
    lo, hi = round(start * 1000), round(end * 1000)
    scope = 'full' if start == 0 and end == duration else f'{lo}-{hi}ms'
    folder = Path('transcripts') / f'{bvid}-p{page}' / scope
    rows = sorted((e for e in events if 'text' in e and e['text'].strip()),
                  key=lambda e: e['start'])
    if not rows:
        raise ValueError('No speech found. Check subtitles, audio and interval.')
    url = f'https://www.bilibili.com/video/{bvid}/?p={page}&t='
    blocks, lines, gaps = [], [], []
    cursor = lo
    section = None
    for i, row in enumerate(rows, 1):
        a, b = round(row['start'] * 1000), round(row['end'] * 1000)
        if not lo <= a < b <= hi:
            raise ValueError(f'Invalid cue {i}: {a}–{b} ms')
        if a - cursor >= 30000:
            gaps.append((cursor, a))
        cursor = max(cursor, b)
        text = row['text']
        span = f'{stamp(a)} --> {stamp(b)}'
        blocks.append(f'{i}\n{span}\n{text}\n')
        if a // 300000 != section:
            section = a // 300000
            lines.append(f'### {stamp(section * 300000)[:8]}')
        lines.append(f'[{stamp(a)}]({url}{a//1000}) {escape(text)}')
    if hi - cursor >= 30000:
        gaps.append((cursor, hi))
    title = '全片' if scope == 'full' else '选段'
    head = [f'# {bvid} P{page} · {title}逐字稿',
            f'来源 {source} · {stamp(lo)} 至 {stamp(hi)} · {len(rows)} 条 · [SRT](transcript.srt)',
            '按字幕或机器识别结果保留，未经逐句核听。时间为原片绝对位置。'
            '跨选段边界的字幕保留整句，起止时间截至选段范围。',
            f'连续 30 秒以上无字幕的区间共 {len(gaps)} 处。可能是静音、演示或漏识别。']
    head.extend(f'[{stamp(a)} 至 {stamp(b)}]({url}{a//1000})' for a, b in gaps)
    folder.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=folder) as tmp:
        files = {'transcript.srt': '\n'.join(blocks),
                 'README.md': '\n\n'.join(head + ['## 正文'] + lines) + '\n'}
        for name, content in files.items():
            (Path(tmp) / name).write_text(content, encoding='utf-8')
        for name in files:
            (Path(tmp) / name).replace(folder / name)
    return folder / 'README.md'
