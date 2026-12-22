"""Genera las versiones en alemán, francés, italiano, portugués e inglés de la web.

Lee las páginas en español de dist/ y escribe dist/de/, dist/fr/, dist/it/, dist/pt/ y dist/en/
usando los diccionarios de tools/i18n/<idioma>.json (texto en español -> traducción).

Uso (se ejecuta solo al final de build.py):
    python3 tools/i18n.py

Para corregir una traducción, edita el JSON del idioma y vuelve a ejecutar build.py.
Los textos que no estén en el diccionario se quedan en español y se listan al final.
"""
from pathlib import Path
import html, json, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from langswitch import langswitch
from legal_de import PAGES as LEGAL_DE

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
LANGS = ['de', 'fr', 'it', 'pt', 'en']
# Textos legales con traducción propia: idioma -> {archivo: texto}. El resto se publica en español.
LEGAL = {'de': LEGAL_DE}
# Textos que no se traducen (nombres propios, códigos, etc.).
KEEP = {'Punto Hispano', 'SEM', 'BAG', 'Priminfo', 'Kanton Zürich', 'Kanton Zürich: Quellensteuer', 'Kanton Zürich: Steuererklärung', '8152 Opfikon, Zürich', 'Thurgauerstrasse 117', 'Thurgauerstrasse 117, 1.ª planta, oficina 181', 'Yonathan Alvarado · Full Stack Developer', 'Punto Hispano Holding GmbH', 'Punto Hispano Gestoria GmbH', 'Punto Hispano Immobilien GmbH', 'Punto Hispano Seguros y Pensiones GmbH', 'CHE-340.218.268', 'CHE-374.730.280', 'CHE-240.749.559', 'CHE-241.821.751', 'WhatsApp +41 77 231 72 88', 'ES', 'DE', 'FR', 'IT', 'PUNTO', 'HISPANO', 'PH', '×', 'Opfikon', 'Digital', 'A2', 'B1',
        'Español', 'Deutsch', 'Français', 'Italiano', 'Português', 'English', '@@LANGSWITCH@@', 'WhatsApp +41 77 231 72 88', 'Pack Express', 'CRM', 'WhatsApp',
        'info@puntohispano.ch', '© 2027 Punto Hispano', 'Opfikon, Suiza', 'Santiago', 'Castillo', 'Iker', 'Mar', 'Silvia', 'Anabel', 'Aleu', 'Maria', 'Yonathan', 'A', 'M', 'Y', '+12',
        'CHF', 'Dietikon', 'Dübendorf', 'Kloten', 'Oerlikon', 'Schlieren', 'Wallisellen', 'Winterthur', 'Zúrich'}
TEXT_ATTRS = ('alt', 'placeholder', 'aria-label', 'title')


def load(lang):
    d = json.loads((ROOT / 'tools' / 'i18n' / f'{lang}.json').read_text(encoding='utf8'))
    for k, v in list(d.items()):
        if '<br>' in k:
            d[k.replace('<br>', ' ')] = v.replace('<br>', ' ')
    return d


def norm(s):
    return ' '.join(html.unescape(s).split())


def translate_tag(tag, d, lang, missing):
    if tag.startswith('<html'):
        tag = tag.replace('lang="es"', f'lang="{lang}"')
    # Rutas de recursos: un nivel más arriba.
    tag = re.sub(r'\b(src|href)="((?:css|js|assets)/[^"]*)"', r'\1="../\2"', tag)
    is_meta = tag.startswith('<meta')
    def attr(m):
        name, val = m.group(1), m.group(2)
        if name == 'content' and not (is_meta and re.search(r'(name="description"|property="og:(title|description)")', tag)):
            return m.group(0)
        key = norm(val)
        if not re.search('[A-Za-zÁ-ú]', key) or (key in KEEP and key not in d):
            return m.group(0)
        if key in d:
            return f'{name}="{html.escape(d[key], quote=True)}"'
        missing.add(key)
        return m.group(0)
    tag = re.sub(r'\b(alt|placeholder|aria-label|title|content)="([^"]*)"', attr, tag)
    if tag.startswith('<input') and 'type="hidden"' in tag:
        tag = re.sub(r'\bvalue="([^"]*)"', lambda m: f'value="{html.escape(d.get(m.group(1), m.group(1)), quote=True)}"', tag)
    return tag


