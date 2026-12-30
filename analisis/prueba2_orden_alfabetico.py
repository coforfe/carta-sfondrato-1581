"""Prueba 2: ¿van por orden alfabético las palabras en código de la tabla de Génova?   Uso: python3 -I analisis/prueba2_orden_alfabetico.py .
La idea salió leyendo estas cartas (no está sellada). Por eso se mide solo con listas que no la usaron:
(a) los valores de Brice Dudout (key_frozen.json, K7 del 14-11-2026), sacados de descifrados de la época;
(b) las palabras que propuso por el sentido un segundo lector que no conocía la idea ni nuestros valores (transcripcion/lector_sentido_2.tsv);
(c) las hipótesis de Dudout para las cartas de Sfondrato de 1582, 218 y 219, propuestas por el sentido por dos lectores suyos (sfondrato1582/NOTES.md, 24-12-2026).
Series: A números solos; X números con cruz; S sílabas; L sílaba + l; M sílaba + m. Dentro de cada sílaba, orden de consonante y luego de vocal.
Medida: pares de la misma serie que siguen el alfabeto / pares totales. Control: 100000 repartos al azar de las palabras dentro de su serie.
Fuera de (a): letras sueltas, terminaciones (sim = mente), femeninos con cruz (pam+, yum+), números con cruz y vocal (8xe, 8xa, 6xo), 10x = diez (es el número), efulx (forma única) y «d.»."""
import random, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]).resolve(); SEED, N = 20420002, 100000
DUD = """145x V.Md|45x quantidad|123x trato|89x servicio|109x su alteza|1008x successos|39x puerto|94x socorro|73x roma|7x persona|133x verdad|108x su magestad|tem nueva|yim orden|vem navios|vil gente|pum municiones
zom para|cul ysla|com ysla|quat dicha|pam nuestro|pal franceses|bem ingleses|xal hermano|bam inglaterra|gil estados|gel estados|dol entonces|quam muy|gal esperança|hom marques|ja duque|som luego|quim nada|yum otro
sam necessidad|po despues|xil gente|61 armas|91 carta|69 bastimentos|59 armada|55 aqui|38 aca|95 castillo|52 antes|80 compañias""".replace("\n", "|").split("|")
CONS = ["", "b", "c", "d", "f", "g", "h", "j", "l", "m", "n", "p", "qu", "r", "s", "t", "v", "x", "y", "z"]
def plano(s):
    s = {"V.Md": "vuestra magestad"}.get(s, s).lower().replace("ç", "z")
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return s.replace("y", "i").replace("v", "u").replace("j", "i").replace(" ", "")
def clase(g):
    if re.fullmatch(r"\d+", g): return "A", (int(g),)
    if re.fullmatch(r"\d+x", g): return "X", (int(g[:-1]),)
    m = re.fullmatch(r"(qu(?=[aeiou])|[a-z])([aeiou])([lmt]?)", g.lower()); return {"l": "L", "m": "M"}.get(m[3], "S"), (CONS.index(m[1]), "aeiou".index(m[2]))
def series(pares):
    D = {}
    for g, w in pares: k, l = clase(g); D.setdefault(k, []).append((l, g, w))
    return {k: sorted(v) for k, v in sorted(D.items()) if len(v) > 1}
def cuenta(v): return sum(v[i] < v[j] for i in range(len(v)) for j in range(i + 1, len(v))), sum(v[i] != v[j] for i in range(len(v)) for j in range(i + 1, len(v)))
def prueba(nombre, pares, r):
    D = series(pares); P = [[plano(w) for _, _, w in v] for v in D.values()]; a, t = (sum(x) for x in zip(*map(cuenta, P))); peor = 0
    for _ in range(N):
        c = 0
        for v in P: w = v[:]; r.shuffle(w); c += cuenta(w)[0]
        peor += c >= a
    o = [f"{nombre}: {sum(map(len, P))} palabras; pares en orden alfabético: {a} de {t} ({a/t:.1%}); al azar se espera la mitad; p = {(peor + 1) / (N + 1):.6f}"]
    for k, v in D.items(): x, y = cuenta([plano(w) for _, _, w in v]); o.append(f"  {k} {x}/{y}: " + ", ".join(f"{g} {w}" for _, g, w in v))
    return o
DUD82 = "Ta duque|xol hijo|xul hombre|pel Francia|bul embaxador|41x qual|40x punto|sem negocio|cam intencion|118x tiempo|143x voluntad|hum mas|55 aqui".split("|")
r = random.Random(SEED)
B = [l.split("\t")[:2] for l in (R / "transcripcion/lector_sentido_2.tsv").read_text(encoding="utf-8").splitlines() if l and l[0] != "#"]
s = "\n".join(prueba("(a) valores de Dudout", [x.split(" ", 1) for x in DUD], r) + [""] + prueba("(b) segundo lector, solo por el sentido", B, r) + [""] + prueba("(c) hipótesis de Dudout para 1582", [x.split(" ", 1) for x in DUD82], r)) + "\n"
(R / "resultados/prueba2_orden_alfabetico.txt").write_text(s, encoding="utf-8"); print(s)
