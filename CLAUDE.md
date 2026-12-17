# CLAUDE.md — Motors

**Idioma: todo en español, siempre.** Cada cosa que se le escribe al dueño va
en español, sin excepción: lo que se está haciendo, los avisos de avance, las
preguntas y sus opciones, los resultados y la descripción de cada comando
(pedido del dueño, 22 oct 2026: «todo en español; guarda esto para toda la
cuenta y siempre»). `.claude/settings.json` fija lo mismo con
`"language": "spanish"`.

Guía para que cualquier sesión de Claude Code entienda el proyecto sin
explorarlo desde cero. Si algo aquí contradice al código, manda el código y
esto se corrige.

## 1 · Qué es esto

**El nombre es Motorigen**, motor y origen (elegido el 11 dic 2026; falta que
un abogado de marcas confirme que se puede registrar). El repositorio sigue
llamándose Motors, su nombre de trabajo. Es un negocio propio del dueño,
aparte de Lanzapps y de Migrando, que se construye desde cero (4 dic 2026:
«no tiene nada todo lo vamos a empezar a construir»).

Trae motores diésel importados de Estados Unidos, Europa y China —sobre todo
Cummins de camión, también otras referencias como los de los NKR y NPR, y
de generador, como el KTA38 (16 dic)—, y
vende también partes de motor, cajas y diferenciales cuando los hay, en
Colombia, en Latinoamérica (Panamá, Costa Rica, Nicaragua, Venezuela…) y
también en EE. UU. Es usado y, desde el 16 dic, también remanufacturado (el
11 dic: «todo es usado»); por ahora, diésel, y más adelante pueden entrar
repuestos de gasolina (11 dic). **El foco son los
talleres y los mecánicos**, que ya tienen el contacto con el cliente y su
confianza y compran con precio especial; el camionero también puede usar la
plataforma, pero no es el foco. No son distribuidores autorizados de ninguna
marca, y tienen empresa en Colombia y en EE. UU. Sus palabras, enteras, en
`docs/decisiones.md`.

**Lo primero es la confianza** (el dueño: «lo maximo que debemos priorizar es
la confianza, por eso se debe de ver como algo muy profesional»). Todo lo que
se construya se mide con esa vara, y con lo que un mecánico debe pensar al ver
la marca: **«con ellos no quedo mal»** (4 dic 2026).

**El plan está en `docs/plan.md`**: la idea central —cada motor llega con su
hoja de vida, comprobable con su serial o el QR de su placa—, para quién, cómo
se llena el registro, las ocho etapas en el orden del dueño, lo que hay que
confirmar con un abogado y las preguntas del negocio. Manda sobre cualquier
idea suelta que lo contradiga; lo que cambie, se cambia ahí.

## 2 · El orden (el dueño, 4 dic 2026)

«lo primero es que quiero explicarte de que es el negocio para que empecemos a
crearlo desde el nombre, luego el logo, el manual de marca, luego la pagina web
muy dinamica y moderna, el crm, luego la app y publicar todo»:

1. El negocio — hecho el 4 dic: el plan y 16 respuestas. Lo que falta se
   pregunta en su etapa (`docs/plan.md` §12).
2. El nombre — hecho el 11 dic: **Motorigen** («Motorigen me gusta… suena a
   original»), con su frase, «Original desde su origen.», y lo que sigue: los
   dominios, las redes y el abogado (`docs/nombre.md`, «El elegido»). Seis
   vueltas antes, en el mismo archivo: 4 dic, Probo, con Certo y Torka; 11 dic,
   siete más, con Impronta recomendada, de las que marcó Impronta, Franca y
   Torka; el mismo 11 dic, con el .com sí o sí y al estilo Lanzapps,
   Miramotor recomendada («Mira tu motor»), que le gustó; y, también en
   inglés, Miramotor con su versión Mira Motors. Después pidió pensarlo con
   todo el contexto (EE. UU., los repuestos, la gasolina después, todo usado
   y el buscador): **Mira Motors**, escrito Miramotors, si se compra
   miramotors.com; si no, Miramotor. Y la sexta, con el .com al precio
   normal, el diésel sí y «un nombre muy creativo»: **Motorigen** (motor y
   origen), con Franca Diesel e Importamotor de respaldo. Con el buscador de
   seriales (`docs/buscador-de-seriales.md`).
