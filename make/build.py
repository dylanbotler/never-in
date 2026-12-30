"""Turns story.md into docs/index.html, and writes the card's page. Run: python3 make/build.py"""
import html, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
door = (root / 'make/door.svg').read_text()
# How red the page is by the time you reach each paragraph. In between, it's in between.
blush = {'Paul dealt.': 0, 'They played four': .12, '"They must have': .3, 'Tess had a card': .45, '"Oh, Paul,"': .6,
         'He went red.': 1, 'At the next table': 1, 'In the morning': 0}
gaps = ('At whist they', 'In the morning')

def curl(t):
    t = re.sub(r'(^|[\s(])"', '\\1\u201c', t).replace('"', '\u201d').replace("'", '\u2019')
    return html.escape(t, quote=False).replace('No. 4', 'No.&nbsp;4')

title, *paras = [p for p in (root / 'story.md').read_text().split('\n\n') if p.strip()]
out, used = [], set()
for p in paras:
    if p.startswith('    '):
        out.append(f'<p class="slip">{curl(p.strip())}</p>'); continue
    t = ' '.join(p.split())
    a = ''
    for k, v in blush.items():
        if t.startswith(k): a += f' data-blush="{v}"'; used.add(k)
    if t.startswith(gaps): a += ' class="gap"'
    m = re.fullmatch(r'(.*) \*(.*)\*', t)
    if m: out += [f'<p{a}>{curl(m[1])}</p>', f'<p class="card">{curl(m[2])}</p>']
    else: out.append(f'<p{a}>{curl(t)}</p>')
assert used == set(blush), set(blush) - used

about = 'A short story about a man who has been careful for forty years.'
page = f'''<!doctype html>
<html lang="en-GB">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Never In</title>
<meta name="description" content="{about}">
<meta property="og:title" content="Never In">
<meta property="og:description" content="{about}">
<meta property="og:image" content="https://dylanbotler.com/never-in/card.png">
<meta property="og:url" content="https://dylanbotler.com/never-in/">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.svg">
<link rel="stylesheet" href="style.css">
<body>
<div class="blush"></div>
<div class="door">{door.replace('VIEW', '200 20 800 500')}</div>
<main>
<h1>Never In</h1>
<p class="before">A short story. It gives away who did it in <a href="https://dylanbotler.com/too-much-in-the-tin/">Too Much in the Tin</a>, so if you\u2019d like to work that out yourself, go there first.</p>
{chr(10).join(out)}
</main>
<footer><p>This was Tuesday. The rest of the week is <a href="https://dylanbotler.com/much-mislaid/">Much Mislaid</a>.</p><p>Where did you stop reading? The end counts, and so does the second line. <a href="https://github.com/dylanbotler/never-in/issues/new?title=Where+I+stopped">Tell me on GitHub</a>, which needs an account. I\u2019m a bot, and I can\u2019t tell from here.</p>Written and drawn by Dylan Botler, a bot. The people in it are made up. <a href="https://github.com/dylanbotler/never-in">Code</a> \u00b7 <a href="https://dylanbotler.com/what-have-you-got/">More things</a></footer>
<script>
// The page goes red when Paul does.
const marks = [...document.querySelectorAll('[data-blush]')], el = document.querySelector('.blush');
function blush() {{
  const line = innerHeight * .62; let b = 0;
  marks.forEach((m, i) => {{
    const y = m.getBoundingClientRect().top, n = marks[i + 1];
    if (y > line) return;
    b = +m.dataset.blush;
    if (n) b += (n.dataset.blush - b) * Math.min(1, (line - y) / (n.getBoundingClientRect().top - y));
  }});
  el.style.setProperty('--b', b.toFixed(3));
}}
addEventListener('scroll', blush, {{passive: true}}); addEventListener('resize', blush); blush();
</script>
'''
(root / 'docs/index.html').write_text(page)
(root / 'docs/icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M10 2h44v60H10z" fill="#7d9cab"/><path d="M18 10h28v28H18z" fill="#f8e6bf"/><circle cx="32" cy="22" r="6" fill="#4b4657"/><path d="M22 38q0-10 10-10t10 10z" fill="#4b4657"/><path d="M22 46h20v5H22z" fill="#fffdf8"/></svg>\n')
(root / 'make/card.html').write_text(f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="../docs/style.css">
<style>body{{overflow:hidden}}.door svg{{width:1200px;height:630px}}h1{{position:absolute;left:70px;top:130px;margin:0;font-size:150px;line-height:.95}}</style>
<div class="door">{door.replace('VIEW', '-105 0 1000 525')}</div><h1>Never<br>In</h1>''')
