"""Lectura sílaba a sílaba con la tabla v2 y recuento de dónde sale cada signo.  Uso: python3 -I analisis/lectura_por_silabas.py ."""
import re, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); sys.dont_write_bytecode = True
import tabla_v2 as T
C, P, sal = Counter(), {}, ["Lectura sílaba a sílaba con la tabla v2. {probable} ‹no leído› (anulado) [roto o dudoso en el papel]", ""]
for f in ("copia_carta1_v2.txt", "copia_respuesta_p2_v1.txt", "respuesta_consenso_v1.txt"):
    for l in (R / "transcripcion" / f).read_text(encoding="utf-8").splitlines():
        if not re.match(r"\d\.\d\d ", l): continue
        o = []
        for g in re.sub(r"\{.*?\}", "", l[5:]).split():
            v, k = T.lee(g)
            if g == "/": o.append("/"); continue
            C[k] += 1; P.setdefault(k, Counter())[g.rstrip("?")] += 1
            o.append({"P": "{%s}", "N": "‹%s›", "R": "[%s]"}.get(k, "%s") % (v if k != "N" else g) if k != "A" else f"({g})")
        sal.append(l[:4] + " " + " ".join(o))
n = sum(C.values()); t = n - C["A"]
NOM = [("L", "Sílabas con las piezas de la tabla de Dudout"), ("D", "Palabras en código de la tabla de Dudout"), ("C", "Cifras en claro (1200, 60, 10)"),
       ("H", "Hipótesis de Dudout para 1582, confirmadas aquí"), ("S", "Valores añadidos aquí, seguros por el sentido"), ("P", "Valores añadidos aquí, probables"), ("R", "Dudosos en el papel (rotos o mal vistos)"), ("N", "Sin leer")]
rec = [f"Signos: {n}; anulados por el secretario: {C['A']}; con texto: {t}", ""] + [f"{C[k]:5d}  {C[k]/t:6.1%}  {x}" for k, x in NOM] + [""]
for k in "PRNAHS": rec.append(f"{k}: " + ", ".join(f"{g}×{c}" for g, c in sorted(P.get(k, {}).items())))
(R / "resultados/lectura_v2_por_silabas.txt").write_text("\n".join(rec + [""] + sal) + "\n", encoding="utf-8"); print("\n".join(rec))