3. **El logo** — **elegido el 16 dic, entre tres conceptos: la placa de
   origen** («si creo que la A es la mejor»), con
   «MOTORES DIÉSEL IMPORTADOS» siempre al lado del nombre (11 dic: «que es de
   motores y no de motos»), en siete usos (`docs/logo.md`,
   `marca/propuesta/`). El color quedó el 16 dic, con la luz de cada motor
   como en las subastas de EE. UU. (`docs/estado.md`), dibujada el 15 dic a
   su pedido en seis pantallas (§5) y aprobada el 16 («siii me gusta»); a la
   primera línea (`docs/linea.md`) le había dicho «No» el 12 dic. Faltan el
   abogado de marcas y los archivos finales. Y una idea suya del 12 dic, por
   decidir: los repuestos por motor y quién los tiene cerca
   (`docs/repuestos.md`). Y el 15 dic, solo en imagen, cómo se vería el
   inicio de la página y del app con el radar de motores y la consulta por
   serial (`marca/propuesta/usos/`, 17 y 18; `docs/decisiones.md`): no se
   construye todavía. Antes, el 12 dic le gustó y el 15 dijo «por ahora no
   esta confirmado ni el logo»; el 16 pidió otras dos opciones igual de
   pensadas y eligió entre las tres —A, la placa de origen; B, el bloque;
   C, la marca de embarque—, del 19 al 24 en `marca/propuesta/usos/`
   (`docs/logo.md`, «Los tres conceptos»).
4. El manual de marca — **hecho el 16 dic** (`docs/manual.md`): en dos partes,
   la marca y el día a día —las fotos y el video de cada motor, la voz y las
   plantillas de WhatsApp y Marketplace—, y de usted. Vive en `marca/manual/`
   —la página, el PDF y las plantillas—, y su fuente, en
   `marca/tokens/motorigen.json`.
5. La página web — **su estrategia, decidida el 16 dic** (`docs/estrategia.md`):
   lo nuestro primero y, si no lo tenemos, los aliados certificados y el
   encargo; hasta tres precios por motor; separar, pagar el resto al recibirlo y
   el seguimiento; las cuentas y el CRM. Contestadas todas sus preguntas —la
   41, el 17 dic—; con eso, se construye una vez. Y la consulta del serial, a
   cambio de un mensaje de WhatsApp que envía el cliente (17 dic,
   `docs/buscador-de-seriales.md` §9). Y el 17 dic, antes del código, tres
   opciones del inicio —A, el tablero; B, el origen; C, la vitrina— en
   `marca/propuesta/inicio/`: **escogió la A, el tablero**, el mismo día.
6. El CRM.
7. La app.
8. Publicar todo.

## 3 · Cómo se trabaja con el dueño

- **Las decisiones se preguntan y se apuntan.** Lo que es suyo decidir se le
  pregunta en el chat, una por una, con opciones para seleccionar —la
  ventana de preguntas, con la recomendada primero— y sin hacerlo escribir,
  salvo que su respuesta sea otra (4 dic: «las preguntas me las puedes ir
  lanzando aca como hacemos siempre»; 16 dic, al recibir 36 juntas: «hazme
  una por una con las opciones recomendadas como siempre» y «pero con
  opciones que solo sea seleccionar no me pongas a escribir a menos que la
  respuesta sea otra»); nunca se decide por él. Cada respuesta va el mismo
  día, con sus palabras, a `docs/decisiones.md`, y se publica en `main`.
- **En lo creativo** (el nombre, el logo, los textos, el diseño), lo que dice
  son ideas y objeciones, no un texto para montar tal cual. Ante una objeción
  se mira el conjunto, se le propone **una** solución pensada —en texto, sin
  montar nada—, se define con él y solo entonces se ejecuta, una vez. Una idea
  nueva no se pone encima de lo que ya estaba bien. Sin prisa: prefiere una
  propuesta bien razonada a muchas versiones montadas.
