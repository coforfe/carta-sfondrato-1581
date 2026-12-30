"""Prueba 1 (Sfondrato y Padilla, 1581): ¿la tabla v1, hecha con la primera carta, da castellano en la respuesta (imagen 3), copiada a ciegas?

Uso:  python3 -I analisis/prueba1_respuesta.py . calibrar | comprobar <lector>     (lee transcripcion/respuesta_lector_<lector>.txt)

Reserva: la imagen 3 entera. No se ha leído ni copiado antes de sellar la predicción.
Medida: castellano por letra (logaritmo medio de cada letra según las tres anteriores; modelo de letras del Quijote, 1.ª parte).
Las palabras en código, los números, lo que está en claro y los signos sin valor cortan el texto y no puntúan: solo cuentan las sílabas.
Controles negativos, 1000 de cada: C = consonantes barajadas entre las bases; V = vocales barajadas entre las marcas y entre los signos de vocal.
Control positivo: 1000 veces, trozos del Quijote (2.ª parte) con las longitudes de los trozos y un 5 % de letras cambiadas.
Calibración: lo mismo con la primera carta (que sí se usó para la tabla), para saber si la medida distingue.
"""
import json, math, random, re, sys, unicodedata
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve(); FASE = sys.argv[2]
sys.path.insert(0, str(ROOT / "analisis")); sys.dont_write_bytecode = True
import tabla_v1 as T
SEED, N, RES, PRE = 20420001, 1000, ROOT / "resultados", "prueba1_respuesta"
ABC = "abcdefghilmnñopqrstuxz"


def plano(s):
    s = unicodedata.normalize("NFD", s.replace("ç", "z")).replace("n\u0303", "ñ").replace("N\u0303", "ñ")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = s.replace("v", "u").replace("y", "i").replace("j", "i").replace("k", "c").replace("w", "u")
    return "".join(c for c in s if c in ABC)


TXT = (ROOT / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
i0, i1 = TXT.find("En un lugar de la Mancha"), TXT.rfind("Segunda parte del ingenioso caballero"); assert 0 < i0 < i1
MOD, OTRA = plano(TXT[i0:i1]), plano(TXT[i1:i1 + 900000])
N4, N3 = Counter(MOD[i:i + 4] for i in range(len(MOD) - 3)), Counter(MOD[i:i + 3] for i in range(len(MOD) - 2))
N2, N1 = Counter(MOD[i:i + 2] for i in range(len(MOD) - 1)), Counter(MOD)


@lru_cache(None)
def lp(c, x):
    p = (N1[x] + 1) / (len(MOD) + len(ABC))
    if c: p = (N2[c[-1:] + x] + 20 * p) / (N1[c[-1:]] + 20)
    if len(c) > 1: p = (N3[c[-2:] + x] + 20 * p) / (N2[c[-2:]] + 20)
    if len(c) > 2: p = (N4[c[-3:] + x] + 20 * p) / (N3[c[-3:]] + 20)
    return math.log(p)


def nota(tr):
    s = [lp(t[max(0, i - 3):i], x) for t in tr for i, x in enumerate(t)]
    return sum(s) / max(1, len(s))


def signos(f):
    """Lista de renglones; cada uno, lista de signos (None donde el texto se corta)."""
    o = []
    for l in f.read_text(encoding="utf-8").splitlines():
        if not re.match(r"\d\.\d\d ", l): continue
        gs = [g.rstrip("?") for g in re.sub(r"\{.*?\}", "|", l[5:]).split()]
        o += [None if g in T.NUEVO["codigo"] and g != "y" or "~" in g or T.silaba(g, T.NUEVO) is None else g for g in gs]   # sin corte al final del renglón: las palabras siguen
    return o


def leer(gs, t):
    o, cur = [], ""
    for g in gs:
        v = "y" if g == "y" else T.silaba(g, t) if g else None
        if v is None: o.append(cur); cur = ""
        else: cur += v
    return [plano(x) for x in o + [cur] if plano(x)]


def barajar(d, ks, r):
    v = [d[k] for k in ks]; r.shuffle(v); return {**d, **dict(zip(ks, v))}


def controles(gs, r):
    b = T.NUEVO; C, V = [], []
    for _ in range(N): C.append(nota(leer(gs, {**b, "cons": barajar(b["cons"], sorted(b["cons"]), r)})))
    for _ in range(N):
        V.append(nota(leer(gs, {**b, "marca": barajar(b["marca"], sorted(b["marca"]), r), "voc": barajar(b["voc"], sorted(b["voc"]), r)})))
    return sorted(C), sorted(V)


def positivo(gs, r):
    largos, o = [len(t) for t in leer(gs, T.NUEVO)], []
    for _ in range(N):
        tr = []
        for n in largos:
            a = r.randrange(len(OTRA) - n); tr.append("".join(r.choice(ABC) if r.random() < .05 else c for c in OTRA[a:a + n]))
        o.append(nota(tr))
    return sorted(o)


def resumen(gs, r):
    x, (C, V), P = nota(leer(gs, T.NUEVO)), controles(gs, r), positivo(gs, r); m = lambda v: sum(v) / len(v)
    return dict(signos=len(gs), silabas_que_puntuan=sum(g is not None for g in gs), nota=round(x, 3), C=dict(media=round(m(C), 3), maximo=round(C[-1], 3)), V=dict(media=round(m(V), 3), maximo=round(V[-1], 3)),
                positivo=dict(p05=round(P[N // 20], 3), media=round(m(P), 3)), umbral=round(max(C[-1], V[-1], (m(C) + m(P)) / 2), 3), nota_tabla_ajena_sin_cambios=round(nota(leer(gs, T.AJENA)), 3))


r = random.Random(SEED)
if FASE == "calibrar":
    c1 = signos(ROOT / "transcripcion/copia_carta1_v1.txt")
    info = dict(prueba=1, semilla=SEED, reserva="imagen 3 entera, copiada por dos lectores (A y B) que no ven la tabla ni la otra copia",
                calibracion_primera_carta=resumen(c1, r), calibracion_primeros_renglones=resumen(c1[:450], r),
                prediccion="En las dos copias ciegas, por separado, la nota de la tabla v1 supera el umbral: la mejor de 1000 tablas con las consonantes barajadas, la mejor de 1000 con las vocales barajadas y el punto medio entre los controles C y positivo.",
                la_refuta="Que en una de las dos copias la nota sea igual o menor que su umbral.")
    (RES / f"{PRE}_prediccion.json").write_text(json.dumps(info, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (RES / f"{PRE}_al_registrar.py.txt").write_text(Path(__file__).read_text(encoding="utf-8") + "\n# ---- tabla_v1.py ----\n" + (ROOT / "analisis/tabla_v1.py").read_text(encoding="utf-8"), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=1))
else:
    L = sys.argv[3]; gs = signos(ROOT / f"transcripcion/respuesta_lector_{L}.txt"); d = resumen(gs, r)
    t = json.dumps(d, ensure_ascii=False, indent=1) + f"\nresultado: {'SÍ' if d['nota'] > d['umbral'] else 'NO'}\n\ntrozos leídos:\n" + "\n".join(leer(gs, T.NUEVO)) + "\n"
    (RES / f"{PRE}_lector_{L}_resultado.txt").write_text(t, encoding="utf-8"); print(t)
