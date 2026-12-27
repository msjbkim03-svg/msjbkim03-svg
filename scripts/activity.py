"""프로젝트 저장소의 커밋을 세어 images/activity-*.svg 를 만든다.

같은 커밋이 여러 저장소(팀 저장소, 포크, v3)에 들어 있으므로
작성 시각과 제목이 같으면 한 번만 센다. 병합 커밋은 세지 않는다.
사용법: python scripts/activity.py [저장소들이 있는 폴더]
"""
import collections, datetime, os, re, subprocess, sys, tempfile

OWNER = 'msjbkim03-svg'
REPOS = ['GOTT', 'lifeproject-backend', 'lifeproject-frontend', 'nextlife-backend',
         'nextlife-frontend', 'lifeproject-backend-v3', 'lifeproject-frontend-v3']
AUTHORS = {'김민승', 'msjbkim03-svg', '재영', 'kms'}  # 모두 김민승이 쓴 이름
LANGS = {'java': 'Java', 'jsx': 'React·JavaScript', 'js': 'React·JavaScript',
         'jsp': 'JSP', 'css': 'CSS', 'xml': 'XML'}
KST = datetime.timezone(datetime.timedelta(hours=9))
HERE = os.path.dirname(os.path.abspath(__file__))


def git(repo, *args):
    return subprocess.run(['git', '-C', repo, *args], check=True, capture_output=True,
                          text=True, encoding='utf-8', errors='replace').stdout


def collect(base):
    seen, prs, days, lines = set(), set(), collections.Counter(), collections.Counter()
    for name in REPOS:
        repo = os.path.join(base, name)
        for row in git(repo, 'log', '--all', '--merges', '--format=%at|%s').splitlines():
            if f'from {OWNER}/' in row:
                prs.add(row)
        mine = False
        for row in git(repo, 'log', '--all', '--no-merges', '--numstat',
                       '--format=@%an|%at|%s').splitlines():
            if row.startswith('@'):
                author, at, subject = row[1:].split('|', 2)
                mine = author in AUTHORS and (at, subject) not in seen
                if mine:
                    seen.add((at, subject))
                    days[datetime.datetime.fromtimestamp(int(at), KST).date()] += 1
            elif mine and row.count('\t') == 2:
                added, _, path = row.split('\t')
                lang = LANGS.get(path.rsplit('.', 1)[-1].rstrip('}').lower())
                if lang and added != '-':
                    lines[lang] += int(added)
    return len(seen), len(prs), days, lines


