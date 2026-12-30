"""Dibujo esquemático de cinco signos de la carta, en español y en inglés.  Uso: python3 -I analisis/figura_signos.py ."""
import sys
from pathlib import Path
R = Path(sys.argv[1]).resolve() / "docs/img"
A, N, K = "#1f3a5f", "#b3541e", "#111"
S = [("11", "+", "", "ga", ("11 = g", "cruz = a"), ("11 = g", "cross = a")),
     ("24", ".", "^", "ten", ("24 = t · punto = e", "ángulo encima = n"), ("24 = t · dot = e", "angle above = n")),
     ("41", "", "x", "qual", ("número con cruz", "= palabra entera"), ("number with a cross", "= a whole word")),
     ("ril", "", "", "gente", ("sílaba + l", "= palabra entera"), ("syllable + l", "= a whole word")),
     ("4", "", "2", "—", ("un 2 pequeño encima", "= signo anulado"), ("a small 2 above", "= sign cancelled"))]
def dibuja(k, f):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260" width="900" height="260" font-family="Georgia, \'Times New Roman\', serif" role="img" aria-label="11+ ga, 24.^ ten, 41x qual, ril gente, 4 (2) -">',
         '<rect width="900" height="260" rx="10" fill="#fbf7ee"/>', '<g text-anchor="middle">']
    for i, (b, m, e, v, es, en) in enumerate(S):
        x = 95 + i * 178; t = es if k == 0 else en; w = 14 * len(b)
        o.append(f'<text x="{x}" y="112" font-size="54" fill="{A}">{b}</text>')
        c = f'stroke="{N}" stroke-width="4" stroke-linecap="round" fill="none"'
        if m == "+": o.append(f'<path d="M{x+w+2} 98 h22 M{x+w+13} 87 v22" {c}/>')
        if m == ".": o.append(f'<circle cx="{x+w+8}" cy="107" r="4.5" fill="{N}"/>')
        if e == "^": o.append(f'<path d="M{x-10} 60 L{x} 46 L{x+10} 60" {c}/>')
        if e == "x": o.append(f'<path d="M{x-26} 56 h52 M{x} 44 v24" {c}/>')
        if e == "2": o.append(f'<text x="{x}" y="62" font-size="26" fill="{N}">2</text>')
        o += [f'<text x="{x}" y="160" font-size="16" fill="{A}">{t[0]}</text>', f'<text x="{x}" y="182" font-size="16" fill="{N}">{t[1]}</text>', f'<text x="{x}" y="230" font-size="32" fill="{K}">{v}</text>']
    (R / f).write_text("\n".join(o + ["</g></svg>"]) + "\n", encoding="utf-8")
dibuja(0, "signos.svg"); dibuja(1, "signs.svg")
