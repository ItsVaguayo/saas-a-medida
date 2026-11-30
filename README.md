<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/banner-oscuro.svg">
  <img alt="saas-a-medida: un SaaS a medida para tu cliente, del primer cuestionario a producción" src=".github/readme/banner-claro.svg" width="100%">
</picture>

<br>
<br>

[![Versión](https://img.shields.io/badge/versión-1.3.0-2563eb?style=for-the-badge)](.claude-plugin/plugin.json)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-d97757?style=for-the-badge)](https://docs.claude.com/en/docs/claude-code)
[![Licencia](https://img.shields.io/badge/licencia-CC_BY--NC_4.0-0b1220?style=for-the-badge)](LICENSE)

**[Instalar](#-instalación)** · **[Las fases](#-las-fases)** · **[Para el cliente](#-para-el-cliente)** · **[El kit](#-el-kit-de-interfaz)** · **[Equipo](#-en-equipo)** · **[Licencia](#-licencia)**

</div>

<br>

Un proyecto a medida se tuerce casi siempre en los mismos sitios: el alcance se queda en el aire, el cliente contesta tarde, dos personas tocan lo mismo y nadie sabe cuánto falta.

Este plugin le da a Claude un método para cada uno de esos puntos. En cada fase sabe qué tiene que salir, cuándo se da por cerrada, qué skill usar y qué preguntarte antes de seguir. **Tú decides**: Claude prepara, te pregunta con un menú y no envía nada al cliente sin que lo hayas visto.

<table>
<tr>
<td width="25%" align="center"><h3>11</h3>fases, del cuestionario al soporte</td>
<td width="25%" align="center"><h3>72</h3>piezas de interfaz listas para copiar</td>
<td width="25%" align="center"><h3>7</h3>skills de diseño y accesibilidad dentro</td>
<td width="25%" align="center"><h3>1, 2 o más</h3>personas por proyecto</td>
</tr>
</table>

## ⚡ Instalación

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

### Y luego, hablar normal

Abre Claude Code en la carpeta del proyecto, o en una vacía, y di lo que tengas:

```text
> empezamos un SaaS para una autoescuela, te paso el cuestionario
> ¿por dónde seguimos?
> revisa el PR de Lucía
```

La skill se carga sola. En un proyecto ya empezado mira sus ficheros y su historial, te dice en qué fase está y sigue desde ahí.

## 🧭 Las fases

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/fases-oscuro.svg">
  <img alt="Las 11 fases: arranque (equipo, información, maqueta), acuerdo (alcance, plan, mockups), construcción (plan técnico, módulos) y entrega (demo, producción, soporte)" src=".github/readme/fases-claro.svg" width="100%">
</picture>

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

Puede haber varias abiertas a la vez. Al cerrar el proyecto se apuntan las lecciones, para que la skill llegue mejor al siguiente.

</details>

## 📄 Para el cliente

Lo que ve el cliente sale con el mismo cuidado que el código. Nada se le envía sin que lo revises.

<table>
<tr>
<td width="50%" valign="top">

**Documento de alcance en PDF**

Qué entra, qué se conecta con sus sistemas, qué queda fuera y qué necesitamos de él. Con tu nombre y tu color.

</td>
<td width="50%" valign="top">

**Panel de dudas**

Cada pregunta explicada fácil, con el porqué y las opciones. Las respuestas se guardan en la propia tarjeta y el equipo tiene su pestaña técnica aparte.

</td>
</tr>
<tr>
<td colspan="2"><img src=".github/readme/alcance.png" alt="Las tres páginas del documento de alcance de ejemplo"></td>
</tr>
<tr>
<td width="50%"><img src=".github/readme/dudas.png" alt="Panel de dudas con dos preguntas abiertas para el cliente"></td>
<td width="50%" valign="top">

**Avance en el OS de Custom Soft Lab**

`scripts/fases.py` convierte el avance de cada módulo en el mapa de fases que se importa en la ficha del trabajo. De ahí sale el porcentaje que ve el cliente.

```markdown
# Desarrollo
- M1. Usuarios y accesos #usuarios
  - [x] Invitación por correo
  - [~] Recuperar contraseña
- M2. Facturas #facturas
  - [!] Serie por año
  - Envío por correo
```

Los commits con `#facturas` aparecen solos en su módulo.

</td>
</tr>
</table>

## 🧩 El kit de interfaz

41 módulos en React y CSS plano, con catálogo y pruebas, más 31 componentes complementarios. Se copian al proyecto y toman el tema de sus variables: cambias el color, el radio o la densidad y cambia todo.

<img src=".github/readme/kit-tablero.png" alt="Catálogo del kit: tablero con tarjetas que se arrastran entre columnas">

<table>
<tr>
<td width="50%"><img src=".github/readme/kit-marco.png" alt="Marco de la app con lateral, cabecera y tabla de clientes"></td>
<td width="50%"><img src=".github/readme/kit-paleta.png" alt="Paleta de comandos abierta en modo oscuro"></td>
</tr>
<tr>
<td width="50%"><img src=".github/readme/kit-tabla.png" alt="Tabla con selección, orden y estados"></td>
<td width="50%"><img src=".github/readme/componentes.png" alt="Catálogo de componentes complementarios con barra lateral"></td>
</tr>
</table>

<details>
<summary><b>Los 41 módulos del kit</b></summary>

<br>

| Grupo | Módulos |
|---|---|
| **Funciones** | Formato (importes, fechas y números en español), `useBusqueda`, `useEstadoUrl`, `useAlmacen`, `useAtajo`, `useCopiar`, `useSeleccion` |
| **Animaciones** | Aparecer, CifraAnimada, Esqueleto, Colapsable, ListaAnimada, Progreso, BotonEstado, TransicionVista |
| **Interactivos** | Avisos, Diálogo, Cajón, Paleta de comandos, Menú, Combo, Pestañas, Segmentado, Interruptor, Pista, Tabla, Filtros, Paginación, Subir archivos, Selector de fecha, Tablero, Edición en línea, Campo de etiquetas, Pasos |
| **Apartados** | Marco, BarraCristal, Cifras, Gráfico, Estados, Actividad, Primeros pasos |

Los textos y los formatos vienen en español de España. Cada módulo trae su demo con datos extremos: nombres larguísimos, listas vacías, importes de siete cifras.

</details>

## 👥 En equipo

| | |
|---|---|
| 🧱 **Reparto por módulos enteros** | Contrato, back, pantalla y tests en manos de una persona. Cada módulo lleva su fichero de avance, así que dos PR no chocan. |
| 🔔 **Aviso de PR** | Al abrir Claude y cada 15 minutos: en qué fase está el proyecto, qué PR esperan tu revisión y cuáles tuyos tienen cambios pedidos. |
| 🔍 **Revisión en dos niveles** | En cada PR, código, simplificación, datos extremos y seguridad si toca. Antes de la demo, una pasada entera de diseño, móvil y accesibilidad. |
| 🛡️ **CI y ramas protegidas** | Plantilla de GitHub Actions y cuatro niveles de protección para `develop` y `main`, que eliges con el menú. |
| 🤖 **Guías para cualquier IA** | Cómo se construye y se comprueba cada módulo, para que otro modelo u otro agente llegue al mismo resultado. |
| 🗳️ **Decisiones con menú** | Alcance, diseño, reparto o ramas: opciones explicadas y la recomendada primero, nunca escondidas en un párrafo. |

## 🚀 Hasta producción

- **Antes de diseñar, productos reales.** Claude mira dos o tres apps que ya resuelvan la pantalla antes de inventar la suya.
- **Textos sin tono de IA.** Lo que explica cosas en una demo va en un bloque marcado, y un comprobador impide que llegue a producción.
- **Migración de datos como un módulo más**, con ensayo antes del día bueno.
- **Lista de salida** con seguridad y textos legales para España y la UE.
- **Despliegue con red:** copia previa, comprobación de salud, vuelta atrás automática y copia nocturna fuera del servidor.

<details>
<summary><b>Skills de terceros incluidas</b></summary>

<br>

`impeccable` · `web-design-guidelines` · `emil-design-eng` · `mobile-native` · `fixing-accessibility` · `break-ui` · `vercel-react-best-practices`

Copiadas sin cambios de sus autores, cada una con su licencia. Detalle en [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

</details>

## 🧰 Requisitos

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

<br>

<div align="center">
<sub>Hecho con Claude Code por <a href="https://github.com/ItsVaguayo">ItsVaguayo</a></sub>
</div>
