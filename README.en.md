# google-free — the Colab GPU that already comes with your plan, used by your agent

[![Your plan already has a GPU](guia/assets/banner-en.jpg)](https://inematds.github.io/google-free/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Google AI plan subscribers (AI Pro or Ultra) get Google Colab units every month to use a cloud GPU (graphics card) at no extra cost. Colab also has a free tier, with limits. This kit connects your AI agent (Claude Code or Gemini CLI) to Colab through Google's official connector and includes three tested heavy workloads: a private open AI model, a Blender render and a batch transcription. You need a Google account and an open Colab tab; you don't need to code.

- 📖 **Guide (landing + getting started):** https://inematds.github.io/google-free/guia/en/
- 🛠️ **Build from scratch (playbook):** [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)
- 🎬 Video: in production.

## To get started, paste this request into your AI

Open Claude Code or Gemini CLI in a folder and paste:

```text
Read the repository https://github.com/inematds/google-free (the README and the casos folder). Then ask me which heavy workload I want to run on the Google Colab GPU (open AI model, Blender render, transcription of a folder of audio files, or something else) and explain in plain language what will happen and roughly how many of my plan's units it should use. Don't install or change anything before I say yes. Once I say yes: set up Google's official Colab MCP (github.com/googlecolab/colab-mcp) in this agent, ask me to open a Colab notebook with a GPU in the browser, run the chosen case using the kit's programs, adapt it to my files, save the result somewhere I won't lose it (download or Google Drive) and remind me to shut down the runtime at the end.
```

## The three cases (measured on Dec 7, 2026, Colab Pro account)

| Case | Program | Measured |
|---|---|---|
| Private open model (Ollama + qwen2.5:14b) | `casos/caso1_modelo_aberto.py` | T4: 17.7 tokens/s, 9.2 GB of VRAM, ~102 s download |
| Blender render on GPU (Cycles) | `casos/caso2_blender.py` | T4: 48 frames 1280x720, 64 samples, 21.3 s/frame · L4: 24 frames, 32 samples, 3.9 s/frame |
| Batch transcription (Whisper large-v3) | `casos/caso3_transcrever.py` | L4: 16.8 s of audio in 2.7 s, model loaded in 3.5 s |

**Measured cost:** the three cases, including errors and retries, used 1.25 of the account's 600 units (T4 ~1.32 units/h, L4 ~2.73/h on the dashboard; the rate changes with demand). Google does not publish the rate for each GPU.

## How much it costs

The guide and the kit are free. The GPU uses the Colab units that come with the Google AI Pro or Ultra plan; there's also free Colab, with limits. You still need an AI agent, which uses your plan's limit. Check plan prices on the official site.

- **🧠 AI:** The agent explains the job, connects Colab, runs the case, and adapts it to your files. This uses the agent plan's limit.
- **⚙️ Software, no AI:** The connector and the check run on your computer. The three cases run on Colab's machine, with open programs and no charge per AI response.
- **🔌 External service:** Google Colab: uses plan units while the GPU is on. The rate changes with the card and demand. The free tier has limits.

## What’s in the kit

This kit helps you run heavy AI work on Google Colab's GPU with your agent's help and without buying hardware. Here’s what you get:

**Three ready-made jobs**

- **[An open, private AI model](casos/caso1_modelo_aberto.py)**: installs an open model on the Colab machine, asks it a test question, and measures how fast it responds.
- **[A Blender render](casos/caso2_blender.py)**: builds a sample 3D coffee shop, renders each frame on the GPU, and puts the frames together into a short video.
- **[Batch transcription](casos/caso3_transcrever.py)**: takes a folder of Portuguese audio or video files and creates a timed subtitle file for each one.

**What's included**

- **[Step-by-step playbook (in Portuguese)](PLAYBOOK.md)**: shows you how to connect your agent to Colab, select a GPU, run a case, save the result, and shut down the runtime.
- **[Ready-to-use prompt for your agent (in Portuguese)](PLAYBOOK.md)**: tells your agent to run the case you choose, explain the result, and remind you to shut down the runtime.
- **[Table of errors found during testing (in Portuguese)](PLAYBOOK.md)**: explains what caused five problems found during testing and how to fix them, including running out of GPU resources and losing a video.
- **[Kit check](tools/conferir.sh)**: uses Python 3 on your computer to check the three programs for syntax errors and see if any pages are missing.

---

## The process, start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Get the kit | `git clone https://github.com/inematds/google-free` | 🧠 you |
| 2 | Check the programs | `bash tools/conferir.sh` → `conferir: ok` | ⚙️ script |
| 3 | Connect the connector to the agent | `claude mcp add --scope project colab-mcp -- uvx git+https://github.com/googlecolab/colab-mcp` | 🧠 you |
| 4 | Open Colab with a GPU | Runtime → Change runtime type → GPU (T4/L4) | 🧠 you |
| 5 | Run the case | the agent connects (`open_colab_browser_connection`) and runs `!wget … casos/<caso>.py && python caso.py` | 🤖 agent |
| 6 | Save and shut down | `files.download(...)` → Disconnect and delete runtime | 🧠 you |

The complete step-by-step, with a check for each step, is in [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese).

## Technical installation

**Prerequisites:** Google account with an AI Pro/Ultra plan (or free Colab), a browser logged into Colab, [`uv`](https://docs.astral.sh/uv/) (`pip install uv`), Claude Code or Gemini CLI.

**Colab MCP in Gemini CLI** (`~/.gemini/settings.json`, under `"mcpServers"`), as in the official README:

```json
"colab-mcp": { "command": "uvx", "args": ["git+https://github.com/googlecolab/colab-mcp"], "timeout": 30000 }
```

The connector runs on your computer, opens a local WebSocket that only accepts Colab and needs the Colab tab open: it does not work in the background.

**Run a case directly in Colab, without an agent** (one cell):

```
!wget -q -O caso.py https://raw.githubusercontent.com/inematds/google-free/main/casos/caso1_modelo_aberto.py && python caso.py
```

Arguments: `caso3 [entrada=/content/entrada] [saida=/content/prontos] [modelo=large-v3]` · `caso2 [quadros=48] [amostras=64]` · `caso1 [modelo=qwen2.5:14b]`. Each case prints a JSON with the result on its last line.

**Files:**

| File | Purpose |
|---|---|
| `casos/caso3_transcrever.py` | folder of audio/video files → `.srt`; with no files, generates 3 test utterances (espeak-ng). Decodes with ffmpeg and installs CUDA 12 cuBLAS/cuDNN (the Dec/2026 Colab ships a different CUDA) |
| `casos/caso2_blender.py` | downloads Blender 4.2.3, builds the coffee shop in code, renders with Cycles (OPTIX/CUDA) and joins it into `/content/render/cafe.mp4` |
| `casos/caso1_modelo_aberto.py` | installs Ollama, downloads the model and measures tokens/s through the local API |
| `tools/conferir.sh` | local suite: compiles the cases, checks README/PLAYBOOK/guide, images and placeholders |
| `guia/` | the landing page + guide (PT, `en/`, `es/`) |

**Tests:** `bash tools/conferir.sh` covers: the three programs compile and print the result JSON; the 3 READMEs, the PLAYBOOK and the guide in all 3 languages exist; no guide image is missing; no stray placeholders. The GPU can only be tested in Colab (numbers above).

**Caveats:** Colab's disk disappears when the session closes (download first); the chosen GPU may be unavailable (switch T4 ↔ L4); shut down the runtime at the end to stop spending units.

## License

MIT ([LICENSE](LICENSE)). Inside Colab, the programs download third-party software with its own licenses (Ollama, Blender, faster-whisper, open models).
