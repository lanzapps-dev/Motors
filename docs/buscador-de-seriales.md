# El buscador de seriales: «Mira tu motor».

La idea es del dueño, el 11 dic 2026 (`docs/decisiones.md`):

> «me gusta miramor, pero tu crees que podemos montar un buscador de seriales,
> donde puedan los clientes ver con el serial el año del motor? asi podemos
> ganarnos el publico, motoorigen o compramotores, pero con la herramienta de
> poder revisar ganariamos, piensalo bien ya hay programas por marcas, seria
> buscar esas bases de datos solo para dar informacion de consultas»

Y su segunda pregunta, el mismo día, después de leer la primera respuesta
(§6):

> «a mi si me gustaria si la informacion es puiblica, pues tener las bases
> guardadas la menos de la informacion basica la potencia o lo que tengan en
> la pagina ellos, revisa si podemos acceder a eso o si podemos hacer un
> puente y darles la respuesta dentro de nuestra plataforma, solo revisa si
> tecnicamente se puede hacer, son empresas gigantes esto ayuda a que nadie
> compre motores robados y muchas mas cosas»

Y la tercera, el 15 dic: si con el serial se ve también el historial o la
referencia, y si no, «mejor solo diésel» (§7). Y la cuarta, el mismo día: si
se podrá revisar también la información de los Caterpillar y los Volvo (§8).

**Estado: lo pidió el 15 dic, con el radar** («quiero que tambien sea un
buscador como un radar de motores»), **y el 16 dic decidió cómo se consulta**:
en una sola casilla —el serial, el VIN o la foto de la placa—, solo diésel, con
el VIN del camión cuando se sabe y, para empezar, Cummins, Isuzu, Caterpillar y
Detroit Diesel (`docs/estrategia.md`, preguntas 28 a 30 y dato 10). Se construye
en la etapa de la página web (`docs/plan.md` §6), y antes de lanzarlo lo revisa
el abogado (§11 del plan).

---

## 1 · La respuesta corta.

**Sí se puede, y es la mejor herramienta para ganarse al gremio**: una
consulta gratis que el mecánico usa aunque no compre, como la consulta de
casos de Migrando. Con una condición: **el año no viene escrito en todos los
seriales.** En un Cummins, el número de 8 cifras no trae el año: lo sabe
Cummins, en su base privada, y a veces lo dice la placa del motor.

Así que el buscador junta lo que sí se puede saber, de fuentes que se pueden
usar, y dice de dónde sale cada dato. Lo que no se sabe, lo dice: nunca
adivina un año.

---

## 2 · Lo que dice el número de cada marca.

| Marca | El número | Qué dice solo | El año |
|---|---|---|---|
| **Cummins** | 8 cifras, en la placa y en el bloque. | Que es un Cummins. | **No viene en el número.** Las «fórmulas» que circulan en internet se contradicen entre ellas. Lo da la base de Cummins, QuickServe Online —gratis para el dueño del motor, con cuenta—, que muestra la fecha de fabricación de cada serial. |
| **Caterpillar** | Un prefijo de tres caracteres y el número: en un ejemplo de Mitchell 1, BXS00782 es el prefijo BXS y el número 00782. Un vendedor de repuestos escribe que siguen siete cifras; el ejemplo tiene cinco. | El prefijo dice el modelo y la fábrica: 6NZ, por ejemplo, es un C15. | Cada prefijo se fabricó entre unas fechas: da un rango, no el año. Las tablas las publican vendedores de repuestos; el año exacto lo tiene Caterpillar, y en los de EE. UU. lo dice la etiqueta (abajo). |
| **Detroit Diesel Serie 60** | Empieza por 06R. | Que es una Serie 60. | Por rangos de números, aproximado. El exacto lo tiene Detroit. |
| **Volvo** (D11, D13, D16; y los Mack MP7 y MP8, del mismo grupo) | En su etiqueta y grabado en el motor. | Poco, solo. | **Lo dice su etiqueta**: el modelo, el año de modelo, la cilindrada y la fecha de fabricación (§8). |
| **Isuzu** (NKR, NPR) | Estampado en el bloque. | Poco: el modelo va en una etiqueta en la tapa de válvulas. | No viene en el número: Isuzu remite a su distribuidor. |
| **El camión, por su VIN** | 17 caracteres. | La marca, el modelo y la fábrica. | **Sí: la posición 10 es el año del modelo**, por norma federal de EE. UU. Y la base pública de NHTSA dice el motor con que salió, cuando el fabricante lo reportó. |

