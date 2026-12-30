"""Tabla v2 de las cartas de Sfondrato y Padilla (1581). Parte de la v1 (sellada, que no se toca) y añade lo visto DESPUÉS de la prueba 1.
Grados: D = valor de Brice Dudout (tabla de Génova de 1577); H = hipótesis de Dudout para las cartas de 1582 (sfondrato1582/NOTES.md), que estas cartas confirman; S = seguro por el sentido, visto aquí; P = probable, por el sentido; N = no leído.
Regla del 2 pequeño encima: anula el signo. Es de Dudout, comprobada por él con dos descifrados de la época (idiaquez1577, notas de 1410,66 y 1410,70)."""
# «ril» (gente) es el «vil/xil» de Dudout: los dos copistas ciegos vieron una r, y con r encaja en el orden alfabético. Lo mismo T por J en Ta, Tam y Tal.
# La regla del orden (prueba 2) ayudó a elegir entre palabras que caben por el sentido: quietud y no paz (50x), qualidad y no importancia (42x), confiança y no certeza (gu),
# condicion y no opinion (ga), mantenimientos y no dineros (hem), negocio y no partido (Sem), effecto (bel), cuydado (mo), satisfacion (76x), governado (Sel). Son inferencias.
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import tabla_v1 as V1
DE_DUDOUT = {k: v for k, v in V1.AJENA["codigo"].items()}
PROPIOS = {  # signo: (valor, grado)
    "6x": ("pero", "S"), "12x": ("platica", "S"), "13x": ("poder", "P"), "21x": ("porque", "S"), "41x": ("qual", "H"), "42x": ("qualidad", "S"), "47x": ("quien", "S"),
    "50x": ("quietud", "P"), "51x": ("rrazon", "S"), "66x": ("Rey", "S"), "68x": ("reyno", "S"), "76x": ("satisfacion", "P"), "87x": ("señor", "S"), "92x": ("siempre", "S"),
    "113x": ("tambien", "S"), "143x": ("voluntad", "H"), "148x": ("V.S.", "S"),
    "42": ("agora", "P"), "60": ("armadas", "P"), "62": ("assi", "S"), "65": ("aviso", "S"), "67": ("aunque", "S"),
    "bi": ("christiandad", "P"), "ga": ("condicion", "P"), "gu": ("confiança", "P"), "Lo": ("cosa", "S"), "mo": ("cuydado", "P"), "ri": ("Dios", "S"), "te": ("duque de Savoya", "P"), "de": ("como", "S"),
    "bel": ("effecto", "P"), "gul": ("exercito", "S"), "pel": ("Francia", "H"), "Sel": ("govern", "S"), "sol": ("grande", "S"), "Tal": ("¿?", "N"), "ril": ("gente", "D"), "til": ("guerra", "S"), "xul": ("hombre", "H"),
    "cum": ("Ytalia", "S"), "fom": ("luego", "S"), "hem": ("mantenimiento", "P"), "hum": ("mas", "H"), "Lum": ("mismo", "S"), "pam": ("mucho", "H"), "quem": ("Napoles", "P"), "Sem": ("negocio", "H"), "som": ("ninguno", "S"), "qua": ("dicho", "S"),
    "Tam": ("nuestro", "S"), "Zim": ("Papa", "S"), "zum": ("para que", "S"), "zim": ("mente", "D"), "pal": ("frances", "D"), "gil": ("estado", "D"), "Ta": ("duque", "D")}
CODIGO = {**{k: (v, "D") for k, v in DE_DUDOUT.items()}, **PROPIOS}
CODIGO["a"] = ("a", "D")
# «som» = luego en la tabla de Dudout; aquí «luego» es «fom» (f y s larga se confunden) y «som+» pide «ninguna».
CONS = {**V1.NUEVO["cons"], "s": "s", "S": "s"}
SUELTAS = {"19": "o", "u": "u", "e^": "en"}  # vocales nuevas, seguras por el sentido
LETRAS = {"34", "37", "V", "d", "y", "t", "z", "m", "s", "S", "o", "u"}  # consonantes y letras sueltas añadidas aquí
T = dict(V1.NUEVO, cons=CONS, codigo={k: v for k, (v, g) in CODIGO.items()})
IGUAL = {"Ja": "Ta", "Jam": "Tam", "Jal": "Tal", "vil": "ril", "sel": "Sel", "sem": "Sem", "Zom": "zom"}  # misma forma, copiada de dos maneras

def lee(g):
    """(texto, grado) de un signo. Grados: D, H, S, P, N, y además A = anulado, C = en claro, R = roto o dudoso en el papel, L = sílaba de la tabla."""
    d = g.endswith("?"); g = g.rstrip("?")
    if g == "/": return "/", "C"
    if g == "[..]": return "[..]", "R"
    if "²" in g: return "", "A"
    if g.endswith("~"): return g[:-1], "C"
    if g in ("y", "a"): return g, "D"
    if g in SUELTAS: return SUELTAS[g], "S"
    m = re.fullmatch(r"(\d+x|[A-Za-z]{2,}|\d+)([+]?)([.]?)([_v]?)([.]?)", g)
    if m:
        b = IGUAL.get(m[1], m[1])
        if b in CODIGO:
            v, gr = CODIGO[b]
            if g == "65+v": return "avisar", gr
            if b == "Sel" and m[2]: return "governa", gr
            if m[2] and v.endswith("o"): v = v[:-1] + "a"
            pl = "_" in g
            if pl: v += "es" if v[-1] in "rsl" else "s"
            return v, gr
    s = V1.silaba(g, T)
    if s is None: return "‹" + g + "›", "N"
    b = re.match(r"\.?(\d+|[A-Za-z])", g)[1]
    return s, "R" if d else ("S" if b in LETRAS or "`" in g else "L")
