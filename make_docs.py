#!/usr/bin/env python3
"""Build the README / HOWTO / CHANGES pages in English, French and Arabic.

    python make_docs.py

Sources: README.md, README-fr.md, README-ar.md (same for HOWTO and CHANGES).
Output:  README.html, README-fr.html, README-ar.html, ...
Style:   docs.css (shared by every page).
Needs the `markdown` package (pip install markdown).
"""
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
DOCS = ['README', 'HOWTO', 'CHANGES']
LANGS = ['en', 'fr', 'ar']
LANG_NAMES = {'en': 'EN', 'fr': 'FR', 'ar': 'عربي'}

TITLES = {
    'en': {'README': 'README', 'HOWTO': 'HOWTO Guide', 'CHANGES': 'Changes'},
    'fr': {'README': 'Présentation', 'HOWTO': 'Guide pratique', 'CHANGES': 'Nouveautés'},
    'ar': {'README': 'تعريف', 'HOWTO': 'دليل الاستعمال', 'CHANGES': 'الجديد'},
}
UI = {
    'en': {'back': '← Back to App', 'app': 'App'},
    'fr': {'back': '← Retour à l’appli', 'app': 'Appli'},
    'ar': {'back': '→ العودة إلى التطبيق', 'app': 'التطبيق'},
}


def page_name(doc, lang):
    return f'{doc}.html' if lang == 'en' else f'{doc}-{lang}.html'


def src_name(doc, lang):
    return f'{doc}.md' if lang == 'en' else f'{doc}-{lang}.md'


def app_link(lang):
    return 'index.html' if lang == 'en' else f'index.html?lang={lang}'


def build(doc, lang):
    md = (HERE / src_name(doc, lang)).read_text(encoding='utf-8')
    body = markdown.markdown(md, extensions=['tables', 'fenced_code', 'toc', 'attr_list'])
    titles, ui = TITLES[lang], UI[lang]
    direction = 'rtl' if lang == 'ar' else 'ltr'
    bar = ''.join(
        f'<span>{LANG_NAMES[l]}</span>' if l == lang
        else f'<a href="{page_name(doc, l)}" hreflang="{l}">{LANG_NAMES[l]}</a>'
        for l in LANGS)
    footer_links = ' · '.join(
        [f'<a href="{app_link(lang)}">{ui["app"]}</a>']
        + [f'<a href="{page_name(d, lang)}">{titles[d]}</a>' for d in DOCS])
    html = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titles[doc]} — Morse Kids Lab</title>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Righteous&family=Tajawal:wght@400;500;700&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="docs.css">
</head>
<body>
<div class="doc">
  <div class="bismillah">✦ بِسْمِ ٱللَّٰهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ ✦</div>
  <nav class="lang-bar" aria-label="Language">{bar}</nav>
  <a href="{app_link(lang)}" class="back-link">{ui['back']}</a>
  {body}
  <div class="footer">
    Morse Kids Lab v1.2 — Workshop DIY<br>
    {footer_links}
  </div>
</div>
</body>
</html>
"""
    (HERE / page_name(doc, lang)).write_text(html, encoding='utf-8', newline='\n')
    print('wrote', page_name(doc, lang))


if __name__ == '__main__':
    for d in DOCS:
        for l in LANGS:
            if (HERE / src_name(d, l)).exists():
                build(d, l)