**La etiqueta también lo dice.** En EE. UU., la etiqueta de emisiones de un
motor diésel pesado, de cualquier marca, dice por norma **el año de modelo**
(«This engine conforms to U.S. EPA regulations applicable to [año] Model Year
New Heavy-Duty Engines»), la familia y la cilindrada; y el mes y el año de
fabricación, salvo que el fabricante guarde ese registro aparte (40 CFR
86.095-35; en la norma nueva, 40 CFR 1036.135).

---

## 3 · Lo que proponemos montar.

Una sola caja en la página: **«Escriba el serial o el VIN.»**

1. **Con el VIN del camión**: el año y el motor con que salió de fábrica, de
   la base del gobierno de EE. UU. (vPIC, de NHTSA). Es pública, gratis y sin
   registro, para vehículos desde 1981, con topes de uso o descargada entera
   para usarla sin límite. Sirve, sobre todo, para los camiones americanos
   que llegan usados a Latinoamérica.
2. **Con el serial del motor**: la marca y el modelo por el formato del
   número, y el rango de años cuando hay tabla, diciendo que es aproximado y
   de dónde sale. Si el número no trae el año, lo dice, y da el camino: la
   placa, o la consulta oficial de la marca, con su enlace.
3. **Con la foto de la placa**: la leemos y explicamos cada dato —el modelo,
   la lista de partes (el CPL, en Cummins), la potencia y la fecha de
   fabricación cuando está—. Es el dato del propio motor: no hace falta el
   permiso de nadie.
4. **Si el motor pasó por nuestra bodega**: su hoja de vida entera, con el
   año, de dónde vino, el video y los papeles (`docs/plan.md` §1). Cada motor
   que traemos agranda la base, y esa base es nuestra.
5. **Y lo cruza con la bodega**: «Tenemos 2 motores como este», con sus
   marquitas. Ahí está el negocio: el buscador le dice al mecánico qué motor
   necesita, y le enseña los nuestros.

**Cómo gana público:** lo básico, gratis y sin registrarse. El informe completo,
por WhatsApp; ~~los precios, solo para talleres registrados, como ya se decidió
(4 dic)~~ los precios, para todos, desde el 16 dic (`docs/estrategia.md` §4). Y
cada consulta dice qué motores busca el gremio: lo que conviene traer.

---

## 4 · Lo que no se puede, dicho claro.

- **Usar las bases de las marcas sin su permiso**: copiarlas, o consultarlas
  con un programa para enseñar lo que dicen. QuickServe de Cummins y las de
  Caterpillar o Detroit son privadas, piden cuenta y las rigen sus
  condiciones; «solo para dar información» sigue siendo usar su base. Lo que
  sí: enlazar a su consulta oficial, como hace Migrando con USCIS, y pedirles
  un acuerdo cuando el negocio crezca. Hay también empresas que venden esos
  datos con licencia, como TecAlliance, que tiene un catálogo para camiones:
  el precio y lo que cubre se preguntan.
- **Las fórmulas de internet para sacar el año de un serial Cummins**: se
  contradicen entre ellas, así que no se usan.
- **Prometer el año de cualquier motor.** El buscador dice lo que se sabe y
  de dónde sale; lo demás, «no se sabe con el serial».

---

## 5 · Por qué le sirve al nombre.

Con el buscador, el nombre deja de ser solo una promesa y se vuelve lo que la
gente hace en la página. Con **Motorigen**, el nombre elegido el 11 dic:
«Sepa de dónde viene su motor: escriba el serial» (`docs/nombre.md`, «El
elegido»). Con Mira Motors o Miramotor, de las vueltas anteriores:
«Mire su motor: escriba el serial».

