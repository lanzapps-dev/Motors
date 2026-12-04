# Las decisiones del dueño

La memoria de lo que el dueño decidió para Motors, con sus palabras. Como en
sus otros proyectos (pedido del dueño, 22 oct 2026: «cuando sean decisiones
pregúntame con las opciones y siempre guárdalo en tu memoria»):

- Lo que es del dueño decidir se le pregunta con opciones, la recomendada
  primero, y nunca se decide por él.
- Cada respuesta se apunta aquí el mismo día —fecha, la pregunta, lo que dijo
  entre comillas y a qué afecta— y se publica en `main`. Este archivo es la
  memoria: el contenedor de cada sesión se borra y el repositorio no.
- Si una decisión nueva cambia una vieja, la vieja se queda tachada con la
  fecha del cambio, no se borra.

---

## Por decidir

- **El negocio, en detalle.** Las 16 preguntas de `docs/plan.md` §12 (4 dic
  2026), esperando sus respuestas. Con ellas se ajusta el plan y empieza el
  nombre.
- **El repositorio, privado.** Eligió hacerlo privado y después dijo que lo
  cambia él (abajo, 4 dic). Se hace en GitHub: Settings → General → Change
  repository visibility. La sesión no puede.

---

## 4 dic 2026 · El arranque

**Qué es Motors.** Se le preguntó si era una app para un cliente, la sucesora
de Carros o un negocio propio aparte. Eligió **«Negocio propio aparte»**, y
añadió: «no tiene nada todo lo vamos a empezar a construir». Afecta a todo: no
se copia código de Lanzapps, de Migrando ni de Carros.

**El negocio, en sus palabras.** Lo escribió al preguntarle a qué se dedica:

> «quiero que me ayudes a pensar como hacer el negocio, es para vender motores
> que traemos diesel en su mayoria de camiones de marca cummins pero tambien
> otras referencias, como nkr npr, pero no se como atraer a los clientes para
> que se registren, sean camioneros o talleres y mecanicos. debe ser algo
> moderno pues todo el mundo tiene un monton de nombres largos logos con
> camiones y un monton de cosas, son importandos, tanto de estados unidos como
> europa y china, quiero cambiar el contexto, no solo va a ser en colombia
> tambien latinoamerica otros paises necesitan esos motores como panama costa
> rica nicargaua y a donde se pueda llevar remanofacturados ymotores usados
> como en venezuela, hazme preguntas para ver que podemos hacer, analiza algo
> muy bueno muy muy creativo que genere confianza tambien pues es algo de mucha
> confianza y voz a voz entre el gremio pero debemos conseguirlo, tambien algo
> como donde puedan pagar, luego ver la garantia la prueba el serial y hasta la
> ubicacion de su servicio por si se envia a donde estan ellos ubicados. lo
> maximo que debemos priorizar es la confianza, por eso se debe de ver como
> algo muy profesional»

Afecta a: el plan entero (`docs/plan.md`).

**El orden.** «lo primero es que quiero explicarte de que es el negocio para
que empecemos a crearlo desde el nombre, luego el logo, el manual de marca,
luego la pagina web muy dinamica y moderna, el crm, luego la app y publicar
todo». Y después: «tu trabaja en todo el plan». Afecta a: `CLAUDE.md` §2 y
`docs/plan.md`.

**Qué se construye primero.** Entre el plan, el sitio público y el sistema
interno, eligió **«El plan»** (la recomendada): se le propone por escrito qué
es Motors, para quién, qué piezas lleva y en qué orden; se ajusta con él y
entonces se construye. Afecta a: `docs/plan.md`.

**La tecnología.** Eligió **«La de Migrando»** (la recomendada): Next.js,
Supabase y Vercel, los mismos servicios, sin copiar su código. La otra opción
era compararle alternativas antes. Afecta a: `CLAUDE.md` §5.

**Cómo se guardan los cambios.** Eligió **«Directo a main»** (la recomendada),
como en Migrando. La otra era trabajar por ramas. Afecta a: `CLAUDE.md` §6.

**El repositorio, público por ahora.** Estaba público, y los otros cuatro
repositorios del dueño son privados. Eligió **«Hacerlo privado»** (la
recomendada), pero GitHub no deja cambiarlo desde la sesión. Después:
«dejalo publico mientras no hay problema luego lo cambio». Afecta a:
`CLAUDE.md` §4 (ninguna llave ni dato de un cliente entra al repositorio).