- **Lo técnico se explica en palabras sencillas**, definiendo cada término.
- **Lo que se lee con esfuerzo se deja escrito** en el `.md` que le toca, en la
  misma tanda: la próxima sesión lo encuentra hecho.
- **Lo que una sesión deja a medias para otra va en `docs/en-curso.md`**: si
  existe, se lee antes que nada; lo que se termina se tacha ahí y va a su
  sitio, y cuando no queda nada, el archivo se borra.

## 4 · Reglas que no se rompen

- **El repositorio es público por ahora** (el dueño, 4 dic 2026: «dejalo
  publico mientras no hay problema luego lo cambio»). Lo que se sube lo puede
  leer cualquiera: **ninguna llave, contraseña, token ni dato de un cliente
  entra al repositorio**. Las llaves van en las variables de entorno de Vercel
  y Supabase, nunca en un archivo.
- **Nada inventado.** Ni opiniones, ni cifras, ni certificaciones, ni fotos que
  no sean del motor de verdad: la confianza es el producto, y una sola mentira
  la rompe.
- **Lo malo se dice igual de claro que lo bueno.** Cada motor lleva sus
  marquitas —cómo arranca, cómo viene, si está completo, si tiene garantía,
  para qué sirve y qué papeles lleva— en el mismo orden, con las mismas
  palabras y a la misma vista (`docs/plan.md` §1). Ninguna se esconde.
- **Los textos, súper concretos y sinceros** (el dueño, 4 dic: «que desde el
  diseño y cada boton o color genere confianza, los textos super concretos,
  sinceros y generando confianza tambien»). Al cliente se le habla de usted
  (16 dic, `docs/manual.md`).
- **El precio, a la vista de todos, y debajo el de mecánicos y talleres**
  (16 dic: «el precio lo ven todos, pero tambien abajo sale el precio con
  descuento para los mecanicos, como hacen los almacenes»). Lo paga quien se
  inscribió como mecánico o taller: el 5 % menos, en todos los motores
  menos en los encargos, que ya cuestan un 20 % menos para todos, y el 20 %
  menos en el envío. En los de un aliado, el precio lo pone él y Motorigen
  cobra el 15 %, que el cliente paga al separar (`docs/estrategia.md`,
  preguntas 9, 11 y 25, y sus datos). ~~Solo para los talleres registrados
  (4 dic).~~ Cada motor lleva hasta tres precios: sin probar, prendido y
  con garantía (pregunta 37).
- **La marca sale de su manual** (`marca/manual/`, 16 dic): los colores, las
  letras y las medidas, de `marca/tokens/motorigen.json`, y cada pantalla,
  plantilla o papel los lee de ahí. El verde, el amarillo y el rojo son solo de
  la luz de cada motor.
- **Nos escriben ellos primero** (17 dic: «no es mejor que nos escriban primero
  para evitar bloqueos de whatsapp?»). Motorigen contesta en el chat que abrió
  el cliente; escribe primero solo en los dos seguimientos (pregunta 62) y en el
  aviso de llegada a quien dijo «Sí», por el WhatsApp oficial y con plantillas.
- **Lo nuestro primero** (16 dic: «primero vendemos lo de nosotros, aunque no
  este alla»). Si Motorigen tiene el motor —en la bodega, en otra ciudad o en
  camino—, se vende el nuestro con su transporte; los aliados y el encargo salen
  solo cuando no lo tenemos (`docs/estrategia.md` §2).
- **Las marcas ajenas solo describen.** No son distribuidores autorizados de
  ninguna marca (4 dic: «No»): Cummins, Isuzu y las demás se nombran para
  decir qué motor es o a qué camión le sirve; nunca en el nombre ni en el
  logo, ni como si fuéramos su distribuidor.

## 5 · Tecnología (4 dic 2026)

«La de Migrando»: Next.js (las páginas), Supabase (los datos, las cuentas y
los archivos) y Vercel (la publicación), los mismos servicios que ya usa el
dueño, sin copiar el código de Migrando. Todavía no hay código: llega con la
etapa de la página web.

