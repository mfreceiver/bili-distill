"""Offline regression tests. No course media or speech model required."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from distill import captions

SCRIPT = Path(__file__).with_name('distill.py').resolve()
BV = 'BV1pb8o6yE8f'


class TranscriptTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.media = self.root / 'sample.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                        'color=size=64x64:rate=1:duration=70', self.media], check=True)
        self.srt = self.root / 'input.srt'
        self.srt.write_text('1\n00:00:00,125 --> 00:00:03,400\n甲\n乙\n\n'
                            '2\n00:00:00,125 --> 00:00:03,400\n甲 乙\n\n'
                            '3\n00:00:33,400 --> 00:00:34,800\n末句\n', encoding='utf-8-sig')
        self.base = self.root / 'transcripts' / f'{BV}-p2'

    def invoke(self, *args, check=True):
        return subprocess.run([sys.executable, SCRIPT, self.media, BV, '--page', '2',
                               '--srt', self.srt, *args], text=True, capture_output=True,
                              cwd=self.root, check=check)

    def test_frames_and_text_are_independent(self):
        result = self.invoke('--step', '35')
        events = json.loads((self.root / result.stdout.strip()).with_name('events.json').read_text())
        path = self.base / 'full/transcript.srt'
        self.assertEqual(list(captions(path)), list(captions(self.srt)))
        self.assertEqual([e['text'] for e in events if 'text' in e], ['甲 乙', '甲 乙', '末句'])
        text = path.with_name('README.md').read_text()
        self.assertIn('区间共 2 处', text)
        self.assertIn(f'[原片](https://www.bilibili.com/video/{BV}/?p=2)', text)
        self.assertIn('00:00:33,400　末句', text)
        self.assertEqual(text.count('https://'), 1)
        self.assertNotIn('https://', text.split('## 正文')[1])
        self.assertNotIn('.jpg', text)
        self.invoke('--step', '10')
        self.assertEqual(text, path.with_name('README.md').read_text())

    def test_clip_does_not_replace_full_transcript(self):
        self.invoke('--transcript-only')
        result = self.invoke('--start', '1', '--end', '3', '--transcript-only')
        clip = (self.root / result.stdout.strip()).with_name('transcript.srt')
        self.assertEqual(list(captions(clip)), [(1, 3, '甲 乙')] * 2)
        self.assertEqual(len(list(captions(self.base / 'full/transcript.srt'))), 3)
        self.assertFalse(list(self.root.rglob('*.jpg')))

    def test_failed_run_keeps_previous_text(self):
        self.invoke('--transcript-only')
        for bad in ('', '1\n00:00:04,000 --> 00:00:01,000\n坏时间'):
            self.srt.write_text(bad)
            self.assertNotEqual(self.invoke('--transcript-only', check=False).returncode, 0)
            self.assertEqual(len(list(captions(self.base / 'full/transcript.srt'))), 3)


if __name__ == '__main__':
    unittest.main()
