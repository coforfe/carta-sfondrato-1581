# Informe: las cartas en cifra de Sfondrato y Padilla (agosto de 1581)

Archivo General de Simancas, EST,LEG,1414,101; [PARES 3550891](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550891).
Estudio histórico, lingüístico y paleográfico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos. Escrito el 2026-12-30.

## La idea general

Las dos cartas usan la tabla de la embajada de Génova de 1577, que Brice Dudout había reconstruido con descifrados de la época. Con ella la primera carta sale
casi seguida. Se añadieron las palabras que faltaban, se cerró la tabla y se probó en la respuesta, que se había apartado. Daba castellano. Al leer se vio
además que las palabras en código van en orden alfabético.

## Qué es de quién

- **La tabla**, de Brice Dudout (`perez1578` e `idiaquez1577` en Cyphersolver; WAINUT trabajó antes en `idiaquez1577`). También es suya la regla del 2 pequeño que anula un signo.
- **Siete palabras**, hipótesis de Dudout para las cartas de Sfondrato de 1582 (`sfondrato1582/NOTES.md`): qual, voluntad, hombre, Francia, mas, negocio y mucho. Estas cartas las confirman.
- **De aquí:** 43 palabras en código (30 seguras por el sentido y 13 probables), 34 = gr, 37 = vr, las consonantes en letra, el acento al revés = m, 19 = o y el orden alfabético.
- **La lectura**, nuestra. No hemos encontrado ninguna anterior publicada (2026-12-30).
- **Orden de los hechos**, visible en el historial: protocolo, copia de la primera carta y tabla v1 → predicción sellada → copias ciegas de la respuesta → resultado → tabla v2.

## La copia de los signos

- En el visor de PARES, sin descargar nada. Reglas: [`protocolo_transcripcion_v1.md`](analisis/protocolo_transcripcion_v1.md).
- **Primera carta y principio de la respuesta:** un lector, un modelo de Claude que conocía la tabla. No es ciega.
- **Resto de la respuesta (imagen 3):** dos lectores, también modelos de Claude, que no conocían la tabla ni la otra copia. 509 signos cada uno; difieren en 3 (uno de ellos, solo en cómo se anota).
  Las copias no se han tocado. Las decisiones están en [`respuesta_consenso_v1.txt`](transcripcion/respuesta_consenso_v1.txt).
- La v2 de la primera carta cambia un rasgo del renglón 1.20, visto otra vez a nueve aumentos, y lo dice en su cabecera.

## Pruebas

### Prueba 1 · ¿Da castellano la tabla en la respuesta, que estaba apartada? (2026-12-30)

- **Script:** `analisis/prueba1_respuesta.py` · **Semilla:** 20420001 · **Predicción sellada:** sí, commit `f39ebcf`.
- **Resultados:** `resultados/prueba1_respuesta_*`.

**Antes de mirar.** La tabla v1 sale de Dudout y de la primera carta. La medida es la nota media por letra en un modelo de letras del *Quijote*. Se predijo que, en las dos copias
ciegas, la tabla superaría a las mejores tablas barajadas (en las consonantes o en las vocales). La refutaría que en una de las dos no las superase.

**Resultado.** Se cumple en las dos.

| Copia | Tabla v1 | Mejor barajada | Tabla de Dudout sin cambios |
|:---:|:---:|:---:|:---:|
| A | −2,018 | −2,106 | −2,071 |
| B | −2,033 | −2,121 | −2,076 |

**Límite.** La mejor barajada queda cerca, creemos que porque al barajar solo las vocales a veces casi todo sigue igual (inferido). Con las consonantes barajadas la mejor es −2,92. Mide si parece castellano, no
si cada palabra está bien. Quien preparó la tabla había visto la hoja en pequeño, sin leerla.

### Prueba 2 · ¿Van las palabras en código por orden alfabético? (2026-12-30)

- **Script:** `analisis/prueba2_orden_alfabetico.py` · **Semilla:** 20420002 · **Predicción sellada:** no.
- **Resultados:** `resultados/prueba2_orden_alfabetico.txt`.

**Antes de mirar.** La idea salió leyendo la primera carta. Por eso se mide solo en listas que no la usaron. Si fuera falsa, la mitad de los pares iría en orden.

**Resultado.**

| Lista | Palabras | Pares en orden | p |
|:---|:---:|:---:|:---:|
| (a) Valores de Dudout, de descifrados de la época | 48 | 212 de 244 (87 %) | 0,00001 |
| (b) Segundo lector, solo por el sentido | 38 | 158 de 178 (89 %) | 0,00001 |
| (c) Hipótesis de Dudout para las cartas de 1582 | 11 | 15 de 15 (100 %) | 0,0003 |

Las series son cinco: números solos, números con cruz, sílabas, sílaba + l y sílaba + m. En las sílabas manda la consonante y luego la vocal.

**Límite.** No está sellada. La lista (b) es de otro modelo de Claude, con el texto en sílabas delante. Algunas excepciones de (a) parecen lecturas de una letra por otra: «vil», gente, encaja
si es «ril», y «vem», navíos, si es «rem» (inferido).

## La lectura independiente

Un segundo lector, un modelo de Claude, recibió las dos cartas en sílabas, con las palabras en código sin valor ([texto dado](transcripcion/lector_sentido_2_texto_dado.md)). No conocía
nuestros valores ni la regla del orden. [Su lectura](transcripcion/lector_sentido_2.md) sale casi igual.

- **Difiere en cuatro palabras:** paz (aquí quietud), importancia (qualidad), certeza (confiança) y opinión (condición). El orden alfabético favorece las nuestras.
- **Nos hizo cambiar una:** 42, que leíamos «allá», es seguramente «agora».
- **No se atrevió con once:** hombre, armadas, dicho, luego, gente, guerra, mantenimientos, governado, satisfación, negocio y effecto. Tampoco con «Tal».
- **Vio que «luego» no cabía en 3.17.** El signo es «som+»; aquí «ninguna» (Dudout da som = luego, pero en la primera carta «luego» se escribe «fom»).

## Comprobaciones de fuera

- **Los nombres encajan.** Una carta inglesa del 1 de marzo de 1581 habla de «'Desguières», del duque «of Maine» y del capitán Anselme, que había tratado con Felipe II
  ([British History Online](https://www.british-history.ac.uk/cal-state-papers/foreign/vol15/pp76-87)).
- **Alençon tenía un ejército.** Entró en Cambrai el [18 de agosto de 1581](https://books.openedition.org/septentrion/120193?lang=en).
- **Los Guisa pretendían Nápoles** ([Catholic Encyclopedia](https://www.newadvent.org/cathen/07074a.htm)).

## El descifrado de la época

La hoja iba «para embiar a Su Magestad a manos de Don Juan de Idiáquez». Alguien la descifró entonces. En PARES hemos mirado las fichas con «Sfondrato» (1579-1583, siete), «Sancho de Guevara
y Padilla» (1581, tres) y «Pedro de Mendoza Génova» (1581, veinticinco): ninguna lo menciona. No se han abierto las cartas cercanas del 12 y del 22 de agosto (1414,106 y 109).

## Lo que no se sabe

- El signo «Tal» (renglón 2.29).
- Las 22 palabras probables, marcadas en la lectura.
- Si Lesdiguières cobró algo, y qué contestó el Rey.
