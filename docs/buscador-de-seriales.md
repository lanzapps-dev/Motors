# El buscador de seriales: «Mira tu motor».

La idea es del dueño, el 11 dic 2026 (`docs/decisiones.md`):

> «me gusta miramor, pero tu crees que podemos montar un buscador de seriales,
> donde puedan los clientes ver con el serial el año del motor? asi podemos
> ganarnos el publico, motoorigen o compramotores, pero con la herramienta de
> poder revisar ganariamos, piensalo bien ya hay programas por marcas, seria
> buscar esas bases de datos solo para dar informacion de consultas»

**Estado: propuesta; espera la decisión del dueño.** Se construye en la etapa
de la página web (`docs/plan.md` §6), y antes de lanzarlo lo revisa el abogado
(§11 del plan).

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
| **Caterpillar** | Tres caracteres y siete cifras. | El prefijo dice el modelo y la fábrica: 6NZ, por ejemplo, es un C15. | Cada prefijo se fabricó entre unas fechas: da un rango, no el año. Las tablas las publican vendedores de repuestos; el año exacto lo tiene Caterpillar. |
| **Detroit Diesel Serie 60** | Empieza por 06R. | Que es una Serie 60. | Por rangos de números, aproximado. El exacto lo tiene Detroit. |
| **Isuzu** (NKR, NPR) | Estampado en el bloque. | Poco: el modelo va en una etiqueta en la tapa de válvulas. | No viene en el número: Isuzu remite a su distribuidor. |
| **El camión, por su VIN** | 17 caracteres. | La marca, el modelo y la fábrica. | **Sí: la posición 10 es el año del modelo**, por norma federal de EE. UU. Y la base pública de NHTSA dice el motor con que salió, cuando el fabricante lo reportó. |

**La placa también lo dice, a veces.** En EE. UU., la etiqueta de emisiones
de los motores diésel pesados lleva el mes y el año de fabricación, salvo que
el fabricante guarde ese registro aparte (40 CFR 86.095-35).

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

**Cómo gana público:** lo básico, gratis y sin registrarse. El informe
completo, por WhatsApp; los precios, solo para talleres registrados, como ya
se decidió (4 dic). Y cada consulta dice qué motores busca el gremio: lo que
conviene traer.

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

Con el buscador, **Miramotor** deja de ser solo una promesa y se vuelve lo que
la gente hace en la página: «Mire su motor: escriba el serial»
(`docs/nombre.md` §0).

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