---

## 6 · ¿Se pueden guardar las bases, o hacer un puente?

Un **puente** es un programa en nuestro servidor que recibe el serial,
pregunta en la página de la marca y devuelve la respuesta dentro de nuestra
plataforma. **Guardar** es bajar la información una vez y tenerla en nuestra
base. Técnicamente, las dos cosas se pueden con cualquier página; lo que
decide es de quién es la información.

| Fuente | Qué da | ¿Es pública? | ¿Guardarla? | ¿Puente? |
|---|---|---|---|---|
| **EPA**, la agencia ambiental de EE. UU. | Cada motor pesado certificado allá, de 1982 a hoy: fabricante, año, familia, modelo, cilindrada, **potencia y torque** y, en los Cummins, su CPL. Desde 2015 son 7.077 versiones: 2.879 de Cummins, 945 de Volvo y Mack, 901 de Detroit, 832 de International y 321 de PACCAR. | **Sí**, gratis y sin cuenta. | **Sí**: se bajó y se leyó en esta revisión (dos archivos de 24 y 21 MB); se pone al día cada tres meses. | No hace falta: se guarda. |
| **vPIC**, de NHTSA, la agencia de seguridad vial de EE. UU. | Por el VIN: marca, modelo, año y motor. Probado desde nuestro servidor: un VIN de Freightliner Cascadia 2017 contestó «Detroit Diesel DD15, 14,8 litros, diésel, 6 cilindros». | **Sí**, gratis, sin cuenta. | **Sí**: se baja entera. | **Sí**, y está probado. |
| **QuickServe Online**, de Cummins | Por el serial: la placa, con la fecha de fabricación, el CPL, el modelo y la potencia. | **No**: es un producto que Cummins vende. Cuenta gratis con límites, y planes de 50 dólares la semana, 200 el mes o 1.200 el año (la captura que mandó el dueño de su tienda). | No: es lo que venden. | Técnicamente sí, entrando con nuestra cuenta; pero sería regalar lo que Cummins cobra. Solo con su permiso por escrito. |
| **Caterpillar** | En parts.cat.com se busca por serial para comprar partes; en su app, SIS2GO, por el serial, los manuales y las partes son gratis y la información de servicio pide suscripción (§8). | En parte. | No. | Solo con su permiso. |
| **Volvo** | No tiene consulta pública por serial: lo que guarda de cada motor va por sus concesionarios; su diagnóstico y su información de servicio, con suscripción (§8). | No. | No. | No. |
| **Detroit, Isuzu** | No tienen consulta pública por serial: van por sus distribuidores. | No. | No. | No. |
| **RUNT**, en Colombia | Con la placa y la cédula del propietario: el número de motor registrado, el chasis, el VIN, y si el motor fue regrabado o repotenciado. | Sí, por placa. | No. | Técnicamente sí, con los datos y el permiso del propietario; sus condiciones se revisan antes. |

**La potencia, que pidió el dueño, sí se puede tener guardada y es nuestra**:
la EPA da la potencia y el torque de cada versión de cada motor, y su
información, por ser del gobierno de EE. UU., se puede usar. Junta con vPIC y
con los motores que pasan por nuestra bodega, es la base de motores más
completa en español que se puede armar sin pedirle permiso a nadie. Tiene
dos límites, dichos claro: cubre lo certificado para EE. UU. —un motor hecho
para Europa o China no sale—, y en el archivo histórico faltan los años 1990
a 1995.

**El año de un serial Cummins sigue siendo de Cummins.** Lo que sí: pagar el
plan anual para el equipo y llenar con él la hoja de vida de cada motor que
traemos, si sus condiciones dejan enseñarle esos datos al comprador (lo lee
el abogado); y, con el tiempo, proponerle un acuerdo a Cummins.

**Que la página de Cummins se vea vieja es la oportunidad** (el dueño: «ni se
lee bien es super obsoleta, con algo tan importante»): la información existe,
pero nadie la presenta bien. La nuestra puede ser la que un mecánico entiende
en su celular, en español.

