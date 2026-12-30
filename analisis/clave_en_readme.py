"""Escribe en los dos README la lista de palabras en código que salen en estas cartas, desde tabla_v2.py, entre las marcas <!-- codigos -->.
Uso: python3 -I analisis/clave_en_readme.py ."""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); sys.dont_write_bytecode = True
import tabla_v2 as T
CONS = ["", "b", "c", "d", "f", "g", "h", "j", "l", "m", "n", "p", "qu", "r", "s", "t", "v", "x", "y", "z"]
vistos = {}
for f in ("copia_carta1_v2.txt", "copia_respuesta_p2_v1.txt", "respuesta_consenso_v1.txt"):
    for l in (R / "transcripcion" / f).read_text(encoding="utf-8").splitlines():
        if not re.match(r"\d\.\d\d ", l): continue
        for g in re.sub(r"\{.*?\}", "", l[5:]).split():
            m = re.fullmatch(r"(\d+x|[A-Za-z]{2,}|\d+)([+]?)([.]?)([_v]?)([.]?)", g.rstrip("?"))
            if m and T.IGUAL.get(m[1], m[1]) in T.CODIGO: vistos[T.IGUAL.get(m[1], m[1])] = vistos.get(T.IGUAL.get(m[1], m[1]), 0) + 1
def lugar(g):
    m = re.fullmatch(r"(qu(?=[aeiou])|[a-z]?)([aeiou])([lm]?)", g.lower())
    return (CONS.index(m[1]), "aeiou".index(m[2])) if m else (99, 0)
def serie(g):
    if re.fullmatch(r"\d+", g): return "A"
    if g.endswith("x"): return "X"
    return {"l": "L", "m": "M"}.get(g[-1], "S")
MARCA = {"D": "", "H": "\u00a0°", "S": "\u00a0·", "P": "\u00a0?", "N": ""}  # espacio que no se parte
def celda(g):
    v, k = T.CODIGO[g]; n = g[:-1] if g.endswith("x") else g
    if n == "zim": return None
    return f"{n} **{'sin leer' if k == 'N' and ES else 'not read' if k == 'N' else v}**{MARCA[k]}"
for f, ES in (("README.es.md", True), ("README.md", False)):
    N = {"A": ("Números solos", "Plain numbers"), "X": ("Números con cruz encima", "Numbers with a cross above"), "S": ("Sílabas", "Syllables"), "L": ("Sílaba + l", "Syllable + l"), "M": ("Sílaba + m", "Syllable + m")}
    o = ["| Serie | Palabras, en el orden de la tabla |" if ES else "| Series | Words, in the order of the table |", "|:---:|:---|"]
    for k in "AXSLM":
        gs = sorted((g for g in vistos if serie(g) == k and g != "a"), key=lambda g: int(re.match(r"\d+", g)[0]) if k in "AX" else lugar(g))
        o.append(f"| {N[k][0 if ES else 1]} | " + ", ".join(c for c in map(celda, gs) if c) + " |")
    p = R / f; s = p.read_text(encoding="utf-8")
    s = re.sub(r"(<!-- codigos -->\n).*?(<!-- /codigos -->)", lambda m: m[1] + "\n".join(o) + "\n" + m[2], s, flags=re.S); p.write_text(s, encoding="utf-8"); print("\n".join(o))
