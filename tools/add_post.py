#!/usr/bin/env python3
"""Adds one blog post to the site.

  python3 tools/add_post.py draft.json          check it and add it
  python3 tools/add_post.py draft.json --check  check only
  python3 tools/add_post.py --list              titles already used
  python3 tools/add_post.py --next              post the first draft waiting in queue/ (the owner's own ideas)

queue/ holds finished drafts from the owner's ideas, posted one a day in file name order
(01-..., 02-...). A queued draft may hold our own videos and may reuse any animation.

draft.json:
{"slug": "short-english-slug", "cat": "n|p|l", "pic": "one name from the list below",
 "en": {"title": "", "lead": "", "body": "<h2>..</h2><p>..</p><ul><li>..</li></ul>"},
 "zh": {"title": "", "lead": "", "body": "same structure, Simplified Chinese"}}
cat: n = new to chiropractic, p = pain and conditions, l = living well.

Pictures. Every post opens with an animation that shows a joint moving on the
inside. The owner wants a different one each day: pick the one closest to the
topic, and write the post so it matches. Not one used in the last 6 posts.
  j-facet (lower back stiffness, facet joints, adjustment)   j-disc (disc, sciatica, sitting, lifting, decompression)
  j-neck (neck, headache, phone, pillow, desk)   j-shoulder (shoulder, swimming, badminton, sleeping on one side)
  j-elbow (tennis or golf elbow, carrying)       j-wrist (typing, phone thumb, gym)
  j-hip (hip, long sitting, walking, ageing)     j-knee (knee, stairs, running)
  j-ankle (ankle, sprains, footwear)             j-heel (heel pain, plantar fascia, standing all day)
"""
import sys, re, json, os, difflib, datetime, glob
from zoneinfo import ZoneInfo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'posts', 'index.json')
index = json.load(open(IDX, encoding='utf-8'))
js = open(os.path.join(ROOT, 'mcsite.js'), encoding='utf-8').read()
i = js.index('DATA=') + 5
DATA, _ = json.JSONDecoder().raw_decode(js[i:])
def fixed(page):
    m = re.search(r'concat\((\[\[.*?\]\])\)', DATA['pages'][page]['s'])
    return [t for _, t, _ in json.loads(m[1])]
old = {'en': fixed('Blog') + [p['en']['title'] for p in index], 'zh': fixed('Zh-Blog') + [p['zh']['title'] for p in index]}
if '--list' in sys.argv:
    print('\n'.join(old['en'])); sys.exit()
QD = sorted(glob.glob(os.path.join(ROOT, 'queue', '*.json')))
if '--next' in sys.argv:
    if not QD: print('QUEUE EMPTY'); sys.exit()
    SRC = QD[0]
else: SRC = sys.argv[1]
queued = os.path.dirname(os.path.abspath(SRC)) == os.path.join(ROOT, 'queue')
VID = re.compile(r'<video src="https://cdn\.jsdelivr\.net/gh/macquarie688/macquarie-site@[0-9a-f]{40}/a/[\w.-]+\.mp4" [^<>]*></video>')
d = json.load(open(SRC, encoding='utf-8'))
today = datetime.datetime.now(ZoneInfo('Asia/Singapore')).date().isoformat()
bad = []
def need(ok, msg):
    if not ok: bad.append(msg)
need(re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+){1,7}', d.get('slug', '')), 'slug: 2 to 8 lowercase words with hyphens')
need(d['slug'] not in DATA['zh'] and d['slug'] not in [p['slug'] for p in index], 'slug already used')
need(d.get('cat') in ('n', 'p', 'l'), 'cat must be n, p or l')
PICS = ('j-facet', 'j-disc', 'j-neck', 'j-shoulder', 'j-elbow', 'j-wrist', 'j-hip', 'j-knee', 'j-ankle', 'j-heel')
need(d.get('pic') in PICS, 'pic must be one of ' + ', '.join(PICS))
need(queued or d.get('pic') not in [p['pic'] for p in index[:6]], 'that animation was used in the last 6 posts, pick another')
need('--check' in sys.argv or not any(p['date'] == today for p in index), "today's post is already up")
BAN = {'en': r"\bguarantee|100%|\bcures?\b|\bcured\b|\bpermanent|\bmiracle|\bbest chiropract|#1|\bno\.? ?1\b|\brisk[- ]free\b|\bpainless\b|\u2014|\bpatient (?:told|said)\b|\bstudies (?:show|prove)\b",
       'zh': r'根治|治愈|保证|百分之百|100%|永久|奇迹|第一名|最好的脊椎|零风险|无风险'}
for l in ('en', 'zh'):
    x = d[l]; b = VID.sub('', x['body']) if queued else x['body']; txt = re.sub(r'<[^>]+>', ' ', b)
    need(x['title'].strip() and x['lead'].strip(), l + ': title and lead are required')
    tags = set(re.findall(r'<(/?[a-z0-9]+)', b))
    need(tags <= {'h2', '/h2', 'p', '/p', 'ul', '/ul', 'li', '/li', 'strong', '/strong'}, l + ': only h2, p, ul, li and strong, got ' + str(tags))
    need(not re.search(r'<\w+\s', b), l + ': tags take no attributes')
    for t in ('h2', 'p', 'ul', 'li', 'strong'):
        need(b.count('<%s>' % t) == b.count('</%s>' % t), l + ': unclosed ' + t)
    need(3 <= b.count('<h2>') <= 7, l + ': 3 to 7 headings')
    need('{{' not in b and '%%' not in b and '\u00a7' not in b, l + ': has a reserved character')
    m = re.search(BAN[l], ' '.join((x['title'], x['lead'], txt)), re.I)
    need(not m, l + ': do not use "%s"' % (m and m[0]))
    n = len(re.findall(r'\w+', txt)) if l == 'en' else len(re.findall(r'[\u4e00-\u9fff]', txt))
    need((220 <= n <= 600) if l == 'en' else (350 <= n <= 1100), l + ': length is %d' % n)
    x['mins'] = max(1, round(n / (200 if l == 'en' else 350)))
    for t in old[l]:
        need(difflib.SequenceMatcher(None, t.lower(), x['title'].lower()).ratio() < (.8 if l == 'en' else .85), l + ': title is too close to "%s"' % t)
need(re.search(r'A&E|995', d['en']['body']) or d['cat'] == 'l', 'en: say when to go to A&E')
need(re.search(r'急诊|995', d['zh']['body']) or d['cat'] == 'l', 'zh: say when to go to 急诊部')
need(d['en']['body'].count('<h2>') == d['zh']['body'].count('<h2>'), 'both languages need the same headings')
if bad:
    print('NOT ADDED'); print('\n'.join('- ' + b for b in bad)); sys.exit(1)
if '--check' in sys.argv:
    print('OK'); sys.exit()
d['date'] = today
json.dump(d, open(os.path.join(ROOT, 'posts', d['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
index.insert(0, {'slug': d['slug'], 'date': today, 'cat': d['cat'], 'pic': d['pic'], **{l: {k: d[l][k] for k in ('title', 'lead', 'mins')} for l in ('en', 'zh')}})
json.dump(index, open(IDX, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if queued: os.remove(SRC); print('TAKEN FROM QUEUE, %d left' % (len(QD) - 1))
print('ADDED https://www.macquariechiropractic.com/blog?a=' + d['slug'])
print('ADDED https://www.macquariechiropractic.com/zh/blog?a=' + d['slug'])