**Contra los motores robados.** En Colombia, lo robado se consulta por placa
—en el RUNT y en la Policía—, no por número de motor: el motor suelto lo
verifica la DIJIN, en persona. En EE. UU., VINCheck, de NICB (la asociación
de las aseguradoras contra el fraude), revisa un VIN contra los robos que
reportaron las aseguradoras, con cinco consultas al día. Así que el buscador
ayuda, pero no certifica que un motor no sea robado. Lo que sí hace:
enseñar, de cada motor nuestro, sus papeles (la declaración de importación,
la factura, la revisión de la DIJIN) y que su serial cuadra con ellos; y,
con la placa, comparar el motor con lo que dice el RUNT.

---

## 7 · El historial y la referencia por el serial, en diésel y en gasolina.

La pregunta del dueño, el 15 dic (`docs/decisiones.md`):

> «tengo una duda, hay forma de ver tambien el historial o la referencia de
> los motores de vehiculos con el serial del motor o eso no es posible por que
> si no es posible mejor .o hacemos solo  con diesel»

Se entiende como: con el serial, ¿se puede ver también el historial o la
referencia de los motores de los vehículos —los de gasolina, que el 11 dic
dejó para más adelante—? Si no, mejor lo hacemos solo con diésel.

Dos palabras, para que se lean igual:

- **El historial** es lo que le pasó al motor o al vehículo de donde salió:
  si se declaró pérdida total, si se inundó, si fue a chatarra, cuánto
  marcaba el odómetro.
- **La referencia** es qué motor es exactamente: el modelo, la versión, la
  potencia.

**La respuesta corta.** Ninguna base pública guarda el historial de un motor
por su número, ni en diésel ni en gasolina: no apareció ninguna, y los
informes de historial piden el VIN, el número de 17 caracteres de cada
vehículo. Por el serial, solo Cummins guarda algo de los suyos, en su sistema
con cuenta. Lo que hay es el historial del vehículo de donde salió el motor.
La referencia sí se sabe, por un camino distinto en cada uno.

| | Un motor de carro de gasolina, de EE. UU. | Un motor diésel de camión, como un Cummins ISX |
|---|---|---|
| **Lo que trae escrito** | Su número grabado y, por la norma federal contra robos, el VIN del carro —o sus últimos ocho caracteres, en las marcas que ya marcaban así en 1984—. La norma cubre los carros y algunas camionetas y furgonetas de hasta 6.000 libras (unos 2.700 kilos), con excepciones. La etiqueta de emisiones es del carro: la pega su fabricante en el compartimiento del motor. | Su número grabado; la placa de Cummins —en el ISX, sobre la tapa de los balancines— con el serial, el CPL, el modelo y la potencia con sus revoluciones; y la etiqueta de emisiones, que la ley manda pegar al motor mismo, en una pieza que no se cambia en su vida, con la familia del motor y su fecha de fabricación (que también puede ir grabada en otra parte del motor o, en las reglas de antes, guardarla el fabricante). La norma contra robos no cubre los camiones: el motor no lleva el VIN del camión. |
| **La referencia** | Por el VIN completo, en vPIC: el motor con que el carro salió de fábrica (§6). Con solo los últimos ocho caracteres no alcanza: el fabricante y el modelo van en los primeros. | Por su placa y su etiqueta, sin permiso de nadie, con la potencia y el torque de la base de la EPA (§6). Por el serial solo, en QuickServe, con cuenta: la placa con la fecha de fabricación y, desde 2006, la fecha en que empezó su garantía. |
| **El historial** | Por el VIN completo, en NMVTIS, el sistema oficial de títulos de EE. UU.: el título, las marcas que pone cada estado —chatarra, salvamento, inundado—, las pérdidas totales de las aseguradoras, si pasó por un desarmadero y la última lectura del odómetro. No trae las reparaciones. Se pide a un proveedor aprobado; en 2020 costaba de 8 a 12,99 dólares por informe. | Por el serial, solo lo que guarda Cummins (arriba). El del camión de donde salió, si el vendedor da su VIN: NMVTIS incluye camiones, pero puede no traer los comerciales en los estados donde los registra otra oficina. Y los Cummins electrónicos guardan en su computadora las fallas y la información de viaje, que se leen con INSITE, el programa de Cummins que vende su distribuidor; qué trae exactamente se verá con el primer motor. |

