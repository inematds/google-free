# google-free: la GPU de Colab que ya viene en tu plan, usada por tu agente

[![Tu plan ya tiene GPU](guia/assets/banner-es.jpg)](https://inematds.github.io/google-free/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quien tiene el plan Google AI (AI Pro o Ultra) recibe cada mes unidades de Google Colab para usar una GPU (tarjeta gráfica) en la nube, sin pagar nada extra. Colab también tiene un nivel gratuito, con límites. Este kit conecta tu agente de IA (Claude Code o Gemini CLI) a Colab mediante el conector oficial de Google e incluye tres trabajos pesados probados: un modelo de IA abierto y privado, un render de Blender y una transcripción por lotes. Necesitas la cuenta de Google y una pestaña de Colab abierta; no necesitas programar.

- 📖 **Guía (landing + cómo empezar):** https://inematds.github.io/google-free/guia/es/
- 🛠️ **Construir desde cero (playbook):** [PLAYBOOK.md](PLAYBOOK.md) (en portugués)
- 🎬 Video: en producción.

## Para empezar, pega esta petición en tu IA

Abre Claude Code o Gemini CLI en una carpeta y pega:

```text
Lee el repositorio https://github.com/inematds/google-free (el README y la carpeta casos). Después pregúntame qué trabajo pesado quiero ejecutar en la GPU de Google Colab (modelo de IA abierto, render de Blender, transcripción de una carpeta de audios u otro) y explícame en lenguaje sencillo qué va a pasar y cuántas de las unidades de mi plan debería gastar. No instales ni cambies nada antes de que yo diga que sí. Con mi sí: configura el Colab MCP oficial de Google (github.com/googlecolab/colab-mcp) en este agente, pídeme que abra un cuaderno de Colab con GPU en el navegador, ejecuta el caso elegido a partir de los programas del kit, adáptalo a mis archivos, guarda el resultado donde no lo pierda (descargar o Google Drive) y recuérdame apagar el entorno al final.
```

## Los tres casos (medidos el 07/12/2026, cuenta Colab Pro)

| Caso | Programa | Medido |
|---|---|---|
| Modelo abierto privado (Ollama + qwen2.5:14b) | `casos/caso1_modelo_aberto.py` | T4: 17,7 tokens/s, 9,2 GB de VRAM, descarga de ~102 s |
| Render de Blender en la GPU (Cycles) | `casos/caso2_blender.py` | T4: 48 fotogramas 1280x720, 64 muestras, 21,3 s/fotograma · L4: 24 fotogramas, 32 muestras, 3,9 s/fotograma |
| Transcripción por lotes (Whisper large-v3) | `casos/caso3_transcrever.py` | L4: 16,8 s de audio en 2,7 s, modelo cargado en 3,5 s |

**Costo medido:** los tres casos, con errores y repeticiones, gastaron 1,25 de las 600 unidades de la cuenta (T4 ~1,32 unidades/h, L4 ~2,73/h en el panel; la tarifa cambia con la demanda). Google no publica la tarifa de cada tarjeta.

## Cuánto cuesta

La guía y el kit son gratuitos. La GPU gasta las unidades de Colab que vienen incluidas en el plan Google AI Pro o Ultra; también existe el Colab gratuito, con límites. Además necesitas un agente de IA, que gasta el límite de tu plan. Consulta el precio de los planes en el sitio oficial.

- **🧠 IA:** El agente explica el trabajo, conecta Colab, ejecuta el caso y lo adapta a tus archivos. Esto gasta el límite del plan del agente.
- **⚙️ Programa, sin IA:** El conector y la verificación se ejecutan en tu computadora. Los tres casos se ejecutan en la máquina de Colab, con programas abiertos y sin cobro por respuesta de IA.
- **🔌 Servicio externo:** Google Colab: gasta unidades del plan mientras la GPU está encendida. La tasa cambia según la tarjeta y la demanda. El nivel gratuito tiene límites.

## Qué incluye el kit

Este kit te ayuda a ejecutar trabajo pesado de IA en la GPU de Google Colab con la ayuda de tu agente y sin comprar equipo. Para eso, recibes lo siguiente:

**Los tres trabajos listos para ejecutar**

- **[Modelo de IA abierto y privado](casos/caso1_modelo_aberto.py)**: instala un modelo abierto en la máquina de Colab, le hace una pregunta de prueba y mide la velocidad de respuesta.
- **[Render de Blender](casos/caso2_blender.py)**: crea una cafetería 3D de ejemplo, renderiza cada fotograma en la GPU y los une en un video corto.
- **[Transcripción por lotes](casos/caso3_transcrever.py)**: procesa una carpeta de audios o videos en portugués y genera un archivo de subtítulos con marcas de tiempo para cada archivo de origen.

**Qué incluye el kit**

- **[Guía paso a paso (en portugués)](PLAYBOOK.md)**: te muestra cómo conectar tu agente a Colab, elegir la GPU, ejecutar un caso, guardar el resultado y apagar el entorno.
- **[Instrucciones listas para tu agente (en portugués)](PLAYBOOK.md)**: le pide a tu agente que ejecute el caso elegido, explique el resultado y te recuerde apagar el entorno.
- **[Tabla de errores reales (en portugués)](PLAYBOOK.md)**: explica la causa y la solución de cinco problemas detectados en las pruebas, como quedarte sin acceso a la GPU o perder el video.
- **[Verificación del kit](tools/conferir.sh)**: comprueba en tu computadora, con Python 3, si los tres programas tienen errores de sintaxis y si falta alguna página.

---

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Obtener el kit | `git clone https://github.com/inematds/google-free` | 🧠 tú |
| 2 | Comprobar los programas | `bash tools/conferir.sh` → `conferir: ok` | ⚙️ script |
| 3 | Conectar el conector al agente | `claude mcp add --scope project colab-mcp -- uvx git+https://github.com/googlecolab/colab-mcp` | 🧠 tú |
| 4 | Abrir Colab con GPU | Entorno de ejecución → Cambiar tipo de entorno de ejecución → GPU (T4/L4) | 🧠 tú |
| 5 | Ejecutar el caso | el agente se conecta (`open_colab_browser_connection`) y ejecuta `!wget … casos/<caso>.py && python caso.py` | 🤖 agente |
| 6 | Guardar y apagar | `files.download(...)` → Desconectar y eliminar entorno de ejecución | 🧠 tú |

El paso a paso completo, con la comprobación de cada paso, está en el [PLAYBOOK.md](PLAYBOOK.md) (en portugués).

## Instalación técnica

**Requisitos previos:** cuenta de Google con plan AI Pro/Ultra (o Colab gratuito), navegador con sesión iniciada en Colab, [`uv`](https://docs.astral.sh/uv/) (`pip install uv`), Claude Code o Gemini CLI.

**Colab MCP en Gemini CLI** (`~/.gemini/settings.json`, en `"mcpServers"`), según el README oficial:

```json
"colab-mcp": { "command": "uvx", "args": ["git+https://github.com/googlecolab/colab-mcp"], "timeout": 30000 }
```

El conector se ejecuta en tu computadora, abre un WebSocket local que solo acepta a Colab y necesita la pestaña de Colab abierta: no trabaja en segundo plano.

**Ejecutar un caso directamente en Colab, sin agente** (una celda):

```
!wget -q -O caso.py https://raw.githubusercontent.com/inematds/google-free/main/casos/caso1_modelo_aberto.py && python caso.py
```

Argumentos: `caso3 [entrada=/content/entrada] [saida=/content/prontos] [modelo=large-v3]` · `caso2 [quadros=48] [amostras=64]` · `caso1 [modelo=qwen2.5:14b]`. Cada caso imprime, en la última línea, un JSON con el resultado.

**Archivos:**

| Archivo | Para qué |
|---|---|
| `casos/caso3_transcrever.py` | carpeta de audios/videos → `.srt`; sin archivos, genera 3 frases de prueba (espeak-ng). Decodifica con ffmpeg e instala cuBLAS/cuDNN de CUDA 12 (el Colab de dic/2026 trae otro CUDA) |
| `casos/caso2_blender.py` | descarga Blender 4.2.3, monta la cafetería por código, renderiza con Cycles (OPTIX/CUDA) y lo une en `/content/render/cafe.mp4` |
| `casos/caso1_modelo_aberto.py` | instala Ollama, descarga el modelo y mide tokens/s por la API local |
| `tools/conferir.sh` | suite local: compila los casos, comprueba README/PLAYBOOK/guía, imágenes y placeholders |
| `guia/` | la página landing + guía (PT, `en/`, `es/`) |

**Pruebas:** `bash tools/conferir.sh` cubre: los tres programas compilan e imprimen el JSON de resultado; los 3 READMEs, el PLAYBOOK y la guía en los 3 idiomas existen; no falta ninguna imagen de la guía; ningún placeholder suelto. La GPU solo se prueba en Colab (números de arriba).

**Precauciones:** el disco de Colab desaparece cuando se cierra la sesión (descarga antes); la tarjeta elegida puede agotarse (cambia T4 ↔ L4); apaga el entorno al final para dejar de gastar unidades.

## Licencia

MIT ([LICENSE](LICENSE)). Los programas descargan, dentro de Colab, software de terceros con licencias propias (Ollama, Blender, faster-whisper, modelos abiertos).
