<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:38bdf8,50:2563eb,100:1e3a8a&text=saas-a-medida&fontColor=ffffff&fontSize=66&fontAlignY=36&desc=Plugin%20de%20Claude%20Code%20para%20hacer%20software%20a%20medida&descAlignY=57&descSize=19&animation=fadeIn" alt="saas-a-medida, plugin de Claude Code para hacer software a medida" width="100%">

<a href="#así-se-trabaja"><img src="https://readme-typing-svg.demolab.com?font=Inter&weight=700&size=26&duration=2600&pause=1100&color=2563EB&center=true&vCenter=true&width=760&height=48&lines=Del+cuestionario+del+cliente+a+producci%C3%B3n;Un+alcance+en+PDF+que+el+cliente+entiende;Un+PR+por+m%C3%B3dulo%2C+revisado+antes+de+entrar;72+piezas+de+interfaz+listas+para+copiar;T%C3%BA+decides.+Claude+prepara+y+pregunta" alt="Del cuestionario del cliente a producción"></a>

<br>

[![Versión](https://img.shields.io/badge/versión-1.4.0-2563eb?style=for-the-badge)](.claude-plugin/plugin.json)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://docs.claude.com/en/docs/claude-code)
[![Licencia](https://img.shields.io/badge/licencia-CC_BY--NC_4.0-1e40af?style=for-the-badge&logo=creativecommons&logoColor=white)](LICENSE)
[![Estrellas](https://img.shields.io/github/stars/ItsVaguayo/saas-a-medida?style=for-the-badge&logo=github&color=0b1220)](https://github.com/ItsVaguayo/saas-a-medida/stargazers)
[![Último cambio](https://img.shields.io/github/last-commit/ItsVaguayo/saas-a-medida?style=for-the-badge&label=último%20cambio&color=0ea5e9)](https://github.com/ItsVaguayo/saas-a-medida/commits/main)

**[Instalación](#-instalación)** &nbsp;·&nbsp; **[Así se trabaja](#-así-se-trabaja)** &nbsp;·&nbsp; **[Las fases](#-las-fases)** &nbsp;·&nbsp; **[El cliente](#-lo-que-recibe-el-cliente)** &nbsp;·&nbsp; **[El kit](#-el-kit-de-interfaz)** &nbsp;·&nbsp; **[En equipo](#-en-equipo)** &nbsp;·&nbsp; **[Seguridad](#-seguridad)** &nbsp;·&nbsp; **[Skills](#-skills)**

</div>

<br>

Claude Code escribe código muy rápido. Lo que no trae de serie es el oficio de llevar un proyecto para un cliente: cerrar el alcance antes de programar, preguntarle lo que falta sin marearlo, repartir el trabajo sin pisarse y saber en todo momento cuánto queda.

Este plugin le enseña ese oficio. Son once fases, y en cada una Claude sabe qué tiene que salir, cuándo se da por cerrada y qué te tiene que preguntar antes de seguir.

<table>
<tr>
<td width="33%" valign="top">
<h3>📄 Alcance cerrado</h3>
Un PDF que el cliente lee en cinco minutos: qué entra, qué no y qué necesitamos de él.
</td>
<td width="33%" valign="top">
<h3>💬 Dudas con respuesta</h3>
Un panel con cada pregunta explicada fácil, donde el cliente contesta en la propia tarjeta.
</td>
<td width="33%" valign="top">
<h3>📊 Avance real</h3>
Sale de puntos comprobables, y de ahí el porcentaje que ve el cliente.
</td>
</tr>
<tr>
<td width="33%" valign="top">
<h3>👥 Equipo sin choques</h3>
Reparto por módulos enteros y aviso de los PR que esperan revisión.
</td>
<td width="33%" valign="top">
<h3>🧩 72 piezas de interfaz</h3>
Probadas, en claro y oscuro, que se copian al proyecto.
</td>
<td width="33%" valign="top">
<h3>🚀 Salida segura</h3>
Seguridad, textos legales y un despliegue que vuelve atrás solo si falla.
</td>
</tr>
</table>

<img src=".github/readme/linea.svg" width="100%" alt="">

## ⚡ Instalación

```bash
claude plugin marketplace add ItsVaguayo/saas-a-medida
```

```bash
claude plugin install saas-a-medida@saas-a-medida
```

> [!NOTE]
> Con él se instalan solos `feature-dev`, `frontend-design`, `pr-review-toolkit` y `claude-security`, del marketplace oficial de Anthropic. Al activarlo te pide el nombre y la web que saldrán en los PDF para clientes; puedes dejarlos vacíos.

<details>
<summary><b>Solo en un proyecto, actualizar y compañeros</b></summary>

<br>

- **Solo en un proyecto:** instálalo con `--scope project` desde su carpeta.
- **Actualizar:** `claude plugin update saas-a-medida@saas-a-medida` y reinicia Claude Code.
- **Compañeros:** la fase 0 deja en el repo un `.claude/settings.json` que declara el plugin y un `CLAUDE.md` con los dos comandos. Al abrir el proyecto, Claude Code les avisa de que falta.
- **Opcionales:** en el primer proyecto te ofrece por grupos Figma, Playwright, ahorro de tokens o plugins legales, y solo instala lo que elijas.

</details>

## 💬 Así se trabaja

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

> [!IMPORTANT]
> Nada sale hacia el cliente sin pasar por ti. Claude prepara el documento, el mensaje o la demo, y tú lo revisas y lo envías.

En un proyecto ya empezado, mira sus ficheros y su historial, te dice en qué fase está y sigue desde ahí.

## 🧭 Las fases

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/fases-oscuro.svg">
  <img alt="Las once fases en cuatro bloques: arranque (equipo, información, maqueta), acuerdo (alcance, plan, mockups), construcción (plan técnico, módulos) y entrega (demo, producción, soporte)" src=".github/readme/fases-claro.svg" width="100%">
</picture>

> [!TIP]
> Puede haber varias abiertas a la vez. Se puede estar desarrollando con dudas del cliente todavía pendientes: lo que espera respuesta se marca y el resto sigue.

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

<img src=".github/readme/linea.svg" width="100%" alt="">

## 📄 Lo que recibe el cliente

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

Un commit con <kbd>#facturas</kbd> en el mensaje aparece solo en su módulo.

<img src=".github/readme/linea.svg" width="100%" alt="">

## 🧩 El kit de interfaz

<img src="https://skillicons.dev/icons?i=react,vite,css,js,vitest&theme=light" alt="React, Vite, CSS, JavaScript y Vitest" height="44">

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

> [!TIP]
> Cada demo del catálogo lleva datos difíciles a propósito: un nombre larguísimo, un importe de siete cifras, una fila sin correo. Si la pieza aguanta eso, aguanta al cliente.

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

## 👥 En equipo

Sirve igual para una persona sola. Con dos o más, añade esto:

| | |
|---|---|
| 🧱 **Reparto por módulos enteros** | Contrato, back, pantalla y tests en manos de una persona. Nadie espera a nadie. |
| 🔔 **Aviso de PR** | Al abrir Claude y cada 15 minutos: qué PR esperan tu revisión, también los que ya revisaste y han cambiado, y cuáles tuyos tienen cambios pedidos. |
| 🔍 **Revisión en dos niveles** | En cada PR, código, simplificación, datos extremos y seguridad si toca. Antes de la demo, una pasada entera de diseño, móvil y accesibilidad. |
| 🛡️ **CI y ramas protegidas** | Plantilla de GitHub Actions y cuatro niveles de protección para `develop` y `main`, que eliges al empezar. |
| 🤖 **Guías para cualquier IA** | Cómo se construye y se comprueba cada módulo, para que otro modelo u otro agente llegue al mismo resultado. |
| 🙋 **Quien no lleva al cliente no decide alcance** | Si te habla otra persona del equipo, Claude apunta la duda para quien lleva el contacto y sigue con lo demás. |

## 🚀 Hasta producción

- [x] **Textos sin tono de IA.** Lo que explica cosas en una demo va en un bloque marcado, y un comprobador impide que llegue a producción.
- [x] **Ningún dato real del cliente** en la semilla, en los tests ni en el repo, aunque nos pase el Excel.
- [x] **Migración de datos como un módulo más**, con ensayo antes del día bueno.
- [x] **Lista de salida** con seguridad y textos legales para España y la UE.
- [x] **Despliegue con red:** copia previa, comprobación de salud, vuelta atrás automática y copia nocturna fuera del servidor.

## 🔒 Seguridad

No hay una skill de seguridad copiada dentro del plugin: la seguridad va por tres caminos que se instalan o vienen aparte, más una lista propia.

| | Qué es | Cuándo actúa |
|---|---|---|
| **`/security-review`** | Viene con Claude Code | En cada PR que toca algo sensible, y sobre el repo entero antes de producción |
| **`claude-security`** | Plugin oficial de Anthropic, se instala solo con este | Auditoría a fondo antes de desplegar |
| **`security-guidance`** | Opcional, grupo «seguridad continua» | Avisa mientras se edita. Gasta tokens en cada turno |

Y antes de cada despliegue, la fase 9 comprueba esto a mano:

- [x] Contraseñas con hash lento (scrypt, bcrypt o argon2)
- [x] Cookie de sesión `HttpOnly`, `Secure` y `SameSite`, que caduca y se puede cerrar en todos los dispositivos
- [x] Límite de intentos y bloqueo temporal en el inicio de sesión
- [x] Ninguna ruta devuelve datos de otro cliente o de otro rol
- [x] Subidas con el tipo comprobado por contenido y tamaño máximo
- [x] Cabeceras: `Content-Security-Policy`, `Strict-Transport-Security` y compañía
- [x] Dependencias sin fallos conocidos y ningún secreto en el historial del repo

> [!WARNING]
> Claude pregunta antes de construir cualquier cosa que cambie permisos o envíe datos a terceros: familias, clientes finales u otras empresas.

## 🧠 Skills

**Vienen dentro del plugin** (11, copiadas sin cambios de sus autores, cada una con su licencia):

| Skill | Para qué | Autor |
|---|---|---|
| `impeccable` | Auditoría y pulido de diseño | Paul Bakaus |
| `emil-design-eng` | Detalles de pulido de interfaz | Emil Kowalski |
| `animate` | Crear las animaciones de una pantalla | Emil Kowalski |
| `review-animations` | Revisar animaciones ya hechas | Emil Kowalski |
| `prototype` | Varias versiones de una pieza para elegir | Emil Kowalski |
| `pick-ui-library` | Elegir librería de interfaz con criterio | Emil Kowalski |
| `mobile-native` | Que la web se sienta nativa en el móvil | Emil Kowalski |
| `break-ui` | Probar pantallas con datos extremos | Emil Kowalski |
| `fixing-accessibility` | Etiquetas, teclado, foco y contraste | Julien Thibeaut |
| `web-design-guidelines` | Revisión contra las pautas de Vercel | Vercel |
| `vercel-react-best-practices` | Rendimiento de React | Vercel |

**Se instalan solas con él:** `feature-dev` · `frontend-design` · `pr-review-toolkit` · `claude-security`

**Recomendadas, las ofrece en el primer proyecto:** `doc-coauthoring` para redactar con el cliente, `compound-engineering` para el plan técnico, los plugins legales de `claude-para-abogados`, Playwright, Figma y `context7`. Si ya tienes `typography-audit` o `accessible-animation`, también las usa.

Licencias y orígenes en [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## 🧰 Requisitos

<img src="https://skillicons.dev/icons?i=github,py,bash,nodejs&theme=light" alt="GitHub, Python, Bash y Node.js" height="40">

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

## 📜 Licencia

© 2026 [ItsVaguayo](https://github.com/ItsVaguayo) · [Creative Commons Atribución-NoComercial 4.0](LICENSE)

Puedes usarlo, cambiarlo y compartirlo citando a ItsVaguayo como autor, con un enlace a este repositorio y diciendo si lo has modificado. Venderlo o usarlo principalmente para sacar dinero, no. Para eso, escríbeme.

Las skills de terceros incluidas mantienen su propia licencia: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=120&color=0:38bdf8,50:2563eb,100:1e3a8a&section=footer" alt="" width="100%">

</div>
