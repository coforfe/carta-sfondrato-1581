# Sfondrato y Padilla, agosto de 1581: dos cartas en cifra sobre Lesdiguières y Saboya

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **Las dos cartas se leen enteras**, salvo un signo. 22 palabras son probables, no seguras. [Aquí está la lectura](lectura_cartas_1581.md).
> - **La clave no es nuestra.** Es la tabla de la embajada de Génova de 1577, que reconstruyó **Brice Dudout**. Aquí se añaden 43 palabras en código y algunas letras, y se confirman 7 que él había propuesto.
> - **Hallazgo:** las palabras en código de esa tabla van en orden alfabético.
> - No hemos encontrado ninguna lectura anterior de estas cartas ([límites](#límites)).
> - Aviso en Cyphersolver: [5492](https://github.com/dbourdeau/cyphersolver/issues/5492). **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

En agosto de 1581 el **barón Sfondrato**, enviado de Felipe II en Turín, cuenta a **don Sancho de Padilla**, gobernador de Milán, una charla con el duque de
Saboya. El tema es delicado: **pagar 60 000 escudos a Lesdiguières**, jefe hugonote, para que mantenga «viva la guerra en Francia» diez meses y los franceses
no puedan entrar en Italia. Sfondrato lo ve «muy acertado».

Padilla contesta con mucha cautela. No cree que los franceses puedan llegar a Nápoles. Sospecha que el negocio le conviene sobre todo al Duque. No aconseja
nada y lo manda todo al Rey.

La hoja es una copia de las dos cartas, hecha para enviársela a Felipe II. Está en el Archivo General de Simancas (EST,LEG,1414,101) y se ve en
[PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550891). Tiene 1.641 signos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVI.

### Lo que sabemos

- **La tabla funciona en la respuesta, que se apartó antes** (comprobado). Se cerró con la primera carta y se probó en la segunda, copiada por dos lectores que no
  conocían la clave (prueba 1).
- **Las palabras en código van en orden alfabético** (comprobado con tres listas que no usaban esa idea, prueba 2). Eso ayuda a elegir entre palabras que caben por
  el sentido, y puede servir para otras cartas con la misma tabla.
- **Un «2» pequeño encima anula el signo.** Lo descubrió Brice Dudout en otras cartas; aquí ocurre cinco veces.
- **La historia encaja con otra fuente** (inferido). Un [informe inglés del 1 de marzo de 1581](https://www.british-history.ac.uk/cal-state-papers/foreign/vol15/pp76-87)
  habla de «'Desguières», que toma castillos en el Delfinado, del duque «of Maine», que va contra él, y del capitán Anselme, que había tratado con Felipe II. Son
  la Degiera, Umena y Anselmo.

### Lo que no sabemos

- **Un signo de la respuesta** («Tal»). Por el orden de la tabla empieza entre «grande» y «guerra».
- **Qué contestó Felipe II**, y si Lesdiguières llegó a cobrar algo.
- **El día de la respuesta**: cae en una rotura.

## Contexto histórico y personajes

**Por qué se escribió.** En 1581 Francia salía de otra guerra de religión. El duque de Mayenne tenía tropas en el Delfinado, junto a Saboya, para hacer cumplir la
paz a los hugonotes. En Turín y en Milán temían que, acabado eso, ese ejército cruzara los Alpes.

**Qué se proponía.** Pagar al jefe hugonote para tener ocupados a los franceses en su casa. Un rey católico pagando a un protestante: por eso Sfondrato avisa de que
lo dice por «la honra de Dios, aunque tuviese alguna apariencia del contrario».

**«Antigua prevención de esta casa».** Los Guisa, la familia de Mayenne, [pretendían el reino de Nápoles](https://www.newadvent.org/cathen/07074a.htm) como
descendientes de la casa de Anjou.

**Qué pasó esos días.** El otro temor, Alençon con un ejército, era real: el [18 de agosto](https://books.openedition.org/septentrion/120193?lang=en), cuatro días
después de la carta, entró en Cambrai.

**Quién es quién**

- *Escribe:* **el barón Sfondrato**, seguramente [Paolo Sfondrati](https://it.wikipedia.org/wiki/Sfondrati) (inferido), embajador de Felipe II en Saboya.
- *Recibe y contesta:* **Sancho de Guevara y Padilla**, [gobernador de Milán](https://en.wikipedia.org/wiki/List_of_governors_of_the_Duchy_of_Milan). Había sido embajador
  en Génova (inferido).
- *Se menciona a:* **[Carlos Manuel I](https://es.wikipedia.org/wiki/Carlos_Manuel_I_de_Saboya)**, duque de Saboya; **«Umena»**, el
  [duque de Mayenne](https://es.wikipedia.org/wiki/Carlos_de_Mayenne); **«la Degiera»**, [Lesdiguières](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Lesdigui%C3%A8res,_Fran%C3%A7ois_de_Bonne,_Duc_de);
  **«Lansón»**, el duque de Alençon, hermano del rey de Francia; y **«Anselmo»**, el capitán Anselme.
- *En el dorso:* **don Juan de Idiáquez**, secretario de Felipe II, que debía entregarlo al Rey.

## Qué dicen, en español y en inglés

En **negrita**, lo cifrado. Ortografía y puntuación regularizadas. Entre corchetes, lo probable y no seguro.
Texto con la ortografía de las cartas y notas: [español](lectura_cartas_1581.md) · [inglés](lectura_cartas_1581.en.md).

| Español | Inglés |
|:---|:---|
| **Sfondrato a Padilla, Turín, 14 de agosto de 1581** | **Sfondrato to Padilla, Turin, 14 August 1581** |
| «**Anoche, preguntando yo al [duque de Saboya] si sabía algo del duque de Umena, y si era verdad que el concierto con la Degiera se enturbiase, porque ayer un caballero me dijo que éste tornaba a romper con Umena, díjome que Umena todavía está con la gente en punto, la que yo escribí ayer a V.S., y los 1200 suizos;**» | “**Last night, when I asked the [Duke of Savoy] whether he knew anything of the Duke of Umena, and whether it was true that the agreement with la Degiera was being troubled, because yesterday a gentleman told me that the latter was breaking with Umena again, he told me that Umena still has his men at the ready, those I wrote of to Your Lordship yesterday, and the 1,200 Swiss;**” |
| «**y que se entiende que él tiene grandísima gana de entrar en Italia, y particularmente ir al reino de Nápoles, que es antigua prevención** (sic) **de esta casa; y que también podría ser que se detenga armado para enfrenar a Lansón, en caso que éste volviese su ejército contra el Rey su hermano, pues se sabe muy cierto que están muy recelosos el uno del otro.**» | “**and that it is understood that he has a very great desire to enter Italy, and in particular to go to the kingdom of Naples, which is an old design** (sic) **of that house; and that it might also be that he remains armed in order to restrain Lansón, should the latter turn his army against the King his brother, since it is known for very certain that they are very wary of one another.**” |
| «**Acerca de lo de la Degiera, respondióme que de rotura no sabe nada, mas sí, bien que un hombre suyo poco ha ha estado ahí en Milán y hablado con ministros principales. Yo dije que no sabía nada de ello y que no lo creía tampoco; y sonriéndose él de falso, pensando que yo también hablase de falso, díjele que Su Majestad no favorece hugonotes, pero que si yo tuviera voto, ahora le aconsejara que, para asegurar Italia de [armadas] de franceses, ayudase a la Degiera; lo cual fuera también, a mi parecer, muy a propósito para la seguridad suya del [duque de Saboya], por lo cual él mismo le debería ayudar.**» | “**As to the matter of la Degiera, he answered that of a break he knows nothing, but yes, although a man of his was there in Milan not long ago and spoke with principal ministers. I said that I knew nothing of it, nor did I believe it; and as he smiled slyly, thinking that I too was speaking slyly, I told him that His Majesty does not favour Huguenots, but that if I had a vote, I would now advise him, in order to secure Italy from French [armies], to help la Degiera; which would also be, in my opinion, much to the purpose for the [Duke of Savoy]'s own safety, for which reason he himself ought to help him.**” |
| «**Replicóme que él no entraría en esto, pero que bien holgaría que otro le ayudase. Antes que, habiéndole poco ha dicho un caballero hugonote, cosa de la Degiera, el cual trata aquí mucho, y fue muy bien quisto y pagado del Duque que esté en el cielo, para que le entretuviese a la Degiera, que si a éste se diesen ahora 60 mil escudos tendría viva la guerra en Francia 10 meses, él ha respondido a este caballero, que yo muy bien conozco, que hiciera muy bien en hablar conmigo, y que pensaba que vendría.**» | “**He replied that he would not enter into this, but that he would be very glad for someone else to help him. Rather, a Huguenot gentleman, a man of la Degiera's, who has many dealings here and was much liked and paid by the Duke who is in heaven so that he should keep la Degiera engaged for him, having told him not long ago that if 60 thousand escudos were now given to this man he would keep the war in France alive for 10 months, he answered this gentleman, whom I know very well, that he would do very well to speak with me, and that he thought he would come.**” |
| «**He querido avisar de ello luego a V.S. para que se sirva de considerar este punto muy bien y mandarme a mí lo que he de responder en caso que éste me venga a hablar. Y protestando que lo que voy a decir es encaminado a la honra de Dios, aunque tuviese alguna apariencia del contrario, me parece, pues que con tan poca suma de dinero y con tanta satisfacción del [duque de Saboya] sí podríamos por muchos meses asegurar en Italia de franceses, de los cuales ahora están muy bien armados en el Delfinado, se ha de estar con mucho cuidado: muy acertado sería este gasto.**» | “**I wished to inform Your Lordship of this at once, so that you may be pleased to consider this point very well and tell me what I am to answer in case this man comes to speak to me. And protesting that what I am about to say is directed to the honour of God, even if it had some appearance of the contrary, it seems to me, since with so small a sum of money and with such satisfaction of the [Duke of Savoy] we could indeed for many months make Italy safe from the French, who are now very well armed in the Dauphiné, and one must be very careful: this expense would be very well judged.**” |
| «**Sabemos que Su Majestad se contentaba que se entretuviese Anselmo, aprobándolo el [duque de Saboya]; mucho más se habrá de contentar ahora que se entretenga la Degiera, aprobándolo el Duque, y resultando de ello a Su Majestad tan grande fruto como es asegurar Italia y los estados que en ella tiene, por muchos meses, de franceses. Y si el Duque entrase por fiador que la Degiera servirá lealmente, no dudo que éste lo ha[rá] muy enteramente, porque sirve en ello también a sus pasiones.**» | “**We know that His Majesty was content that Anselmo should be kept in pay, with the [Duke of Savoy]'s approval; he will be much more content now that la Degiera should be, with the Duke's approval, and since from it there would come to His Majesty so great a fruit as to make Italy, and the states he has in it, safe from the French for many months. And if the Duke stood surety that la Degiera will serve loyally, I do not doubt that he will do it very fully, because in this he also serves his own passions.**” |
| «**Estaré aguardando con extremo deseo respuesta de V.S., y si viniese correo con ella, tendríalo por acertado. Su Majestad está ahora tan ocupado que, si le quitásemos la pesadumbre [cual] le podría cargar, entiendo que le haríamos muy señalado servicio.**» | “**I shall be waiting with extreme desire for Your Lordship's answer, and if a courier came with it I should think it well done. His Majesty is now so busy that, if we took from him the burden [that] it could lay on him, I understand that we should do him a very notable service.**” |
| **Respuesta de Padilla, agosto de 1581** | **Padilla's reply, August 1581** |
| «La carta de V.S. de 14 de éste he recibido, y con ella la merced acostumbrada **en avisarme tan particularmente lo que entiende, y de la plática que pasó con Su Alteza, el cual discurre con mucha agudeza y entendimiento. Pero en algunas cosas del coloquio que pasó, si bien nos ha de obligar a todo [cuidado] y recato, los viejos y que las [Tal: ¿guardas?] tenemos no ignoramos lo que ha menester un ejército para [poder] tener la mira a la vieja pretensión que dicen de [Nápoles], y el caudal de gente de guerra que habría menester para pasar tan largo viaje y tan dificultoso, no teniendo un Papa que los [llame] y le ofrezca los [mantenimientos] y favor para sustento del ejército, o el mismo reino alterado, ofreciéndoles lo mismo;**» | “I have received Your Lordship's letter of the 14th of this month, and with it the accustomed favour **of informing me in such detail of what you hear, and of the talk you had with His Highness, who reasons with much sharpness and understanding. But in some things of the conversation that took place, although it must oblige us to all [care] and caution, we who are old and who hold the [Tal: guards?] are not ignorant of what an army needs in order [to be able] to set its sights on the old claim, as they say, to [Naples], and of the wealth of men of war that it would need to make so long and so difficult a journey, without a Pope to [call] them and offer them the [provisions] and favour to sustain the army, or that same kingdom in revolt, offering them the same;**” |
| «**de lo cual, bendito nuestro Señor, estamos tan asegurados como es razón de un Papa tan santo y tan amigo de la [quietud] de la [cristiandad], y de un reino tan leal y tan bien gobernado como [ahora] está.**» | “**of which, blessed be our Lord, we are as assured as is right, with a Pope so holy and so fond of the [quiet] of [Christendom], and with a kingdom so loyal and so well governed as it is [now].**” |
| «**De la voluntad de los señores franceses creo que es la que siempre fue y será, y que si [ahora] tuvieren la mira a alguna inquietud, será darla a los más vecinos y donde tuvieren [confianza] que han de tener favor y ayuda para el sustento de su ejército. Y así me parece que quien más recatado habría de estar, y más temeroso, sería el señor Duque, pues todas las puñadas procuraríamos que no fuesen dentro de este estado; y espero en Dios favorecería la justicia del Rey nuestro señor, como siempre lo ha hecho.**» | “**As to the will of the French lords, I believe that it is what it always was and will be, and that if they should [now] have their sights on some disturbance, it will be to give it to their nearest neighbours, and where they have [confidence] of finding favour and help to sustain their army. And so it seems to me that the one who ought to be most cautious, and most fearful, would be my lord the Duke, since we would try to see to it that none of the blows fell within this state; and I hope in God that He would favour the justice of the King our lord, as He has always done.**” |
| «**En la demás plática sobre la materia que V.S. me escribió, yo soy de la [condición] que V.S. tiene conocido, y espero en Dios me alumbrará a no proponer a Su Majestad cosas de que yo no tenga entera [confianza] y [satisfacción]; y el que la podría dar a Su Majestad sería el que a V.S. dice que le estaría tan bien aquel negocio, pues en [efecto] ninguna cosa podría ser más en su provecho, y de su mano a la suya, como cosa tan importante, dar aviso a Su Majestad de ello, pues éste y cualquiera cosa que fuese de más calidad se podría fiar.**» | “**In the rest of the talk on the matter that Your Lordship wrote to me about, I am of the [disposition] that Your Lordship knows, and I hope in God that He will enlighten me not to propose to His Majesty things of which I do not have entire [confidence] and [satisfaction]; and the one who could give it to His Majesty would be the one who tells Your Lordship that this business would suit him so well, since in [effect] nothing could be more to his advantage, and to give notice of it to His Majesty from his own hand to His Majesty's, as so important a thing, since this and anything of greater quality could be entrusted.**” |
| «**Y así, no sabría yo qué aconsejar a V.S. si le hablasen en ello, no embargante que no dejaré de enviar el aviso de V.S. a Su Majestad, de quien aguardaré lo que fuere servido enviarme a mandar.**» | “**And so I would not know what to advise Your Lordship if they spoke to you about it, although I shall not fail to send Your Lordship's notice to His Majesty, from whom I shall await whatever he may be pleased to send and command me.**” |

<!-- clave -->
## La clave y el sistema de cifrado

**De quién es.** Es la tabla de la embajada de España en Génova de 1577. La reconstruyó **Brice Dudout** con descifrados de la época
([`perez1578`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/perez1578) e [`idiaquez1577`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/idiaquez1577)
en Cyphersolver). También la usó en cuatro cartas de Sfondrato de 1582
([`sfondrato1582`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/sfondrato1582)). WAINUT trabajó antes en `idiaquez1577`.

**Qué se añade aquí.** Las palabras señaladas abajo con · o con ?, las consonantes 34 (gr) y 37 (vr), las consonantes en letra, el acento al revés (m) y la regla del orden
alfabético.

![Cinco signos: 11 con cruz, ga; 24 con punto y ángulo encima, ten; 41 con cruz encima, qual; ril, gente; 4 con un 2 pequeño encima, anulado](docs/img/signos.svg)

*Dibujo propio: las formas son esquemáticas.*

**El número es la consonante**

| N.º | Vale | N.º | Vale | N.º | Vale | N.º | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 2 | f | 14 | gu | 22, X | r | 30 | br |
| 6 | d | 15 | l | 23 | s | 31 | cr |
| 7 | c | 16 | m | 24 | t | 33 | fr |
| .7 | ch | 17 | n | 25, 26 | v | 34 | gr · |
| 8 | b | 20 | p | 27 | x | 35 | pr |
| 11 | g | 21 | qu | 28 | y | 36 | tr |
| 12 | h | | | 29 | z | 37 | vr · |

También hay consonantes en letra: d, s, t, v, y, z.

**La marca de detrás es la vocal:** cruz, a · punto, e · lazo, i · gancho, o · palito, u.

**El rasgo de encima cierra la sílaba:** ángulo, n · raya, s · curva, r · acento, l · acento al revés, m. Dos puntos doblan la consonante. Una raya debajo cambia r por l
(35 pr, pl). Un **2 pequeño** anula el signo.

**Vocales sueltas:** 9 y 10, a · 3 y 4, e · 2, i · 18, 19 y o, o · 0, 1 y u, u.

**Palabras enteras.** Sin señal, valor de Dudout; con °, hipótesis suya para las cartas de 1582, confirmada aquí; con ·, añadida aquí y segura por el sentido; con ?, añadida aquí y solo probable.

<!-- codigos -->
| Serie | Palabras, en el orden de la tabla |
|:---:|:---|
| Números solos | 42 **agora** ?, 55 **aqui**, 60 **armadas** ?, 62 **assi** ·, 65 **aviso** ·, 67 **aunque** · |
| Números con cruz encima | 6 **pero** ·, 12 **platica** ·, 13 **poder** ?, 21 **porque** ·, 41 **qual** °, 42 **qualidad** ·, 47 **quien** ·, 50 **quietud** ?, 51 **rrazon** ·, 66 **Rey** ·, 68 **reyno** ·, 76 **satisfacion** ?, 87 **señor** ·, 89 **servicio**, 92 **siempre** ·, 108 **su magestad**, 109 **su alteza**, 113 **tambien** ·, 143 **voluntad** °, 148 **V.S.** · |
| Sílabas | bi **christiandad** ?, de **como** ·, ga **condicion** ?, gu **confiança** ?, Lo **cosa** ·, mo **cuydado** ?, qua **dicho** ·, ri **Dios** ·, Ta **duque**, te **duque de Savoya** ? |
| Sílaba + l | bel **effecto** ?, gil **estado**, gul **exercito** ·, pal **frances**, pel **Francia** °, ril **gente**, Sel **govern** ·, sol **grande** ·, Tal **sin leer**, til **guerra** ·, xul **hombre** ° |
| Sílaba + m | cum **Ytalia** ·, fom **luego** ·, hem **mantenimiento** ?, hum **mas** °, Lum **mismo** ·, pam **mucho** °, quam **muy**, quem **Napoles** ?, Sem **negocio** °, som **ninguno** ·, Tam **nuestro** ·, yum **otro**, Zim **Papa** ·, zom **para**, zum **para que** · |
<!-- /codigos -->

Con cruz detrás, el femenino (pam+, mucha); con raya encima, el plural. «Ril» es el «vil» de Dudout: los dos copistas vieron una r.

**El orden alfabético.** Dentro de cada serie, las palabras siguen el alfabeto: 6 pero, 12 plática, 13 poder, 21 porque, 41 qual, 47 quien, 51 razón, 66 Rey… Las sílabas
van por su consonante y luego por su vocal.

**Cuánta seguridad hay.** De los 1.636 signos con texto, 1.335 (81,6 %) se leen con la tabla de Dudout; 17 (1,0 %), con hipótesis suyas que aquí se confirman; 257 (15,7 %), con
valores añadidos aquí que el sentido hace seguros; 18 (1,1 %) son probables; 8 (0,5 %) están rotos o se ven mal; y 1 no se lee. Está [contado signo a signo](resultados/lectura_v2_por_silabas.txt).
<!-- /clave -->

## Cambios recientes y conclusiones

### Dos cartas leídas y una regla nueva en la tabla de Génova · 30 de diciembre de 2026

- La tabla de Brice Dudout lee las dos cartas. Funcionó en la respuesta, que se había apartado.
- Las palabras en código van en orden alfabético, y eso ha servido para fijar las dudosas.
- La propuesta de pagar a Lesdiguières queda clara, y Padilla no se compromete.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida |
|:---:|:---|:---:|:---:|
| 1 | ¿Da castellano la tabla en la respuesta, que estaba apartada? (sellada) | Sí, con las dos copias | −2,02 y −2,03; la mejor tabla barajada, −2,11 y −2,12 |
| 2 | ¿Van las palabras en código por orden alfabético? | Sí | 87 %, 89 % y 100 % de los pares, según la lista; al azar, 50 % |

La medida de la prueba 1 es la nota media por letra en un modelo del *Quijote*: cuanto más cerca de cero, más castellano. Las dos copias ciegas coinciden en 506 de 509
signos. Detalle y límites en [`informe_sfondrato.md`](informe_sfondrato.md).

## Límites

- **Puede existir el descifrado de la época.** La hoja iba al Rey, así que alguien la descifró. Lo hemos buscado en las fichas de PARES del legajo y no aparece. Puede estar
  en otro sitio, o impreso en un libro que no hemos visto. NO VERIFICADO.
- **La primera carta tiene un solo copista**, un modelo de Claude que conocía la tabla. La respuesta tiene dos copias ciegas, también de modelos de Claude.
- **22 palabras son probables.** El orden alfabético ayudó a elegir varias, así que no sirven como prueba de ese orden.
- **La prueba 1 mide si parece castellano**, no si cada palabra está bien.
- **La identidad de los personajes** sale del sentido y de otras fuentes, no de un documento que los identifique.
- **Las fotos no están aquí.** Se han mirado en el visor de PARES, sin descargarlas.

## Cómo reproducirlo

Los programas solo leen la transcripción de estas dos cartas. La prueba 1 necesita además el texto del *Quijote* (Proyecto Gutenberg, libro 2000, en
`datos/referencia/pg2000_es_quijote.txt`). Ver [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba1_respuesta.py . comprobar A
python3 -I analisis/prueba1_respuesta.py . comprobar B
python3 -I analisis/prueba2_orden_alfabetico.py .
python3 -I analisis/lectura_por_silabas.py .
```

## Licencia y créditos

- **Documento e imágenes:** Ministerio de Cultura, Archivo General de Simancas, EST,LEG,1414,101, PARES. Documento en dominio público.
- **La clave:** tabla de Génova de 1577, reconstruida por **Brice Dudout** en [Cyphersolver](https://github.com/dbourdeau/cyphersolver), proyecto de Dan Bourdeau (licencia MIT).
- **La carta está en el catálogo** de Cyphersolver (entrada 745).
- **Este trabajo:** código con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcripción y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
