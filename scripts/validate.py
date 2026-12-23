"""Check the published GSE reading pack without retaining downloaded material."""
from pathlib import Path
import re
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'outputs/gse2026'
VIDEO = re.compile(r'https://www\.bilibili\.com/video/(BV\w{10})/')
INDEX = re.compile(r'^(\d\d|ai) \| (\d+) \| .*?' + VIDEO.pattern, re.M)
LINK = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')


def main():
    rows = INDEX.findall((COURSE / 'COURSE.md').read_text())
    keys = [f'{i:02}' for i in range(1, 19)] + ['ai']
    if [k for k, _, _ in rows] != keys or len({b for _, _, b in rows}) != len(keys):
        raise ValueError('Expected lectures 01–18 and one separate AI video')
    errors = []
    total = 0
    for key, duration, bvid in rows:
        points = set()
        names = ['README.md', 'card.md', 'timeline.md', 'guide.md']
        for name in names:
            path = COURSE / key / name
            if not path.exists():
                errors.append(f'Missing file {path}')
                continue
            if not path.read_text().strip():
                errors.append(f'Empty file {path}')
            if name == 'guide.md':
                sections = path.read_text().split('\n## ')[1:]
                if not sections:
                    errors.append(f'{key}: no guide sections')
                previous = -1
                for section in sections:
                    mark = re.search(rf'/video/{bvid}/\?(?:p=1&)?t=(\d+)', section)
                    if not mark or int(mark[1]) <= previous:
                        errors.append(f'{key}: check playback point for {section[:30]}')
                    else:
                        previous = int(mark[1])
            for label, url in LINK.findall(path.read_text()):
                video = VIDEO.match(url)
                if not video:
                    continue
                query = parse_qs(urlsplit(url).query)
                if video[1] != bvid or query.get('p', ['1']) != ['1']:
                    errors.append(f'{path}: wrong source {url}')
                if 't' not in query:
                    continue
                t = int(query['t'][0])
                if not 0 <= t < int(duration):
                    errors.append(f'{path}: outside video {url}')
                if re.fullmatch(r'(?:\d+:)?\d+:\d\d', label):
                    value = 0
                    for part in label.split(':'):
                        value = value * 60 + int(part)
                    if value != t:
                        errors.append(f'{path}: {label} differs from {t}')
                if name == 'timeline.md':
                    points.add(t)
        if not points or min(points) > int(duration) * .1 or max(points) < int(duration) * .9:
            errors.append(f'{key}: check coverage at start/end')
        total += len(points)

    docs = [ROOT / 'README.md']
    for folder in ('methodology', 'workflow', 'outputs'):
        docs.extend((ROOT / folder).rglob('*.md'))
    for path in docs:
        if {'snapshots', 'runs'} & set(path.parts):
            continue
        for _, url in LINK.findall(path.read_text()):
            ref = urlsplit(url)
            if ref.scheme or not ref.path:
                continue
            dest = (path.parent / unquote(ref.path)).resolve()
            if not dest.is_relative_to(ROOT) or not dest.exists() or 'work' in dest.parts:
                errors.append(f'{path}: bad local link {url}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'{len(rows)} videos, {total} distinct timeline positions, local links OK')


if __name__ == '__main__':
    main()
