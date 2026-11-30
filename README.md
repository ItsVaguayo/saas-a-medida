<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/banner-oscuro.svg">
  <img alt="saas-a-medida: un SaaS a medida para tu cliente, del primer cuestionario a producción" src=".github/readme/banner-claro.svg" width="100%">
</picture>

<br>
<br>

[![Versión](https://img.shields.io/badge/versión-1.3.0-2563eb?style=flat-square)](.claude-plugin/plugin.json)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-d97757?style=flat-square)](https://docs.claude.com/en/docs/claude-code)
[![Licencia](https://img.shields.io/badge/licencia-CC_BY--NC_4.0-555?style=flat-square)](LICENSE)
[![Idioma](https://img.shields.io/badge/idioma-español-555?style=flat-square)](#)

[Instalación](#instalación) · [Así se trabaja](#así-se-trabaja) · [Las fases](#las-fases) · [Lo que recibe el cliente](#lo-que-recibe-el-cliente) · [El kit](#el-kit-de-interfaz) · [En equipo](#en-equipo)

</div>

<br>

Claude Code escribe código muy rápido. Lo que no trae de serie es el oficio de llevar un proyecto para un cliente: cerrar el alcance antes de programar, preguntarle lo que falta sin marearlo, repartir el trabajo sin pisarse y saber en todo momento cuánto queda.

Este plugin le enseña ese oficio. Son once fases, y en cada una Claude sabe qué tiene que salir, cuándo se da por cerrada y qué te tiene que preguntar antes de seguir.

| Donde se tuerce un proyecto | Lo que hace el plugin |
|---|---|
| El alcance se queda en el aire | Un documento de alcance en PDF que el cliente lee en cinco minutos: qué entra, qué no y qué necesitamos de él |
| El cliente contesta tarde y a medias | Un panel con cada duda explicada fácil y sus opciones, donde responde en la propia tarjeta |
| Dos personas tocan lo mismo | Reparto por módulos enteros, un fichero de avance por módulo y aviso de los PR que esperan revisión |
| Nadie sabe cuánto falta | El avance sale de puntos comprobables, y de ahí el porcentaje que ve el cliente |
| Cada pantalla se inventa desde cero | 72 piezas de interfaz ya probadas, y la norma de mirar productos reales antes de diseñar |
| La demo se cuela en producción | Lista de salida con seguridad, textos legales y un despliegue que vuelve atrás solo si falla |

## Instalación

```bash
claude plugin marketplace add ItsVaguayo/saas-a-medida
```

```bash
claude plugin install saas-a-medida@saas-a-medida
```

Con él se instalan solos `feature-dev`, `frontend-design`, `pr-review-toolkit` y `claude-security`, del marketplace oficial de Anthropic. Al activarlo te pide el nombre y la web que saldrán en los PDF para clientes; puedes dejarlos vacíos.

<details>
<summary><b>Solo en un proyecto, actualizar y compañeros</b></summary>

<br>

- **Solo en un proyecto:** instálalo con `--scope project` desde su carpeta.
- **Actualizar:** `claude plugin update saas-a-medida@saas-a-medida` y reinicia Claude Code.
- **Compañeros:** la fase 0 deja en el repo un `.claude/settings.json` que declara el plugin y un `CLAUDE.md` con los dos comandos. Al abrir el proyecto, Claude Code les avisa de que falta.
- **Opcionales:** en el primer proyecto te ofrece por grupos Figma, Playwright, ahorro de tokens o plugins legales, y solo instala lo que elijas.

</details>

## Así se trabaja

Abres Claude Code en la carpeta del proyecto, o en una vacía, y hablas normal. La skill se carga sola.

```text
> empezamos un SaaS para una autoescuela, te paso el cuestionario
> ¿por dónde seguimos?
> revisa el PR de Lucía
```

Cuando hay algo que decidir, no lo esconde en un párrafo ni decide por ti. Te lo pregunta con un menú: el contexto dentro de la pregunta, lo que pasa con cada opción y su recomendación la primera.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/sesion-oscuro.svg">
  <img alt="Claude pregunta con un menú cómo poner en el documento de alcance una integración que aún no se ha podido probar" src=".github/readme/sesion-claro.svg" width="100%">
</picture>

En un proyecto ya empezado, mira sus ficheros y su historial, te dice en qué fase está y sigue desde ahí. Y nada sale hacia el cliente sin pasar por ti: Claude lo prepara y tú lo envías.

## Las fases

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/fases-oscuro.svg">
  <img alt="Las once fases en cuatro bloques: arranque (equipo, información, maqueta), acuerdo (alcance, plan, mockups), construcción (plan técnico, módulos) y entrega (demo, producción, soporte)" src=".github/readme/fases-claro.svg" width="100%">
</picture>

Puede haber varias abiertas a la vez: se puede estar desarrollando con dudas del cliente todavía pendientes.

<details>
<summary><b>Qué sale de cada fase y cuándo se cierra</b></summary>

<br>

| | Fase | Qué sale | Se cierra cuando |
|:-:|---|---|---|
| **0** | Equipo y proyecto | Ficha, `CLAUDE.md`, `docs/`, CI y ramas protegidas | confirmas equipo y carpetas |
| **1** | Información del cliente | Lo que contó, y sus dudas en un panel | lo que decide el alcance tiene respuesta |
| **2** | Maqueta base | Demo de partida o referencia, stack decidido | confirmas la base |
| **3** | Documento de alcance | PDF para el cliente | lo revisas y lo envías tú |
| **4** | Plan de la plataforma | Pantallas, roles y recorridos | lo apruebas |
| **5** | Mockups y estilo | Dos o tres direcciones, la elegida en variables | eliges una |
| **6** | Plan técnico | Especificación, reparto, ramas, avance por módulo | lo das por bueno |
| **7** | Desarrollo | Un PR por módulo, revisado y con el CI en verde | todo está en `develop` |
| **8** | Demo al cliente | Guion, datos de demo, correcciones | el cliente da su conformidad por escrito |
| **9** | Producción | Despliegue seguro, legal y copias que salen del servidor | se ha probado una restauración |
| **10** | Soporte | Registro de cambios e incidencias | no se cierra |

Al cerrar el proyecto se apuntan las lecciones, para que la skill llegue mejor al siguiente.

</details>

## Lo que recibe el cliente

### Un documento de alcance que se entiende

Qué entra, qué se conecta con sus sistemas, qué queda fuera y qué necesitamos de él. Sale en PDF con tu nombre y tu color, y cada integración lleva su estado: se hace, con condición, por comprobar o no se hace.

<img src=".github/readme/alcance.png" alt="Las tres páginas del documento de alcance de ejemplo: portada, módulos e integraciones, y lo que se necesita del cliente">

### Un panel para sus dudas

<table>
<tr>
<td width="56%"><img src=".github/readme/dudas.png" alt="Panel de dudas con dos preguntas abiertas para el cliente, una de ellas marcada como bloqueante"></td>
<td width="44%" valign="top">

Cada pregunta va explicada fácil, con el porqué y las opciones que vemos. El cliente responde en la propia tarjeta.

Si una duda bloquea un módulo, se ve. El resto del trabajo sigue mientras tanto.

El equipo tiene una pestaña con el detalle técnico. Con el enlace de solo lectura, el cliente no la ve.

</td>
</tr>
</table>

### El porcentaje de avance, sin inventarlo

Cada módulo tiene sus puntos sacados de la especificación: hecho, a medias, falta o espera al cliente. `scripts/fases.py` los convierte en el mapa de fases que se importa en el OS de Custom Soft Lab, y de ahí sale el porcentaje que ve el cliente.

```markdown
# Desarrollo
- M1. Usuarios y accesos #usuarios
  - [x] Invitación por correo
  - [~] Recuperar contraseña
- M2. Facturas #facturas
  - [!] Serie por año
  - Envío por correo
```

Un commit con `#facturas` en el mensaje aparece solo en su módulo.

## El kit de interfaz

41 módulos en React y CSS plano, con catálogo y pruebas, y otros 31 componentes complementarios. Se copian al proyecto y toman el tema de sus variables: cambias el color, el radio o la densidad y cambia todo. Vienen en claro y en oscuro.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/app-oscuro.png">
  <img alt="El armazón de una app montado con el kit: lateral, cabecera y tabla de clientes" src=".github/readme/app-claro.png" width="100%">
</picture>

<table>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/kit-tablero-oscuro.png"><img alt="Tablero con tarjetas en columnas" src=".github/readme/kit-tablero-claro.png"></picture>
<br><b>Tablero.</b> Tarjetas que se arrastran con ratón, con el dedo y con el teclado.
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/kit-actividad-oscuro.png"><img alt="Historial de actividad agrupado por días" src=".github/readme/kit-actividad-claro.png"></picture>
<br><b>Actividad.</b> Quién hizo qué y cuándo, agrupado por días.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/kit-selector-fecha-oscuro.png"><img alt="Selector de fecha con calendario" src=".github/readme/kit-selector-fecha-claro.png"></picture>
<br><b>Selector de fecha.</b> De lunes a domingo, en español y manejable con el teclado.
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/kit-estados-oscuro.png"><img alt="Estado vacío de una lista de facturas" src=".github/readme/kit-estados-claro.png"></picture>
<br><b>Estados.</b> Vacío, sin resultados, error, sin permiso y sin conexión.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/kit-pasos-oscuro.png"><img alt="Formulario por pasos" src=".github/readme/kit-pasos-claro.png"></picture>
<br><b>Pasos.</b> Un formulario largo partido en tramos: no se avanza con el paso mal.
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/kit-primeros-pasos-oscuro.png"><img alt="Lista de primeros pasos de una cuenta nueva" src=".github/readme/kit-primeros-pasos-claro.png"></picture>
<br><b>Primeros pasos.</b> Lo que falta por montar en una cuenta nueva. Los pasos se marcan solos.
</td>
</tr>
</table>

Cada demo del catálogo lleva datos difíciles a propósito: un nombre larguísimo, un importe de siete cifras, una fila sin correo. Si la pieza aguanta eso, aguanta al cliente.

<details>
<summary><b>Los 41 módulos del kit</b></summary>

<br>

| Grupo | Módulos |
|---|---|
| **Funciones** | Formato (importes, fechas y números en español), `useBusqueda`, `useEstadoUrl`, `useAlmacen`, `useAtajo`, `useCopiar`, `useSeleccion` |
| **Animaciones** | Aparecer, CifraAnimada, Esqueleto, Colapsable, ListaAnimada, Progreso, BotonEstado, TransicionVista |
| **Interactivos** | Avisos, Diálogo, Cajón, Paleta de comandos, Menú, Combo, Pestañas, Segmentado, Interruptor, Pista, Tabla, Filtros, Paginación, Subir archivos, Selector de fecha, Tablero, Edición en línea, Campo de etiquetas, Pasos |
| **Apartados** | Marco, BarraCristal, Cifras, Gráfico, Estados, Actividad, Primeros pasos |

Para verlo en tu equipo, desde `skills/saas-a-medida/assets/kit`:

```bash
npm install && npm run dev
```

</details>

## En equipo

Sirve igual para una persona sola. Con dos o más, añade esto:

| | |
|---|---|
| **Reparto por módulos enteros** | Contrato, back, pantalla y tests en manos de una persona. Nadie espera a nadie. |
| **Aviso de PR** | Al abrir Claude y cada 15 minutos: qué PR esperan tu revisión, también los que ya revisaste y han cambiado, y cuáles tuyos tienen cambios pedidos. |
| **Revisión en dos niveles** | En cada PR, código, simplificación, datos extremos y seguridad si toca. Antes de la demo, una pasada entera de diseño, móvil y accesibilidad. |
| **CI y ramas protegidas** | Plantilla de GitHub Actions y cuatro niveles de protección para `develop` y `main`, que eliges al empezar. |
| **Guías para cualquier IA** | Cómo se construye y se comprueba cada módulo, para que otro modelo u otro agente llegue al mismo resultado. |
| **Quien no lleva al cliente no decide alcance** | Si te habla otra persona del equipo, Claude apunta la duda para quien lleva el contacto y sigue con lo demás. |

## Hasta producción

- **Textos sin tono de IA.** Lo que explica cosas en una demo va en un bloque marcado, y un comprobador impide que llegue a producción.
- **Ningún dato real del cliente** en la semilla, en los tests ni en el repo, aunque nos pase el Excel.
- **Migración de datos como un módulo más**, con ensayo antes del día bueno.
- **Lista de salida** con seguridad y textos legales para España y la UE.
- **Despliegue con red:** copia previa, comprobación de salud, vuelta atrás automática y copia nocturna fuera del servidor.

## Requisitos

| Herramienta | Para qué |
|---|---|
| Claude Code reciente | todo |
| `gh` con sesión iniciada | avisos, revisiones de PR y protección de ramas |
| `python3` | aviso de PR, avance y fases del OS |
| Chrome, Chromium o Playwright | generar los PDF |
| `pdftoppm` (`poppler-utils`) | revisar las páginas de los PDF |

El panel de dudas usa los artifacts de claude.ai. Sin ellos, las dudas van a `docs/dudas-cliente.md`.

<details>
<summary><b>Estructura del repo</b></summary>

<br>

```text
.claude-plugin/          manifiesto del plugin y del marketplace
hooks/hooks.json         fase en curso al abrir la sesión y aviso de PR cada 15 minutos
skills/saas-a-medida/
  SKILL.md               el flujo, las reglas y la tabla de fases
  references/            una guía por fase y las que valen para varias
  assets/                plantillas: documentos, PDF, panel de dudas, fases del OS, despliegue,
                         el kit (kit/) y los componentes complementarios (componentes/)
  scripts/               PDF, aviso de PR, avance, fases del OS, protección de ramas y comprobaciones
skills/<otras>/          skills de terceros, cada una con su LICENSE y su ORIGEN.md
```

</details>

<details>
<summary><b>Skills de terceros incluidas</b></summary>

<br>

`impeccable` · `web-design-guidelines` · `emil-design-eng` · `mobile-native` · `fixing-accessibility` · `break-ui` · `vercel-react-best-practices`

Copiadas sin cambios de sus autores, cada una con su licencia. Detalle en [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

</details>

## Licencia

© 2026 [ItsVaguayo](https://github.com/ItsVaguayo) · [Creative Commons Atribución-NoComercial 4.0](LICENSE)

Puedes usarlo, cambiarlo y compartirlo citando a ItsVaguayo como autor, con un enlace a este repositorio y diciendo si lo has modificado. Venderlo o usarlo principalmente para sacar dinero, no. Para eso, escríbeme.

Las skills de terceros incluidas mantienen su propia licencia: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