**En Colombia, tampoco por el número del motor** (§6): el RUNT se consulta con
la placa y el documento del propietario, y el motor suelto lo revisa la DIJIN,
en persona.

**Lo que dice para el negocio.**

- **El serial no obliga a quedarse en diésel.** En gasolina, el camino es el
  VIN que la ley manda grabar en el motor; en diésel, la placa, la etiqueta y
  la base de la EPA. El buscador puede atender los dos, cada uno por su camino.
- **El motor diésel de camión trae más de sí mismo**: su placa y su etiqueta
  viajan con él, y por eso su hoja de vida se llena aunque no se sepa de qué
  camión salió. En el de carro, la referencia y el historial dependen del VIN
  del carro.
- **Se propone, para la hoja de vida**: pedir siempre el VIN del vehículo de
  donde sale cada motor que se compra en EE. UU. Con él, la hoja de vida
  puede traer el informe de NMVTIS de ese vehículo. ~~Espera el sí del
  dueño.~~ Lo aprobó el 16 dic, cuando se sabe (`docs/estrategia.md`,
  pregunta 29).
- **Lo que decide si entra la gasolina es el negocio.** El 11 dic el dueño
  dijo «mejor un solo nicho» y que la gasolina podía entrar más adelante, en
  repuestos; y el logo, elegido el 16 dic, lleva «MOTORES DIÉSEL
  IMPORTADOS». Se le preguntó (15 dic, `docs/decisiones.md`), y el 16 dic
  escogió solo diésel (`docs/estrategia.md`, pregunta 28).

## 8 · Caterpillar y Volvo.

La pregunta del dueño, el mismo 15 dic, después de ver las pantallas
(`docs/decisiones.md`):

> «y caterpilar no vamos a poder revisar la informacion del motor o volvo?»

Se entiende como: en el buscador y en la hoja de vida, ¿se podrá revisar
también la información de los motores Caterpillar y Volvo, y no solo la de
los Cummins del ejemplo?

**La respuesta corta: sí, por los mismos caminos que un Cummins.** Lo que el
motor trae escrito —su placa y su etiqueta de emisiones— se lee en cualquier
marca, sin permiso de nadie; y si el motor se certificó para EE. UU., la base
de la EPA da su potencia y su torque por la familia que dice la etiqueta.
**En cualquier marca de EE. UU., la etiqueta dice además el año de modelo**,
por norma (§2). Lo que no se puede, igual que con Cummins: el historial del
motor por su número (§7) y usar sin permiso lo que cada marca guarda en sus
sistemas con cuenta (§4).

| | Caterpillar | Volvo (y los Mack MP7 y MP8, que hace el mismo grupo) |
|---|---|---|
| **El número** | Un prefijo de tres caracteres y el número. **El prefijo dice el modelo** (§2): 6NZ o BXS, por ejemplo, son un C15. | En su etiqueta y grabado en el motor. Solo, dice poco. |
| **Lo que trae escrito** | La placa, con el modelo, el serial y el **número de arreglo**: la lista de las piezas con que salió de fábrica, como el CPL de Cummins. En el C15 va sobre la tapa de los balancines o al lado del bloque. Y, si es de EE. UU., su etiqueta de emisiones. | **La etiqueta de información del motor**: el modelo, el año de modelo, la cilindrada, la fecha de fabricación y el serial. Si se pierde, solo un concesionario Volvo la repone —las hay de 1996 en adelante—, con el serial del motor y el VIN del camión. |
| **En la EPA** | Sus motores de camión de 1996 a 2009 —C7, C9, C10, C12, C13, C15, C16, 3126, 3406—, la mayoría con su potencia y su torque; de 2002, 2003, 2005, 2006 y 2009 el archivo trae la familia sin la potencia. | De 1996 a hoy: los D12 de antes y los D11, D13 y D16, con los MP7 y MP8 de Mack; desde 2015, 945 versiones (§6). |
| **Lo que guarda la marca** | Su app, SIS2GO: por el serial de cada equipo Cat, los manuales de operación y la lista de partes, gratis; la información de servicio, con suscripción mensual o anual, con el precio de cada país en la tienda de apps. Falta probarla con el serial de un motor de camión. En Colombia, su distribuidor oficial es Gecolsa. | No tiene consulta abierta por serial: lo que guarda de cada motor lo piden sus concesionarios, como la etiqueta de repuesto. Su programa de diagnóstico, Premium Tech Tool, lee y borra los códigos de falla de la computadora de los camiones Volvo desde 1998 y de los Mack; se paga con suscripción, como su información de servicio. |

