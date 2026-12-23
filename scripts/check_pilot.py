"""Run the lecture 1 change experiments against the real timeline generator."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
BVID = 'BV1pb8o6yE8f'


def sample(folder, second, step, count=1):
    subtitle = folder / 'sample.srt'
    block = f'00:45:0{second},300 --> 00:45:02,900\n测试\n'
    subtitle.write_text('\n'.join(f'{i+1}\n{block}' for i in range(count)), encoding='utf-8')
    result = subprocess.check_output([
        sys.executable, ROOT / 'distill.py', ROOT.parent / 'work/lecture.mp4', BVID,
        '--start', '2700', '--end', '2703', '--step', str(step), '--srt', subtitle
    ], cwd=folder, text=True)
    events = json.loads((folder / result.strip()).with_name('events.json').read_text())
    speeches = [e for e in events if 'text' in e]
    assert len(speeches) == count and len(events) == len({e['id'] for e in events})
    speech = speeches[0]
    frames = [e['start'] for e in events if 'image' in e]
    print(count, second, step, speech['id'], speech['start'], speech['url'], frames)
    return speech, frames


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        first, sparse = sample(folder, 0, 5)
        moved, same = sample(folder, 2, 5)
        dense, frames = sample(folder, 2, 1)
        assert sparse == same == [2700] and frames == [2700, 2701, 2702]
        assert first['start'] == 2700.3 and moved['start'] == 2702.3
        assert first['url'].endswith('?p=1&t=2700') and moved['url'].endswith('?p=1&t=2702')
        for key in ('text', 'start', 'end', 'url', 'source'):
            assert first[key] == moved[key] or key in ('start', 'url')
            assert moved[key] == dense[key]
        many, unchanged = sample(folder, 2, 5, count=10)
        assert many == moved and unchanged == same
