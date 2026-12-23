"""Join the local Bilibili metadata snapshot with the NJU syllabus by lecture number."""
import json
import re
from pathlib import Path
from urllib.parse import quote

base = 'https://jyywiki.cn/GSE/2026/'
repo = 'https://github.com/NinZeige/NJU-2026-GSE-Captions'
rev = '44f2a0f5ce79'
data = json.loads(Path('work/view').read_text())['data']
names = {int(d.name[:2]): quote(d.name) for d in Path('work/cap/release').glob('[0-9][0-9]-*')}
print(f"""# 南京大学 · 蒋炎岩《生成式软件工程》2026 秋

[课程主页]({base}) · [视频合集](https://space.bilibili.com/202224425/lists?sid=8942017) · [社区校对状态]({repo}/tree/{rev})

按视频标题中的讲次匹配官网资料。社区版来自 NinZeige，快照中仅第 1 讲标为人工校对，缺项表示该版本未收录。讲义和视频标题可能不同。

讲次 | 时长（秒） | 原视频 | 官网 | 社区整理
---|---|---|---|---""")
extra = []
seen = set()
for section in data['ugc_season']['sections']:
    for ep in section['episodes']:
        title = ep['title']
        url = 'https://www.bilibili.com/video/' + ep['bvid'] + '/'
        duration = ep['arc']['duration']
        match = re.search(r'\[(\d+)-Raw/', title)
        if not match:
            extra.append(f"ai | {duration} | [{title.split(' [')[0]}]({url})")
            continue
        n = int(match[1])
        if n in seen:
            raise ValueError(f'Duplicate lecture {n}')
        seen.add(n)
        lab = {3:1, 7:2, 13:3, 17:4}.get(n)
        links = f'[讲义]({base}lect{n}.md) · [幻灯片]({base}slides{n}.html)'
        if lab:
            links += f' · [Lab {lab}]({base}lab{lab}.md)'
        cap = f'[整理稿]({repo}/blob/{rev}/release/{names[n]}/README.md)' if n in names else '—'
        print(f"{n:02} | {duration} | [{title[:match.start()].strip()}]({url}) | {links} | {cap}")
print('\n附录单列，避免影响讲次编号。\n\n编号 | 时长（秒） | 原视频\n---|---|---\n' + '\n'.join(extra))
