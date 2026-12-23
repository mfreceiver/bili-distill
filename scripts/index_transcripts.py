"""Audit local GSE transcripts against the course manifest and build a reading index."""
import argparse
from bisect import bisect_left
import re
import subprocess
from html import escape
from pathlib import Path
from shutil import copyfile

from distill import captions
from transcript import stamp
from validate import COURSE, INDEX, ROOT, LINK

BASE = ROOT / 'transcripts'
REV = '44f2a0f5ce79'


def relocate(section, key):
    """Retain the guide's relative links when copying it to a local comparison."""
    def rewrite(match):
        label, url = match.groups()
        if url.startswith(('https://', 'http://', '#')):
            return match[0]
        return f'[{label}](../../outputs/gse2026/{key}/{url})'
    return LINK.sub(rewrite, section)


def compare_speech(folder, key, bv, rows):
    """Partition the unabridged ASR by the guide's approximate playback cues."""
    guide = (COURSE / key / 'guide.md').read_text()
    sections = guide.split('\n## ')[1:]
    marks = []
    for section in sections:
        point = re.search(rf'/video/{bv}/\?(?:p=1&)?t=(\d+)', section)
        if not point:
            raise ValueError(f'{key}: missing playback point in {section[:30]}')
        marks.append(int(point[1]))
    if not marks or marks != sorted(set(marks)):
        raise ValueError(f'{key}: check guide section order')
    starts = [a for a, _, _ in rows]
    cuts = [0] + [bisect_left(starts, t) for t in marks[1:]] + [len(rows)]
    if any(a == b for a, b in zip(cuts, cuts[1:])):
        raise ValueError(f'{key}: empty transcript section, check timing or missing speech')
    lines = [guide.splitlines()[0] + ' · 逐字对读',
             f'[原通读](../../outputs/gse2026/{key}/guide.md) · [纯时间戳稿](full/README.md)',
             '按每节首个回看点近似分段，开头并入第一节。跨界句按开始时间归入前节。'
             '讲解可能在回看点之前开始，请同时看相邻段。机器转写未经逐句核听。']
    for section, a, b in zip(sections, cuts, cuts[1:]):
        lines.append('## ' + relocate(section.strip(), key))
        lines.append(f'<details><summary>展开本段机器稿（{b-a} 条）</summary>')
        lines.extend(f'{stamp(round(t*1000))}　{escape(text)}' for t, _, text in rows[a:b])
        lines.append('</details>')
    (folder / 'aligned.md').write_text('\n\n'.join(lines) + '\n')