**Caterpillar dejó los camiones de Norteamérica en 2010.** Lo anunció en
junio de 2008, después de los problemas de sus motores de 2007, y quedó
Cummins como el único fabricante independiente de motores pesados allá
(Transport Topics). En la base de la EPA, su último motor de camión es de
2009. Así que **los Caterpillar de camión que se consiguen usados son de 2009
o de antes**.

**Un motor hecho para Europa no sale en la EPA**, sea Volvo o de otra marca:
se certificó allá, con otras normas (§6).

**Lo que dice para el negocio.**

- **El buscador sirve para las grandes marcas del camión americano por la
  misma puerta**: la foto de la etiqueta y de la placa es la entrada más
  completa en cualquiera de ellas, porque la etiqueta de EE. UU. dice el año
  de modelo y la familia, y con la familia sale la potencia de la EPA.
- **Con el serial solo**, el Caterpillar dice más que el Cummins —su prefijo
  dice el modelo—, y el Volvo, menos.
- **Por el serial, con cuenta**: Cummins tiene QuickServe y Caterpillar su app
  SIS2GO; Volvo, sus concesionarios. Ninguna se copia ni se consulta con un
  programa sin su permiso (§4).
- **En la hoja de vida de cada motor que traemos, de cualquier marca**: la
  foto de la placa y la de la etiqueta y, si el dueño dice que sí, el VIN del
  camión de donde salió (§7).

**Lo que decidió el 16 dic.** El radar arranca con Cummins, Isuzu, Caterpillar y
Detroit Diesel; las marcas de Europa y de China no se publican, y Volvo quizás
más adelante («estas no las publiquemos, quizas volvo pero no es mucho»;
`docs/estrategia.md`, dato 10).

---

## 9 · La consulta, a cambio de un mensaje de WhatsApp.

**Propuesta y decidida el 17 dic 2026.** Él pidió que la
consulta traiga base de datos: antes del resultado, un dato o que sigan a
Motorigen, rápido y útil también para el camionero que no tiene Instagram
(`docs/decisiones.md`, 17 dic).

**Por qué WhatsApp, y no un formulario ni un «síganos».** Lo tiene todo el
gremio, también el camionero. Seguir una página no se puede comprobar y no deja
el número; un mensaje de WhatsApp sí: es el número de verdad, sin escribirlo, y
es por donde se le vende después.

**Cómo va, en tres toques:**

1. Escribe el serial o el VIN, o sube la foto de la placa.
2. La página le dice lo primero, gratis, para que vea que funciona: la marca y
   el modelo, y si tenemos uno así. Lo que vale —el año, la potencia y de dónde
   viene— va en el informe, por WhatsApp.
3. «Recibir el informe» abre su WhatsApp con el mensaje ya escrito y un código
   («Quiero el informe del serial 00000000 · K7P2»). Lo envía, y le llega el
   informe: una tarjeta, como las del manual, para guardarla o mandársela a su
   cliente. Con el código, la página se lo enseña también.

**Nos escriben ellos primero** (17 dic: «no es mejor que nos escriban primero
para evitar bloqueos de whatsapp?»). El botón no manda nada desde Motorigen:
abre el WhatsApp de la persona con el mensaje ya escrito, y lo envía ella.
Motorigen le contesta en ese chat, en las 24 horas que WhatsApp deja contestar
libremente.

