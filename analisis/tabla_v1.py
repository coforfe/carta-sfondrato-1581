"""Tabla v1 de la carta de Sfondrato (1581). Base: la tabla de la embajada de Génova de 1577, reconstruida por Brice Dudout
con descifrados de la época (AGS, Estado 1410; Cyphersolver, targets/perez1578/key.tsv e idiaquez1577/donjuan/key_frozen.json).
AJENA = sus valores, sin cambios. NUEVO = lo añadido o cambiado aquí leyendo solo la primera carta (imágenes 1 y 2, renglones 1.01-2.24)."""
import re
CONS = {"6": "d", "7": "c", "8": "b", "11": "g", "12": "h", "13": "j", "14": "gu", "15": "l", "16": "m", "17": "n", "20": "p", "21": "qu", "22": "r", "23": "s",
        "24": "t", "25": "v", "26": "v", "27": "x", "28": "y", "29": "z", "30": "br", "31": "cr", "32": "dr", "33": "fr", "34": "str", "35": "pr", "36": "tr", "X": "r"}
VOC = {"10": "a", "9": "a", "4": "e", "3": "e", "2": "i", "18": "o", "1": "u", "0": "u"}
MARCA = {"+": "a", ".": "e", "i": "i", "o": "o", "u": "u"}
SOBRE = {"^": "n", "_": "s", "v": "r", "'": "l"}
CODIGO = {"145x": "V.Md.", "148x": None, "45x": "quantidad", "123x": "trato", "89x": "servicio", "10x": "diez", "6xo": "republica", "109x": "su alteza", "1008x": "successos",
          "39x": "puerto", "94x": "socorro", "73x": "roma", "7x": "persona", "133x": "verdad", "8xa": "secreta", "8xe": "señoria", "108x": "su magestad",
          "tem": "nueva", "yim": "orden", "vem": "navios", "vil": "gente", "pum": "municiones", "zom": "para", "cul": "ysla", "com": "ysla", "quat": "dicha", "pam": "nuestro", "pam+": "nuestra",
          "pal": "franceses", "bem": "ingleses", "xal": "hermano", "y": "y", "bam": "inglaterra", "gil": "estados", "gel": "estados", "dol": "entonces", "quam": "muy", "gal": "esperança",
          "hom": "marques", "Ja": "duque", "som": "luego", "quim": "nada", "yum": "otro", "sam": "necessidad", "po": "despues", "a": "a", "xil": "gente", "sim": "mente", "yum+": "otra",
          "61": "armas", "91": "carta", "69": "bastimentos", "59": "armada", "55": "aqui", "38": "aca", "95": "castillo", "52": "antes", "80": "compañias"}
AJENA = dict(cons=CONS, voc=VOC, marca=MARCA, sobre=SOBRE, codigo={k: v for k, v in CODIGO.items() if v})
# Reglas de signos de Dudout (idiaquez1577/dudout/images_3_6): «.7» = ch, 2 + marca = f, diéresis = consonante doble, raya debajo = r que se vuelve l.
NUEVO = dict(
    cons={**CONS, "34": "gr", "37": "vr", "2": "f", "V": "v", "d": "d", "y": "y", "t": "t", "z": "z", "m": "m"},
    voc={**VOC, "o": "o"}, marca=MARCA, sobre={**SOBRE, "`": "m"},
    codigo={**{k: v for k, v in CODIGO.items() if v}, "zim": "mente", "fom": "luego", "pam": "mucho", "pam+": "mucha", "pel": "Francia", "cum": "Ytalia", "gil": "estado", "xul": "hombre",
            "zum": "para que", "qua": "dicho", "Lo": "cosa", "te": "duque de Savoya", "148x": "V.S.", "41x": "qual", "21x": "porque", "6x": "pero", "12x": "platica", "66x": "Rey",
            "68x": "reyno", "113x": "tambien", "65": "avis", "67": "aunque", "60": "armada", "de": "como"})
SINVALOR = {"Lum", "sol", "11+²"}  # vistos en la primera carta y no resueltos

def silaba(g, t):
    """Valor de un signo compuesto con las piezas de la tabla t, o None."""
    m = re.fullmatch(r"(\.?)(\d+|[A-Za-z]+?)([+.iou]*)([\^_v'`:=]*)([+.iou]*)([\^_v'`:=]*)", g)
    if not m: return None
    ch, b, m1, s1, m2, s2 = m.groups(); mar, sob = m1 + m2, s1 + s2
    cola = "".join(t["sobre"].get(x, "") for x in sob if x not in ":=")
    if b in t["voc"] and not (b in t["cons"] and mar):
        return t["voc"][b] + "".join(t["marca"][x] for x in mar) + cola
    if b not in t["cons"]: return None
    c = "ch" if ch and b == "7" else t["cons"][b]
    if "=" in sob: c = c.replace("r", "l")
    if ":" in sob: c = "ñ" if c == "n" else c[0] + c
    v = "".join(t["marca"][x] for x in mar)
    if c == "c" and v[:1] in ("e", "i"): pass
    return c + v + cola

def valor(g, t=NUEVO):
    g = g.rstrip("?"); c = t["codigo"]
    if g in c: return c[g]
    if g.endswith("~"): return "{" + g[:-1] + "}"
    m = re.fullmatch(r"(\d+x|[A-Za-z]{2,}|65)(\+?)(\.?)([_v]?)", g)
    if m and m[1] in c: return c[m[1]] + ("a" if m[2] else "") + ("e" if m[3] else "") + {"_": "s", "v": "r", "": ""}[m[4]]
    return silaba(g, t)
