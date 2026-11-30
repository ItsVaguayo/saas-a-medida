# Fases en el OS de Custom Soft Lab

Cada proyecto tiene en el OS (os.customsoftlab.com, ficha del Trabajo) un mapa de fases con su porcentaje, y el cliente ve ese avance. El OS lo saca de un fichero Markdown que se importa a mano. Ese fichero no se escribe: lo genera `scripts/fases.py` juntando dos cosas que ya están en el repo.

- `docs/fases-base.md`: demo, infraestructura y entrega. Plantilla en `assets/docs/fases-base.md`. Es un documento común: se toca en una rama `docs/<tema>`, nunca desde la rama de un módulo.
- `docs/avance/`: un apartado por módulo con sus puntos, con el estado que ya lleva cada fichero.

Así el porcentaje del OS y el de `avance.py` salen de los mismos puntos, y dos PR no chocan por las fases.

## Cómo calcula el OS

- Cuenta solo las hojas (los apartados sin hijos). Terminada vale 1, en curso 0,5, pendiente y bloqueada 0. Porcentaje = suma ÷ número de hojas. No usa los pesos del avance: un módulo grande pesa más porque tiene más puntos.
- El estado de una fase con hijos sale de ellos. La marca que pongas en una fase con apartados se ignora.
- Si faltan «Presentación de demo», «Desarrollo», «Integración en infraestructura» o «Pruebas y entrega», las añade vacías, y una fase vacía cuenta como hoja pendiente. El script avisa si falta alguna.
- Al reimportar, gana la marca del fichero. Un apartado sin marca conserva el estado que tenga en el OS si se llama igual. Si cambias el nombre de un apartado, pierde su estado.
- Límites: 300 apartados, 3 niveles, 160 caracteres por nombre. Códigos en minúscula, empezando por letra, de 2 a 40 caracteres, sin repetir. El script lo comprueba.

## Montarlo (fase 6)

1. Copia `assets/docs/fases-base.md` a `docs/fases-base.md`. Cambia `{{PROYECTO}}`, quita los apartados que no apliquen (sin migración, fuera «Migración de datos») y marca `[x]` lo ya hecho: maqueta, alcance, mockups.
2. En cada fichero de `docs/avance/`, la línea `Código: asistencia`. Corto y fácil de recordar al escribir commits. Si falta, el script lo saca del nombre del fichero (`M4-asistencia.md` → `asistencia`).
3. Los puntos de `docs/avance/` los ve el cliente en el OS: escríbelos en su lenguaje («Emisión de facturas con serie», no «POST /facturas»).
4. Genera y comprueba: `python3 "${CLAUDE_SKILL_DIR}/scripts/fases.py" -o /tmp/fases-<proyecto>.md`. Si sale un error, corrígelo en el fichero que nombra.
5. Dile a la persona que importe ese fichero en el OS (Trabajo > Fases > Importar fases) y que vincule el repo en el mismo Trabajo con la rama `develop`. Sin rama, el OS lee la rama por defecto (normalmente `main`) y no verá los módulos hasta la entrega.

## Commits y PR

El OS pone en cada apartado los commits que lo nombran: `#asistencia`, `[asistencia]` o `fase:asistencia` en el mensaje. Esto sí es automático. Los `#12` no cuentan (son incidencias de GitHub).

- Cada commit de un módulo lleva su código: `Asistencia: falta justificada #asistencia`.
- Con «Squash and merge», el commit que queda en `develop` es el título del PR. El código va también en el título: `M4 · Asistencia a sesiones #asistencia`.
- Lo de infraestructura y entrega, con los códigos de la base: `#servidor`, `#seguridad`, `#demo`, `#produccion`.

## Mantenerlo

El estado de los módulos ya se mantiene en `docs/avance/`; no hay nada más que tocar. Lo que sí hay que hacer:

- **Reimportar** cuando se integra un módulo en `develop`, se cierra una demo o algo cambia de estado de forma visible para el cliente. Genera el fichero desde `develop` actualizado, no desde la rama de un módulo, y pide a la persona que lo suba con «Reimportar». El porcentaje del OS no cambia hasta entonces.
- **Demo, infraestructura y entrega** (fases 8 y 9): sus marcas en `docs/fases-base.md`, en una rama `docs/<tema>`.
- **Cambio de alcance**: un módulo nuevo es un fichero nuevo en `docs/avance/`; uno que sale, se borra. El porcentaje sube o baja de golpe: avisa a la persona antes de reimportar, porque el cliente lo nota.
- **Estados cambiados a mano en el OS**: si alguien marca algo allí, pásalo a `docs/avance/` o a la base antes de la siguiente reimportación, o se pierde. Si el porcentaje del OS no se parece al de `avance.py`, pregunta.
