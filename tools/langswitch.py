"""Selector de idioma (desplegable con banderas en SVG, se ven también en Windows)."""
FLAGS = {
 'es': '<path fill="#AA151B" d="M0 0h30v20H0z"/><path fill="#F1BF00" d="M0 5h30v10H0z"/>',
 'de': '<path d="M0 0h30v7H0z"/><path fill="#DD0000" d="M0 7h30v6H0z"/><path fill="#FFCE00" d="M0 13h30v7H0z"/>',
 'fr': '<path fill="#ED2939" d="M0 0h30v20H0z"/><path fill="#fff" d="M0 0h20v20H0z"/><path fill="#002395" d="M0 0h10v20H0z"/>',
 'it': '<path fill="#CE2B37" d="M0 0h30v20H0z"/><path fill="#fff" d="M0 0h20v20H0z"/><path fill="#009246" d="M0 0h10v20H0z"/>',
 'pt': '<path fill="#DA291C" d="M0 0h30v20H0z"/><path fill="#046A38" d="M0 0h12v20H0z"/><circle cx="12" cy="10" r="4.2" fill="#FFE900"/><circle cx="12" cy="10" r="2.6" fill="#DA291C"/><path fill="#fff" d="M10.9 8.6h2.2v2.4c0 .8-2.2.8-2.2 0z"/>',
 'en': '<path fill="#012169" d="M0 0h30v20H0z"/><path stroke="#fff" stroke-width="4" d="M0 0l30 20M30 0L0 20"/><path stroke="#C8102E" stroke-width="1.5" d="M0 0l30 20M30 0L0 20"/><path stroke="#fff" stroke-width="6" d="M15 0v20M0 10h30"/><path stroke="#C8102E" stroke-width="3.5" d="M15 0v20M0 10h30"/>',
}
LANGS = [('es', 'Español'), ('de', 'Deutsch'), ('fr', 'Français'), ('it', 'Italiano'), ('pt', 'Português'), ('en', 'English')]
CHEVRON = '<svg class="lang-chevron" viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
CHECK = '<svg class="lang-check" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>'
LABEL = {'es': 'Idioma', 'de': 'Sprache', 'fr': 'Langue', 'it': 'Lingua', 'pt': 'Idioma', 'en': 'Language'}


def flag(code):
    return f'<svg class="flag" viewBox="0 0 30 20" width="22" height="15" aria-hidden="true">{FLAGS[code]}</svg>'


def langswitch(file, current='es'):
    """file: nombre de la página (p. ej. 'movilidad.html'); current: idioma de la página."""
    links = []
    for code, name in LANGS:
        if current == 'es':
            href = file if code == 'es' else f'{code}/{file}'
        else:
            href = f'../{file}' if code == 'es' else (file if code == current else f'../{code}/{file}')
        cur = ' aria-current="true"' if code == current else ''
        links.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{cur}>{flag(code)}<span>{name}</span>{CHECK if cur else ""}</a>')
    return (f'<div class="lang-switch"><details><summary aria-label="{LABEL[current]}: {dict(LANGS)[current]}">'
            f'{flag(current)}<span>{current.upper()}</span>{CHEVRON}</summary>'
            f'<div class="lang-menu">{"".join(links)}</div></details></div>')
