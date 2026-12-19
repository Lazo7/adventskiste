#!/usr/bin/env python3
"""Battleplan-Theme (3.11): erzeugt theme.css aus dem Stil von index.html.

Teil 1 (automatisch): Jede Regel aus index.html, die Farben setzt, wird für
html[data-theme="battleplan"] mit Papierfarben neu geschrieben (Weiß -> Bleistiftgrau,
Nachtblau -> Papier, Gold -> Wachsmal-Gelb bzw. Orange). Teil 2 (theme_extra.css):
Formen, Schrift, Wachskorn, Startseite.

Nach jeder Änderung am Stil von index.html neu ausführen:
    python3 themes/battleplan/build_theme.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
P = 'html[data-theme="battleplan"]'
G = '#33343F'

src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
css = src[src.index('<style>') + 7:src.index('</style>')]
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)

# Farbe des Textes bleibt bei Elementen auf kräftigen Flächen (Rot, Grün, Fotos) erhalten
KEEP_COLOR = re.compile(r'\.go\b|\.danger\b|#vClose|\.phSlide(?!\.ghost)|\.prepSlide|\.psDone|\.psUndo|\.phsEnd|\.phsTx|#lsDone|\.gCap|\.gPlay|#shutBtn|\.chip\.st-umgesetzt|\.prepDone button\.done|\.lrow input\.sw')
# Ganz ausgenommen: Kamera, Fotos, Vollbild-Fotoansicht
SKIP = re.compile(r'video|#camOff|#gBig\b(?! \.pvPanel)|#shotFrame|#ghost|#shotPrev|\.gSeq img|#ar\b|#ar |#arCv|#fx|\.gPlay|#shutBtn')


def hexa(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return h.lower()


def alpha_of(h):
    return int(h[6:8], 16) if len(h) == 8 else 255


def map_color(prop, tok):
    h = hexa(tok)
    rgb, a = h[:6], alpha_of(h)
    A = '' if a == 255 else '%02x' % a
    is_bg = prop.startswith('background')
    if rgb == 'ffffff':
        if prop == 'color':
            return G + A
        if is_bg:
            return tok if a == 255 else G + '%02x' % max(10, int(a * .6))
        return G + A
    if rgb == '0b1c36':
        if prop == 'color':
            return G
        if is_bg:
            return '#FCF9F1' + ('' if a == 255 else '%02x' % max(a, 0xcc))
        return G + A
    if rgb == '1c3f6b':
        return '#F4EEDE' if is_bg else G
    if rgb == 'f6c343':
        if prop == 'color':
            return '#B8561C'
        if is_bg:
            return '#F7D774' + A
        return '#E8772E' + A
    if rgb == '05070c':
        return tok if a == 255 else G + '%02x' % min(a, 0x80)
    if rgb in ('e6e8ec', 'e9eef5'):
        return '#FCF9F1' if rgb == 'e9eef5' else '#F4EEDE'
    if rgb == '3b4a63':
        return '#5A5E68'
    if rgb == 'ff9a9a':
        return '#B3261E'
    if rgb == 'ffb3bc':
        return '#B3261E'
    if rgb == 'ffd866' or rgb == 'fff4c9':
        return tok
    return tok


COLOR_PROPS = ('color', 'background', 'background-color', 'border', 'border-color', 'border-top', 'box-shadow',
               'outline', 'accent-color', 'caret-color', 'fill', 'stroke')
HEX = re.compile(r'#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b')


def convert_decl(prop, val):
    if prop == 'color-scheme':
        return 'light' if 'dark' in val else None
    if prop not in COLOR_PROPS:
        return None
    nv = HEX.sub(lambda m: map_color(prop, m.group(0)), val)
    if prop == 'color' and val.strip() in ('var(--ink)',):
        nv = G
    if prop.startswith('background') and 'var(--gold)' in nv:
        nv = nv.replace('var(--gold)', '#F7D774')
    if prop == 'color' and nv.strip() == 'var(--gold)':
        nv = '#B8561C'
    if prop.startswith('background') and 'linear-gradient(#0B1C36' in val:
        nv = '#F4EEDE'
    return nv if nv != val else None


def walk(text):
    """Liefert (prelude, body) auf oberster Ebene."""
    i, n, out = 0, len(text), []
    while i < n:
        j = text.find('{', i)
        if j < 0:
            break
        pre = text[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if text[k] == '{':
                depth += 1
            elif text[k] == '}':
                depth -= 1
            k += 1
        out.append((pre, text[j + 1:k - 1]))
        i = k
    return out


def rules(text, media=None):
    res = []
    for pre, body in walk(text):
        if pre.startswith('@media'):
            res += rules(body, pre)
        elif pre.startswith('@'):
            continue
        else:
            res.append((media, pre, body))
    return res


def prefix(sel):
    parts = []
    for s in sel.split(','):
        s = s.strip()
        if not s:
            continue
        if s.startswith(':root'):
            parts.append(P + s[5:])
        elif s.startswith('html'):
            parts.append(P + s[4:])
        else:
            parts.append(P + ' ' + s)
    return ','.join(parts)


out, cur_media = [], None
for media, sel, body in rules(css):
    sels = [s.strip() for s in sel.split(',')]
    sels = [s for s in sels if not SKIP.search(s)]
    if not sels:
        continue
    decls = []
    for d in body.split(';'):
        if ':' not in d:
            continue
        prop, val = d.split(':', 1)
        prop, val = prop.strip(), val.strip().replace('!important', '').strip()
        if prop == 'color' and any(KEEP_COLOR.search(s) for s in sels):
            continue
        nv = convert_decl(prop, val)
        if nv is not None:
            decls.append(f'{prop}:{nv}!important')
    if not decls:
        continue
    rule = prefix(','.join(sels)) + '{' + ';'.join(decls) + '}'
    out.append((media, rule))

lines = ['/* 3.11 Battleplan-Theme – erzeugt von build_theme.py aus index.html. Nicht von Hand ändern; Ergänzungen in theme_extra.css. */',
         '/* Teil 1: Farben automatisch */']
for media, rule in out:
    lines.append(f'{media}{{{rule}}}' if media else rule)
lines.append('/* Teil 2: theme_extra.css */')
lines.append(open(os.path.join(HERE, 'theme_extra.css'), encoding='utf-8').read())
open(os.path.join(HERE, 'theme.css'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(len(out), 'Regeln')