def lecture_one(folder):
    """Match the 12 guide sections to paragraphs in the pinned community edition."""
    parts = (COURSE / '01/guide.md').read_text().split('\n## ')[1:]
    paragraphs = (folder / 'community.md').read_text().strip().split('\n\n')
    starts = [0, 19, 31, 43, 66, 79, 93, 111, 121, 128, 144, 158, 187]
    if len(parts) != len(starts) - 1 or len(paragraphs) != starts[-1]:
        raise ValueError('Recheck lecture 1 paragraph boundaries')
    lines = ['# 第一讲 · 按段对读',
             '每节先列本项目通读与练习，再附对应的社区整理稿。回看链接在段内，'
             '并非逐句对齐。社区稿已编辑口语，核对原话请听原片。',
             '[机器逐字稿](full/README.md) · [社区稿](community.md) · '
             '[来源与许可](../README.md)']
    for section, a, b in zip(parts, starts, starts[1:]):
        section = section.split('\n---')[0].strip()
        section = relocate(section, '01')
        lines.extend(['## ' + section, f'### 社区整理稿 · 第 {a + 1}–{b} 段'])
        lines.extend(paragraphs[a:b])
    (folder / 'compare.md').write_text('\n\n'.join(lines) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--community', type=Path, help='optional pinned community checkout')
    args = parser.parse_args()
    if args.community:
        head = subprocess.check_output(['git', '-C', args.community, 'rev-parse', 'HEAD'], text=True)
        if not head.startswith(REV):
            parser.error(f'Expected community revision {REV}')
    BASE.mkdir(exist_ok=True)
    intro = ['# 南京大学《生成式软件工程》逐字稿',
             '蒋炎岩主讲 · [课程笔记](../outputs/gse2026/README.md) · [资料索引](../outputs/gse2026/COURSE.md)',
             '机器稿按原片时间定位，可全文搜索。英文、数字和否定词需回听。'
             '全片指处理范围，不能保证每句话都识别正确。连续 30 秒无字幕的区间请优先核对。',
             f'[社区整理稿](https://github.com/NinZeige/NJU-2026-GSE-Captions/tree/{REV})'
             '由 NinZeige 等整理，有删改，无逐句时间。仅第 01 讲标为人工校对。'
             '[来源与许可](https://github.com/NinZeige/NJU-2026-GSE-Captions/blob/' + REV + '/NOTICE.md)']
    table = ['讲次 | 逐字稿 | 对读 | 条数 | 首句至末句 | ≥30 秒空档 | 笔记',
             '---|---|---|---:|---|---:|---']
    missing, total, count = [], 0, 0
    videos = INDEX.findall((COURSE / 'COURSE.md').read_text())
    if [key for key, _, _ in videos] != [f'{i:02}' for i in range(1, 19)] + ['ai']:
        raise ValueError('Course manifest incomplete')
    for key, duration, bv in videos:
        count += 1
        folder = BASE / f'{bv}-p1'
        folder.mkdir(exist_ok=True)
        if args.community and key.isdigit() and int(key) <= 15:
            src, = (args.community / 'release').glob(f'{key}-*/README.md')
            copyfile(src, folder / 'community.md')
        other = f'[整理稿]({folder.name}/community.md)' if (folder / 'community.md').exists() else '—'
        if key == '01' and (folder / 'community.md').exists():
            lecture_one(folder)
            other += f' · [分段对读]({folder.name}/compare.md)'
        full = folder / 'full'
        if not (full / 'transcript.srt').exists() or not (full / 'README.md').exists():
            missing.append(key)
            info = f'待转写 | {other} | — | — | —'
        else:
            rows = list(captions(full / 'transcript.srt'))
            text = (full / 'README.md').read_text()
            body = text.partition('## 正文\n')[2]
            source = f'[原片](https://www.bilibili.com/video/{bv}/?p=1)'
            lines = [line for line in body.splitlines() if line and not line.startswith('### ')]
            expected = [f'{stamp(round(a*1000))}　{escape(t)}' for a, _, t in rows]
            if source not in text or lines != expected:
                raise ValueError(f'{key}: check Markdown source, timestamps and text against SRT')
            cursor = gaps = 0
            previous = -1
            for a, b, _ in rows:
                if a < previous or b > int(duration) + 2:
                    raise ValueError(f'{key}: timestamp outside video')
                previous = a
                gaps += round(a*1000) - round(cursor*1000) >= 30000
                cursor = max(cursor, b)
            gaps += int(duration) - cursor >= 30
            compare_speech(folder, key, bv, rows)
            other = (other + ' · ' if other != '—' else '') + f'[逐字对读]({folder.name}/aligned.md)'
            total += len(rows)
            span = f'{stamp(round(rows[0][0]*1000))[:8]}–{stamp(round(cursor*1000))[:8]}'
            info = (f'[阅读]({folder.name}/full/README.md) · [SRT]({folder.name}/full/transcript.srt)'
                    f' | {other} | {len(rows)} | {span} | {gaps}')
        table.append(f'{key} | {info} | [回看](../outputs/gse2026/{key}/timeline.md)')
    (BASE / 'README.md').write_text('\n\n'.join(intro) + '\n\n' + '\n'.join(table) + '\n')
    print(f'{count-len(missing)}/{count} transcripts, {total} cues')
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))


if __name__ == '__main__':
    main()
