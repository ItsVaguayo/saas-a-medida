<div align="center">

# saas-a-medida

**Plugin de Claude Code para hacer un SaaS a medida para un cliente, del primer cuestionario a producción.**

Para una persona sola, una pareja o un equipo entero.

[![Versión](https://img.shields.io/badge/versión-1.3.0-0b1f44?style=flat-square)](.claude-plugin/plugin.json)
[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-d97757?style=flat-square)](https://docs.claude.com/en/docs/claude-code)
[![Licencia](https://img.shields.io/badge/licencia-CC_BY--NC_4.0-ef9b20?style=flat-square)](LICENSE)
[![Idioma](https://img.shields.io/badge/idioma-español-2563eb?style=flat-square)](#)

[Instalación](#instalación) · [Cómo se usa](#cómo-se-usa) · [Las fases](#las-fases) · [Qué trae](#qué-trae) · [Licencia](#licencia)

</div>

---

Un proyecto a medida se tuerce casi siempre en los mismos sitios: el alcance se queda en el aire, el cliente contesta tarde, dos personas tocan lo mismo y nadie sabe cuánto falta. Este plugin le da a Claude un método para cada uno de esos puntos. En cada fase sabe qué tiene que salir, cuándo se da por cerrada, qué skill usar y qué preguntarte antes de seguir.

Tú decides. Claude prepara, pregunta con un menú y no envía nada al cliente sin que lo hayas revisado.

## Instalación

```bash
claude plugin marketplace add ItsVaguayo/saas-a-medida
```

```bash
claude plugin install saas-a-medida@saas-a-medida
```

Con él se instalan solos, desde el marketplace oficial de Anthropic, los plugins de los que depende: `feature-dev`, `frontend-design`, `pr-review-toolkit` y `claude-security`. Al activarlo te pide el nombre y la web que saldrán en los PDF para clientes. Puedes dejarlos vacíos.

En el primer proyecto te ofrece por grupos lo opcional (Figma, Playwright, ahorro de tokens, plugins legales…) y solo instala lo que elijas. Si lo quieres solo en un proyecto, instálalo con `--scope project` desde su carpeta. Tus compañeros no tienen que hacer nada raro: la fase 0 deja en el repo un `.claude/settings.json` que declara el plugin y un `CLAUDE.md` con los dos comandos.

Para actualizarlo:

```bash
claude plugin marketplace update saas-a-medida
```

## Cómo se usa

Abre Claude Code en la carpeta del proyecto, o en una vacía si aún no existe, y habla normal:

> empezamos un SaaS para una autoescuela, te paso el cuestionario

> ¿por dónde seguimos?

> revisa el PR de Lucía

La skill se carga sola. Si quieres llamarla a mano: `/saas-a-medida:saas-a-medida`. En un proyecto ya empezado, mira sus ficheros y su historial, te dice en qué fase está y sigue desde ahí.

## Las fases

```mermaid
flowchart LR
    F0[0 · Equipo] --> F1[1 · Información]
    F1 --> F2[2 · Maqueta]
    F2 --> F3[3 · Alcance PDF]
    F3 --> F4[4 · Plan]
    F4 --> F5[5 · Mockups]
    F5 --> F6[6 · Plan técnico]
    F6 --> F7[7 · Módulos]
    F7 --> F8[8 · Demo]
    F8 --> F9[9 · Producción]
    F9 --> F10[10 · Soporte]
    F8 -. correcciones .-> F7
```

| | Fase | Qué sale |
|---|---|---|
| 0 | Equipo y proyecto | Ficha del proyecto, `CLAUDE.md`, carpeta `docs/`, CI y ramas protegidas a tu medida |
| 1 | Información del cliente | Lo que contó el cliente, y sus dudas en un panel aparte |
| 2 | Maqueta base | Demo de partida o referencia elegida, y el stack decidido |
| 3 | Documento de alcance | PDF para el cliente: qué se hace, qué no y qué necesitamos de él |
| 4 | Plan de la plataforma | Pantallas, roles y recorridos |
| 5 | Mockups y estilo | Dos o tres direcciones; la elegida queda fijada en variables |
| 6 | Plan técnico | Especificación, reparto por módulos, ramas y avance por módulo |
| 7 | Desarrollo | Un PR por módulo, revisado, con el CI en verde e integrado |
| 8 | Demo al cliente | Guion, datos de demo y conformidad por escrito |
| 9 | Producción | Despliegue con seguridad, textos legales y copias que salen del servidor |
| 10 | Soporte | Registro de cambios e incidencias |

Puede haber varias abiertas a la vez. Al cerrar el proyecto se apuntan las lecciones, para que la skill aprenda del siguiente.

## Qué trae

### Para decidir rápido

- **Menú para cada decisión.** Alcance, diseño, reparto o ramas: te lo pregunta con opciones explicadas y la recomendada primero, nunca escondido en un párrafo.
- **Nada inventado.** Antes de diseñar una pantalla mira dos o tres productos reales que ya lo resuelvan.

### Para el cliente

- **Documento de alcance en PDF** con estilo sobrio de documento técnico.
- **Panel de dudas** con cada pregunta explicada fácil y las respuestas guardadas. Con el enlace de solo lectura, el cliente no ve la pestaña técnica.
- **Avance en el OS de Custom Soft Lab.** `scripts/fases.py` convierte el avance de cada módulo en el mapa de fases que se importa en la ficha del trabajo, y de ahí sale el porcentaje que ve el cliente. Los commits con `#codigo` aparecen solos en su módulo.

### Para el equipo

- **Reparto por módulos enteros**: contrato, back, pantalla y tests en manos de una persona. Cada módulo lleva su propio fichero de avance, así que dos PR no chocan.
- **Guías de desarrollo para cualquier IA**: cómo se construye y se comprueba el back y las pantallas de un módulo, para que otro modelo u otro agente llegue al mismo resultado.
- **CI y ramas protegidas**: plantilla de GitHub Actions y cuatro niveles de protección para `develop` y `main`, de nada a estricta.
- **Aviso de PR** al abrir Claude y cada 15 minutos: en qué fase está el proyecto, qué PR esperan tu revisión (también los que ya revisaste y han cambiado) y cuáles tuyos tienen cambios pedidos.
- **Revisión en dos niveles**: en cada PR, código, simplificación, datos extremos y seguridad si toca; antes de la demo, una pasada completa de diseño, móvil y accesibilidad.

### Para construir

- **Kit de 41 módulos de interfaz** en React y CSS plano, con catálogo y pruebas: tabla, diálogo, avisos, paleta de comandos, selector de fecha, tablero con arrastre, gráficos, estados vacíos y de error. Y 31 componentes complementarios para lo que el kit no cubre. Se copian al proyecto y toman su tema de las variables.
- **Migración de datos como un módulo más**, con ensayo antes de producción.
- **Textos de la app sin tono de IA.** Las explicaciones de las demos van en un bloque marcado, y un comprobador impide que lleguen a producción.

### Para producción

- **Lista de salida**: seguridad y textos legales para España y la UE.
- **Despliegue con red**: copia previa, comprobación de salud y vuelta atrás automática, más una copia nocturna que sale del servidor.

### Skills incluidas

`impeccable` · `web-design-guidelines` · `emil-design-eng` · `mobile-native` · `fixing-accessibility` · `break-ui` · `vercel-react-best-practices`

Copiadas sin cambios de sus autores, cada una con su licencia. Detalle en [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Requisitos

| Herramienta | Para qué |
|---|---|
| Claude Code reciente | todo |
| `gh` con sesión iniciada (`gh auth login`) | avisos, revisiones de PR y protección de ramas |
| `python3` | aviso de PR, avance y fases del OS |
| Chrome, Chromium o Playwright | generar los PDF |
| `pdftoppm` (`poppler-utils`) | revisar las páginas de los PDF |

El panel de dudas usa los artifacts de claude.ai. Sin ellos, las dudas van a `docs/dudas-cliente.md`.

## Estructura

```text
.claude-plugin/          manifiesto del plugin y del marketplace
hooks/hooks.json         fase en curso al abrir la sesión y aviso de PR cada 15 minutos
skills/saas-a-medida/
  SKILL.md               el flujo, las reglas y la tabla de fases
  references/            una guía por fase y las que valen para varias
  assets/                plantillas de documentos, PDF, panel de dudas, fases del OS, despliegue,
                         el kit (kit/) y los componentes complementarios (componentes/)
  scripts/               PDF, aviso de PR, avance, fases del OS, protección de ramas y comprobaciones
skills/<otras>/          skills de terceros, cada una con su LICENSE y su ORIGEN.md
```

## Licencia

© 2026 [ItsVaguayo](https://github.com/ItsVaguayo). Publicado con la licencia [Creative Commons Atribución-NoComercial 4.0](LICENSE) (CC BY-NC 4.0).

Puedes usarlo, cambiarlo y compartirlo, citando a ItsVaguayo como autor con un enlace a este repositorio y diciendo si lo has modificado. Lo que no se permite es venderlo ni usarlo principalmente para sacar beneficio comercial. Para eso, escríbeme.

Las skills de terceros incluidas mantienen su propia licencia: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
