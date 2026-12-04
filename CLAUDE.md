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

**Motors es el nombre de trabajo** de un negocio propio del dueño, aparte de
Lanzapps y de Migrando, que se construye desde cero (4 dic 2026: «no tiene
nada todo lo vamos a empezar a construir»). El nombre de verdad es la etapa 2.

Trae motores diésel importados de Estados Unidos, Europa y China —sobre todo
Cummins de camión, también otras referencias como los de los NKR y NPR—,
usados y remanufacturados, y los vende a camioneros, talleres y mecánicos de
Colombia y de Latinoamérica (Panamá, Costa Rica, Nicaragua, Venezuela…). Sus
palabras, enteras, en `docs/decisiones.md`.

**Lo primero es la confianza** (el dueño: «lo maximo que debemos priorizar es
la confianza, por eso se debe de ver como algo muy profesional»). Todo lo que
se construya se mide con esa vara.

**El plan está en `docs/plan.md`**: la idea central —cada motor llega con su
hoja de vida, comprobable con su serial o el QR de su placa—, para quién, cómo
se llena el registro, las ocho etapas en el orden del dueño, lo que hay que
confirmar con un abogado y las preguntas del negocio. Manda sobre cualquier
idea suelta que lo contradiga; lo que cambie, se cambia ahí.

## 2 · El orden (el dueño, 4 dic 2026)

«lo primero es que quiero explicarte de que es el negocio para que empecemos a
crearlo desde el nombre, luego el logo, el manual de marca, luego la pagina web
muy dinamica y moderna, el crm, luego la app y publicar todo»:

1. **El negocio** — en curso: el plan está escrito y esperan sus respuestas a
   las preguntas de `docs/plan.md` §12.
2. El nombre.
3. El logo.
4. El manual de marca.
5. La página web.
6. El CRM.
7. La app.
8. Publicar todo.

## 3 · Cómo se trabaja con el dueño

- **Las decisiones se preguntan y se apuntan.** Lo que es suyo decidir se le
  pregunta con opciones, la recomendada primero; nunca se decide por él. Cada
  respuesta va el mismo día, con sus palabras, a `docs/decisiones.md`, y se
  publica en `main`.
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
- **Las marcas ajenas solo describen.** Cummins, Isuzu y las demás se nombran
  para decir qué motor es o a qué camión le sirve; nunca en el nombre ni en el
  logo, ni como si fuéramos su distribuidor autorizado, mientras el dueño no
  confirme que lo son (`docs/plan.md` §12, pregunta 6).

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

- `docs/plan.md` — el plan, versión 1.
- `docs/decisiones.md` — lo decidido, con lo que falta preguntar arriba.
- `README.md` — la portada del repositorio en GitHub.