THEMES = {
    'light': dict(bg='#e6eef8', ink='#14305a', sub='#40618f',
                  cells=['#d3dfee', '#a9c6ea', '#6f9fda', '#3a73bd', '#14457f'],
                  langs=['#14457f', '#3a73bd', '#c2571f', '#6f9fda', '#8a99ad']),
    'dark': dict(bg='#14233b', ink='#f2f6fc', sub='#9db4d3',
                 cells=['#213552', '#2f5a8f', '#4583c9', '#7db1ea', '#cfe4fb'],
                 langs=['#cfe4fb', '#7db1ea', '#f0935c', '#4583c9', '#71839c']),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Malgun Gothic','Apple SD Gothic Neo','Noto Sans KR',sans-serif"


def draw(theme, commits, prs, days, lines):
    c = THEMES[theme]
    first, last = min(days), max(days)
    end = last - datetime.timedelta(days=(last.weekday() + 1) % 7)  # 일요일부터
    start = max(first - datetime.timedelta(days=(first.weekday() + 1) % 7),
                end - datetime.timedelta(weeks=25))
    weeks = (end - start).days // 7 + 1
    left, right, top = 470, 1216, 150
    step = min(54, (right - left + 6) / weeks)
    size, rowh = step - 6, 30
    cellh = rowh - 6
    loop = 14.0
    peak = max(days.values())
    out, marks, month = [], [], None
    for w in range(weeks):
        x = left + w * step
        for d in range(7):
            day = start + datetime.timedelta(days=w * 7 + d)
            n = days.get(day, 0)
            level = 0 if not n else 1 + min(3, int(4 * (n - 1) / peak))
            cls = f' class="c" style="animation-delay:{(w + .5) / weeks * loop * .8:.2f}s"' if n else ''
            tip = f'<title>{day:%Y.%m.%d} 커밋 {n}개</title>' if n else ''
            out.append(f'<rect{cls} x="{x:.1f}" y="{top + d * rowh}" width="{size:.1f}" height="{cellh}" rx="4" fill="{c["cells"][level]}">{tip}</rect>')
        thursday = start + datetime.timedelta(days=w * 7 + 4)
        if thursday.month != month:
            month = thursday.month
            marks.append(f'<text x="{x:.1f}" y="{top + 7 * rowh + 20}" class="s">{month}월</text>')

    stats = [(commits, '커밋'), (prs, '병합된 PR'), (len(days), '커밋한 날')]
    nums = ''.join(f'<text x="64" y="{188 + i * 76}" class="n">{v}</text>'
                   f'<text x="190" y="{188 + i * 76}" class="l">{t}</text>' for i, (v, t) in enumerate(stats))

    total, x, bar, names = sum(lines.values()), 64.0, [], []
    lx = 64
    for i, (lang, n) in enumerate(lines.most_common(5)):
        w = 1152 * n / total
        bar.append(f'<rect x="{x:.1f}" y="462" width="{max(w - 3, 1):.1f}" height="16" fill="{c["langs"][i]}"/>')
        label = f'{lang} {n / total * 100:.0f}%'
        names.append(f'<rect x="{lx}" y="499" width="14" height="14" rx="3" fill="{c["langs"][i]}"/>'
                     f'<text x="{lx + 22}" y="512" class="s">{label}</text>')
        lx += 62 + sum(18 if ord(ch) > 0x2e80 else 11 for ch in label)
        x += w

    ufo = open(os.path.join(HERE, 'ufo.svgpart'), encoding='utf-8').read()
    box = [tuple(float(re.search(a + r'="(-?[\d.]+)"', r)[1]) for a in ('x', 'y', 'width', 'height'))
           for r in re.findall(r'<rect[^>]*>', ufo) if ' x=' in r]
    x0, y0 = min(b[0] for b in box), min(b[1] for b in box)
    wide = max(b[0] + b[2] for b in box) - x0
    k = 3
    travel = weeks * step
    fly = (f'<g class="ufo"><g transform="translate({left - wide * k / 2 - x0 * k:.1f} {44 - y0 * k:.1f}) scale({k})" '
           f'shape-rendering="crispEdges">{ufo}</g></g>')
    desc = f'커밋 {commits}개, 병합된 PR {prs}개, 커밋한 날 {len(days)}일'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 540" role="img" aria-label="{desc}"><style>
text{{font-family:{FONT}}}
.h{{font-size:30px;font-weight:700;fill:{c['ink']}}}.n{{font-size:54px;font-weight:700;fill:{c['ink']}}}
.l{{font-size:24px;fill:{c['sub']}}}.s{{font-size:19px;fill:{c['sub']}}}
.ufo{{animation:fly {loop}s linear infinite}}
.c{{transform-box:fill-box;transform-origin:center;animation:hit {loop}s linear infinite}}
@keyframes fly{{0%{{transform:translateX(0)}}80%,100%{{transform:translateX({travel:.0f}px)}}}}
@keyframes hit{{0%{{transform:scale(1.22)}}6%,100%{{transform:scale(1)}}}}
@media (prefers-reduced-motion:reduce){{.ufo,.c{{animation:none}}.ufo{{transform:translateX({travel / 2:.0f}px)}}}}
</style><rect width="1280" height="540" rx="14" fill="{c['bg']}"/>
<text x="64" y="84" class="h">프로젝트 활동</text><text x="64" y="114" class="s">{first:%Y.%m} ~ {last:%Y.%m}</text>
{nums}{''.join(out)}{''.join(marks)}{fly}
<text x="64" y="444" class="s">내 커밋에서 추가한 줄 기준 언어</text>{''.join(bar)}{''.join(names)}</svg>'''


def main():
    if len(sys.argv) > 1:
        data = collect(sys.argv[1])
    else:
        with tempfile.TemporaryDirectory() as tmp:
            for name in REPOS:
                subprocess.run(['git', 'clone', '--quiet', '--bare',
                                f'https://github.com/{OWNER}/{name}.git', os.path.join(tmp, name)], check=True)
            data = collect(tmp)
    if not data[0]:
        sys.exit('커밋을 찾지 못했습니다')
    for theme in THEMES:
        with open(os.path.join(HERE, '..', 'images', f'activity-{theme}.svg'), 'w', encoding='utf-8') as f:
            f.write(draw(theme, *data))
    print(data[0], data[1], len(data[2]), dict(data[3]))


main()
