#!/usr/bin/env python3
"""Remove every concrete PRO price from the site; stores show the local price."""
from pathlib import Path
import html, json, re
ROOT = Path(__file__).resolve().parent.parent
PRICE = re.compile(r'\$\s?\d')
# A boundary is the end of a sentence, a clause or a tag; a dot inside "$1.99" is not one.
LEFT = re.compile(r'(?:[.!?](?=\s)|[。；;:：]\s*(?=\S)|>|"|^)', re.S)
RIGHT = re.compile(r'\((?:USD|US\$)\)[.。]?|（米ドル）。?|（USD）。?|[.!?](?=\s|<|"|$)|[。；;](?!\d)|(?=<)|(?="|$)')

def strip(text, lang):
    while True:
        m = PRICE.search(text)
        if not m:
            break
        start = 0
        for b in LEFT.finditer(text, 0, m.start()):
            start = b.end()
        if lang == 'th':
            for store in ('ใน Google Play', 'ใน App Store'):
                i = text.rfind(store, start, m.start())
                if i != -1:
                    start = i
                    break
        r = RIGHT.search(text, m.end())
        end = r.end() if r else len(text)
        while True:
            more = PRICE.search(text, end)
            if not more or text[end:more.start()].strip(' ,') not in ('', '/', '·'):
                break
            r = RIGHT.search(text, more.end())
            end = r.end() if r else len(text)
        text = text[:start].rstrip(' ') + (' ' if text[end:].strip() and start and text[start - 1] not in '>"' and not text[:start].endswith(('。', '：')) else '') + text[end:].lstrip(' ')
    text = re.sub(r'[;；]\s*(?=<|$)', '', text)
    return re.sub(r'  +', ' ', text).strip(' ') if text.strip() else text

def ld(source, lang):
    for m in list(re.finditer(r'"text"\s*:\s*("(?:[^"\\]|\\.)*")', source))[::-1]:
        old = json.loads(m[1])
        if PRICE.search(old):
            source = source[:m.start(1)] + json.dumps(strip(old, lang), ensure_ascii=False) + source[m.end(1):]
    for om in list(re.finditer(r'"offers"\s*:\s*', source))[::-1]:
        offers, length = json.JSONDecoder().raw_decode(source[om.end():])
        if isinstance(offers, list):
            free = [o for o in offers if str(o.get('price')) == '0']
            if len(free) != len(offers):
                body = '[\n' + ',\n'.join('    ' + json.dumps(o, ensure_ascii=False) for o in free) + '\n   ]'
                source = source[:om.end()] + body + source[om.end() + length:]
    return source

changed = 0
for p in sorted(ROOT.rglob('*.html')):
    if any(part.startswith(('_', '.')) for part in p.relative_to(ROOT).parts):
        continue
    s = p.read_text()
    m = re.search(r'<html[^>]*lang="([^"]+)"', s)
    lang = m[1].lower() if m else 'en'
    new = re.sub(r'<dl class="prices">.*?</dl>', '', s, flags=re.S)
    parts = re.split(r'(<script type="application/ld\+json">.*?</script>)', new, flags=re.S)
    for i, part in enumerate(parts):
        if i % 2:
            parts[i] = ld(part, lang)
            json.loads(re.sub(r'^<script[^>]*>|</script>$', '', parts[i]))
        else:
            parts[i] = re.sub(r'>([^<>]*\$\s?\d[^<>]*)<', lambda t: '>' + html.escape(strip(html.unescape(t[1]), lang), quote=False) + '<', part)
    new = ''.join(parts)
    if new != s:
        p.write_text(new)
        changed += 1
print('pages changed:', changed)
