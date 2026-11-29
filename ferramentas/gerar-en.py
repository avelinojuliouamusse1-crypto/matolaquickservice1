"""
Gera a versão inglesa do site (pasta en/) a partir das páginas em português.

Uso:   python gerar-en.py <pasta-do-site> <traducao-en.json>
Ex.:   python ferramentas/gerar-en.py site ferramentas/traducao-en.json

Como funciona: cada texto visível (e alt, aria-label, title, placeholder, meta description)
é procurado no dicionário traducao-en.json (português -> inglês). Textos que não
estão no dicionário ficam iguais e são listados no fim, para acrescentar ao JSON.
"""
import sys, os, re, json, html, glob
from urllib.parse import unquote, quote

site, dic_path = sys.argv[1], sys.argv[2]
D = json.load(open(dic_path, encoding='utf8'))
missing = set()

def tr(s):
    """Traduz um texto completo, mantendo os espaços à volta."""
    core = s.strip()
    if not core or not re.search('[A-Za-zÀ-ú]{2}', core): return s
    if core in D: return s.replace(core, D[core], 1)
    missing.add(core); return s

def tr_text(raw):
    u = html.unescape(raw)
    core = u.strip()
    if core in D:  # frase inteira (inclui as que têm &)
        return raw[:len(raw) - len(raw.lstrip())] + html.escape(D[core], quote=False) + raw[len(raw.rstrip()):]
    parts = re.split(r'(&[#\w]+;|&)', raw)
    return ''.join(p if (p.startswith('&')) else tr(p) for p in parts)

ATTR = re.compile(r'\b(alt|aria-label|title|placeholder|data-wa|label)="([^"]*)"')
META = re.compile(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]*)(")')
OPTV = re.compile(r'(<option value=")([^"]*)(")')

def translate(doc, page):
    # separar scripts/estilos (não traduzir)
    chunks = re.split(r'(<script[\s\S]*?</script>|<style[\s\S]*?</style>)', doc)
    out = []
    for c in chunks:
        if c.startswith('<script') or c.startswith('<style'): out.append(c); continue
        c = re.sub(r'>([^<]+)<', lambda m: '>' + tr_text(m.group(1)) + '<', c)
        c = ATTR.sub(lambda m: f'{m.group(1)}="{html.escape(tr(html.unescape(m.group(2))))}"', c)
        c = META.sub(lambda m: m.group(1) + html.escape(tr(html.unescape(m.group(2)))) + m.group(3), c)
        c = OPTV.sub(lambda m: m.group(1) + html.escape(tr(html.unescape(m.group(2)))) + m.group(3), c)
        c = re.sub(r'linha=([^"#&]+)', lambda m: 'linha=' + quote(tr(unquote(m.group(1).replace('+', ' ')))), c)
        out.append(c)
    doc = ''.join(out)
    # caminhos: en/ fica um nível abaixo
    doc = re.sub(r'(src|href|poster|content)="assets/', r'\1="../assets/', doc)
    doc = doc.replace('<html lang="pt">', '<html lang="en">')
    doc = doc.replace(f'<a href="{page}" aria-current="true" hreflang="pt">PT</a><a href="en/{page}" hreflang="en" lang="en">EN</a>',
                      f'<a href="../{page}" hreflang="pt" lang="pt">PT</a><a href="{page}" aria-current="true" hreflang="en">EN</a>')
    doc = doc.replace('aria-label="Language"', 'aria-label="Language"')
    return doc

os.makedirs(os.path.join(site, 'en'), exist_ok=True)
for f in sorted(glob.glob(os.path.join(site, '*.html'))):
    if os.path.basename(f) == '404.html': continue   # página de erro é bilingue
    page = os.path.basename(f)
    doc = translate(open(f, encoding='utf8').read(), page)
    open(os.path.join(site, 'en', page), 'w', encoding='utf8').write(doc)
    print('ok en/' + page)
if missing:
    print('\nSem tradução (%d) — acrescentar a traducao-en.json se necessário:' % len(missing))
    for m in sorted(missing): print('  ', m)