## 6 · Git

- Se trabaja y se publica directo en `main` (4 dic 2026: «Directo a main»).
- Commits en español: titular en una línea y cuerpo que explica el porqué.
  Nada de identidad del modelo en commits ni código.

## 7 · Mapa

- `docs/plan.md` — el plan, versión 1.2.
- `docs/decisiones.md` — lo decidido, con lo que falta preguntar arriba.
- `docs/nombre.md` — la etapa 2: el nombre elegido, Motorigen, lo que dice y
  su frase, lo que sigue con él, la plataforma de marca, las seis vueltas y
  cómo se revisaron los dominios, para repetirlo.
- `docs/logo.md` — la etapa 3: el logo, elegido el 16 dic entre tres
  conceptos —la placa de origen—, sus versiones y sus usos, cómo está hecho,
  lo que se descartó y por qué, y lo que sigue.
- `docs/linea.md` — la línea de color, primera versión (12 dic), a la que el
  dueño dijo «No»: los colores con su contraste, las cuatro marcas de las
  marquitas, «Por probar» y las pantallas —la vitrina, la hoja de vida y el
  celular—, con cómo están hechas.
- `docs/estado.md` — el estado de cada motor, como en las subastas de EE. UU.
  (aprobado el 16 dic): lo que hacen las subastas, con sus
  fuentes, y la luz de cada motor con sus cuatro testigos; y, del 15 dic,
  cómo se ve, en seis pantallas (§5).
- `docs/repuestos.md` — los repuestos por motor y quién los tiene cerca (idea
  del dueño, 12 dic): la propuesta, los vendedores certificados, lo que pide
  la ley y la pregunta de quién vende en la página, contestada el 16 dic.
- `docs/estrategia.md` — la estrategia de la página, decidida el 16 dic: lo
  nuestro primero y, si no lo tenemos, los aliados certificados y el encargo; lo
  que dice del origen; el registro, los tres precios y las cuentas; separar y
  pagar al recibir; el viaje de lo que viene; lo que dice la ley del consumidor;
  lo que le pide al CRM; y las preguntas y las dudas al dueño (§11 y §12),
  todas contestadas (la 41, el 17 dic). Y las quince dudas del CRM y de la
  cuenta del cliente, del 17 dic (§13, preguntas 70 a 84), con lo que va sin
  preguntar.
- `docs/manual.md` — la etapa 4: la propuesta del manual de marca, aprobada y
  hecha el 16 dic, en dos partes —la marca y el día a día—, y lo que se le
  preguntó.
- `docs/cliente.md` — el cliente que hay que atraer: dónde busca, de qué
  desconfía, qué le pide el tránsito, la garantía de la ley y qué le da
  seriedad (11 dic).
- `marca/` — los archivos del logo: `propuesta/` (los SVG, los siete usos,
  del 7 al 10 las pantallas de la primera línea, del 11 al 16 las de la luz
  y, el 17 y el 18, el inicio de la página y del app con el radar y la
  consulta; y del 19 al 24, los tres conceptos de logo, con la A elegida,
  hasta que estén los finales; e `inicio/`, las tres opciones del inicio, del
  17 dic, con la A elegida), `manual/` (el manual de marca: la página, el
  PDF, las plantillas en PNG y los textos de WhatsApp), `tokens/` (la fuente
  de la marca: los colores, la luz, las letras y las medidas, de la que leen
  la página, el CRM y la app), `herramientas/` (los programas que los
  dibujan), `letras/` (Barlow, con su licencia) y `LEEME.md` (cómo volver a
  sacarlos).
- `docs/buscador-de-seriales.md` — la idea del dueño del 11 dic: qué dice el
  serial de cada marca, de dónde sale cada dato y qué se puede montar; y, del
  15 dic, el historial y la referencia por el serial, en diésel y en
  gasolina (§7), y Caterpillar y Volvo (§8); cómo se consulta, decidido el
  16 dic; y la consulta a cambio de un mensaje de WhatsApp (§9, 17 dic).
- `README.md` — la portada del repositorio en GitHub.
