"""Lo que leen Google y las redes: direcciones canónicas, idiomas, imagen al compartir,
datos del negocio, sitemap.xml y robots.txt. Se ejecuta solo al final de build.py.

AL CAMBIAR DE DOMINIO: cambia solo SITE_URL (p. ej. 'https://www.puntohispano.ch') y ejecuta build.py.
"""
from pathlib import Path
import html, json, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from legal import COMPANY as CO, PAGES as LEGAL_PAGES, SOCIAL

SITE_URL = 'https://techantoni380-create.github.io/Punto-Hispano-Web'

DIST = Path(__file__).resolve().parent.parent / 'dist'
LANGS = ['es', 'de', 'fr', 'it', 'pt', 'en']
LOCALES = {'es': 'es_ES', 'de': 'de_CH', 'fr': 'fr_CH', 'it': 'it_CH', 'pt': 'pt_PT', 'en': 'en_GB'}
# Los textos legales solo existen en español y alemán.
LEGAL = {f'{slug}.html' for slug, _, _ in LEGAL_PAGES}
# Plantilla del detalle de una vivienda: no es una página por sí misma.
NOINDEX = {'vivienda.html'}
# Horario del negocio, igual que en el pie y en contacto.
OPENS, CLOSES = '08:00', '18:00'
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']


def url(lang, file):
    return SITE_URL + ('/' if lang == 'es' else f'/{lang}/') + ('' if file == 'index.html' else file)


def page_langs(file):
    return ['es', 'de'] if file in LEGAL else LANGS


def business(lang, description):
    postcode, town = CO['city'].split(',')[0].split(' ', 1)
    data = {
        '@context': 'https://schema.org', '@type': 'LocalBusiness', '@id': SITE_URL + '/#negocio',
        'name': 'Punto Hispano', 'legalName': CO['holding'], 'description': description,
        'url': url(lang, 'index.html'), 'logo': f'{SITE_URL}/assets/img/logo.png',
        'image': f'{SITE_URL}/assets/img/compartir-{lang}.jpg',
        'telephone': CO['phone'], 'email': CO['email'],
        'address': {'@type': 'PostalAddress', 'streetAddress': CO['street'], 'postalCode': postcode,
                    'addressLocality': town, 'addressRegion': 'ZH', 'addressCountry': 'CH'},
        'hasMap': 'https://www.google.com/maps/search/?api=1&query=Thurgauerstrasse+117,+8152+Opfikon',
        'openingHoursSpecification': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': DAYS, 'opens': OPENS, 'closes': CLOSES},
    }
    if any(u for _, u in SOCIAL):
        data['sameAs'] = [u for _, u in SOCIAL if u]
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + '</script>'


def head(lang, file, src):
    langs = page_langs(file)
    here = url(lang if lang in langs else 'es', file)
    out = '<meta name="robots" content="noindex">' if file in NOINDEX else f'<link rel="canonical" href="{here}">'
    if file not in NOINDEX and lang in langs:
        out += ''.join(f'<link rel="alternate" hreflang="{l}" href="{url(l, file)}">' for l in langs)
        out += f'<link rel="alternate" hreflang="x-default" href="{url("es", file)}">'
    out += (f'<meta property="og:site_name" content="Punto Hispano"><meta property="og:locale" content="{LOCALES[lang]}">'
            f'<meta property="og:url" content="{here}"><meta property="og:image" content="{SITE_URL}/assets/img/compartir-{lang}.jpg">'
            '<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta property="og:image:alt" content="Punto Hispano"><meta name="twitter:card" content="summary_large_image">')
    if file in ('index.html', 'contacto.html'):
        out += business(lang, html.unescape(re.search(r'<meta name="description" content="([^"]*)"', src).group(1)))
    return out


def main():
    files = sorted(f.name for f in DIST.glob('*.html'))
    for lang in LANGS:
        for file in files:
            path = DIST / file if lang == 'es' else DIST / lang / file
            src = path.read_text(encoding='utf8')
            path.write_text(src.replace('<link rel="icon"', head(lang, file, src) + '<link rel="icon"', 1), encoding='utf8')
    rows = []
    for file in files:
        if file in NOINDEX:
            continue
        langs = page_langs(file)
        alt = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l, file)}"/>' for l in langs)
        rows += [f'<url><loc>{url(l, file)}</loc>{alt}</url>' for l in langs]
    (DIST / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                      + '\n'.join(rows) + '\n</urlset>\n', encoding='utf8')
    (DIST / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n', encoding='utf8')
    print(f'sitemap.xml: {len(rows)} direcciones')


if __name__ == '__main__':
    main()
