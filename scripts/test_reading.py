"""Offline checks for local guide/ASR comparisons."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import index_transcripts as reading


class ReadingTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / '02').mkdir()
        self.guide = self.root / '02/guide.md'
        self.bv = 'BV1CQt365EzW'
        self.content = ('# Two\n\n## Start\n[2](https://www.bilibili.com/video/'
                        + self.bv + '/?t=2) · [source](../SOURCES.md)\n'
                        + '## Next\n[5](https://www.bilibili.com/video/'
                        + self.bv + '/?p=1&t=5)\n')
        self.guide.write_text(self.content)

    def build(self):
        rows = [(0, 1, '开头'), (4.5, 5.1, '跨界'), (5, 6, '新段'), (8, 9, '末尾')]
        with patch.object(reading, 'COURSE', self.root):
            reading.compare_speech(self.root, '02', self.bv, rows)
        return (self.root / 'aligned.md').read_text()

    def test_partition(self):
        text = self.build()
        first, second = text.split('## Next')
        self.assertIn('开头', first)
        self.assertIn('跨界', first)
        self.assertNotIn('跨界', second)
        self.assertIn('新段', second)
        self.assertIn('末尾', second)
        self.assertEqual(text.count('（2 条）'), 2)
        self.assertIn('../../outputs/gse2026/02/../SOURCES.md', first)

    def test_bad_order_or_wrong_source(self):
        for url in ('?t=1', '?t=2', '?other=5'):
            self.guide.write_text(self.content.replace('?p=1&t=5', url))
            with self.assertRaises(ValueError):
                self.build()


if __name__ == '__main__':
    unittest.main()