**Después, en el mismo chat y con botones, sin escribir:**

- «¿Usted es…?» Mecánico · Taller · Camionero · Planta eléctrica.
- «¿Le avisamos cuando llegue un motor como este?» Sí · No. El aviso le llega
  solo a quien tocó «Sí», por el WhatsApp oficial y con plantilla, un mensaje
  que WhatsApp revisa antes (17 dic).
- La invitación al canal de WhatsApp de «Llegadas de la semana»
  (`docs/plan.md` §3), sin obligación.

**Lo que queda en el CRM:** su número y su nombre de WhatsApp, el motor que
consultó, qué es y si quiere avisos. Cada consulta dice además qué motores
busca el gremio: lo que conviene traer (§3).

**El informe dice lo que se sabe y de dónde sale** (§1): lo que no se sabe con
el serial, lo dice y da el camino. Nunca un año adivinado.

**Lo que cuida:** un tope de consultas por número al día, para que nadie se
lleve la base; y junto al botón, el aviso de datos personales (Ley 1581 de
2012), que revisa el abogado.

**Lo que no cambia:** mirar los motores sigue sin pedir nada (pregunta 8 de
`docs/estrategia.md`).

---

## Fuentes.

Consultadas el 11 dic 2026:

- Cummins: [QuickServe Online](https://qsol.cummins.com/info),
  [dónde está el serial](https://quickserve.cummins.com/calibration/finding_esn.html)
  y [la fecha de inicio de la garantía en QuickServe](https://quickserve.cummins.com/info/qsol/news/wrnty_start_date.html).
  Las fórmulas que se contradicen: [The Diesel Store](https://www.thedieselstore.com/blog/cummins-engine-serial-number-lookup)
  y [un foro](https://groups.google.com/g/acrepisu/c/FHcXOagZA0o).
- Caterpillar: [Highway and Heavy Parts, los prefijos](https://highwayandheavyparts.com/blog/a-guide-to-caterpillar-esns-finding-your-engine-serial-number-formatting-and-prefixes/)
  y [Friday Parts, el año de un Caterpillar](https://www.fridayparts.com/blog/what-year-is-my-caterpillar).
- Detroit Diesel: [Diesel Pro](https://dieselpro.com/blog/finding-your-detroit-diesel-engine-serial-number/)
  y [el manual del operador de la Serie 60](https://manualslib.com/manual/737897/Detroit-Diesel-60.html?page=24).
- Isuzu: [preguntas frecuentes de Isuzu](https://www.isuzuengines.com/faqs/).
- El VIN: [49 CFR 565.15](https://www.law.cornell.edu/cfr/text/49/565.15);
  [vPIC, de NHTSA](https://vpic.nhtsa.dot.gov/api/) y
  [qué es vPIC](https://vpic.nhtsa.dot.gov/about).
- La etiqueta de emisiones: [40 CFR 86.095-35](https://www.law.cornell.edu/cfr/text/40/86.095-35),
  párrafo (a)(3)(iii)(D).
- TecAlliance, con camiones: [Tyrepress](https://tyrepress.com/2018/07/tecalliance-additions-make-it-ultimate-in-technical-data).
- La EPA: [los datos de certificación](https://www.epa.gov/compliance-and-fuel-economy-data/annual-certification-data-vehicles-engines-and-equipment),
  con la [hoja de 2015 a hoy](https://www.epa.gov/system/files/documents/2026-03/heavy-duty-gas-and-diesel-engines-2015-present.xlsx)
  y el [archivo de 1982 a 2016](https://www.epa.gov/sites/default/files/2018-11/heavy-duty-gas-and-diesel-engines-archive1982-2016.zip).
- vPIC: [la API](https://vpic.nhtsa.dot.gov/api/), probada el 11 dic con un
  VIN de Freightliner.
- Caterpillar: [buscar partes por serial (blog de Cat)](https://www.cat.com/en_US/blog/top-tips-to-finding-the-right-parts.html)
  y [SIS 2.0, con cuenta (guía de Toromont)](https://toromontcat.com/docs/default-source/toromont-solutions-toolbox/pcc/pcc_how-to-use-sis_en_guide.pdf).
- El RUNT: [su instructivo de la consulta de automotores](https://www.runt.gov.co/sites/default/files/RUNT.I.541%20Instructivo%20Consulta%20Automotores%20V2_CIUDADANOS.pdf)
  y [cómo saber si un carro tiene reporte de robo (Alcaldía de Bogotá)](https://bogota.gov.co/mi-ciudad/seguridad/como-saber-si-un-carro-o-moto-tiene-reporte-de-robo-en-bogota).
- VINCheck: [NICB](https://www.nicb.org/node/16).

Consultadas el 15 dic 2026, para §7:

- NMVTIS: [para los compradores](https://vehiclehistory.bja.ojp.gov/nmvtis_consumers)
  y [sus preguntas frecuentes](https://vehiclehistory.bja.ojp.gov/faq/list):
  lo que trae, los camiones y el precio.
- Que los informes de historial piden el VIN:
  [NerdWallet](https://www.nerdwallet.com/article/loans/auto-loans/check-car-history).
- La norma contra robos: [49 CFR 541.3](https://www.law.cornell.edu/cfr/text/49/541.3),
  a qué vehículos aplica, y [49 CFR 541.5](https://www.law.cornell.edu/cfr/text/49/541.5),
  el VIN en el motor.
- Las etiquetas de emisiones: la del carro,
  [40 CFR 86.1807-01](https://www.law.cornell.edu/cfr/text/40/86.1807-01);
  la del motor pesado, [40 CFR 86.095-35](https://www.law.cornell.edu/cfr/text/40/86.095-35),
  párrafo (a)(3), y [40 CFR 1036.135](https://www.law.cornell.edu/cfr/text/40/1036.135).
- Cummins: la placa del ISX, en
  [dónde está el serial](https://quickserve.cummins.com/calibration/finding_esn.html);
  lo que QuickServe muestra por serial, en
  [la fecha de inicio de la garantía](https://quickserve.cummins.com/info/qsol/news/wrnty_start_date.html);
  y [INSITE](https://qsol.cummins.com/info/qsol/products/infoandtools/insite.html).

Consultadas el 15 dic 2026, para §8:

- Caterpillar: [el serial y el número de arreglo de un C15 (Mitchell 1)](https://mitchell1.com/shopconnection/why-is-a-caterpillar-engine-arrangement-number-critical-to-efficiency/);
  [su app SIS2GO](https://www.cat.com/en_US/support/maintenance/sis2go-app.html)
  y [su guía de inicio (Carter Machinery)](https://www.cartermachinery.com/wp-content/uploads/2023/03/SIS2GO-Quick-Start-Guide.pdf);
  [su salida de los motores de camión (Transport Topics, 16 jun 2008)](https://www.ttnews.com/articles/caterpillar-exits-us-truck-market);
  y [Gecolsa, su distribuidor oficial en Colombia (Alcaldía de Cali)](https://www.cali.gov.co/publicaciones/182278/secretaria-de-infraestructura-fortalece-alianzas-y-visita-a-la-distribuidora-oficial-de-caterpillar-en-colombia/).
- Volvo: [la etiqueta del motor y quién la repone (su boletín FSB 210-046, de 2018, en NHTSA)](https://static.nhtsa.gov/odi/tsbs/2018/MC-10145222-9999.pdf);
  [Premium Tech Tool](https://www.volvotrucks.us/parts-and-services/services/premium-tech-tool/)
  y [sus suscripciones](https://volvotrucks.us/parts-and-services/services/resources/).
- La EPA: los archivos de §6, leídos otra vez para Caterpillar, Volvo y Mack.
- El año de modelo en la etiqueta: [40 CFR 86.095-35](https://www.law.cornell.edu/cfr/text/40/86.095-35),
  párrafo (a)(3)(iii)(H), y [40 CFR 1036.135](https://www.law.cornell.edu/cfr/text/40/1036.135),
  párrafo (c)(8).