def legal_text(src, file, lang):
    text = LEGAL.get(lang, {}).get(file)
    if text is None:
        return src
    src = re.sub(r'<p class="legal-lang">.*?</p>', '', src, count=1, flags=re.S)
    return re.sub(r'(<!--i18n:off-->).*?(<!--i18n:on-->)', lambda m: m.group(1) + text + m.group(2), src, count=1, flags=re.S)


def translate_page(src, d, lang, missing, file):
    src = re.sub(r'<div class="lang-switch">.*?</details></div>', '@@LANGSWITCH@@', src, count=1, flags=re.S)
    parts = re.split(r'(<[^>]*>)', src)
    out, skip, off = [], False, False
    for p in parts:
        if p == '<!--i18n:off-->':
            off = True; out.append(p); continue
        if p == '<!--i18n:on-->':
            off = False; out.append(p); continue
        if off and not p.startswith('<'):
            out.append(p); continue
        if p.startswith('<'):
            low = p.lower()
            if low.startswith('<script') or low.startswith('<style'):
                skip = True
            elif low.startswith('</script') or low.startswith('</style'):
                skip = False
            out.append(translate_tag(p, d, lang, missing))
            continue
        key = norm(p)
        if skip or not key or not re.search('[A-Za-zÁ-ú]', key) or (key in KEEP and key not in d) or re.fullmatch(r'[\w.+-]+@[\w.-]+', key):
            out.append(p)
            continue
        if key in d:
            lead = p[:len(p) - len(p.lstrip())]
            trail = p[len(p.rstrip()):]
            out.append(lead + html.escape(d[key], quote=False) + trail)
        else:
            missing.add(key)
            out.append(p)
    page = ''.join(out)
    page = re.sub(r'<script src="\.\./js/app\.js(\?v=\w+)?" defer></script>',
                  lambda m: f'<script src="../js/i18n.{lang}.js{m.group(1) or ""}" defer></script>{m.group(0)}', page, count=1)
    return page.replace('@@LANGSWITCH@@', langswitch(file, lang), 1)


def js_file(d, lang):
    return (f"/* Traducciones ({lang}) generadas por tools/i18n.py. No editar a mano: edita tools/i18n/{lang}.json. */\n"
            "window.PH_ROOT='../';\n"
            f"window.PH_I18N={json.dumps(d, ensure_ascii=False, separators=(',', ':'))};\n"
            "(()=>{const t=s=>window.PH_I18N[s]||s;"
            "(window.PH_HOUSES||[]).forEach(h=>{h.title=t(h.title);h.city=t(h.city);h.type=t(h.type);h.description=t(h.description);h.features=h.features.map(t);});"
            "(window.PH_SEARCH||[]).forEach(r=>{r[0]=t(r[0]);r[1]=t(r[1]);});})();\n")


def main():
    pages = sorted(DIST.glob('*.html'))
    for lang in LANGS:
        d = load(lang)
        missing = set()
        out_dir = DIST / lang
        out_dir.mkdir(exist_ok=True)
        for f in pages:
            (out_dir / f.name).write_text(translate_page(legal_text(f.read_text(encoding='utf8'), f.name, lang), d, lang, missing, f.name), encoding='utf8')
        (DIST / 'js' / f'i18n.{lang}.js').write_text(js_file(d, lang), encoding='utf8')
        print(f'{lang}: {len(pages)} páginas', '' if not missing else f'· {len(missing)} textos sin traducir: ' + ' | '.join(sorted(missing)[:30]))


if __name__ == '__main__':
    main()
